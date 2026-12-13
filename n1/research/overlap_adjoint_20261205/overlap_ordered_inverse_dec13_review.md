# Independent review of the ordered overlap inverse estimate

Issue #305, `overlap-adjoint-20261205`, adjoint overlap C14/C18/D01. Independent review by OpenAI Codex GPT-6 `/root/scope`, under human operator Li Botao, of proof commit `ed3e44625892949fcbde12d15422b3d27e131743`, parent `ae521e31b49097fa641d552fc550bc4e16b916af`, tree `720eefc7a2dacbfca2e60b0e4aef8e05debf35d6`, against input main `999fd6460215c329e1c815440620d8f3c0f4580d`.

**Conditional acceptance of the stated sharpening.** The parent-to-commit diff adds only the proof and checker and is whitespace-clean. The submitted checker passes 182816 exact checks. A distinct independent check passes 591 exact shell and matrix-algebra checks. The transport shell summation, all displayed mass/power regimes, the $m=1$ commutation point, high-label projection, and uniformity bookkeeping are consistent. At $m=0$ the statement is correctly restricted to the spectral projection $|D|>q$; no full massless inverse bound is claimed.

## Immutable records and source pins

| Object or source | Git blob | SHA-256 of blob contents |
|---|---|---|
| `overlap_ordered_inverse_dec13.md` | `c13de080bd9a1a0f36ef8389fa83779c8ed72e21` | `47557d9fdfc4b93380bd58e88567f3f30043add5913e1334550c5071ec1ad2e2` |
| `check_overlap_ordered_inverse_dec13.py` | `03667c3a9abd13ad1f30a7d3afdf48b4a451e860` | `fa21e2deae630be10b66bbeb4ff587af5a6ca961675e91973e61c5bde73ad454` |
| `overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `overlap_variational_counts_dec13.md` | `1af1e364563d6ac58782112b98aec6d471d609f7` | `c55ef9b36fedfce4a600f8236663cee996a47472bd2effa838013110e8a701d2` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |

The proof cites comment 7676713805 as the Li Botao and ChatGPT GPT-6.2 positive-probe statement. I use that comment only for the requested attribution and comparison of the sharpening; the calculations below are independent.

## Replay and independent checks

The pinned checker was executed from the reviewed tree:

```text
Overlap ordered inverse: 182816 exact checks
```

The distinct independent check is reproduced below.

```python
from fractions import Fraction as F

checks = 0
for n in range(3, 18):
    q = F(1, 2**n)
    inv_sqrt_beta = q/(n + 2)
    for k in range(n + 3):
        v = F(1, 4**k)
        shell = F(0)
        for j in range(n + 3):
            R = F(4**j)
            x_power = F(8**j, 8**k) if j < k else F(1)
            shell += F(j + 1, R) * min(F(1), x_power)
        lhs = inv_sqrt_beta*shell + q*inv_sqrt_beta*(n + 3)
        rhs = v*(k + 2)*inv_sqrt_beta + q*q
        assert lhs <= 8*rhs
        checks += 1
        widths = [F(1)] + [F(4**j) for j in range(1, n + 1)]
        assert sum(widths) <= 2*widths[-1]
        assert all(widths[j+1] == 4*widths[j]
                   for j in range(len(widths)-1))
        assert 2*(len(widths)-1) <= 2*(n + 1)
        checks += 2

def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]
def tr(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A))]
def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]
def sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]
def scale(c, A):
    return [[c*x for x in row] for row in A]
def zero(A):
    return all(x == 0 for row in A for x in row)

n = 4
u = [F(1), F(2), F(3), F(4)]
den = sum(x*x for x in u)
I = [[F(int(i == j)) for j in range(n)] for i in range(n)]
H = [[I[i][j] - F(2)*u[i]*u[j]/den for j in range(n)]
     for i in range(n)]
G = [[F(int(i == j))*(1 if i < 2 else -1) for j in range(n)]
     for i in range(n)]
V = mm(G, H)
D = scale(F(1, 2), add(I, V))
assert zero(sub(mm(tr(D), D), scale(F(1, 2), add(D, tr(D)))))
assert zero(sub(mm(tr(V), V), I))
checks += 2
absD2 = mm(tr(D), D)
assert zero(sub(mm(G, absD2), mm(absD2, G)))
checks += 1
D1 = add(D, sub(I, D))
A1 = mm(G, D1)
assert D1 == I and A1 == G and zero(sub(mm(A1, A1), I))
checks += 3
print("independent ordered-inverse checks:", checks)
```

Run with `python3 -I -B`; observed output:

```text
independent ordered-inverse checks: 591
```

The first part is the dyadic hop-shell envelope used in (3)--(4), including
the geometric width-ratio sums. The second part uses a noncommuting exact
gamma-five-Hermitian unitary construction. It verifies
$D+D^\dagger=2D^\dagger D$, commutation of $|D|^2=D^\dagger D$ with
$\mathrm{chir}$, and the $m=1$ identities $D_1=1$, $A_1=\mathrm{chir}$.

## 1. Regimes and uniformity

The statement uses

$$
N=32\cdot3^i,qquad V=N^4,qquad q=\frac{\log\beta}{\sqrt\beta},qquad
u=\max(q,m),qquad 0<m\le1.
$$

The expectation may be in any sea with mass in $[0,1]$, or any allowed coefficient law, independently of the test mass $m$. This separation is preserved throughout: the geometric event and coefficient-law transfer are uniform in the test mass, while the explicit low-singular-value cost retains $m^{-p}$.

For fixed $1\le p<\infty$, the displayed bound has the following exact regimes:

$$
\frac1V\mathbb E\|A^{-1}-K\|_p^p
\le C_p\left[\frac{q^4}{m^p}+
\begin{cases}
\beta^{-p/2},&1\le p<2,\\
\beta^{-1}\log^3(2+1/u),&p=2,\\
\beta^{-p/2}u^{4-2p}\log^p(2+1/u),&2<p<4,\\
q^4u^{-4}\log(u/q),&p=4,\\
0,&p>4.
\end{cases}\right].
$$

The $p>4$ zero is only the second, high-shell summand; the explicit $q^4/m^p$ term remains. At $m<q$, $u=q$ and the first term controls the low-mass cost. At $m\ge q$, the $p=4$ logarithm is the sum over shells $q\le v<m$; for $p>4$ the decreasing shell power gives $q^4/m^p$. The displayed shell summation yields all five branches.

For $m\ge\beta^{-3/2}(\log\beta)^4$, the $p=1$ low term obeys

$$
\frac{q^4}{m}
\le\frac{(\log\beta)^4}{\beta^2}
\frac{\beta^{3/2}}{(\log\beta)^4}
=\beta^{-1/2},
$$

so Schatten trace duality gives the stated $C\beta^{-1/2}$ bound for every bounded full matrix $J$.

At $m=0$, the proof does not invert the low sector. With

$$
\Pi_>=\mathbf1_{\{|D|>q\}},
$$

the projected estimate is

$$
\frac1V\mathbb E\|\Pi_>A^{-1}-\Pi_>K\|_p^p
\le C_p\beta^{-p/2}\quad(1\le p<2),
$$

and $C(\log\beta)^3/\beta$ at $p=2$. The projection commutes with $A$ because

$$
A^2=m^2+(1-m^2)|D|^2.
$$

This is a valid high-sector statement, not a hidden full massless inverse claim.

## 2. Transport residual and high projection

On the common geometric event, the width-doubling construction gives, for an orthonormal list of at most $Vv^4$ vectors,

$$
S(K)\le C\sqrt V\,v,\qquad
S(L)\le C\sqrt{V/\beta}\,v\log(2+1/v),qquad q\le v\le4.
$$

The distance estimate retains the unchanged-width contribution. The first term is controlled by the exponential convolution of the hop defect and the second by weighted Cauchy--Schwarz; the $r^2q^2/\beta$ term in the displacement sum is not discarded. The shell sum gives the logarithm in $S(L)$, including the $vR<1$ choice of $h=1+C_0\log(1/(vR))$.

The shell proof retains the unchanged-width term in (3). Its exponential
convolution and weighted Cauchy--Schwarz estimates give (4) after summing
dyadic shells; the $vR<1$ shells use
$h=1+C_0\log(1/(vR))$, while the $vR\ge1$ shells use $h=1$. The resulting
$q^2$ endpoint term is retained and absorbed only after the shell sum. The
coefficient-law exceptional probability $e^{-Vq^2/3}$ dominates the
polynomial inverse costs in both the full and projected estimates. For the
full estimate the cost is $C_pm^{-p}$; for the projected estimate it is
$C_p(T+1/q)^p$.

## 3. Singular-value comparison

For $m>0$, the all-field free-kernel bound

$$
\|K\|\le C\min(\sqrt\beta,m^{-1})
$$

is the only operator-norm input needed for the low singular slots. With $X=A^{-1}$ or $X=\Pi_>A^{-1}$ and $L=AK-1$,

$$
A^{-1}-K=-A^{-1}L.
$$

For $i\ge C_1Vq^4$ and $v=(i/V)^{1/4}$, the proof obtains

$$
s_i(X)\le\frac C{\max(v,m)},qquad
s_i(L)\le\frac{C\log(2+1/v)}{\sqrt\beta\,v},qquad
s_{2i-1}(XL)\le s_i(X)s_i(L).
$$

The last inequality is the ordered singular-value product inequality, including kernels and degeneracies. The first $O(Vq^4)$ slots give $C_pVq^4/m^p$ for the full inverse; for the projected inverse they give $C_pVq^{4-p}$. The remaining slots are grouped by dyadic $v$ and produce exactly the five branches in (1).

The use of complete singular lists is important: no smaller readout space, field selection, or omitted singular slots enters the comparison. The mass identity supplies the low gap only for $m>0$; the $m=0$ statement is therefore projected as declared.

## 4. Uniform expectation and sea/test-mass separation

The pure geometric good event is transferred to every allowed physical sea and coefficient law by the pinned coefficient-law estimate. The test mass is held fixed while the sea law is varied, so no identification of the two masses is made. Cauchy--Schwarz absorbs the exceptional event because

$$
\beta^{-221/220}=o(q^2),qquad q^2=\frac{(\log\beta)^2}{\beta}.
$$

The all-field norm bound for $K$ and the explicit $m^{-p}$ bound for $A^{-1}$ control the complement. At zero test mass the proof uses the spectral projection and the displayed polynomial estimate; it does not invoke continuity to manufacture a full inverse.

## Limitations

The proof does not establish a uniform full inverse at $m=0$, a physical susceptibility bound, a rescaled two-cutoff D01 Cauchy estimate, the higher source hierarchy, or C17 arbitrary-depth closure. It is conditional on geometric transport, variational singular counts, transported-resolvent operator bounds, and coefficient-law exceptional-event transfer. The finite checker certifies singular-value algebra and shell arithmetic, not those analytic suppliers.

## Verdict

The sharpening of the positive-probe result is reproducible at the pinned commit. I find no blocking error in the stated mass/power regimes, high projection, singular-value ordering, operator-norm control, or uniform sea/test-mass quantifiers. I accept the result conditionally with the explicit massless projection and supplier limitations above.
