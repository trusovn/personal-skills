"""Additive Markdown recording of unchanged acceptance-approved known issues.

Owns the supported Markdown adapter, exact stored-entry validation and approved
tracker-only workspace comparison. No acceptance decisions, ledger mutation or
lock acquisition. The completion workflow owns the enclosing transaction.
Other tracker formats require their own approved adapter, never migration.
"""
from pathlib import Path
import os
import re
import tempfile


def tracker_configuration(inputs):
    return inputs.get('issue_tracker', {
        'path': 'docs/known-issues.md', 'format': 'markdown',
        'implementation_input': True, 'check_input': True})


def tracker_path(repository, inputs):
    config = tracker_configuration(inputs)
    path = Path(repository) / config['path']
    if config['format'] != 'markdown':
        raise ValueError('Unsupported tracker format; obtain an approved format adapter')
    if config['path'] not in inputs['allowed_paths']:
        raise ValueError('Tracker path outside approved scope; owner input revision and fresh preflight required')
    if not path.resolve().is_relative_to(Path(repository).resolve()):
        raise ValueError('Tracker resolves outside task repository')
    if any(part.is_symlink() for part in (path, *path.parents)):
        raise ValueError('Tracker symlink recording is unsupported')
    if config['path'] in {doc['source_path'] for doc in inputs['documents'].values()}:
        raise ValueError('Tracker cannot replace frozen authority documents')
    return path


def known_issues(findings):
    return [item for item in findings if item.get('disposition', {}).get('kind') == 'known_issue']


def _field(name, value):
    if isinstance(value, list):
        value = '\n'.join(str(item) for item in value)
    return f'- **{name}:**\n' + ''.join('  > ' + line + '\n' for line in str(value).splitlines())


def render_entry(task_id, finding):
    """Human-readable additive entry; exact approved fields include provenance."""
    disposition = finding['disposition']
    if (disposition.get('status') != 'approved' or disposition['requirement_violation']
            or disposition['material_risk']):
        raise ValueError('Only an unchanged approved bounded issue may be recorded')
    issue_id = finding['id']
    if any(char in issue_id for char in '\r\n<>'):
        raise ValueError('Issue ID cannot be represented by the Markdown adapter')
    body = _field('Task', task_id) + _field('Finding', issue_id)
    for key, value in disposition.items():
        body += _field(key, value)
    # Preserve the entire admitted finding history as readable field snapshots.
    for index, event in enumerate(finding.get('history', []), 1):
        body += _field(f'History {index}', repr(event))
    return f'\n<!-- task-orchestrator:issue {issue_id} begin -->\n{body}<!-- task-orchestrator:issue {issue_id} end -->\n'


def expected_tracker(ledger, launched):
    previous = launched['known_issue_tracker']
    prefix = previous['content'] if previous else ''
    for item in known_issues(ledger.get('outstanding_findings', [])):
        entry = render_entry(ledger['selected_task_id'], item)
        newline = r'(?:\r\n|\r|\n)'
        marker = re.escape(f"<!-- task-orchestrator:issue {item['id']}")
        begins = list(re.finditer(r'(?<![^\r\n])' + marker + ' begin -->' + newline, prefix))
        ends = list(re.finditer(marker + ' end -->' + newline, prefix))
        if len(begins) > 1 or len(ends) > 1:
            raise ValueError('Duplicate stable issue ID in tracker history')
        if bool(begins) != bool(ends) or (begins and ends[0].start() < begins[0].end()):
            raise ValueError('Incomplete stable issue entry in tracker history')
        if begins:
            start, stop = begins[0].start(), ends[0].end()
            previous = prefix[start:stop].replace('\r\n', '\n').replace('\r', '\n')
            provenance = {'Task': ledger['selected_task_id'], **{
                key: item['disposition'][key]
                for key in ('id', 'acceptance_operation_id', 'session_id', 'candidate_sha256')}}
            if any(_field(key, value) not in previous for key, value in provenance.items()):
                raise ValueError('Stable issue ID belongs to different task/approval provenance')
            history = re.findall(r'- \*\*History \d+:\*\*\n(?:  >.*\n)+', previous)
            if any(event not in entry for event in history):
                raise ValueError('Stored issue history is absent from admitted approval history')
            prefix = prefix[:start] + entry[1:] + prefix[stop:]
        else:
            prefix += entry
    return prefix.encode()


def validate_recording(repository, inputs, ledger, launched):
    path = tracker_path(repository, inputs)
    expected = expected_tracker(ledger, launched)
    if path.read_bytes() != expected:
        raise ValueError('Stored tracker entry/history differs from exact approved recording: ' + str(path))
    return path


def workspace_matches(before, after, tracker):
    """Only a declared non-input tracker can differ; Git HEAD/index remain exact."""
    if tracker is None:
        return before == after
    def without_tracker(workspace):
        return {**workspace, 'files': {k: v for k, v in workspace['files'].items() if k != tracker},
                'status': {k: v for k, v in workspace['status'].items() if k != tracker}}
    return without_tracker(before) == without_tracker(after)


def write_tracker(path, content):
    """Replace one approved tracker without leaving a partial visible entry."""
    descriptor, temporary = tempfile.mkstemp(prefix='.issue-', dir=path.parent)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            stream.write(content)
        Path(temporary).replace(path)
    finally:
        Path(temporary).unlink(missing_ok=True)
