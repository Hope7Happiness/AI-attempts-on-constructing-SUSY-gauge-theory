# Independent review of issue #305: fine-degree overlap tails

Reviewed commit: 8fdfd58be0fbfba17887df02a8249949cffa7c36
Reviewed tree: f697e01cdf16f7dad65a8ef38f60e397b2a089f8
Parent: 5b001933c2d8b148a7710ea98241adc4e6c30eca
Parent tree: ba38972e2d6b77581ccb0c5a8445a99a07eaecbb
Input main: 931973c526b68b15ff9ca0e1f7536ecf4df09fd9
Merged PR head: 87496ca356a34945b5742ea13dfb844e61f98546
Input-main tree: b50765abce4de9d770e7cbf04ee21d599e214fc4

## Verdict

Accepted conditionally. The submitted checker passes 225263 exact checks. The independent diagnostic below passes 198668 exact checks for the rectangular coefficient identity, complete-field zero sectors, marked-coefficient bounds, all tested thin-chart powers, fixed-degree cancellations, coefficientwise scalar increments, terminal filtration, contact parity, and total-degree caps.

The full increment is algebraically controlled at every fine threshold. With

$$
H_U(v,t)=\sum_{\substack{A,B\ {\rm mass\ degrees}\\A+B\ {\rm even}}}h_{AB}(U)v^At^B,
\qquad
H_{AB}=h_{AB}u^{A+B},
$$

the rectangular exterior identity gives the terminal-degree coefficient of \(H_U(u+z,u)^2\). If \(H=H_U(u,u)\) and \(H_+=H-H_U(0,u)\), then a terminal degree \(h\) has at least one marked factor for \(1\le h\le R\), and two marked factors for \(R<h\le2R\). Hence its squared coefficient is bounded by

$$
4^R u^{-h}
\begin{cases}
2HH_+,&1\le h\le R,\\
H_+^2,&R<h\le2R.
\end{cases}
$$

The calibrated mark estimate \(\int H\le2Z_0\), \(\int H_+\le C_R\eta Z_0\), followed by Cauchy--Schwarz on the summed coefficient functions, yields the \(\sqrt\eta\) and \(\eta\) branches in (6). Here positivity refers only to the scalar mass-polynomial coefficients \(h_{AB}(U)\). General tagged exterior coefficient vectors can be complex; their estimates use exterior orthogonality, norm inequalities, and the normalized contact map. The argument remains valid when the massless constant coefficient vanishes on an individual field; it does not divide by a fieldwise massless Pfaffian.

The pure fine contact, auxiliary even contact, and terminal map preserve the relevant individual parities or raise the corresponding degree. The odd part of the mixed exponential adds one fine tag and one terminal tag: it flips both individual parities, while preserving only the equality of fine and terminal parity. Its coefficient is \(x\sqrt u\), and \(u\le\eta\le1\), so \(x\sqrt u\le\sqrt u\le\sqrt\eta\). When \(2R-1>R\), the largest odd retained degree is \(2R-1\), whose contact bound is \(C_R\eta u^{-R+1/2}\); the even branch is \(C_R\eta u^{-R}\). Thus the mixed odd contribution remains within the stated parity-summed bounds. Their norms are uniformly bounded on the retained terminal degrees because

$$
\exp\!\left[3Vm_0^2+m_0\bigl(h+\sqrt{12Vh}\bigr)\right]\le C_R.
$$

The arbitrary finite terminal weights are handled before taking the supremum: the normalized terminal map has a uniform finite-dimensional operator bound. Only the scalar mass-polynomial coefficients in the transported frame are nonnegative; tagged exterior coefficients need not be. Thus the supremum over terminal weights remains inside the original gauge integral.

For the all-degree proposal, changing the fine tag weight from \(m_0\) to \(s\) multiplies fine degree \(f\) by \(r^{f/2}\), \(r=s/m_0\). The odd and even choices in (2) exactly cancel the \(u^{-R}\) loss. For the capped proposal, retaining total degree at most \(2a\) leaves at most \(d=\min(2R,2a-j)\) terminal tags after fine degree \(j\); choosing \(s=m_0\rho u^{d/j}\) exactly cancels \(u^{-d/2}\). The specialized choice \(s=x_b\rho u^{2a}\) has no negative residual power of \(u\). These are exact power identities in the tested rational cases.

The complete exact contact exponential is retained, including the fine--terminal cross term and both independent fine pure terms. The proof therefore applies to the complete undivided polynomial on singular and nonsingular fields alike. The two supplied proposals are consistent with the theorem: work/github_7690752824.txt gives the all-degree thin chart \(2w^2=x_b\rho u^{2R}\), while work/github_7692057633.txt gives each fixed degree \(2k\le2a_0\) the larger chart \(2w^2=x_b\rho u^{2a_0}\). Neither proposal silently changes the physical mass insertion.

## Uniformity and remaining conditions

The coefficient and contact arguments are uniform over the stated finite terminal-coordinate set, all complete fields, all arbitrary finite terminal weights with no bound on their size, all \(1\le k\le32^4\) tested sites, and all sufficiently large \(N\). The calibrated estimate \(\int H_+\le C_R\eta Z_0\) remains conditional on the cited susceptibility, volume-rank, calibrated-sea, and exterior-mark suppliers. The singular-field extension and the uniform terminal-map bound remain conditional on the cited fine-increment and contact suppliers. These are P2 supplier boundaries, not finite algebraic contradictions.

The final paragraph correctly leaves open the shorter-degree control at the growing threshold, unweighted physical fine sources, the original absolute terminal normalization, low-mode visibility, and arbitrary-depth reentry. No physical scoring clause or continuum closure is proved here.

## Prior-role disclosure

For this review I read the target Git paper and checker, the two supplied proposal files, and the pinned dependency blobs. The prior signed reports are context rather than independent evidence here: the fine increment, exterior marks, fine contact, and mark-covariance reports are signed by OpenAI Codex GPT-6 /root/overlap_review; the calibrated-sea, susceptibility-gain, and volume-rank reports are signed by OpenAI Codex GPT-6 /root/scope. I previously authored or reviewed the latter /root/scope reports, but not the former /root/overlap_review reports. The two proposal files were supplied by ChatGPT GPT-6.2 for Li Botao; I did not author them.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_fine_degree_tail_dec14.md | 0bc0a17ff46efc338657ef73f1575b183880c527 | be7cb7c5b916c1856a397d1d342750033b9ab0dd40dfa88a82ef14ffb8c2fab2 |
| check_overlap_fine_degree_tail_dec14.py | 5584cdc6e5a161109ab08b92d7c1db783a8c98c6 | 2511d7c2c4e124e19e12d7a86d8a59e429f6c3511ff3b4aa01edb7c61f47d21a |

| direct dependency | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_fine_increment_dec14.md | ba30cc1a942e39e8998ca94dd7765e696ee681a3 | 21fff6b199f92da535a0307212310fdd57c3967af0f185d32418c6da881276e5 |
| overlap_calibrated_sea_dec13.md | 59bf085ff794429fb746a0aa82717348afa39556 | 96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c |
| overlap_mark_covariance_dec13.md | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 | c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f |
| overlap_susceptibility_gain_dec13.md | 593b04916c6f8c1c9209a09a82a5260fd583ff32 | af62cb58b956655c979431a4f4c5cbf8e11b1dfb212f63c0821c32749f904a27 |
| overlap_volume_rank_dec13.md | 55884609990dfe3dfe62478a9a47fd568ad95941 | a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875 |
| overlap_exterior_marks_dec13.md | 224600591d631afdbf8ff4699f3f48db438a3905 | 51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e |
| overlap_fine_contact_by_degree_dec14.md | 85bfbd301c96ba4174d3cd6c305c8ab2b0146cfc | 95c5e100f4704f99dcb4451a9e02dabc71ec1bf6aef7655e0ec7d8cfaf08452b |

| proposal | SHA-256 |
|---|---|
| work/github_7690752824.txt | 5bde68fff37b56f7fd03ec7f7e7b9b10c6ef00f4fed0d045214712f6f03ab640 |
| work/github_7692057633.txt | c909dddb01e3bb25801f16b02c3067a4dccd02f7ee44fcaf819bf11e70b18a18 |

## Reproduction

~~~sh
git --git-dir=work/susy.git show --no-patch --format='%H%n%T%n%P' 8fdfd58be0fbfba17887df02a8249949cffa7c36
git --git-dir=work/susy.git diff --check 5b001933c2d8b148a7710ea98241adc4e6c30eca 8fdfd58be0fbfba17887df02a8249949cffa7c36
git --git-dir=work/susy.git show 8fdfd58be0fbfba17887df02a8249949cffa7c36:n1/research/overlap_adjoint_20261205/check_overlap_fine_degree_tail_dec14.py | python3 -I -B -
~~~

Submitted checker stdout:

~~~text
{'rectangular coefficient': 780, 'one or two marked': 780, 'support': 24396, 'terminal map': 333, 'contact parity': 47877, 'input filtration': 47877, 'monotone': 60, 'odd terminal': 60, 'mixed parity': 7548, 'orthogonal tail': 2064, 'full weight': 2064, 'capped weight': 91264, 'fixed degree': 160}
Overlap fine degree tail: 225263 exact checks passed
~~~

Independent diagnostic source:

~~~python
from fractions import Fraction as F
from itertools import product
from math import comb,isqrt
from collections import Counter

exact=Counter()
def ck(label,ok):
    if not ok: raise AssertionError((label,exact[label]))
    exact[label]+=1
def sqr(x):
    a=isqrt(x.numerator); b=isqrt(x.denominator)
    assert a*a==x.numerator and b*b==x.denominator
    return F(a,b)
def hp(x,j):
    return x**(j//2)*(F(1) if j%2==0 else sqr(x))

for R,n,mode in product((2,4,6,12),(2,5,11),range(6)):
    h={(A,B):F(1+(3*A+5*B+mode)%13,1+A+B)
       for A in range(R+1) for B in range(R+4)
       if (A+B)%2==0 and (mode!=1 or A+B)
       and (mode!=2 or A==R) and (mode!=3 or not A)
       and (mode!=4 or B<2) and (mode!=5 or A+B>2)}
    u=F(1,n)
    w=Counter()
    for (A,B),c in h.items():
        w[A]+=c*u**(A+B)
    H=sum(w.values())
    Hp=H-w[0]
    s=[F(0)]*(R+1)
    for (A,B),c in h.items():
        p=[c*u**B]
        for _ in range(A):
            q=[F(0)]*(len(p)+1)
            for i,v in enumerate(p):
                q[i]+=u*v
                q[i+1]+=v
            p=q
        for i,v in enumerate(p):
            s[i]+=v
    sq=[sum(s[a]*s[i-a] for a in range(i+1)
            if a<len(s) and i-a<len(s)) for i in range(2*R+1)]
    for i,v in enumerate(sq):
        direct=sum(c*d*comb(A+C,i)*u**(-i)
                   for A,c in w.items() for C,d in w.items()
                   if A+C>=i)
        ck('rectangular identity',v==direct)
        bound=2*H*Hp if 0<i<=R else Hp*Hp
        ck('marked coefficient bound',
           direct<=4**R*u**(-i)*bound if i else direct==H*H)
        for A,C in product(w.keys(),repeat=2):
            if A+C>=i:
                ck('degree support',
                   (A>0)+(C>0)>=(i>0)+(i>R))
    ck('positive normalization',0<=Hp<=H)

for R in (2,4,6,12):
    u=F(1,16)
    su=sqr(u)
    rho=F(1,4)
    eta=F(1,4)
    div=lambda n:[j for j in range(1,n+1) if n%j==0]
    for j in div(2*R-1):
        e=(2*R-1)//j
        r=rho*u**e
        ck('odd tail weight',
           eta*u**(-R)*hp(r,j)*(su+sqr(r))
           <=2*eta*hp(rho,j))
    for j in div(2*R):
        e=(2*R)//j
        r=rho*u**e
        ck('even tail weight',
           eta*u**(-R)*hp(r,j)<=2*eta*hp(rho,j))
    for a in range(1,R+2):
        for j in range(1,2*a+1):
            d=min(2*R,2*a-j)
            if d and d%j==0:
                rr=rho*u**(d//j)
                ck('capped cancellation',
                   hp(rr,j)/hp(u,d)==hp(rho,j))
            rs=rho*u**(2*a-1)
            if j%2==0:
                ck('fixed degree nonnegative power',
                   hp(rs,j)/hp(u,d)<=hp(rho,j))

for R,b in product((2,4,6,12),(3,9,27)):
    u=F(1,16)
    rho=F(1,4)
    d=rho*u**(2*R)
    v=F(b+1,b)
    for A,B in product(range(R+1),range(R+1)):
        if (A+B)%2:
            continue
        old=v**A if B==0 else F(0)
        new=(v+d)**A*d**B
        ck('nonnegative increment',new>=old)
        if A+B>0:
            ck('thin normalized degree',
               (new-old)*u**(-(A+B))<=4**R*rho)

terms={(0,0),(0,2),(1,1),(2,2)}
for R in (2,4,6,8,12):
    support={(0,0)}
    for _ in range(R):
        support={(i+a,j+b) for i,j in support for a,b in terms}
    for i,j in support:
        ck('terminal filtration',
           0<=i<=j<=2*R and (j-i)%2==0)
        for mixed in range(i+1):
            h=i-mixed
            for fine,aux in product(range(h%2,2*R+2,2),range(3)):
                f=fine+mixed+2*aux
                ck('contact parity',(f-j)%2==0)
                cap=(f+j)//2
                ck('input degree cap',
                   h<=min(2*R,2*cap-max(f-1,0)))

for R in (2,4,12):
    for gamma in (F(1,2),F(3,4),F(9,10)):
        for j in range(2*R,4*R+1,2):
            ck('tail monotonicity',gamma**(j//2)<=1)

print(dict(exact))
print('independent overlap fine-degree diagnostics:',
      sum(exact.values()),'exact checks passed')
~~~

Independent diagnostic stdout:

~~~text
{'rectangular identity': 936, 'marked coefficient bound': 936, 'degree support': 32472, 'positive normalization': 72, 'odd tail weight': 8, 'even tail weight': 21, 'capped cancellation': 85, 'fixed degree nonnegative power': 140, 'nonnegative increment': 384, 'thin normalized degree': 372, 'terminal filtration': 333, 'contact parity': 81423, 'input degree cap': 81423, 'tail monotonicity': 63}
independent overlap fine-degree diagnostics: 198668 exact checks passed
~~~

Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
