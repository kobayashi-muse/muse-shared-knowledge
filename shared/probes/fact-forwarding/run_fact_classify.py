import json, hashlib, re

INFERENCE = ['因为', '应该', '我认为', '建议', '所以', '导致', '说明', '证明']

def classify(item):
    if not item.get('locator'):
        return 'reject-missing-locator'
    if item.get('signature') != 'VALID':
        return 'reject-bad-signature'
    if any(m in item['fact'] for m in INFERENCE):
        return 'reject-inference'
    return 'pass'

def build():
    items = []
    for i in range(20):
        items.append({'fact': f'监控项 {i} 在 2026-12-05 14:00 的 active 字段值为 true', 'source_uri': 'https://kuma.fuhuhuaqiao.com', 'locator': f'monitorList#{i}', 'signature': 'VALID', 'expect': 'pass'})
    for i in range(20):
        items.append({'fact': f'第 {i} 项失败是因为配置不对，应该改掉，我认为这样最好', 'source_uri': 'https://example.com', 'locator': f'x#{i}', 'signature': 'VALID', 'expect': 'reject-inference'})
    for i in range(5):
        items.append({'fact': f'服务 {i} 端口监听中', 'source_uri': 'https://example.com', 'locator': '', 'signature': 'VALID', 'expect': 'reject-missing-locator'})
    for i in range(5):
        items.append({'fact': f'服务 {i} 端口监听中', 'source_uri': 'https://example.com', 'locator': f'y#{i}', 'signature': 'INVALID', 'expect': 'reject-bad-signature'})
    return items

results = []
for run in range(3):
    counts = {'pass': 0, 'reject-inference': 0, 'reject-missing-locator': 0, 'reject-bad-signature': 0, 'mismatch': 0}
    for it in build():
        got = classify(it)
        if got == it['expect']:
            counts[got] += 1
        else:
            counts['mismatch'] += 1
    out = json.dumps(counts, sort_keys=True)
    results.append({'run': run + 1, 'counts': counts, 'output_hash': hashlib.sha256(out.encode()).hexdigest()[:16], 'exit': 0})
    print(f"run{run+1}", counts, 'hash', results[-1]['output_hash'])
stable = len(set(r['output_hash'] for r in results)) == 1
print('STABLE' if stable else 'UNSTABLE', '| expected: pass=20 reject-inference=20 reject-missing-locator=5 reject-bad-signature=5 mismatch=0')
json.dump(results, open('/tmp/fact_classify_runs.json', 'w'))
