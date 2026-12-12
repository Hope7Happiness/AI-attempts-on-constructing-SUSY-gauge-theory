# Marker scan of a depgraph.py closure (read-only text processing).
# usage: python3 -I classify.py CLOSURE.json [--list]
# Flags per declaration (statement + body text in the local donor copy):
#   SU5  : SU.group / SU.F / SU.E / SU.fund / G5 / bare `group` (CF opens SU) / Matter/Rep.lean
#   FERM : fermion content or fermion operators (matter rep, Slot, Single/Iota index sets, overlap projector, Fock/phase objects)
#   KERN : donor gauge blocking data (StepData, Forest, Tube, Teller, Roam, lifting, Pricing/Grasp/Tender charts, bare weight)
#   GEN  : declared in a non-CF file with a `Gauge` variable/argument (group-generic)
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SCR = os.path.abspath(os.path.join(HERE, '..', '..'))
ROOTS = [os.path.join(SCR, 'w34', 'src'), os.path.join(SCR, 'w34', 'ext'), os.path.join(SCR, 'c15_map', 'src'), os.path.join(HERE, '..', 'fetched')]
def path(rel):
    for r in ROOTS:
        p = os.path.join(r, rel)
        if os.path.exists(p): return p
M = {
 'SU5': re.compile(r"\bSU\.(group|F|E|fund|Slot)\b|\bG5\b|(?<![\w.])group(?![\w])|Fin 5"),
 'FERM': re.compile(r"\b(matter|Slot|triple|brand|firstF|profile|Single|Iota|SpinIdx|spar|funde|art|dome|projector|skewE|pine|wh|lobe|hood|endorse|ticketT|Male|upMale|relV|changeM|candle|pairWave|mateK|Thread|Spack|Along|cloth|coatG|leftN|chir|chiral|Wilson|overlap|polarity|Fock|Wave)\b"),
 'KERN': re.compile(r"\b(StepData|Forest|Tube|Teller|Roam|lifting|Pricing|Grasp|Tender|penaltyZ|penalty|likelihood|prediction|primal|basicP|Calm|Monk|frames)\b"),
}
def flags(e):
    p = path(e['file']); L = open(p, encoding='utf-8', errors='replace').read().split('\n')
    t = '\n'.join(L[e['line'] - 1:e['end']])
    t = re.sub(r'--[^\n]*', '', t)
    f = [k for k, r in M.items() if r.search(t)]
    if e['file'] == 'YM/CF/Matter/Rep.lean' and 'SU5' not in f: f.append('SU5')
    if not e['file'].startswith('YM/CF/'):
        whole = open(p, encoding='utf-8', errors='replace').read()
        if re.search(r"[({]\s*G\s*:\s*Gauge\s*[)}]|variable\s*[^\n]*\bG\s*:\s*Gauge", whole) and re.search(r"\bG\b", t): f.append('GEN')
    return f
def main():
    r = json.load(open(sys.argv[1])); lst = '--list' in sys.argv
    ids = {x['id'] for x in r}
    from collections import Counter
    c = Counter(); out = []
    for e in r:
        f = flags(e); e['flags'] = f
        for k in f: c[k] += 1
        leaf = not [u for u in e['uses'] if u in ids]
        out.append((e['depth'], e['file'], e['line'], e['name'], ','.join(f), 'leaf' if leaf else ''))
    cf = sum(1 for e in r if e['file'].startswith('YM/CF/'))
    print('reached', len(r), 'CF', cf, 'nonCF', len(r) - cf, dict(c))
    if lst:
        for o in out: print('%d\t%s:%d\t%s\t%s\t%s' % o)
if __name__ == '__main__':
    main()
def why(r, target):
    import collections
    byid = {e['id']: e for e in r}; root = r[0]['id']
    prev = {root: None}; dq = collections.deque([root])
    while dq:
        x = dq.popleft()
        for u in byid[x]['uses']:
            if u in byid and u not in prev: prev[u] = x; dq.append(u)
    t = [e['id'] for e in r if e['name'].endswith(target)]
    for tt in t:
        ch = []; x = tt
        while x is not None: ch.append('%s [%s:%d]' % (byid[x]['name'].split('.')[-1], byid[x]['file'], byid[x]['line'])); x = prev.get(x)
        print(' <- '.join(ch))
if len(sys.argv) > 3 and sys.argv[2] == '--why':
    why(json.load(open(sys.argv[1])), sys.argv[3])
