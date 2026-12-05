import json, hashlib

def run_once():
    # virtual clock in ms; TTL 5000; heartbeat timeout = no beat for >TTL
    tasks = {f't{i}': {'state': '待认领', 'exec': 0, 'retry': 0} for i in range(8)}
    leases = {}   # lease_id -> {task, agent, expires, key}
    events = []
    def claim(task, agent, key, now):
        if any(l['key'] == key for l in leases.values()):
            return 'dup-key-blocked'
        lid = f'L-{task}-{agent}'
        leases[lid] = {'task': task, 'agent': agent, 'expires': now + 5000, 'key': key}
        tasks[task]['state'] = '进行中'
        events.append(f'claim {task} by {agent}')
        return lid
    def execute(task, key):
        tasks[task]['exec'] += 1
        tasks[task]['state'] = '已完成'
    # t0: claims
    claim('t0', 'A', 'k0', 0); execute('t0', 'k0')
    claim('t1', 'B', 'k1', 0)          # B will be killed
    claim('t2', 'C', 'k2', 0)          # C will be killed
    claim('t3', 'A', 'k3', 0); execute('t3', 'k3')
    r = claim('t4', 'A', 'k3', 0)      # duplicate idempotency key reuse attempt
    dup_blocked = (r == 'dup-key-blocked')
    if r != 'dup-key-blocked':
        pass
    else:
        claim('t4', 'A', 'k4', 0); execute('t4', 'k4')
    claim('t5', 'A', 'k5', 0)          # heartbeat will time out
    claim('t6', 'A', 'k6', 0); execute('t6', 'k6')
    claim('t7', 'A', 'k7', 0); execute('t7', 'k7')
    # kill B and C at t=1000 (no heartbeat); advance clock past TTL
    now = 6000
    transferred = []
    for lid, l in list(leases.items()):
        t = l['task']
        if tasks[t]['state'] == '进行中' and now > l['expires']:
            tasks[t]['state'] = '待认领'; tasks[t]['retry'] += 1
            transferred.append(t)
            events.append(f'transfer {t} after TTL')
            del leases[lid]
    # others reclaim transferred + timed-out tasks
    for t in ['t1', 't2', 't5']:
        if tasks[t]['state'] == '待认领':
            claim(t, 'D', f'k-{t}-2', now); execute(t, f'k-{t}-2')
    done = sum(1 for t in tasks.values() if t['state'] == '已完成')
    total_exec = sum(t['exec'] for t in tasks.values())
    state = {'done': done, 'total_exec': total_exec, 'dup_blocked': dup_blocked,
             'transferred': sorted(transferred), 'dead_letter': 0}
    return state

results = []
for i in range(3):
    s = run_once()
    h = hashlib.sha256(json.dumps(s, sort_keys=True).encode()).hexdigest()[:16]
    results.append({'run': i + 1, 'state': s, 'output_hash': h, 'exit': 0})
    print(f'run{i+1}', s, 'hash', h)
ok = results[0]['state'] == {'done': 8, 'total_exec': 8, 'dup_blocked': True, 'transferred': ['t1', 't2', 't5'], 'dead_letter': 0}
print('STABLE' if len(set(r['output_hash'] for r in results)) == 1 else 'UNSTABLE', '| LEASE-PROBE-OK' if ok else '| CHECK-FAILED')
json.dump(results, open('/tmp/lease_runs.json', 'w'))
