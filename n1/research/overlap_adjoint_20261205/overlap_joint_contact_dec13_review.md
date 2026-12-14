# Independent review of issue #305 pair 12: joint contact compression

Reviewed commit: a68cf9be146ad52144e02600a0fba500ed9b07ed
Reviewed tree: d96477b8718adc8174fe639603dca3907ac30a83
Parent: 9342949887bd7d488ab01ae6cd12c304dfa5499b
Parent tree: aa4dbc53c59eabd57e3a5fb8fdc9f7bfbd77f191
Input main: f073dbaf3f3caefe03f11efa0e5420c6e93fbf92
Input-main tree: 5d066e7dceb3146381c68422f3ec23013ee2b049

## Verdict

Accepted conditionally. The submitted checker passes 14700 exact checks. The independent diagnostic below passes 2620 exact checks for the contact algebra, charge conventions, mass-zero auxiliary factorization, and singular-rank cases. The lambda-terminal compression is consistent when the source functional is kept at physical mass zero, as stated in §1: s is the squared external lambda-tag weight, not a spurion mass inserted into F.

The scalar p(s1+xP) in (1) is only the comparator obtained from the mass-insertion identity; it is not the mass-coupled tagged functional. At physical mass zero the independent chi integral factors into G_aux, and the auxiliary tag block need not appear in A. The prior apparent mixed-source obstruction resulted from inserting s into the doubled physical mass while retaining the tags, which changes the claimed functional and is not a counterexample to (1).

The remaining theorem boundaries are the singular-sector wedge continuation and the explicitly open physical normalization in (2). No physical susceptibility or interacting continuum conclusion is proved.

Prior-role disclosure: I previously reviewed the adjacent #305 two-ordered-events proof and related overlap contact suppliers in this workspace. Those reviews are treated only as pinned context; they are not independent evidence for the present verdict.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_joint_contact_dec13.md | a12142651cb00a9047d38adf5149cf9e5c763b5d | b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559 |
| check_overlap_joint_contact_dec13.py | d6810fb985712025ddcf9e99d842e333dd0f8932 | d8a711f03d4b0ab374ba50ef41deeffbc7ea622bd6f231beef5d669e40d639af |

| direct dependency | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_independent_fine_tags_dec13.md | bd52858354b8feea035e0cf37c3842c9bbb785a3 | 3e0d2eb67d06f904b2a84be776f3085280d9611e8a651f65b4f8b27ec4ed0011 |
| uv20_exact_blocking.md | f1c9be16f985bef85869c7c86f04981537aa3ca4 | 8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f |
| overlap_relative_high_restoration_dec13.md | ca7313a6b2160d5936196c3b457aaf3ebc0aa319 | ba8ab66f1b5e2cced088c2165b043605daa0fa3e00a32d5caf8c759ddb44fe60 |
| overlap_all_weight_supremum_dec13.md | d602d6f8eb6379a033603e6922dfbb6c0ac78212 | 3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227 |
| overlap_contact_norm_dec13.md | f9921d0b30d1b33cee589d0f434ef490b15dbc20 | 15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231 |
| overlap_exterior_marks_dec13.md | 224600591d631afdbf8ff4699f3f48db438a3905 | 51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e |

Proposal snapshot work/github_7687360465.txt: Git blob SHA-1 169c4096688f9806b1058fbd834f51eebe39e825; raw SHA-1 382353087327afff87c125a30302e9cb6d24fa9b; SHA-256 139bc0896ea7644ad031d82210c675c46118f3db4ecb53c55aa06c9305033108.

## Charge and mixed-contact conventions

The checked convention is

$$
D^T C=CD,\qquad K=D^{-1}-1,\qquad K^T=-K
$$

on nonsingular real circle blocks. The terminal noise contact Q C^{-1} Q^T is skew when Q is charge-compatible. The paper's

$$
A=\begin{pmatrix}\sqrt{s}\,1\\ \sqrt{x}\,H^{1/2}Q\end{pmatrix},
\qquad
U=AA^\dagger+
\begin{pmatrix}0&0\\0&(1-x)H\end{pmatrix},
\qquad
Y=AKA^\dagger
$$

does retain the pure lambda contact and the mixed lambda-terminal contact. Since xH=b^{-1}W_t^2, the terminal noise gives (1-x)H=c_bW_t^2, so the stated terminal compression is algebraically consistent.

The A-compression does not retain an auxiliary chi-tag block because the source is at physical mass zero. The prior independent-source identity has a nonzero-mass shift a'=a-M(a-d); therefore d, the auxiliary chi-tag list, would enter a different mass-coupled polynomial whenever M=s1+xP is nonzero. Calling the auxiliary integral “original independent Gaussian” is correct for the stated mass-zero source.

## Mass-zero auxiliary factorization

Take one charge pair with \(C=J\), \(D=1\), no terminal tags, an external lambda-tag coefficient \(q\), and an independent auxiliary chi-tag coefficient \(w\). At physical mass zero, direct Pfaffian coefficient extraction gives

$$
\|F\|_1^2=(1+q^4)(1+w^4)|p_0|^2,
\qquad
\|G_{\rm aux}\|_1^2=1+w^4.
$$

Thus division by \(G_{\rm aux}\) leaves precisely the lambda-tag factor, as required by the paper. The independent diagnostic tests this identity for sixteen rational \((q,w)\) choices. The nonzero-mass shift in the earlier independent-source supplier is relevant only if one changes F to a mass-coupled functional; it does not apply to the stated physical-mass-zero source.

## Contact algebra, zero sectors, and rank

The scalar contraction and prefactor inequalities used in section 2 pass exact rational tests for all tested s,x,t. The two-sign determinant identity and the Schur lower bound pass independent rational matrix tests for dimensions 2 through 6. The charge/circle identities and induced terminal skew contacts also pass.

For a singular block, the relevant condition is the rank of the source map restricted to ker D. With s>0, the lambda block is injective. At s=0, the terminal map must cover the kernel image. In the tested D=diag(0,0,1,1) sectors,

$$
\det\!\left(D+(1-D)(s1+xQ^TQ)\right)\ne0
\quad\Longleftrightarrow\quad
\operatorname{rank}\!\left[
\begin{pmatrix}s1\\xQ\end{pmatrix}\bigg|_{\ker D}\right]=\dim\ker D.
$$

Thus the small zero-sector/rank cases are consistent, but the paper should state this rank condition explicitly rather than saying only “deficient in rank.”

## Derivation-gap audit

| gap id | type | location | claim | missing step | severity |
|---|---|---|---|---|---|
| G1[G-THM] | singular-sector theorem | section 3 | every deficient source image makes the full polynomial zero and the remaining wedge reduction is exact | define the restricted source rank and derive the kernel wedge and induced p(M) vanishing in the full charge-compatible space | P2 |
| G2[G-SCOPE] | physical normalization | section 1, (2) | the physical integral is uniformly bounded in Z_0 units | the paper explicitly leaves this expectation bound open | P2 |

## Reproduction

    git --git-dir=work/susy.git show --no-patch --format='%H%n%T%n%P' a68cf9be146ad52144e02600a0fba500ed9b07ed
    git --git-dir=work/susy.git diff --check 9342949887bd7d488ab01ae6cd12c304dfa5499b a68cf9be146ad52144e02600a0fba500ed9b07ed
    git --git-dir=work/susy.git show a68cf9be146ad52144e02600a0fba500ed9b07ed:n1/research/overlap_adjoint_20261205/check_overlap_joint_contact_dec13.py | python3 -I -B -

Submitted checker stdout:

    Overlap joint contact: 14700 exact checks passed

Independent diagnostic source:

```python
from fractions import Fraction as F
from itertools import product, combinations
from sympy import Matrix, Rational, eye, zeros, diag, kronecker_product

counts={}
def ck(label, ok):
    if not ok: raise AssertionError((label, counts.get(label,0)))
    counts[label]=counts.get(label,0)+1

for s,x,t in product((F(0),F(1,39),F(1,2),1,3,20),
                     (F(2,b+1) for b in (1,3,9,32)),
                     tuple(F(i,11) for i in range(32))+(F(50),F(10**8))):
    a=(s+x*t)**2+s**2*(1-x)**2*t**2
    d=(1-s*(1-x)*t)**2+(s+t)**2
    ck('contact identity',d==1+s*s+t*t+2*s*x*t+s*s*(1-x)**2*t*t)
    ck('contraction',a <= (s+x)**2*d)
    ck('prefactor',d <= (1+t*t)*(1+s*s+s*x))

for n,seed in product(range(2,7),range(8)):
    y=Matrix(n,n,lambda i,j:Rational((7*i+5*j+seed*i*j+seed)%13-6,11))
    y=y-y.T
    a=Matrix(n,n,lambda i,j:Rational((3*i+2*j+seed*j*i)%11-5,7))
    u=a*a.T
    d=(eye(n)+(u+y).T*(u+y)).det()
    w=a.T*(eye(n)+y).inv()*a
    ck('two signs',d==(eye(n)+(u-y).T*(u-y)).det())
    ck('Schur',d==(eye(n)+y.T*y).det()*(eye(n)+w.T*w).det())
    ck('lower',d >= (eye(n)+y.T*y).det())

J=Matrix([[0,1],[-1,0]]); C=diag(J,-J)
for z in (Rational(0),Rational(1,3),Rational(2),Rational(5),Rational(-2)):
    d0=Matrix([[1,z],[-z,1]])/(1+z*z)
    D=kronecker_product(d0,eye(2))
    ck('circle',D+D.T==2*D.T*D)
    ck('charge',D.T*C==C*D)
    ck('K anti-Hermitian',(D.inv()-eye(4)).T==-(D.inv()-eye(4)))
    for Q in (eye(4),eye(4)[:2,:],eye(4)[2:,:]):
        N=Q*C.inv()*Q.T
        ck('induced charge',N.T==-N)

D=diag(zeros(2),eye(2)); x=F(1,2)
for s in (F(0),F(1,3)):
    for Q in (eye(4),eye(4)[:2,:],eye(4)[2:,:]):
        P=Q.T*Q; M=s*eye(4)+x*P
        p=(D+(eye(4)-D)*M).det()
        source=(s*eye(4)).col_join(x*Q)
        ck('rank-p determinant',(p!=0)==(source[:,0:2].rank()==2))

J2=Matrix([[0,1],[-1,0]])
def pf(B,inds):
    inds=tuple(inds)
    from functools import cache
    @cache
    def rec(ii):
        if not ii: return 1
        i=ii[0]
        return sum((-1)**(k+1)*B[i,ii[k]]*rec(ii[1:k]+ii[k+1:])
                   for k in range(1,len(ii)) if B[i,ii[k]])
    return rec(inds)
def n2(B,nphys,ntags):
    out=0
    for k in range(ntags+1):
        for T in combinations(range(nphys,nphys+ntags),k):
            v=pf(B,tuple(range(nphys))+T); out += v*v
    return out
for q,w in product((F(0),F(1,7),F(1,2),2),(F(0),F(1,5),1,9)):
    B=zeros(8); B[:2,:2]=J2; B[2:4,2:4]=-J2
    B[:2,4:6]=eye(2)*q; B[4:6,:2]=-eye(2)*q
    B[2:4,6:8]=eye(2)*w; B[6:8,2:4]=-eye(2)*w
    ck('mass-zero auxiliary factor',
       n2(B,4,4)==(1+q**4)*(1+w**4))

print(counts)
print('independent joint-contact diagnostics:',
      sum(counts.values()),'exact checks passed')
```

Independent diagnostic stdout:

    {'contact identity': 816, 'contraction': 816, 'prefactor': 816, 'two signs': 40, 'Schur': 40, 'lower': 40, 'circle': 5, 'charge': 5, 'K anti-Hermitian': 5, 'induced charge': 15, 'rank-p determinant': 6, 'mass-zero auxiliary factor': 16}
    independent joint-contact diagnostics: 2620 exact checks passed
Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
