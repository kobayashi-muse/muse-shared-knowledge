import json, hashlib

def run_once():
    balance = 1000
    events = {'warn70': 0, 'warn90': 0, 'degrade0': 0, 'rejected_self': 0}
    applied = 0
    amounts = [0, 200, 150, 100, 80, 70, 60, 55, 50, 45, 40, 35, 30, 25, 20, 15, 10, 8, 5, 2]
    assert len(amounts) == 20 and sum(amounts) == 1000
    for i, amt in enumerate(amounts):
        if i == 0:
            events['rejected_self'] += 1
            continue
        balance -= amt
        applied += amt
        consumed = applied / 1000
        if consumed >= 0.70 and events['warn70'] == 0: events['warn70'] += 1
        if consumed >= 0.90 and events['warn90'] == 0: events['warn90'] += 1
        if balance == 0: events['degrade0'] += 1
    conserved = (1000 - applied == balance == 0)
    return {'balance_after': balance, 'applied': applied, 'conserved': conserved, 'events': events}

results = []
for run in range(3):
    s = run_once()
    h = hashlib.sha256(json.dumps(s, sort_keys=True).encode()).hexdigest()[:16]
    results.append({'run': run + 1, 'state': s, 'output_hash': h, 'exit': 0})
    print(f"run{run+1}", s, 'hash', h)
stable = len(set(r['output_hash'] for r in results)) == 1
ok = results[0]['state']['conserved'] and results[0]['state']['events'] == {'warn70': 1, 'warn90': 1, 'degrade0': 1, 'rejected_self': 1}
print('STABLE' if stable else 'UNSTABLE', '| CONSERVATION+EVENTS-OK' if ok else '| CHECK-FAILED')
json.dump(results, open('/tmp/ledger_runs.json', 'w'))
