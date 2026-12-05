# Final certification driver.  Usage:
#   python3 -I certify.py E1out  <target> <maxevals>
#   python3 -I certify.py E1eps  <target> <maxevals> <faces e.g. 0+,1+,2+>
#   python3 -I certify.py E2     <target> <maxevals> <faces e.g. 0+,1+,1-,2+>
#   python3 -I certify.py E2p    <target> <maxevals>
# Writes res_<name>_<target>[_<faces>].json with the certified bound (max upper bound over accepted boxes).
import numpy as np, sys, json, time, hashlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_eval import *
from driver import run, grid

HERE = os.path.dirname(os.path.abspath(__file__))
which = sys.argv[1]; target = float(sys.argv[2]); maxev = float(sys.argv[3])
faces = sys.argv[4].split(',') if len(sys.argv) > 4 else [None]
name = '%s_%s%s' % (which, sys.argv[2], ('_' + sys.argv[4]) if len(sys.argv) > 4 else '')
logf = open(os.path.join(HERE, 'log_%s.txt' % name), 'w')
def log(s): logf.write(s + '\n'); logf.flush()
shas = {f: hashlib.sha256(open(os.path.join(HERE, f), 'rb').read()).hexdigest()
        for f in ('arith.py', 'closed.py', 'eps.py', 'common_eval.py', 'driver.py', 'certify.py')}
out = dict(which=which, target=target, maxevals=maxev, sha256=shas, parts={})
for fs in faces:
    if which == 'E1out':
        LO, HI = grid([0, 0, 0, 0], [PIHI] * 4, [8] * 4)
        ev, dom = eval_E1out, dom_E1out
    elif which == 'E2p':
        LO, HI = grid([0, -PIHI, 0, 0, -0.2], [PIHI, PIHI, PIHI, PIHI, 0.2], [8, 16, 8, 8, 2])
        ev, dom = eval_E2p, dom_E2p
    else:
        face = (int(fs[0]), 1 if fs[1] == '+' else -1)
        others = [v for v in range(4) if v != face[0]]
        if which == 'E1eps':
            LO, HI = grid([0.0] * 4, [1.0] * 4, [8] * 4)
            ev = eval_E1eps_face(face)
        elif which == 'E2':
            lo3 = [(-1.0 if v == 1 else 0.0) for v in others]
            LO, HI = grid(lo3 + [0.0, -0.25], [1.0] * 3 + [1.0, 0.25], [4, 4, 4, 4, 2])
            ev = eval_E2_face(face)
        dom = dom_face(face)
    scale = None                       # bisection of the widest side
    log('part %s initial boxes %d' % (fs, LO.shape[0]))
    res = run(ev, LO, HI, target, domainf=dom, scale=scale, B=20000, minw=1e-6, maxevals=maxev, log=log,
              tag='%s %s' % (which, fs))
    r = {k: (float(v) if isinstance(v, (np.floating, float)) else v) for k, v in res.items()
         if k in ('ok', 'best', 'nev', 'nacc', 'ndisc', 'minw', 'time')}
    if res.get('bestbox') is not None:
        r['bestbox_lo'] = [float(v) for v in res['bestbox'][0]]
        r['bestbox_hi'] = [float(v) for v in res['bestbox'][1]]
    if not res['ok']:
        r['fails'] = repr(res.get('fails'))[:2000]
    out['parts'][str(fs)] = r
    log(json.dumps(r))
    json.dump(out, open(os.path.join(HERE, 'res_%s.json' % name), 'w'), indent=1)
out['all_ok'] = all(p['ok'] for p in out['parts'].values())
out['bound'] = max(p['best'] for p in out['parts'].values()) if out['all_ok'] else None
json.dump(out, open(os.path.join(HERE, 'res_%s.json' % name), 'w'), indent=1)
print(json.dumps({k: out[k] for k in ('which', 'target', 'all_ok', 'bound')}))
