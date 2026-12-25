#!/usr/bin/env python3
"""Standalone local-only replay prototype. Never writes canonical repo files.

This is an accounting test, not mathematical proof or a publication receipt.
Pinned source bytes were independently checked on main by source-audit agents.
The production publisher, if adopted, still needs git-tree/ancestry pins and
distinct implementation review.
"""
from __future__ import annotations
import copy, hashlib, json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / 'archive'
SOURCE_DIR = HERE / 'source_bytes'
PLAN = HERE / 'plan.json'
PLAN_BLOB = 'fddb250eafe296d8d5391dd9bd6233a43b26f40d'
LEDGER_BLOB = 'd0211bca7fc5ae5ad32ab665b30d654d1ef4fca1'
ASSESS_BLOB = 'e7e0b1e3f188b5c5e3974c470a75c2c2e62566a5'
ROUTE = 'adjoint_overlap'
WEIGHTS = {'D04.2':F(4,5), 'D07.2':F(4,5), 'D10.2':F(8,5),
           'E09':F(1), 'E11':F(1), 'F01':F(1)}
EXPECTED = {'native_original':F('39.8'), 'native_corners':F('37.8'),
            'wilson_majorana':F('72.7'), ROUTE:F('79.7')}
COMPLETE = {'native_original':F(25), 'native_corners':F(26),
            'wilson_majorana':F('45.68'), ROUTE:F('59.40')}
DEFAULT = {'open':F(0), 'blocked':F(0), 'partial':F(1,2), 'complete':F(1)}
ACTIVE={'wilson_majorana', ROUTE}
# Sections named by independent scope review, not the review file's headings.
PROOF_SECTIONS = {
    'overlap_composite_products_dec25.md': 'Theorems 2, 4, 5; §4; (16), (18)',
    'overlap_antiperiodic_tags_dec25.md': '§§3–6; Theorems 1–3',
    'overlap_antiperiodic_common_dec25.md': '§1; §4',
    'overlap_supercurrent_separated_dec25.md': 'Theorems 3–4; (18)',
    'overlap_supercharge_action_dec25.md': 'Theorem 4',
    'overlap_physical_charges_dec25.md': 'Theorems 1–4; Lemma 2; §§2–7',
    'overlap_energy_bounds_dec25.md': 'Theorems 2–5; (16)–(20)',
    'overlap_clustered_sectors_dec25.md': 'Theorems 1–2; §6',
}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def read_json(path):
    return json.loads(Path(path).read_bytes(), parse_float=F)

def git_blob(path):
    raw = Path(path).read_bytes()
    return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()

def decimal(value):
    value=F(value)
    if value.denominator==1: return str(value.numerator)
    d=value.denominator
    n=0
    while d>1 and d%2==0: d//=2; n+=1
    m=0
    while d>1 and d%5==0: d//=5; m+=1
    require(d==1, 'nonterminating fraction is not a ledger JSON number')
    k=max(n,m); z=abs(value.numerator)*10**k//value.denominator
    s=str(z).zfill(k+1)
    return ('-' if value<0 else '')+s[:-k]+'.'+s[-k:]

def exact_json(x, level=0):
    if isinstance(x,F): return decimal(x)
    if isinstance(x,dict):
        if not x: return '{}'
        return '{\n'+',\n'.join('  '*(level+1)+json.dumps(k,ensure_ascii=False)+': '+exact_json(v,level+1)
                                  for k,v in x.items())+'\n'+'  '*level+'}'
    if isinstance(x,(list,tuple)):
        if not x: return '[]'
        return '[\n'+',\n'.join('  '*(level+1)+exact_json(v,level+1) for v in x)+'\n'+'  '*level+']'
    return json.dumps(x,ensure_ascii=False,allow_nan=False)

def atomic_entries(ledger):
    leaves={}
    def visit(node, weight):
        if 'credit_parts' not in node:
            require(node['id'] not in leaves, 'duplicate atomic id')
            leaves[node['id']]=(node,F(weight))
            return
        kids=node['credit_parts']
        weights=[F(c['credit_units'],node['credit_divisor']) for c in kids]
        require(sum(weights,F(0))==weight,'refined weights do not sum to parent')
        for c,w in zip(kids,weights): visit(c,w)
    for m in ledger['milestones']: visit(m,F(m['weight']))
    require(len(leaves)==103 and sum((w for _,w in leaves.values()),F(0))==100,'atomic budget')
    return leaves

def grade(state):
    g=F(state['grade']) if 'grade' in state else DEFAULT[state['status']]
    require(g in {'open':{F(0),F(1,4)},'blocked':{F(0),F(1,4)},'partial':{F(1,4),F(1,2),F(3,4)},'complete':{F(1)}}[state['status']], 'invalid grade')
    return g

def totals(ledger):
    sources={s['id']:s for s in ledger['evidence']}
    require(len(sources)==len(ledger['evidence']),'duplicate evidence ID')
    route_ids=[r['id'] for r in ledger['routes']]
    scores={r:F(0) for r in route_ids}; main=dict(scores); complete=dict(scores)
    counts={r:Counter() for r in route_ids}; categories={g['id']:{r:F(0) for r in route_ids} for g in ledger['categories']}
    coverage=F(0); maincoverage=F(0); explicit=0
    for atom,(node,w) in atomic_entries(ledger).items():
        best=F(0); best_main=F(0)
        for r,state in node['routes'].items():
            g=grade(state); scores[r]+=w*g; counts[r][str(g)]+=1
            categories[atom[0]][r]+=w*g
            explicit+=int('grade' in state)
            if state['status']=='complete': complete[r]+=w
            refs=state['closure_evidence']
            there=all(sources[ref['source']]['availability']=='assessed_main' for ref in refs) and (bool(refs) or r not in ACTIVE)
            if r in ACTIVE and g:
                require(any(sources[ref['source']]['kind']=='proof_note' for ref in refs),'positive grade without direct analytic evidence')
            if there: main[r]+=w*g
            best=max(best,g); best_main=max(best_main,g if there else F(0))
        coverage+=w*best; maincoverage+=w*best_main
    return {'route_scores':scores,'main_only_route_scores':main,'completed_weight':complete,
            'graded_incomplete_credit':{r:scores[r]-complete[r] for r in route_ids},
            'headline_score':max(scores.values()),'cross_route_coverage':coverage,
            'main_only_headline_score':max(main.values()),'main_only_cross_route_coverage':maincoverage,
            'grade_counts':{r:dict(c) for r,c in counts.items()}, 'explicit_grade_count':explicit,
            'category_scores':categories,'atomic_gate_count':103}

def validate_plan(plan, source_dir):
    # The exact reviewed local plan is itself pinned. Validate semantic
    # conditions too, so changes to the pin cannot weaken the checks.
    require(plan==read_json(PLAN) and git_blob(PLAN)==PLAN_BLOB,'plan differs from pinned local fixture')
    require(plan['local_only'] is True and plan['proposed_version']=='1.13.0-local-prototype','not a local prototype')
    require(plan['frozen']=={'map':'1.12.0','ledger_blob':LEDGER_BLOB,'assessment_blob':ASSESS_BLOB},'different baseline')
    require(len(plan['decisions'])==6 and {d['atom'] for d in plan['decisions']}==set(WEIGHTS),'unexpected target list')
    require(plan['refused']==['D03.2.2','D09','D12'],'refused list changed')
    require(plan['expected']['graded_delta']=='31/20' and plan['expected']['completed_delta']=='0','incorrect plan delta')
    for name,src in plan['sources'].items():
        require(Path(name).name==name and Path(src['path']).name==name,'unsafe or mismatched path')
        require(src['id']==src['commit']+':'+src['path'] and src['availability']=='assessed_main','malformed source')
        require(git_blob(Path(source_dir)/name)==src['blob_sha'],'changed source bytes: '+name)
    require(plan['sources'][plan['arithmetic']]['kind']=='status_note','accounting receipt kind')
    for row in plan['decisions']:
        atom=row['atom']
        require(row['route']==ROUTE and F(row['weight'])==WEIGHTS[atom] and F(row['prior_grade'])==F(1,2)
                and F(row['grade'])==F(3,4) and row['status']=='partial','wrong decision arithmetic: '+atom)
        require(row['grade_basis'].strip() and row['reviewer'].strip(),'missing grade reasoning/reviewer')
        require(row['reviewer_family'].strip().casefold()!=row['author_family'].strip().casefold(),'same-family review')
        require(plan['sources'][row['review']]['kind']=='scope_review','missing independent scope_review')
        require(row['proofs'] and all(plan['sources'][p]['kind']=='proof_note' for p in row['proofs']),'missing direct proof')
        require(row['review_receipt']['commit']==plan['sources'][row['review']]['commit'],'citation receipt mismatch')

def replay(ledger, plan, source_dir=SOURCE_DIR):
    validate_plan(plan, source_dir)
    frozen=read_json(ARCHIVE/'ledger.json')
    require(git_blob(ARCHIVE/'ledger.json')==LEDGER_BLOB and git_blob(ARCHIVE/'assessment.json')==ASSESS_BLOB,
            'archive does not match frozen pins')
    require(ledger==frozen,'input ledger changed from exact frozen map')
    before=totals(ledger)
    require(before['route_scores']==EXPECTED and before['completed_weight']==COMPLETE,'frozen score discrepancy')
    new=copy.deepcopy(ledger)
    evidence={s['id']:s for s in new['evidence']}
    ids={}
    for name,src in plan['sources'].items():
        sid=src['id']
        if sid in evidence:
            require(evidence[sid]==src,'incompatible existing source record: '+name)
        else:
            require(not any(s['path']==src['path'] and s['blob_sha']==src['blob_sha']
                            and s['availability']=='assessed_main' for s in evidence.values()),
                    'would duplicate an existing exact on-main source')
            new['evidence'].append(copy.deepcopy(src)); evidence[sid]=src
            if src['commit'] not in new['main_evidence_commits']:
                new['main_evidence_commits'].append(src['commit'])
        ids[name]=sid
    old_rev=new['scoring_revision']
    new['scoring_revision_history'].append(copy.deepcopy(old_rev))
    new['map_version']=plan['proposed_version']
    revision=new['scoring_revision']={
        'from_map_version':'1.12.0','to_map_version':plan['proposed_version'],
        'kind':'graded_scope_reassessment_prototype','local_only':True,
        'review_status':'pending','distinct_code_review':'pending',
        'previous_assessed_main':ledger['assessed_main'],'source_main':plan['source_main'],
        'previous_ledger_blob':LEDGER_BLOB,'previous_assessment_blob':ASSESS_BLOB,
        'plan_blob':PLAN_BLOB,'prior_graded_revision':copy.deepcopy(old_rev),
        'arithmetic_receipt':ids[plan['arithmetic']], 'proof_decisions':[],
        'note':'Local engineering prototype only; independent publication review remains pending.'
    }
    leaves=atomic_entries(new)
    for row in plan['decisions']:
        atom=row['atom']; node,w=leaves[atom]; state=node['routes'][ROUTE]
        require(w==WEIGHTS[atom] and state['status']=='partial' and grade(state)==F(1,2)
                and not any(k in state for k in ('grade','grade_basis','grade_review')),'unexpected frozen leaf: '+atom)
        def ref(name, sections, scope):
            return {'source':ids[name],'sections':sections,'scope':scope}
        review=ref(row['review'],row['review_sections'],'Independent cross-family grade scope review for '+atom)
        arithmetic=ref(plan['arithmetic'],'Corrected atomic weights and candidate accounting',
                       'Arithmetic receipt only; no scientific proof or publication')
        grade_refs=[review,arithmetic]
        if atom!='F01':
            grade_refs.append(ref(plan['proposal'],'Sections 1–3; '+atom,'Original author proposal; superseded arithmetic'))
        closure=[ref(p,PROOF_SECTIONS[p],'Proof support within the independently reviewed '+atom+' scope only')
                 for p in row['proofs']]+[review]
        state['closure_evidence'].extend(x for x in closure if not any(q['source']==x['source'] for q in state['closure_evidence']))
        state['grade']=F(3,4); state['grade_basis']=row['grade_basis']
        state['grade_review']={'reviewer':row['reviewer'],'reviewer_family':row['reviewer_family'],
                               'author_family':row['author_family'],'evidence':grade_refs}
        revision['proof_decisions'].append({'route':ROUTE,'atom':atom,'weight':w,'prior_grade':F(1,2),'grade':F(3,4),
                                            'scope_review':ids[row['review']], 'review_receipt':copy.deepcopy(row['review_receipt']),
                                            'status':'partial','prior_status':'partial'})
    after=totals(new)
    delta=F(31,20)
    require(after['route_scores']=={**EXPECTED,ROUTE:EXPECTED[ROUTE]+delta},'unexpected candidate scores')
    require(after['main_only_route_scores']=={**before['main_only_route_scores'],ROUTE:before['main_only_route_scores'][ROUTE]+delta},
            'unexpected main-only score change')
    require(after['completed_weight']==before['completed_weight'],'completed weight changed')
    require(after['cross_route_coverage']==before['cross_route_coverage']+delta
            and after['main_only_cross_route_coverage']==before['main_only_cross_route_coverage']+delta,'coverage changed incorrectly')
    require(after['explicit_grade_count']==6 and after['grade_counts'][ROUTE].get('3/4')==6,'grade-count mismatch')
    return new

def validate_candidate(before,candidate,plan,source_dir=SOURCE_DIR):
    require(candidate==replay(before,plan,source_dir),'candidate differs from deterministic append-only replay')
    return True

def audit(before,after):
    prior=totals(before); later=totals(after)
    return {'local_only':True,'canonical_publication':False,'implementation_review':'pending','plan_blob':PLAN_BLOB,
            'before':prior,'after':later,
            'graded_delta':later['route_scores'][ROUTE]-prior['route_scores'][ROUTE],
            'completed_delta':later['completed_weight'][ROUTE]-prior['completed_weight'][ROUTE],
            'source_note':'Local source bytes verified; source ancestry and signed production receipt remain publication requirements.'}

def main():
    ledger=read_json(ARCHIVE/'ledger.json'); plan=read_json(PLAN)
    candidate=replay(ledger,plan)
    candidate_raw=exact_json(candidate)+'\n'
    require(json.loads(candidate_raw,parse_float=F)==candidate,'serialization round trip failed')
    # These exact names are confined to the isolated local prototype directory.
    (HERE/'candidate_ledger.json').write_text(candidate_raw)
    (HERE/'audit.json').write_text(exact_json(audit(ledger,candidate))+'\n')
    print('LOCAL ONLY: Overlap 79.70 -> 81.25; completed weight 59.40 unchanged; Wilson 72.70/45.68')
    return 0

if __name__=='__main__': raise SystemExit(main())
