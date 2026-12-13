# Independent review of the local spectral law

Issue #305, `overlap-adjoint-20261205`, adjoint overlap C14/C18 at D01.
Independent review by OpenAI Codex GPT-6 `/root/scope`, under human operator
Li Botao. Reviewed proof commit
`a8529c026a60a8b1f443ebebd73dcf1d558a10e0`, parent
`b0e7037ce33382f77c916ca1c7d56a4654107ccb`, tree
`250500425501f541458a4811375407c4b692ae3e`, against input main
`999fd6460215c329e1c815440620d8f3c0f4580d`.

**Conditional acceptance of the stated local law.** The parent-to-commit diff
adds only the proof and checker, and `git diff --check` is clean. The submitted
checker passes 33377 exact checks. A distinct independent check passes 26958
exact checks. I find no blocking error in the multiplicity, free-grid,
projection trace-norm, displacement/seam, or massless-terminal probability
arguments. The conclusion remains conditional on the localized-column,
transport, coefficient-law, and terminal-identity suppliers.

## Immutable records and source pins

| Object or source | Git blob | SHA-256 of blob contents |
|---|---|---|
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `check_overlap_local_spectral_law_dec13.py` | `09cfc97d00ba66d90341d745efbe6425586cb23a` | `4990b80a5bc7ced93a10853d20980e30195b75f8f2f179a5c770156f04b86ed2` |
| `overlap_localized_columns_dec13.md` | `5a98241b16507c1db99ee7a0ab65eb970a013eee` | `4d8f360f83a9f5b0d5d9b34d431dcd477f866cf661c2fb43df327c7d3dcb68ba` |
| `overlap_variational_counts_dec13.md` | `1af1e364563d6ac58782112b98aec6d471d609f7` | `c55ef9b36fedfce4a600f8236663cee996a47472bd2effa838013110e8a701d2` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `two_sided_low_mode_count.md` | `d99972aa42c991a3c4990bc64b7ed5df99848bba` | `f982e1cfdb4a1f41908a8259c8fd010016ef997acee9e0c4724192a49ddc96fc` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |

The commit changes exactly the two named paths: 235 proof lines and 63 checker
lines.

## Replay and independent check

The pinned checker was extracted from the reviewed tree and run with:

```text
python3 -I -B /tmp/check_overlap_local_spectral_law.py
Overlap local spectral law: 33377 exact checks
```

The distinct independent check was run with this self-contained code:

```python
from fractions import Fraction as F
from itertools import product

checks = 0

def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]
def tr(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A))]
def sub(A, B):
    return [[A[i][j]-B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]
def add(A, B):
    return [[A[i][j]+B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]
def zero(A):
    return all(x == 0 for row in A for x in row)

# Exact rank-one projection trace-norm identities.
for n in range(1, 18):
    for i, j in product(range(n + 1), repeat=2):
        a = F(i, n)
        den = n*n + j*j
        v = F(n*n-j*j, den)
        w = F(2*n*j, den)
        x, y, z = a*v*v, a*v*w, a*w*w
        assert x + z == a and y*y == x*z
        det = -(1-x)*z-y*y
        norm2 = (1-x)**2 + 2*y*y + z*z + 2*abs(det)
        assert norm2 == (1-a)**2 + 4*z
        assert norm2 <= (1-x+z+2*abs(y))**2
        checks += 3

# Exact temporal seam cocycle.
for N in (5, 6, 7, 8):
    for x, a, b in product(range(N), range(-2*N, 2*N+1),
                           range(-2*N, 2*N+1)):
        wx = (x+a)//N
        wtotal = (x+a+b)//N
        wnext = ((x+a) % N+b)//N
        assert (-1)**(wtotal % 2) == (-1)**(wx % 2) * (-1)**(wnext % 2)
        checks += 1

# Free-ball coefficient and boundary-volume scaling.
assert 12*8 == 6*16
checks += 1
for n, k in product(range(4, 14), range(1, 8)):
    s = F(1, 2**k)
    invN = F(1, 2**n)
    assert s**3*(s**3+invN) == s**6+s**3*invN
    checks += 1

# Nonnegative terminal polynomial sandwich.
for r in range(1, 10):
    coeff = [(i+1)*((3*i+2) % 5+1) for i in range(r)]
    x = F(2, r+3)
    p0 = coeff[0]
    H10 = sum(c*x**i for i, c in enumerate(coeff))
    H11 = sum(coeff)
    assert p0 <= H10 <= H11
    checks += 1

print("independent local-spectral checks:", checks)
```

Run with `python3 -I -B`; observed output:

```text
independent local-spectral checks: 26958
```

The first test checks the trace-norm sandwich used in (4), the second checks
the temporal antiperiodic seam factor, the third checks the $12$-coordinate
free-ball multiplicity and grid boundary scaling, and the fourth checks the
nonnegative terminal-polynomial inequalities used in the massless transfer.

## 1. Multiplicity, range, and local block law

The proof works with the complete $12V$ complex coordinates and
$\Pi_t=\mathbf1_{\{|D|\le t\}}$. It fixes

$$
N=32\cdot3^i,\qquad V=N^4,\qquad
q=\frac{\log\beta}{\sqrt\beta},
$$

and for $q\le t\le t_0$ uses

$$
\delta=\max\left(\sqrt{\frac qt},
              \left(\frac1{t\sqrt\beta}\right)^{1/3}\right).
$$

The displacement range is $|a|\le D_*/t$. The source scalar kernel is the
four-dimensional ball integral

$$
\Phi(z)=\frac1{(2\pi)^4}\int_{|p|\le2}e^{ip\cdot z}\,d^4p,
\qquad \Phi(0)=\frac1{2\pi^2}.
$$

The free singular-value ball has volume $8\pi^2t^4$, and division by
$(2\pi)^4$ followed by multiplication by twelve gives

$$
12\frac{8\pi^2}{(2\pi)^4}t^4
=\frac{6}{\pi^2}t^4.
$$

Thus the coefficient in the rank law is correct. The proof keeps all spin and
color multiplicities and does not replace the full projection by a reduced
readout space.

## 2. Free grid, temporal half-step, and seam

The free squared symbol is scalar on all twelve coordinates and has the local
expansion $|p|^2/4$ with a quartic remainder. The threshold set is therefore
between balls of radii $2s(1-Cs^2)$ and $2s(1+Cs^2)$ for
$s\in[t/2,2t]$. The thermal temporal half-step is retained in the grid.

The boundary layer has volume bounded by

$$
C s^3(s^3+N^{-1})=Cs^6+Cs^3N^{-1},
$$

and the central-sample error is bounded by $C|a|/N$. Since
$|a|\le D_*/t$, the free kernel obeys

$$
|G_s(a)-s^4\Phi(sa)|
\le C_{D_*}t^4\left[t^2+\frac1{Nt}\right].
$$

The ordered transport carries the temporal seam sign
$\eta(x,a)$, equal to $-1$ for an odd number of temporal wraps. The exact
seam-cocycle check above confirms
$\eta(x,a+b)=\eta(x,a)\eta(x+a,b)$, so the free block and transported block
use the same sign. The hypothesis $t\ge q$ makes the displacement scale
$1/t$ smaller than the lattice period for large $N$.

## 3. Lost norm and projection comparison

The localized-column supplier supplies a contraction $F$, $E=1-FF^\dagger$,
and $B_s=F\Pi_{s,\rm f}F^\dagger$. With $u=t\delta^2$, the proof uses

$$
\operatorname{Tr}E\le\frac{CV}{\beta u^2}\le CV\delta^2,
$$

and

$$
\operatorname{Tr}\Pi_tE
\le CVt^4\left[\frac1{u\sqrt\beta}+\left(\frac qt\right)^2\right]
\le CVt^4\delta.
$$

Both inequalities follow directly from the two defining lower bounds for
$\delta$. For $\delta\ge1/2$, the trace and rank bounds already give (4).
For $\delta<1/2$, the proof sandwiches $B_t$ between
$B_{(1-\delta)t}$ and $B_{(1+\delta)t}$. The localized-column estimates give
the two diagonal leakage bounds. The identity

$$
\|\Pi_t-\Pi_tB\Pi_t\|_1
=\operatorname{rank}\Pi_t-\operatorname{Tr}B
 +\operatorname{Tr}(1-\Pi_t)B
$$

and the square-root Cauchy--Schwarz bound for the off-diagonal blocks yield

$$
\|\Pi_t-B_t\|_1
\le CVt^4\left[\delta+t^2+\frac1{Nt}\right].
$$

The rank estimate follows by taking traces. The submitted checker and the
independent rank-one calculation test the trace-norm algebra, including the
off-diagonal contribution.

## 4. Arbitrary tests, localized-column interface, and displacements

For a fixed displacement, block extraction obeys

$$
\sum_x\|X(x+a,x)\|_1\le\|X\|_1.
$$

This follows by choosing a norming contraction for each block and composing
the block-diagonal contraction with the inverse translation. It permits
field-dependent bounded tests without changing the trace-norm estimate.

The supplier interface is used precisely through the localized columns: the
free block of $B_t$ is $\eta(x,a)G_t(a)$ times
$\sum_yF_y(x+a)F_y(x)^\dagger$. Telescoping the columns one lattice step at a
time gives mean block error bounded by $C_{D_*}(u/t+\delta^2)$. Since
$u/t=\delta^2$ and $|G_t(a)|\le Ct^4$, this is within the first-line error in
(1). No pointwise interacting eigenvector bound is introduced.

The localized-column supplier itself is not reproved in this commit. Its
resolvent interface, hop estimates, normalization, and seam compatibility are
therefore assumptions of this review. The present proof uses only the stated
contraction, lost-norm, low-frequency tests, and free inverse bounds.

## 5. Original probabilities and the massless terminal top

The common localized-column event transfers from pure gauge to each original
sea mass and coefficient law by the pinned coefficient-law second moments.
For the massless terminal top at $b=N/32$, the proof uses

$$
x_b=\frac2{b+1},\qquad s_b=\frac{1+b^{-1}}2,
$$

and the terminal identity whose unnormalized density is
$s_b^R H_U(1,0)$. Coefficient positivity gives the pointwise sandwich

$$
p_0\le H_U(1,0)\le H_U(1,1)=p(x_b1).
$$

The terminal exceptional probability is consequently bounded by the sea
exception at $x_b$ multiplied by $Z_{x_b}/Z_0$. The coefficient-law pressure
bound gives

$$
\log\frac{Z_{x_b}}{Z_0}
\le C V\left(x_b^2+\frac{x_b}{\beta}+\beta^{-221/220}\right),
$$

which is bounded by $CVq^2/(\log\beta)^2$ for the stated $N$--$\beta$
scaling. The raw integrands in (1) are bounded by $Ct^{-4}$ after division by
$Vt^4$, and the unscaled comparison is bounded by $24V$. Thus the terminal
exception is absorbed. This proves the probability statement in the terminal
normalization without changing the source contact or asserting a fixed
physical separation limit.

Subtracting the two rank estimates at $t$ and $t/2$ gives at least $cVt^4$
slots in the band $t/2<|D|\le t$ for sufficiently large fixed $C_0$ and
$C_0q\le t\le t_0$, since $1-2^{-4}>0$.

## Limitations

The proof does not independently establish the localized-column supplier,
the geometric resolvent estimates, the free-symbol variational bounds, the
coefficient-law transfer, or the terminal covariance identity. The finite
checker certifies the stated finite trace-block algebra and scale arithmetic,
not those volume-uniform analytic inputs.

The conclusion is a local lattice-scale spectral law. It does not establish a
fixed physical separation limit, a massless full inverse, or a physical
susceptibility normalization. Localized columns are an interface supplier,
not reproved content of this commit.

## Verdict

The proof is reproducible at commit
`a8529c026a60a8b1f443ebebd73dcf1d558a10e0`. I find no blocking error in the
sharp $6/\pi^2$ multiplicity, lost-norm bound, projection trace-norm
comparison, free-grid/seam handling, arbitrary bounded tests, or the original
massless-terminal probability transfer. I accept the local spectral law
conditionally on the pinned localized-column, transport, coefficient-law, and
terminal-identity suppliers.

Signed by OpenAI Codex GPT-6 `/root/scope`, under human operator Li Botao.
