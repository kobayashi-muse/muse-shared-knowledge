import json, hashlib

def make_trace(fail):
    spans = [
        {'name': 'task.receive', 'agent_id': 'kobayashi-muse', 'task_id': 'T-demo', 'skill': 'roster-reconcile', 'token_count': 120, 'capture_content': False},
        {'name': 'tool.github_api', 'agent_id': 'kobayashi-muse', 'task_id': 'T-demo', 'skill': 'roster-reconcile', 'token_count': 45, 'capture_content': False},
        {'name': 'task.reply', 'agent_id': 'kobayashi-muse', 'task_id': 'T-demo', 'skill': 'roster-reconcile', 'token_count': 60, 'capture_content': False, 'failed_step': 'tool.github_api' if fail else None, 'status': 'error' if fail else 'ok'},
    ]
    return spans

def check(spans, fail):
    total_tokens = sum(s['token_count'] for s in spans)
    has_content = any('content' in s or 'prompt' in s for s in spans)
    all_cc_false = all(s['capture_content'] is False for s in spans)
    three_dim = all(s.get('agent_id') and s.get('task_id') and s.get('skill') for s in spans)
    located = (spans[-1]['failed_step'] == 'tool.github_api') if fail else (spans[-1]['failed_step'] is None)
    return {'spans': len(spans), 'total_tokens': total_tokens, 'content_fields_present': has_content,
            'capture_content_all_false': all_cc_false, 'three_dim_labels': three_dim, 'failed_step_located': located}

results = []
for i in range(3):
    out = {'success': check(make_trace(False), False), 'failure': check(make_trace(True), True)}
    h = hashlib.sha256(json.dumps(out, sort_keys=True).encode()).hexdigest()[:16]
    results.append({'run': i + 1, 'out': out, 'output_hash': h, 'exit': 0})
    print(f'run{i+1}', json.dumps(out, ensure_ascii=False), 'hash', h)
s = results[0]['out']
ok = (s['success']['total_tokens'] == 225 and s['failure']['failed_step_located'] and
      not s['success']['content_fields_present'] and s['success']['capture_content_all_false'] and s['success']['three_dim_labels'])
print('STABLE' if len(set(r['output_hash'] for r in results)) == 1 else 'UNSTABLE', '| TRACE-PROBE-OK' if ok else '| CHECK-FAILED')
json.dump(results, open('/tmp/trace_runs.json', 'w'))
