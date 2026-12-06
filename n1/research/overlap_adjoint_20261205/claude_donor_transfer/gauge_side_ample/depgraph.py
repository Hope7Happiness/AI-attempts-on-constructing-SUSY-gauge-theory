# Identifier-level dependency closure over the local donor copy (read-only text scan).
# usage: python3 -I depgraph.py ROOT_FILE:NAME [ROOT_FILE:NAME ...] [--depth D] [--cf-only] [--out FILE]
#   ROOT_FILE relative to the donor tree, e.g. YM/CF/Stake/Fair.lean:rootWide
# Sources (read only): w34/src, w34/ext, c15_map/src, ../fetched (first hit wins; ../fetched holds YM/Lattice/Site.lean, blob 8f1fbf59, fetched by W40), located relative to this file.
import sys, os, re, collections, json
HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.path.abspath(os.path.join(HERE, '..', '..'))
ROOTS = [os.path.join(SCR, 'w34', 'src'), os.path.join(SCR, 'w34', 'ext'), os.path.join(SCR, 'c15_map', 'src'), os.path.join(HERE, '..', 'fetched')]
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(lemma|theorem|def|abbrev|structure|class|instance|inductive|opaque)\s+([^\s:({\[⦃]+)")
NS = re.compile(r"^\s*namespace\s+(\S+)")
END = re.compile(r"^\s*end\s+(\S+)")
IDENT = re.compile(r"[A-Za-z_Ͱ-Ͽᴀ-ᶿἀ-῿℀-⅏][A-Za-z0-9_'.Ͱ-Ͽᴀ-ᶿἀ-῿₀-ₜ℀-⅏!?]*")
SKIP = set("""fun by have show from at with let in if then else match do return this rfl exact intro
refine obtain using simp rw unfold change apply constructor omega linarith positivity norm_num calc
Type Prop Sort true false True False lemma theorem def abbrev structure where open namespace end
variable set_option import noncomputable section local notation attribute instance private
exact_mod_cast push_cast field_simp nlinarith ring abel decide trivial cases rcases induction
filter_upwards dsimp split_ifs split specialize subst choose classical swap first congr ext funext
mem_univ le_rfl le_refl id Nat Real Complex Finset Set Fintype Function Matrix ContinuousLinearMap
mul_nonneg add_nonneg lt_min le_max_left le_max_right min_le_left min_le_right sum_nonneg""".split())
files = {}
for r in ROOTS:
    for dp, dn, fn in os.walk(r):
        for f in fn:
            if f.endswith('.lean'):
                rel = os.path.relpath(os.path.join(dp, f), r)
                files.setdefault(rel, os.path.join(dp, f))
imports = {}; decls = []; byshort = collections.defaultdict(list)
for rel, path in files.items():
    lines = open(path, encoding='utf-8', errors='replace').read().split('\n')
    imp = []; ns = []; cur = []; opens = set()
    for i, l in enumerate(lines, 1):
        s = l.strip()
        if s.startswith('open ') and not s.startswith('open scoped'):
            for w in s.split()[1:]:
                if w in ('in',) : break
                opens.add(w)
        mi = re.match(r"^(?:/-.*?-/\s*)?import\s+(.*)$", s)
        if mi:
            imp += [m.replace('.', '/') + '.lean' for m in mi.group(1).split()]
        m = NS.match(l)
        if m: ns.append(m.group(1)); continue
        m = END.match(l)
        if m and ns and ns[-1] == m.group(1): ns.pop(); continue
        m = DECL.match(l)
        if m and not l.startswith('  ') and not l.startswith('\t'):
            name = m.group(2)
            full = '.'.join(ns + [name])
            cur.append(len(decls))
            decls.append({'file': rel, 'line': i, 'name': name, 'full': full, 'kind': m.group(1), 'ns': list(ns), 'opens': opens})
    for k, di in enumerate(cur):
        d = decls[di]; nxt = decls[cur[k + 1]]['line'] - 1 if k + 1 < len(cur) else len(lines)
        d['end'] = nxt
        d['text'] = '\n'.join(lines[d['line'] - 1:nxt])
        byshort[d['name'].split('.')[-1]].append(di)
    imports[rel] = imp
clos_cache = {}
def closure(rel):
    if rel in clos_cache: return clos_cache[rel]
    seen = {rel}; st = [rel]
    while st:
        x = st.pop()
        for y in imports.get(x, []):
            if y not in seen and y in files: seen.add(y); st.append(y)
    clos_cache[rel] = seen; return seen
def visible_prefixes(d):
    nsfull = '.'.join(d['ns']).split('.') if d['ns'] else []
    pre = ['.'.join(nsfull[:k]) for k in range(len(nsfull), -1, -1)]
    out = set(pre)
    for o in d['opens']:
        for p in pre:
            out.add((p + '.' + o) if p else o)
    return out
def nsok(c, qual, d):
    full = decls[c]['full']; vis = d['_vis']
    for p in vis:
        cand = (p + '.' if p else '') + '.'.join(qual)
        if full == cand: return True
    return False
def resolve(tok, d):
    parts = tok.split('.')
    cl = closure(d['file'])
    if '_vis' not in d: d['_vis'] = visible_prefixes(d)
    for k in range(len(parts), 0, -1):
        short = parts[k - 1]; qual = parts[:k]
        if short in SKIP or len(short) <= 1: continue
        cands = [c for c in byshort.get(short, []) if decls[c]['file'] in cl]
        if k > 1:
            q = [c for c in cands if decls[c]['full'].endswith('.'.join(qual)) or ('/' + '/'.join(qual[:-1]) + '/') in ('/' + decls[c]['file']) or decls[c]['file'].endswith('/' + qual[-2] + '.lean')]
            if q: cands = q
        vis = [c for c in cands if nsok(c, qual, d)]
        if vis: cands = vis
        elif STRICT: continue
        if not cands: continue
        if len(cands) > 1:
            same = [c for c in cands if decls[c]['file'] == d['file']]
            if same: cands = same
        if len(cands) > 1:
            direct = [c for c in cands if decls[c]['file'] in imports.get(d['file'], [])]
            if len(direct) == 1: cands = direct
        return cands
    return []
STRICT = True
def main():
    args = sys.argv[1:]; depth = 99; cfonly = False; out = None; roots = []
    i = 0
    while i < len(args):
        if args[i] == '--depth': depth = int(args[i + 1]); i += 2
        elif args[i] == '--cf-only': cfonly = True; i += 1
        elif args[i] == '--out': out = args[i + 1]; i += 2
        else: roots.append(args[i]); i += 1
    start = []
    for r in roots:
        f, n = r.split(':')
        c = [di for di in byshort.get(n.split('.')[-1], []) if decls[di]['file'] == f and decls[di]['name'] == n]
        if not c: print('root not found', r); sys.exit(1)
        start.append(c[0])
    dist = {s: 0 for s in start}; edges = collections.defaultdict(set); amb = collections.defaultdict(set)
    dq = collections.deque(start)
    while dq:
        x = dq.popleft(); d = decls[x]
        if dist[x] >= depth: continue
        if cfonly and not d['file'].startswith('YM/CF/'): continue
        body = re.sub(r'--[^\n]*', '', d['text'])
        toks = set(IDENT.findall(body)) - {d['name']}
        for t in toks:
            c = resolve(t, d)
            c = [y for y in c if y != x]
            if len(c) > 3: amb[x].add(t); continue
            if len(c) > 1: amb[x].add(t)
            for y in c:
                edges[x].add(y)
                if y not in dist: dist[y] = dist[x] + 1; dq.append(y)
    res = []
    for x, dd in sorted(dist.items(), key=lambda z: (z[1], decls[z[0]]['file'], decls[z[0]]['line'])):
        d = decls[x]
        res.append({'id': x, 'depth': dd, 'file': d['file'], 'line': d['line'], 'end': d['end'], 'name': d['full'], 'kind': d['kind'],
                    'uses': sorted(edges[x]), 'ambiguous': sorted(amb[x])})
    if out:
        json.dump(res, open(out, 'w'), indent=0, ensure_ascii=False)
    print(len(res), 'declarations reached')
if __name__ == '__main__':
    main()
