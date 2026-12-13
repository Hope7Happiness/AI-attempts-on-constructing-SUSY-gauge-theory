# Independent technical review of the massless doubled overlap error

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Li Botao, human operator. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) and the corrected checker. No correction required.** I authored upstream geometric transport, contributed the loss observation credited in local spectral law §3 and previously reviewed exterior marks, massless visibility, threshold erasure, logarithmic cost, rectangle moments, binary averages, resolution fourth moment, momentum trace, weighted and measurable exterior, terminal markings and related results. I checked this application independently.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4d413d93ca41d08c62a32c84c171d4df2f80897e` | `9f77280ff27b92d54daa2fea7cfdf5cc1a3590d7` |
| Reviewed parent | `8fe7513451ee5199fb0591c3d87aecd8ec62d9e0` | `09ae1f7d0a80e9afbe3ffccb225358c92a532a60` |
| Reviewed commit | `62440884a3d99b36807fccc7e57f3b58b1a79dcc` | `a019f27bfd0ec75d8602a46e520c10327d7695d5` |

Only these two files were added under `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_massless_exterior_dec13.md` | `7ea31675f758fb8adeeb19253ff631513f9a35c9` | `44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910` |
| `check_overlap_massless_exterior_dec13.py` | `d862320f72d804d055e73c898536a2d4426ea67c` | `15437b4005ee7064593bbfa5156eaf5c6b3acd425a13a01ee8457293a3457dc2` |

| Unchanged supplier relative to that directory | Git blob |
|---|---|
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` |
| `overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `overlap_spread_exterior_dec13.md` | `91a0515ce69ca5dcd91d6e96d913c84edc490992` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` |
| `overlap_sharp_response_dec13.md` | `5f8fbb642d15e22981fd77cfee0aa7e124c78140` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` |

All eight direct supplier pins in the manuscript agree with these objects. KaTeX 0.16.21 parsed its 14 displayed and 108 inline expressions in strict mode.

## Orthogonal separation in the undivided integral

Keep the thermal adjoint half overlap $D$ on $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact positive interval, smooth collar, periodic links and spatial spin, antiperiodic time. Spurion (1)–(4) has a common source for $\lambda+\chi$. At zero mass its integral separates, so independent left tags $\eta,\zeta$ with weight $w\ge0$ give the two covariances $D^{-1}C^{-1}$ and $-C^{-1}$ when $D$ is invertible. The auxiliary division by $\operatorname{Pf}(-C)$ leaves vacuum $p_0=\operatorname{Pf}(CD)$ for charge $C$. Write $\Phi$ for the resulting undivided polynomial.

By exterior marks §2 the coefficient norm $\|\cdot\|_1$ gains $(1+w^4 a^2)^{1/2}$ per skew pair of size $a$. With squared singular value $v_i$ once per quartet, logarithmic cost §1 gives $p_t=\operatorname{Pf}(C[D+t(1-D)])$ at $t=w^2/\sqrt{1+w^4}$. Two physical pairs per quartet and $6V$ auxiliary pairs give

$$
 \|\Phi\|_1=(1+w^4)^{3V}
 \prod_{i\ \mathrm{quartets}}v_i(1+w^4/v_i)
 =(1+w^4)^{6V}p_t,\qquad
 v_i+t^2(1-v_i)=\frac{v_i+w^4}{1+w^4}.
$$

For $h=\beta^{-1/2}$ let $\Pi_>$ project orthogonally onto $|D|>h$. Massless visibility §2 gives $\Pi_>^T C=C\Pi_>$ and commutation with $D$ and spin chirality $\mathrm{chir}$. Substitution $\eta\mapsto\Pi_>^T\eta$ acts on coefficient columns by exterior powers of $\Pi_>$. Each is an orthogonal projection, also for complex entries. More generally every exterior power of a rectangular contraction is contractive by its singular values, and identity attains the supremum. Since $C^{-1}\Pi_>^T=\Pi_> C^{-1}$, the two-sided projection of $D^{-1}C^{-1}$ gives exactly $\Pi_>D^{-1}C^{-1}$. Removing each of the $d$ low quartets contributes $v_i/(v_i+w^4)$ to the projected norm relative to the whole. The auxiliary pairs remain. For $\rho$ the conditional probability of no low mark this gives (4), including the factor $\|\Phi_>\|_1=\|\Phi\|_1(1+w^4)^{-d}\rho$ for the high projection $\Phi_>$.

For singular $D$, $2D-1$ is unitary. Thus $D_\theta=(1+e^{\mathrm i\theta}(2D-1))/2$ is invertible away from finitely many phases. It commutes with the fixed $\Pi_>$, and $D_\theta^T C=CD_\theta$. Pair the singular values of the skew matrix $CD_\theta$. The fourth power of the physical norm is

$$
 \left|\operatorname{Pf}(CD_\theta)\right|^4
 \det\!\left(1+w^4(D_\theta^\dagger D_\theta)^{-1}\right)
 =\det(D_\theta^\dagger D_\theta+w^4 1).
$$

This uses neither chirality nor quartet multiplicities at nonzero angle. Continuity of all undivided coefficients gives (3) at zero angle. On the fixed high range the inverse converges, so the projected exponential stays bounded as its Pfaffian prefactor vanishes. At $w>0$ a zero forces $\rho=0$ and the saturated norm is positive. At $w=0$ both polynomials equal $p_0$ and $\rho=1$. Pythagoras applies throughout.

## Absolute costs in vacuum units

Take $Vw^4\le C_0$, $u_0=\sqrt{\log\beta/\beta}$, $q=(\log\beta)/\sqrt\beta$. The proof in threshold erasure §§2–3 replaces the exponent of rectangle moments §1 by $\sigma=1/[\beta(\log\beta)^2]$ on a common event for both seas $0,t$. This follows before Markov since $N^3(1+\log\beta)+V\beta^{-221/220}=o(V\sigma)$. Binary averages need $\beta\sigma\le1$. The resolution fourth moment uses weight $(\log\beta)^{1/2}$ to cancel $(\log\beta)^{-2}$ in its fourth power, and the number of levels is $O(\log\beta)$. Thus the momentum residual and all ranks (1),(5) apply there. Threshold erasure (3) uses sharp response (2) at $u_0$, with $h=\beta^{-1/2}$ allowed.

For $Z_t=\int p_t\,d\mu_\beta$ against the original gauge weight and $z=Z_t/Z_0$, the estimate in coefficient laws (3) bounds the pressure difference by the free log ratio, the Lipschitz loss $CVt/\beta$ and $CV\beta^{-221/220}$. The free odds per volume $\alpha_N$ are bounded by thermal counting. Since $Vt^2\le C_0$,

$$
 0\le\frac{\log z}{V\sigma}\le C(\log\beta)^2
 \left(\frac\beta V+\frac1{\sqrt V}+\beta^{-1/220}\right)\longrightarrow0,
 \qquad (1+z)e^{-V\sigma}\le2e^{-V\sigma/2}
$$

eventually. For high odds $a_i=(1-v_i)/v_i$,

$$
 p_t\rho=p_0\prod_{\substack{i\ \mathrm{quartets}\\v_i>h^2}}(1+t^2a_i),\qquad
 \left|\sum_{\substack{i\ \mathrm{quartets}\\v_i>h^2}}\log(1+t^2 a_i)
 -V\alpha_N t^2\right|
 \le C(Vt^2 q^2+Vt^4\log^2\beta)\le C' q^2 .
$$

The identity includes forced zeros. The bound holds on the event by $0\le y-\log(1+y)\le y^2/2$ for $y\ge0$. Exponentiation costs a bounded factor. Integrate with $p_0/Z_0$ there and charge the two exceptional integrals to the preceding exponential bound. This proves the last line of (1), hence $z\mathbb E_t\rho\le C$ under the sea $p_t/Z_t$.

Use $A=\mathrm{chir}\,D$, $|A|=|D|$, and $K=FA_{\rm f}^{-1}F^\dagger$ with the free thermal inverse on the color copies. The rectangular estimate (5) of all ranks multiplied on the right by $F^\dagger$ costs $CV u_0^2\log(2/u_0)$ in squared Hilbert–Schmidt norm above $u_0$. Through $u_0$ the rank $k\le CVu_0^4$ gives comparator cost $C\sqrt{kV}$ by all ranks (1), while the true inverse on $h<|D|\le u_0$ costs at most $k/h^2$. Thus

$$
 V^{-1}\|\Pi_>A^{-1}-K\|_{\rm HS}^2
 \le C\left[u_0^2\log(2/u_0)+u_0^2+u_0^4/h^2\right]\le C'q^2.
$$

Color resolution gives $FF^\dagger=1$ everywhere, so $K K^\dagger\le F A_{\rm f}^{-2} F^\dagger$. Its majorant has bounded diagonal by the free count and gap $c/N$ even at zero mass. Since $D^{-1}=A^{-1}\mathrm{chir}$ on the high subspace and $w^2\sqrt V\le\sqrt{C_0}$, the two-forms in (4) and §1 satisfy $\|B_>-B'\|_1\le Cq$ on the event and $\|B'\|_1\le C$ everywhere. Spread (6) gives the high exponential error $Cq$ integrated against $p_0/Z_0$. Off the event $\|\Phi_>\|_1\le(1+w^4)^{6V}p_t\le e^{6C_0}p_t$. This proves (5) without dividing by $p_0$.

## Both implications

For $\mathcal E=Z_0^{-1}\int\|\Phi-p_0\exp B'\|_1\,d\mu_\beta$, the reverse triangle inequality and (5) allow an absolute error $Cq$ upon replacing $\mathcal E$ by

$$
 (1+w^4)^{6V}z\,\mathbb E_t\sqrt{1-(1+w^4)^{-2d}\rho^2}.
$$

On the event $d\le CVu_0^4$, the root decreases by at most $\rho\sqrt{2dw^4}\le C u_0^2\rho$ upon dropping the power. Its integrated cost is bounded by $C u_0^2 z\mathbb E_t\rho\le C'u_0^2$. Off the event the cost is at most $e^{6C_0}ze^{-V\sigma}$. This proves (1) with additive error independent of $z$.

For $r=1-\mathbb E_t\rho$ the probability of at least one low mark, $1-\rho\le\sqrt{1-\rho^2}\le\sqrt{2(1-\rho)}$ and Cauchy–Schwarz give

$$
 zr-Cq\le\mathcal E\le e^{6C_0} z\sqrt{2r}+Cq,\qquad
 \left|z-e^{V\alpha_N t^2}-zr\right|\le Cq^2 .
$$

Hence either $\mathcal E\to0$ or $z-e^{V\alpha_N t^2}\to0$ forces $zr\to0$ and $r\to0$ since $z\ge1$. Conversely, $r\to0$ bounds $z$ by $z(1-r)\le C$, giving both other limits. This proves (2). Unconditional boundedness of $z$ and convergence for the actual terminal substitution remain open.

## Reproduction

I ran the shell block at the repository root with Bash and both Python blocks there via `python3 -I -B -` using Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=62440884a3d99b36807fccc7e57f3b58b1a79dcc
base=4d413d93ca41d08c62a32c84c171d4df2f80897e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_massless_exterior_dec13.md check_overlap_massless_exterior_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_massless_exterior_dec13.py" | python3 -I -B -
```

```text
62440884a3d99b36807fccc7e57f3b58b1a79dcc a019f27bfd0ec75d8602a46e520c10327d7695d5 8fe7513451ee5199fb0591c3d87aecd8ec62d9e0
A	n1/research/overlap_adjoint_20261205/check_overlap_massless_exterior_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_massless_exterior_dec13.md
7ea31675f758fb8adeeb19253ff631513f9a35c9
44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910  -
d862320f72d804d055e73c898536a2d4426ea67c
15437b4005ee7064593bbfa5156eaf5c6b3acd425a13a01ee8457293a3457dc2  -
Overlap massless exterior: 9778 exact checks passed
```

I reconstructed the initial unpublished checker defect in memory by changing only the Pfaffian partner loop.

```python
from subprocess import check_output
source = check_output(["git", "show",
    "62440884a3d99b36807fccc7e57f3b58b1a79dcc:"
    "n1/research/overlap_adjoint_20261205/check_overlap_massless_exterior_dec13.py"],
    text=True)
g = {}
try:
    exec(source.replace("range(1, len(ids))", "range(1, len(ids), 2)"), g)
except ArithmeticError as err:
    assert str(err) == "vacuum"
    print(err, g["p"], g["q"], *g["v"], g["phi"][()])
else:
    raise AssertionError
```

```text
vacuum 3/5 4/5 0 1/10 104976/244140625
```

For rotation $(3/5,4/5)$ and quartet values $(0,1/10)$ the exact vacuum is zero by rank. The odd-only loop returned $104976/244140625$. In zero-based order the partner at position $i$ crosses $i-1$ entries. Its sign is $(-1)^{i-1}$, so omitting even positions drops every negative branch. The committed loop covers every partner with $(-1)^{i+1}=(-1)^{i-1}$. Induction pairs the first remaining slot exactly once in each matching. In `principal`, moving left tags together and then sorting selected slots before the complement gives exactly its two sign contributions. The correction is valid.

## Independent exact Grassmann calculation

The following diagnostic directly multiplies the even binomials for all skew entries and all source entries. The low eight bits encode tags, the next eight encode integration slots. After the last factor for a slot, terms missing it cannot contribute. Extracting the full integration mask gives all 256 coefficients without a Pfaffian recurrence. Weighting the inner product by degree inserts $w$.

The two-quartet examples include the failed rotation, a complex charge-preserving change of basis and the phase $(3+4\mathrm i)/5$. For high projection $P$, the source $\eta^T P\lambda$ implements substitution by $P^T$. Using $P^T$ in that source instead changes the projected coefficients in both complex invertible examples. At nonzero angle the determinant check is for the physical factor alone.

```python
from collections import Counter
from sympy import Matrix, Rational as Q, I, diag, eye, zeros, expand, kronecker_product as kp

checks = Counter()
def check(label, ok):
    assert ok, label
    checks[label] += 1

def attach(f, i, j, a):
    if a:
        pair = (1 << i) | (1 << j)
        for m, c in list(f.items()):
            if not (m & pair):
                n = (m >> (i+1)).bit_count() + (m >> (j+1)).bit_count()
                f[m | pair] = expand(f.get(m | pair, 0) + (-1)**n * c * a)

def gaussian(A, offset=0):
    assert (A+A.T).expand() == zeros(8)
    f = {0: 1}
    for i in range(8):
        for j in range(i+1, 8):
            attach(f, i+offset, j+offset, A[i,j])
    return f

E = eye(8)
def integral(A, P=E):
    f = gaussian(A, 8)
    for j in range(8):
        for i in range(8):
            attach(f, i, j+8, P[i,j])
        f = {m: c for m, c in f.items() if (m >> (j+8)) & 1}
    return Matrix([f.get(65280 | m, 0) for m in range(256)])

def dot(f, g, w):
    return expand(sum(x.conjugate()*g[m]*w**(2*m.bit_count())
                      for m, x in enumerate(f) if x))

J = Matrix([[0,1],[-1,0]])
C = diag(J,J,J,J)
X = kp(J,diag(1,-1))
G = diag(1,1,-1,-1,1,1,-1,-1)
O = kp(Matrix([[3,4],[-4,3]])/5, eye(4))
R = diag(eye(4), I,-I,I,-I)
aux = integral(-C)
check("orientation", aux[0] == 1)
values = [(0,0),(Q(1,10),-Q(3,10)),(Q(1,2),-Q(1,2)),(1,0)]
for U in (O, R*O):
    P = U*diag(zeros(4),eye(4))*U.H
    check("unitary", U.H*U == E and U.T*C*U == C and G*U == U*G)
    check("projection", P == P.H == P*P and P.T*C == C*P and (P.T != P) == (U != O))
    for (x,y),(u,v) in zip(values,values[1:]):
        H = u*eye(4)+v*X
        D = U*diag(x*eye(4)+y*X,H)*U.H
        check("circle", D.T*C == C*D and G*D*G == D.H and D.H*D == x*(E-P)+u*P)
        f = integral(C*D)
        g = integral(C*D,P)
        check("vacuum", f[0] == g[0] == x*u)
        B = U*diag(zeros(4),H.H/u)*U.H*C.inv()
        b = gaussian(B)
        check("inverse", g == Matrix([x*u*b.get(m,0) for m in range(256)]))
        if x and U != O:
            check("transpose", g != integral(C*D,P.T))
        T = ((E+(3+4*I)*(2*D-E)/5)/2).expand()
        check("phase", T.T*C == C*T and T.det(method="domain-ge") != 0)
        a = integral(C*T)
        b = gaussian((P*T.inv()*C.inv()).expand())
        check("phase high", integral(C*T,P) == Matrix([expand(a[0]*b.get(m,0)) for m in range(256)]))
        for w in (0,Q(1,2),2):
            t2 = Q(w**4,1+w**4)
            pt = (x+t2*(1-x))*(u+t2*(1-u))
            rho = x/(x+t2*(1-x)) if w else 1
            contact = dot(aux,aux,w)
            whole = dot(f,f,w)*contact
            part = dot(g,g,w)*contact
            check("contact", contact == (1+w**4)**4)
            check("total", whole == (1+w**4)**8*pt**2)
            check("high", part == whole*rho**2/(1+w**4)**2)
            check("orthogonal", dot(g,f-g,w) == 0 and dot(f-g,f-g,w)*contact == whole-part)
            check("angle", dot(a,a,w)**2 == (T.H*T+w**4*E).expand().det(method="domain-ge"))
print(dict(checks), sum(checks.values()))
```

```text
{'orientation': 1, 'unitary': 2, 'projection': 2, 'circle': 6, 'vacuum': 6, 'inverse': 6, 'phase': 6, 'phase high': 6, 'contact': 18, 'total': 18, 'high': 18, 'orthogonal': 18, 'angle': 18, 'transpose': 2} 127
```

The 9,778 submitted and 127 independent checks total 9,905. The reproduced failure is excluded. These finite diagnostics supplement the analytic argument. No external human refereeing, formal verification, score or milestone change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
