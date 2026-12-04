"""Coordinator final validation, issue recording and one completion publication.

Owns the entire RunCommandLock transaction: reload authority, recheck required
proof/observed sessions, validate actual recording, publish an exclusive immutable
completion and then persist its ledger pointer. Exact retries reconcile that
record; conflicts or drift stop without overwriting it. No commit, release,
automatic recovery, actor launch or acceptance authority.
"""
from contextlib import ExitStack
from pathlib import Path

from . import acceptance
from . import acceptance_workflow
from . import candidate_checks
from . import issue_recording
from . import review_contracts
from . import run_authority
from . import run_records
from . import run_storage as storage


LIMITS = 'Local scripted actors qualify wiring only; sbx/provider/model identity, enforced edit isolation and semantic judgment remain unqualified.'


def _request_authority(run_dir, request):
    ledger, _ = run_authority.load_run_context(run_dir)
    if set(request) != {'expected_version', 'task_id', 'candidate_sha256', 'decision_sha256'}:
        raise ValueError('Exact completion request fields required')
    if type(request['expected_version']) is not int or request['expected_version'] < 1:
        raise ValueError('Invalid expected version')
    inputs = run_authority.load_frozen_inputs(run_dir, ledger)
    if request['task_id'] != inputs['task_id']:
        raise ValueError('Task mismatch')
    if request['candidate_sha256'] != ledger.get('candidate_sha256'):
        raise ValueError('Candidate mismatch')
    if request['decision_sha256'] != ledger.get('evidence', {}).get('acceptance', {}).get('sha256'):
        raise ValueError('Decision mismatch')
    if run_records.active_actor(ledger) or ledger['active_operation_path'] or ledger['active_attempt_id']:
        raise ValueError('Operation active or unknown; inspect terminality before completion')
    if ledger.get('correction_request') or ledger.get('actor_blocker'):
        raise ValueError('Unresolved operational blocker; inspect evidence and intervention')
    return ledger, inputs


def _actor_proof(run_dir, ledger, operation_id):
    operation = run_records.actor_operation(ledger, operation_id)
    if operation['state'] != 'terminal':
        raise ValueError('Required actor is not terminal')
    outcome = operation['transport']['outcome']
    observed, terminal = run_records.read_actor_observation(run_records.actor_directory(run_dir, operation), operation)
    if (not terminal or observed != outcome['observed'] or outcome['blocker']
            or observed.get('exit_code') != 0 or observed.get('stop_requested')
            or observed.get('attempt_outcome') in {'timed_out', 'interrupted'}):
        raise ValueError('Required observed actor proof is invalid: ' + operation_id)
    return operation, observed


def _required_actor_proof(run_dir, ledger, context, decision):
    proof = {}
    sessions = {}
    for stage in ('preflight', 'implement', 'semantic_review', 'acceptance'):
        item = run_records.evidence_view(ledger, stage)
        if item['status'] != 'passed':
            raise ValueError('Current passed required evidence missing: ' + stage)
        operation, observed = _actor_proof(run_dir, ledger, item['operation_id'])
        expected_stage = {'implement': {'implement', 'correction'}}.get(stage, {stage})
        if operation['assignment']['stage'] not in expected_stage:
            raise ValueError('Required evidence operation stage mismatch: ' + stage)
        sessions[stage] = observed['thread_id']
        relative = f"actors/{item['operation_id']}/result.state.json"
        proof[relative] = run_records.sha256_bytes((run_dir / relative).read_bytes())
    producers = {item.get('transport', {}).get('outcome', {}).get('observed', {}).get('thread_id')
                 for item in ledger['actor_operations'] if item['assignment']['stage'] in {'implement', 'correction'}}
    if sessions['semantic_review'] in producers:
        raise ValueError('Collector must be independent of product producers')
    operation = run_records.actor_operation(ledger, ledger['evidence']['acceptance']['operation_id'])
    prior = {item.get('transport', {}).get('outcome', {}).get('observed', {}).get('thread_id')
             for item in ledger['actor_operations'] if item is not operation}
    conditional = {item['session_id'] for item in context['conditional_review_records'].values()}
    if sessions['acceptance'] in prior | conditional:
        raise ValueError('Acceptance must be fresh and separate from prior sessions')
    if decision['observed'] != operation['transport']['outcome']['observed']:
        raise ValueError('Acceptance observed provenance mismatch')
    if context['collection']['observed']['thread_id'] != sessions['semantic_review']:
        raise ValueError('Collector observed provenance mismatch')
    return proof


def completion_context(run_dir, ledger, inputs, *, recording_required):
    evidence = run_records.evidence_view(ledger, 'acceptance')
    if evidence['status'] != 'passed':
        raise ValueError('Current passed separate acceptance required')
    decision = run_records.retained_json(run_dir, evidence['path'], evidence['sha256'])
    review_contracts.validate_acceptance_decision(decision['decision'])
    if decision['decision']['action'] != 'accept':
        raise ValueError('Separate accept decision required')
    if ledger.get('outstanding_findings', []) != decision['findings']:
        raise ValueError('Outstanding findings differ from admitted acceptance')
    acceptance.evaluate_acceptance(decision['findings'], decision['decision'],
        evidence['operation_id'], decision['observed']['thread_id'], ledger['candidate_sha256'])
    launched = storage.read_json(run_dir / f"acceptance-inputs/{evidence['operation_id']}.json")
    tracker = None
    issues = issue_recording.known_issues(ledger.get('outstanding_findings', []))
    if issues:
        path = issue_recording.tracker_path(ledger['repository'], inputs)
        config = issue_recording.tracker_configuration(inputs)
        if recording_required:
            issue_recording.validate_recording(ledger['repository'], inputs, ledger, launched)
        if not config['implementation_input'] and not config['check_input']:
            tracker = config['path']
        elif path.exists() and (launched['known_issue_tracker'] or {}).get('sha256') != run_records.sha256_bytes(path.read_bytes()):
            raise ValueError('Tracker is an implementation/check input; fresh affected evidence and acceptance required')
    context = acceptance_workflow.acceptance_context(run_dir, ledger, inputs, tracker=tracker)
    current = acceptance_workflow.current_acceptance(run_dir, ledger, tracker=tracker)
    if current != decision:
        raise ValueError('Accepted decision is no longer current')
    if tracker is None and launched['known_issue_tracker'] != context['known_issue_tracker']:
        raise ValueError('Tracker context changed; fresh acceptance required')
    preflight = ledger['evidence']['preflight']
    raw = run_records.retained_json(run_dir, preflight['path'], preflight['sha256'])
    preflight_op = run_records.actor_operation(ledger, preflight['operation_id'])
    run_records.validate_observed_result(preflight_op['assignment'], preflight_op['transport']['outcome']['observed'], raw)
    if raw['status'] != 'complete' or raw['readiness']['status'] != 'ready' or raw['readiness']['requirements_complete'] is not True:
        raise ValueError('Retained preflight is incomplete')
    if any(item['status'] != 'passed' for key in ('tools', 'dependencies', 'skills') for item in raw['readiness'][key]):
        raise ValueError('Retained prerequisites are not passed')
    proof = _required_actor_proof(run_dir, ledger, context, decision)
    proof[preflight['path']] = preflight['sha256']
    candidate = candidate_checks.load_current_candidate(run_dir, ledger, inputs, tracker=tracker)
    if candidate['operation_id'] != ledger['evidence']['implement']['operation_id']:
        raise ValueError('Implementation evidence does not own candidate')
    producer = run_records.actor_operation(ledger, candidate['operation_id'])
    raw_path = f"actors/{producer['operation_id']}/result.json"
    raw = run_records.retained_json(run_dir, raw_path, candidate['result_sha256'])
    run_records.validate_observed_result(producer['assignment'], producer['transport']['outcome']['observed'], raw)
    if raw['status'] != 'complete':
        raise ValueError('Retained implementation is incomplete')
    proof[raw_path] = candidate['result_sha256']
    if ledger.get('completion'):
        receipt = ledger['completion']
        published = run_records.retained_json(run_dir, receipt['path'], receipt['sha256'])
        if published != _record(run_dir, ledger, published['request'], context, proof):
            raise ValueError('Persisted completion differs from current exact proof; inspect completion.json')
    return decision, launched, context, proof


def _record(run_dir, ledger, request, context, proof):
    evidence = {**context['evidence'], **proof}
    item = ledger['evidence']['acceptance']
    evidence[item['path']] = item['sha256']
    launch_path = f"acceptance-inputs/{item['operation_id']}.json"
    evidence[launch_path] = run_records.sha256_bytes((run_dir / launch_path).read_bytes())
    issues = issue_recording.known_issues(ledger.get('outstanding_findings', []))
    recording = None
    if issues:
        inputs = run_authority.load_frozen_inputs(run_dir, ledger)
        path = issue_recording.tracker_path(ledger['repository'], inputs)
        recording = {'path': str(path.relative_to(ledger['repository'])),
                     'sha256': run_records.sha256_bytes(issue_recording.expected_tracker(
                         ledger, storage.read_json(run_dir / launch_path)))}
    return {'version': 1, 'request': request, 'run_id': ledger['run_id'],
            'task_id': request['task_id'], 'candidate_sha256': ledger['candidate_sha256'],
            'inputs_sha256': ledger['inputs_sha256'], 'policy_sha256': ledger['policy_sha256'],
            'flow_sha256': ledger['flow_sha256'], 'decision_path': item['path'],
            'decision_sha256': item['sha256'], 'evidence': evidence,
            'known_issues': issues, 'recording': recording,
            'correction_count': ledger['correction_cycle'], 'limitations': LIMITS}


def record_issues(run_dir: Path, request):
    """Coordinator-only additive recording. No acceptance or completion mutation."""
    try:
        with storage.RunCommandLock(run_dir):
            ledger, inputs = _request_authority(run_dir, request)
            if ledger.get('completion'):
                raise ValueError('Task already completed')
            if request['expected_version'] != ledger['revision']:
                raise ValueError('Stale version')
            _, launched, _, _ = completion_context(run_dir, ledger, inputs, recording_required=False)
            if not issue_recording.known_issues(ledger.get('outstanding_findings', [])):
                return {'status': 'not_required'}
            path = issue_recording.tracker_path(ledger['repository'], inputs)
            expected = issue_recording.expected_tracker(ledger, launched)
            previous = launched['known_issue_tracker']
            before = previous['content'].encode() if previous else b''
            current = path.read_bytes() if path.exists() else b''
            if current not in (before, expected):
                raise ValueError('Tracker history changed; reconcile stored recording without overwriting it')
            if current != expected:
                path.parent.mkdir(parents=True, exist_ok=True)
                issue_recording.write_tracker(path, expected)
            # Another writer may have changed relevant inputs during recording.
            completion_context(run_dir, ledger, inputs, recording_required=True)
            return {'status': 'recorded', 'path': str(path), 'sha256': run_records.sha256_bytes(path.read_bytes())}
    except (OSError, ValueError, KeyError, TypeError) as error:
        return {'status': 'refused', 'reason': str(error), 'next_actions': ['inspect stored recording and current proof', 'intervene']}


def _validate_publication(run_dir, request, ledger, inputs, record):
    """Check both sides of each write against the same authority/proof binding."""
    current, current_inputs = _request_authority(run_dir, request)
    if current != ledger or current_inputs != inputs:
        raise ValueError('Completion authority changed during publication; inspect retained proof')
    _, _, context, proof = completion_context(run_dir, current, current_inputs, recording_required=True)
    if _record(run_dir, current, request, context, proof) != record:
        raise ValueError('Completion proof changed during publication; inspect retained proof')
    if (run_dir / 'completion.json').read_bytes() != storage.canonical_record_bytes(record):
        raise ValueError('Completion publication changed; inspect retained proof')


def _archive_refused_publication(run_dir):
    """Keep failed new publication inspectable without advertising completion."""
    path = run_dir / 'completion.json'
    raw = path.read_bytes()
    relative = 'refused-completions/' + run_records.sha256_bytes(raw) + '.json'
    storage.publish_or_reuse_bytes(run_dir / relative, raw)
    path.unlink()
    storage.sync_directory(run_dir)
    return relative


def complete_task(run_dir: Path, request):
    """Publish once for exact current proof; reconcile only exact retained bytes."""
    relative = 'completion.json'
    archive_on_refusal = False
    archived = None
    # Enter inside the handled operation, but release only after refusal cleanup.
    # A retry must not adopt a publication that this writer can still archive.
    with ExitStack() as transaction:
        try:
            transaction.enter_context(storage.RunCommandLock(run_dir))
            ledger, inputs = _request_authority(run_dir, request)
            retained = storage.read_json(run_dir / relative) if (run_dir / relative).exists() else None
            if ledger.get('completion') and retained is None:
                raise ValueError('Persisted completion.json is missing; inspect retained receipt without republishing')
            if not ledger.get('completion') and request['expected_version'] != ledger['revision']:
                raise ValueError('Stale version')
            if retained is not None and retained['request'] != request:
                raise ValueError('Completion request conflicts with retained completion.json; inspect exact original request')
            _, _, context, proof = completion_context(run_dir, ledger, inputs, recording_required=True)
            record = _record(run_dir, ledger, request, context, proof)
            if retained is not None and retained != record:
                raise ValueError('Completion proof conflicts with retained completion.json; inspect without overwriting')
            expected_receipt = {'path': relative, 'sha256': run_records.sha256_bytes(storage.canonical_record_bytes(record))}
            if ledger.get('completion') not in (None, expected_receipt):
                raise ValueError('Persisted completion receipt conflicts with completion.json')
            storage.publish_or_reuse_bytes(run_dir / relative, storage.canonical_record_bytes(record))
            archive_on_refusal = retained is None
            _validate_publication(run_dir, request, ledger, inputs, record)
            digest = run_records.sha256_bytes((run_dir / relative).read_bytes())
            receipt = {'path': relative, 'sha256': digest}
            if ledger.get('completion') not in (None, receipt):
                raise ValueError('Persisted completion receipt conflicts with completion.json')
            if ledger.get('completion') is None:
                before = storage.read_json(run_dir / 'ledger.json')
                ledger['completion'] = receipt
                ledger['state'] = 'completed'
                # Do not release dependencies or select another task.
                ledger['tasks'] = [dict(task, state='accepted') if task['id'] == inputs['task_id'] else task
                                   for task in ledger['tasks']]
                try:
                    run_records.save_actor_ledger(run_dir, ledger)
                    _validate_publication(run_dir, request, ledger, inputs, record)
                except (OSError, ValueError, KeyError, TypeError) as validation_error:
                    try:
                        storage.atomic_write_json(run_dir / 'ledger.json', before)
                    except OSError as rollback_error:
                        # The durable ledger may still reference this publication.
                        archive_on_refusal = False
                        raise ValueError(
                            f'{validation_error}; completion ledger rollback failed: {rollback_error}'
                        ) from rollback_error
                    raise
            return {'status': 'completed', 'path': relative, 'completion': record}
        except (OSError, ValueError, KeyError, TypeError) as error:
            if archive_on_refusal:
                try:
                    archived = _archive_refused_publication(run_dir)
                except (OSError, ValueError) as archive_error:
                    error = ValueError(f'{error}; publication archival failed: {archive_error}')
            return {'status': 'refused', 'reason': str(error),
                    'retained_path': relative if (run_dir / relative).exists() else archived,
                    'next_actions': ['inspect retained completion/proof and retry exact request only if current', 'intervene']}
