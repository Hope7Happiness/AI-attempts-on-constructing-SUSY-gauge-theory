# usage: python3 -I -B w37_fwd.py OUT.json ROOT1 [ROOT2 ...] -- ROOTSPEC [...] -- MARKERRE [...] -- TARGETSPEC [...] [-- STOPSPEC ...]
#   ROOTk: directories containing YM/... (donor local copy); read only.
#   ROOTSPEC / TARGETSPEC / STOPSPEC: relpath:line of a declaration; STOP declarations are not expanded.
#   MARKERRE: Python regex searched in reached declaration values (textual hits).
#   TARGETSPEC: declarations whose reachability is reported (resolution hits), with one BFS path each.
# Forward dependency closure over declaration VALUES (proof terms / definition bodies after the
# top-level `:=`; structure and class declarations contribute no edges; binder types are not followed):
#   - identifiers bound locally (statement binders, let/have/set/obtain/rcases/fun/intro/∀/∃ binders)
#     are not resolved, except as heads of dot notation;
#   - token N1...Nk resolves to declarations H.N1...Nk with H a component-prefix of the current
#     namespace (innermost preferred) or H ending with an `open`ed namespace (opens accumulated per file);
#   - dot notation x.f1...fm (x local or section binder): with x a section binder of type head T,
#     f1 resolves to *.T.f1; otherwise a final component that is a structure field name in scope and
#     no lemma is a projection (no edge); a final component f naming declarations *.Tcap.f gives
#     edges flagged ambiguous (AMB); a candidate *.T.f whose prefix *.T lies in the donor hierarchy YM.*
#     but is not itself a declaration (a namespace, not a type) is dropped;
#   - candidates restricted to the import closure of the using file;
#   - a `local notation/infix/prefix/postfix/macro` whose quoted symbol occurs in a later value of the same
#     file contributes the identifiers of its right-hand side (over-approximation of notation expansion).
# Env W37_NO_AMB=1: ambiguous edges are not followed.
# Env W37_DECIDE=FILE: decided edges (see below).
# Env W37_FRONTIER=1: also report the ambiguous frontier of the unambiguous closure (see below).
import sys, os, re, json, collections

a = sys.argv[1:]
out = a[0]; a = a[1:]
parts = []; cur = []
for x in a:
    if x == '--': parts.append(cur); cur = []
    else: cur.append(x)
parts.append(cur)
roots, specs, markers = parts[0], parts[1], list(parts[2])
targets = parts[3] if len(parts) > 3 else []
stops = parts[4] if len(parts) > 4 else []
NO_AMB = os.environ.get('W37_NO_AMB', '0') == '1'
FRONTIER = os.environ.get('W37_FRONTIER', '0') == '1'

TXT = {}
for r in roots:
    for dp, dn, fn in os.walk(r):
        for f in fn:
            if f.endswith('.lean'):
                p = os.path.join(dp, f)
                TXT[os.path.relpath(p, r)] = open(p, encoding='utf-8', errors='replace').read().split('\n')
IMP = {}
for p, t in TXT.items():
    L = []
    for s in t:
        if s.startswith('import '):
            L += [m.replace('.', '/') + '.lean' for m in s.split()[1:]]
    IMP[p] = [q for q in L if q in TXT]
ICL = {}
def iclos(p):
    if p in ICL: return ICL[p]
    seen = {p}; st = [p]
    while st:
        x = st.pop()
        for y in IMP.get(x, ()):
            if y not in seen: seen.add(y); st.append(y)
    ICL[p] = frozenset(seen); return ICL[p]

CMD = set('open lemma theorem def abbrev structure class instance inductive local variable set_option import end namespace attribute noncomputable include private omit section protected scoped #print #check #eval example universe notation macro syntax mutual'.split())
KIND = set('lemma theorem def abbrev structure class instance inductive'.split())
ID = r"[^\W\d][\w'!?₀-₉ₐ-ₜ]*"
TOK = re.compile(r"(?<![\w'.])" + ID + r"(?:\." + ID + r")*")
DOT = re.compile(r"(?<=[)\]⟩])\.(" + ID + r"(?:\." + ID + r")*)")
IDRE = re.compile(ID)
LOCPAT = [re.compile(x) for x in [
    r"\b(?:let|have|set)\s+(" + ID + r")",
    r"\b(?:obtain|rcases|rintro)\b[^⟨\n]*⟨([^⟩]*)⟩",
    r"\bfun\s+([^=]*?)=>",
    r"\bλ\s+([^=]*?)=>",
    r"\bintro\s+([^;\n]*)",
    r"[∀∃]\s*([^,]*),",
    r"\bwith\s*\|?\s*([^=]*)=>",
    r"\|\s*([^=|]*)=>",
]]
KW = set('fun by have let show from at with in if then else match do return this exact rw simp intro obtain refine apply calc'.split())

def strip_comments(lines):
    res = []; inblk = 0
    for l in lines:
        o = []; i = 0
        while i < len(l):
            if inblk:
                if l.startswith('-/', i): inblk -= 1; i += 2; continue
                if l.startswith('/-', i): inblk += 1; i += 2; continue
                i += 1; continue
            if l.startswith('/-', i): inblk += 1; i += 2; continue
            if l.startswith('--', i): break
            o.append(l[i]); i += 1
        res.append(''.join(o))
    return res

def is_cmd(l):
    if not l or l[0] in ' \t': return False
    w = re.split(r'[\s({\[]', l)[0]
    return w in CMD or w.startswith('@[') or w.startswith('#')

def groups(s):
    out = []; i = 0; n = len(s)
    op = {'(': ')', '{': '}', '[': ']', '⦃': '⦄'}
    while i < n:
        c = s[i]
        if c in op:
            stack = []; j = i
            while j < n:
                if s[j] in op: stack.append(op[s[j]])
                elif stack and s[j] == stack[-1]:
                    stack.pop()
                    if not stack: break
                j += 1
            inner = s[i + 1:j]; dd = 0; k = None
            for t, ch in enumerate(inner):
                if ch in '({[⦃': dd += 1
                elif ch in ')}]⦄': dd -= 1
                elif ch == ':' and dd == 0 and inner[t + 1:t + 2] != '=':
                    k = t; break
            if k is not None: out.append((inner[:k].split(), inner[k + 1:]))
            i = j + 1
        else: i += 1
    return out

def split_value(body):
    dd = 0
    for ci in range(len(body) - 1):
        ch = body[ci]
        if ch in '([{⦃⟨': dd += 1
        elif ch in ')]}⦄⟩': dd -= 1
        elif ch == ':' and body[ci + 1] == '=' and dd == 0: return body[:ci], body[ci + 2:]
    mw = re.search(r'\bwhere\b', body)
    if mw: return body[:mw.start()], body[mw.end():]
    mb = re.search(r'\n\s*\|', body)
    if mb: return body[:mb.start()], body[mb.start():]
    return body, ''

DECLS = []
BYSHORT = collections.defaultdict(list)
FIELDS = collections.defaultdict(set)   # field short name -> files
for p, raw in TXT.items():
    t = strip_comments(raw)
    ns = []; opens = set(); binders = []; incl = {}; notes = []
    starts = [i for i, l in enumerate(t) if is_cmd(l)] + [len(t)]
    for a_, b_ in zip(starts, starts[1:]):
        l = t[a_]; ws = l.split()
        if not ws: continue
        h = ws[0]
        if h == 'namespace': ns.append(('n', ws[1].split('.'))); continue
        if h == 'section': ns.append(('s', [])); continue
        if h == 'end':
            if ns: ns.pop()
            continue
        if h == 'open':
            body = ' '.join(t[a_:b_])
            mi = re.search(r'\bin\b', body)
            if mi: body = body[:mi.start()]   # `open X in`: over-approximated as open for the rest of the file
            for w in body.split()[1:]:
                if w in ('scoped',) or w.startswith('(') or w.startswith('hiding'): continue
                opens.add(w)
            continue
        if h.startswith('variable'):
            for names, typ in groups(' '.join(t[a_:b_])[len('variable'):]):
                for nm in names: binders.append((nm, typ))
            continue
        if h == 'local' and len(ws) > 1 and re.match(r'(notation|infix|infixl|infixr|prefix|postfix|macro)\b', ws[1]):
            body = ' '.join(t[a_:b_]); k_ = body.find('=>')
            if k_ > 0:
                syms = [x.strip() for x in re.findall(r'"([^"]*)"', body[:k_]) if x.strip()]
                if syms: notes.append((syms, body[k_ + 2:]))
            continue
        if h == 'include':
            for nm in ' '.join(t[a_:b_]).split()[1:]:
                if nm != 'in': incl[nm] = 1
            continue
        if h == 'omit':
            for nm in ' '.join(t[a_:b_]).split()[1:]: incl.pop(nm, None)
            continue
        toks = l.strip().split(); k = None
        for j, w in enumerate(toks):
            if w in KIND: k = j; break
        if k is None: continue
        kd = toks[k]
        name = re.split(r'[\s({\[:]', toks[k + 1])[0] if k + 1 < len(toks) else ''
        if not name: name = '_anon%d' % a_
        prefix = [c for _, cs in ns for c in cs]
        full = '.'.join(prefix + [name])
        body = '\n'.join(t[a_:b_])
        if kd in ('structure', 'class', 'inductive'):
            stmt, val = body, ''
            mw = re.search(r'\bwhere\b', body)
            if mw:
                for fl in body[mw.end():].split('\n'):
                    mf = re.match(r"\s*(" + ID + r")\s*(?:[({\[]|:)", fl)
                    if mf: FIELDS[mf.group(1)].add(p)
        else:
            stmt, val = split_value(body)
        locs = set()
        for names, typ in groups(stmt[len(kd) + len(name) + 1:] if stmt.startswith(kd) else stmt):
            locs |= set(names)
        for pat in LOCPAT:
            for m in pat.finditer(val):
                locs |= set(IDRE.findall(m.group(1)))
        locs -= KW
        btoks = set(TOK.findall(val)); dots = set(DOT.findall(val))
        for syms, nb in notes:          # local notation used in the value: its body's identifiers count
            if any(x in val for x in syms):
                btoks |= set(TOK.findall(nb)); dots |= set(DOT.findall(nb))
        btype = {}
        for nm, typ in binders:
            m = TOK.match(typ.strip())
            if m: btype[nm] = m.group(0).split('.')[-1]
        bnames = set(nm for nm, _ in binders)
        d = dict(file=p, line=a_ + 1, kind=kd, name=name, full=full, ns=prefix, opens=frozenset(opens), stmt=stmt if FRONTIER else '',
                 toks=sorted(btoks), dots=sorted(dots), btype=btype, locs=locs, bnames=bnames, text=val)
        DECLS.append(d); BYSHORT[full.split('.')[-1]].append(len(DECLS) - 1)

def visible(i, d, icl):
    e = DECLS[i]
    return e['file'] in icl and not (e['file'] == d['file'] and e['line'] > d['line'])

def field_in_scope(f, icl):
    return any(q in icl for q in FIELDS.get(f, ()))

def resolve_global(comps, d, icl):
    tail = comps; r_ns = {}; r_open = []
    for i in BYSHORT.get(tail[-1], ()):
        if not visible(i, d, icl): continue
        fc = DECLS[i]['full'].split('.')
        if fc[-len(tail):] != tail: continue
        head = fc[:-len(tail)]
        if d['ns'][:len(head)] == head: r_ns.setdefault(len(head), []).append(i)
        elif any(head[-len(o.split('.')):] == o.split('.') for o in d['opens']): r_open.append(i)
    if r_ns:
        best = r_ns[max(r_ns)]
        return best, len(best) > 1
    if r_open: return r_open, len(r_open) > 1
    return [], False

def resolve_dot(head, rest, d, icl):
    # head: local/binder name or '_' ; rest: list of components
    if head in d['btype'] and head in d['bnames']:
        T = d['btype'][head]
        r = [i for i in BYSHORT.get(rest[0], ()) if visible(i, d, icl) and DECLS[i]['full'].split('.')[-2:-1] == [T]]
        if r: return r, False
        if len(rest) == 1: return [], False      # field projection of a typed binder
    f = rest[-1]
    r = [i for i in BYSHORT.get(f, ()) if visible(i, d, icl) and len(DECLS[i]['full'].split('.')) >= 2 and DECLS[i]['full'].split('.')[-2][:1].isupper()
         and is_type_ns(DECLS[i]['full'].rsplit('.', 1)[0])]
    return r, bool(r)

FULLSET = None
def is_type_ns(P):
    # generalized field notation x.f resolves to T.f only for a declared constant T (the head of the
    # type of x, possibly after unfolding); a donor namespace YM.* with no declaration of that full
    # name is not a type, so T.f under it is never a dot-notation target.
    global FULLSET
    if FULLSET is None: FULLSET = set(e['full'] for e in DECLS)
    return not P.startswith('YM.') or P in FULLSET

def resolve(tok, d):
    icl = iclos(d['file'])
    if tok.startswith('_.'):
        return resolve_dot('_', tok[2:].split('.'), d, icl)
    comps = tok.split('.')
    if comps[0] in d['locs'] or comps[0] in d['bnames']:
        if len(comps) == 1: return [], False
        return resolve_dot(comps[0], comps[1:], d, icl)
    for k in range(len(comps)):
        r, amb = resolve_global(comps[:len(comps) - k], d, icl)
        if r:
            if k == 0: return r, amb
            # comps[:len-k] is a declaration; remaining components are dot notation on its value
            rr, amb2 = resolve_dot('_', comps[len(comps) - k:], d, icl)
            return r + rr, amb or amb2
    return [], False

def find_spec(s):
    f, ln = s.rsplit(':', 1); ln = int(ln)
    for i, d in enumerate(DECLS):
        if d['file'] == f and d['line'] == ln: return i
    raise SystemExit('spec not found ' + s)

rootsi = [find_spec(s) for s in specs]
stopi = set(find_spec(s) for s in stops)
# Env W37_DECIDE=FILE: TSV lines  SRC<TAB>TOKEN<TAB>TARGETS<TAB>reason ; SRC = relpath:line or '*';
# TARGETS = comma-separated relpath:line, or '-' (no edge: field projection / non-donor constant).
# A decided (SRC, TOKEN) edge replaces the resolver's result and is unambiguous.
DEC = {}
if os.environ.get('W37_DECIDE'):
    for ln in open(os.environ['W37_DECIDE'], encoding='utf-8'):
        if not ln.strip() or ln.startswith('#'): continue
        f = ln.rstrip('\n').split('\t')
        tg = () if f[2].strip() == '-' else tuple(find_spec(x.strip()) for x in f[2].split(','))
        DEC[(None if f[0] == '*' else find_spec(f[0]), f[1])] = tg
EDG = {}
par = {i: (None, None, False) for i in rootsi}
q = collections.deque(rootsi)
while q:
    i = q.popleft(); d = DECLS[i]
    if i in stopi: continue
    el = []
    for tk in d['toks'] + ['_.' + x for x in d['dots']]:
        if (i, tk) in DEC: c, amb = DEC[(i, tk)], False
        elif (None, tk) in DEC: c, amb = DEC[(None, tk)], False
        else: c, amb = resolve(tk, d)
        c = tuple(j for j in c if j != i)
        if FRONTIER and c: el.append((tk, c, amb))
        if amb and NO_AMB: continue
        for j in c:
            if j not in par:
                par[j] = (i, tk, amb); q.append(j)
    if FRONTIER: EDG[i] = el

MRE = re.compile('|'.join('(?:%s)' % m for m in markers)) if markers else None
targeti = [find_spec(s_) for s_ in targets]
def path(j):
    pth = []
    while j is not None:
        pi, tk, amb = par[j]
        pth.append('%s [%s:%d]%s' % (DECLS[j]['full'], DECLS[j]['file'], DECLS[j]['line'], '' if tk is None else ' <- %s%s' % (tk, ' (AMB)' if amb else '')))
        j = pi
    return list(reversed(pth))
hits = []
for j in par:
    d = DECLS[j]
    m = sorted(set(mm.group(0) for mm in MRE.finditer(d['text']))) if MRE else []
    if m:
        k = j; amb = 0
        while par[k][0] is not None:
            amb += par[k][2]; k = par[k][0]
        hits.append(dict(decl=d['full'], at='%s:%d' % (d['file'], d['line']), markers=m, n_ambiguous_edges=amb, path=path(j)))
hits.sort(key=lambda h: (h['n_ambiguous_edges'], len(h['path']), h['at']))
thits = []
for j in targeti:
    if j in par:
        k = j; amb = 0
        while par[k][0] is not None:
            amb += par[k][2]; k = par[k][0]
        thits.append(dict(target=DECLS[j]['full'], at='%s:%d' % (DECLS[j]['file'], DECLS[j]['line']), n_ambiguous_edges=amb, path=path(j)))
    else:
        thits.append(dict(target=DECLS[j]['full'], at='%s:%d' % (DECLS[j]['file'], DECLS[j]['line']), reached=False))
frontier = []; carrier_miss = []
if FRONTIER:
    # Env W37_FRONTIER=1 (with ambiguous edges followed): DANGER = reached declarations from which a
    # target is reachable in the over-approximate graph; C0 = closure of the roots under unambiguous
    # edges; frontier = ambiguous edges (s, token) with s in C0 having a candidate in DANGER outside C0.
    rev = collections.defaultdict(list)
    for i, el in EDG.items():
        for tk, c, amb in el:
            for j in c: rev[j].append(i)
    danger = set(j for j in targeti if j in par); st = list(danger)
    while st:
        x = st.pop()
        for y in rev.get(x, ()):
            if y not in danger: danger.add(y); st.append(y)
    c0 = set(rootsi); st = list(rootsi)
    while st:
        x = st.pop()
        if x in stopi: continue
        for tk, c, amb in EDG.get(x, ()):
            if amb: continue
            for j in c:
                if j not in c0: c0.add(j); st.append(j)
    for i in sorted(c0, key=lambda i: (DECLS[i]['file'], DECLS[i]['line'])):
        for tk, c, amb in EDG.get(i, ()):
            if not amb: continue
            dc = [j for j in c if j in danger and j not in c0]
            if dc:
                frontier.append(dict(src=DECLS[i]['full'], at='%s:%d' % (DECLS[i]['file'], DECLS[i]['line']), token=tk, n_cand=len(c),
                                     danger_cand=['%s [%s:%d]' % (DECLS[j]['full'], DECLS[j]['file'], DECLS[j]['line']) for j in dc]))
    print('C0', len(c0), 'danger', len(danger), 'frontier edges', len(frontier))
    # unresolved identifiers in reached values whose last component is the short name of a CARRIER
    # (a declaration whose statement mentions Along/Clad/Tender/Spack/WindV textually)
    CRE = re.compile(r'\b(?:Along|Clad|Tender|Spack|WindV)\b')
    carr = collections.defaultdict(list)
    for k_, e in enumerate(DECLS):
        st_ = e.get('stmt', '')
        if CRE.search(st_): carr[e['full'].split('.')[-1]].append(k_)
    for i in sorted(par, key=lambda i: (DECLS[i]['file'], DECLS[i]['line'])):
        d = DECLS[i]
        for tk in d['toks'] + ['_.' + x for x in d['dots']]:
            sn = tk.split('.')[-1]
            if sn not in carr: continue
            if tk.split('.')[0] in d['locs'] and '.' not in tk: continue
            c, amb = resolve(tk, d)
            if (i, tk) in DEC or (None, tk) in DEC: continue
            if not c:
                carrier_miss.append(dict(src=d['full'], at='%s:%d' % (d['file'], d['line']), token=tk,
                                         carriers=['%s [%s:%d]' % (DECLS[j]['full'], DECLS[j]['file'], DECLS[j]['line']) for j in carr[sn]][:6]))
    print('carrier-name unresolved tokens', len(carrier_miss))
json.dump(dict(target_hits=thits, frontier=frontier, carrier_miss=carrier_miss, no_amb=NO_AMB, roots=[DECLS[i]['full'] for i in rootsi], stops=[DECLS[i]['full'] for i in stopi], markers=sorted(markers),
               n_decls=len(DECLS), n_reached=len(par), hits=hits,
               reached=sorted('%s:%d %s%s' % (DECLS[j]['file'], DECLS[j]['line'], DECLS[j]['full'], ' (AMB)' if par[j][2] else '') for j in par)),
          open(out, 'w'), indent=1, ensure_ascii=False)
print('decls', len(DECLS), 'reached', len(par), 'hits', len(hits), 'unambiguous-path hits', sum(1 for h in hits if h['n_ambiguous_edges'] == 0))
for h in hits[:30]:
    print(h['n_ambiguous_edges'], h['decl'], h['at'], h['markers'], len(h['path']))
for h in thits:
    print('TARGET', h['target'], h['at'], 'not reached' if h.get('reached') is False else 'reached, ambiguous edges on path: %d, length %d' % (h['n_ambiguous_edges'], len(h['path'])))
