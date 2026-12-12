# Collect res_*.json and /usr/bin/time outputs into receipt.json and receipt_parts.json.
import json, glob, re, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
runs = {}
for f in sorted(glob.glob(os.path.join(HERE, 'res_*.json'))):
    r = json.load(open(f))
    key = os.path.basename(f)[4:-5]
    rss = real = None
    for out in glob.glob(os.path.join(HERE, 'out_*.txt')):
        s = open(out).read()
        m = re.search(r'^\{"which": "(\w+)", "target": ([\d.]+)', s, re.M)
        if not m or m.group(1) != r['which'] or float(m.group(2)) != r['target']:
            continue
        m = re.search(r'(\d+)\s+maximum resident set size', s); rss = int(m.group(1)) if m else None
        m = re.search(r'([\d.]+) real', s); real = float(m.group(1)) if m else None
    runs[key] = dict(which=r['which'], target=r['target'], all_ok=r.get('all_ok'), bound=r.get('bound'),
                     nev=sum(p['nev'] for p in r['parts'].values()),
                     nacc=sum(p.get('nacc', 0) for p in r['parts'].values()),
                     parts={k: {kk: p[kk] for kk in ('ok', 'best', 'nev', 'nacc', 'ndisc', 'minw', 'time',
                                                     'bestbox_lo', 'bestbox_hi') if kk in p}
                            for k, p in r['parts'].items()},
                     sha256=r['sha256'], peak_rss_bytes=rss, wall_s=real)
need = {'E1out': None, 'E1eps': None, 'E2': None, 'E2p': None}
for k, r in runs.items():
    if r['all_ok']:
        if need[r['which']] is None or r['bound'] < need[r['which']]:
            need[r['which']] = r['bound']
parts = dict(E1=max(need['E1out'], need['E1eps']) if None not in (need['E1out'], need['E1eps']) else None,
             E1out=need['E1out'], E1in=need['E1eps'], E2=need['E2'], E2p=need['E2p'])
json.dump(parts, open(os.path.join(HERE, 'receipt_parts.json'), 'w'), indent=1)
aux = {f: hashlib.sha256(open(os.path.join(HERE, f), 'rb').read()).hexdigest()
       for f in ('test_ref.py', 'test_interval.py', 'test_eps.py', 'sym_limit.py', 'sym_f2form.py', 'sym_corner.py',
                 'check_mp.py', 'refine_max.py', 'refine_e2.py', 'explore_deps.py', 'consts.py', 'make_receipt.py',
                 'certify_v0.py')}
note = ('runs E1eps_8.6 and E2p_320 used certify_v0.py (sha256 72b90206...); it differs from certify.py only by '
        'the line scale = None and the argument scale=scale, equal to the default of driver.run')
json.dump(dict(runs=runs, certified=parts, aux_sha256=aux, note=note), open(os.path.join(HERE, 'receipt.json'), 'w'), indent=1)
print(json.dumps(parts, indent=1))
for k, r in runs.items():
    print(k, r['all_ok'], r['bound'], r['nev'], r['nacc'], r['peak_rss_bytes'], r['wall_s'])
