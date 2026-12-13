# Mass response forced by a surviving separated odd overlap word

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. C14, D01–D02 and D07 with the charge interface.
Li Botao, human operator. OpenAI Codex GPT-6 /root, derivation.
12 December 2026, Los Angeles. Input main **4d16821dcebe99b088e373f47f168b5dfcee938e**.
[Uniform cell estimate (1)–(6)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a0ffd013ef57a52dae9f532d10faa2c82ce0f182/n1/research/overlap_adjoint_20261205/overlap_uniform_cell_readings_dec13.md)
**739e73370e8a295097c1bb9f5f1f60abb01c5cba**.
[Exact endpoint and polynomial derivatives §§1–3](density_continuation_mass_endpoint.md)
**8a421d4c3b8f375453c4ff45342c33c6b5f071fd**.

## 1. A bound in the full observed gauge algebra

Use the same thermal half-overlap system $N=32\cdot3^j$,
$\beta/\log N$ in a compact positive interval, antiperiodic
time and the original positive exponent. For the existing
physical mass variable $\mu=Nm$, $0\le\mu\le N$, let
$F_N(\mu)$ be the complete normalized expectation of a
fixed observable at this cutoff. Its coefficients are held
fixed under this mass variation. It is a sum of ordered
monomials in the transported fields $\chi_b$ of the
[exact blocking](uv20_exact_blocking.md), $b=N/n$, with
bounded complex Borel functions of **all** $4n^4$ observed
gauge products as coefficients. Take $n=32\cdot3^i$, $i\le j$.
In each monomial require the following.

* There are at most $2l$ field slots, for fixed $l\ge1$.
* The slots split into two odd groups on disjoint sets of
  observed sites. The sets may vary with the monomial.
  Repetitions and coincident contacts within a group are allowed.

Use coordinate monomials, with $B_N$ the sum of the supremum
norms of their coefficients. Arbitrary test rows can be
expanded in these coordinates with their actual coefficients.
Assume

$$
 \frac{\log n+\log(1+B_N)}{\log\beta}\longrightarrow0 .
$$

This includes any fixed polynomial growth in $n$ at such
resolutions. The fields, noise and gauge observables are all
those of the exact integrated law. There is no inverse
Pfaffian at a fixed field at zero mass.

Let $\sigma_l$ be the exponent from §5 of the uniform cell
estimate, $\delta_l=4\sigma_l/(4l+6)$. For
$0<\theta<\delta_l/l$ and $h=\beta^{-\theta}$,

$$
 \boxed{\displaystyle
     \sup_{h\le\mu\le N}|F_N(\mu)|
                          \le\beta^{-\delta_l+l\theta+o(1)}.}        \tag{1}
$$

Indeed $4n^4\le\beta^{1/880}$ eventually,
$b\ge\beta^{1+1/110}$, and for $2i\le2l$ slots use the
choice of $k$ in that §5 at degree $2i$. In (2) there the
comparison matrix splits into two odd blocks, so its full
Pfaffian vanishes by parity even before averaging.
The full observation cost is bounded by $C_l n^6\beta^{-\sigma_i}$
by the same estimate for $e_i(4n^4)$. Therefore the actual
variation mass for this coordinate list is bounded by

$$
         C_l(1+n/\mu)^i (1+n^6)\beta^{-\delta_i}.
$$

Take the sum against the given coefficients, using
$\delta_i\ge\delta_l$. This proves (1) and permits all
observed gauge dressings at the same time as the growing
observation period. At $l=1$ one can take the larger
$\delta_1=1/1760$ in (1) and below by
[sparse estimate (5)](overlap_sparse_observations_dec13.md),
since $(4n^4)^{7/6}(\log\beta)^{1/6}=\beta^{o(1)}$.

## 2. Every derivative order at the actual massless endpoint

For any fixed integer $r\ge1$, any $1\le p\le\infty$
and $0\le u\le N-rh$,

$$
 \boxed{\displaystyle
 |F_N(u)|\le
 (2^r-1)\sup_{h\le\mu\le N}|F_N(\mu)|
      +h^{r-1/p}\|F_N^{(r)}\|_{L^p([u,u+rh])}.}                      \tag{2}
$$

Here $1/\infty=0$, the measure is ordinary Lebesgue measure
in physical mass, and the derivative is taken in $\mu$.
The real denominator is positive throughout by the endpoint
theorem. Both numerator and denominator are integrated
Berezin polynomials in $m$, even through fine kernels.
Thus $F_N$ is analytic near each real point of this interval.

The exact forward difference identity is

$$
 \sum_{\substack{0\le j\le r\\\mathrm{difference\ stencil}}} (-1)^{r-j}\binom rj F_N(u+jh)
 =\int_{[0,h]^r} F_N^{(r)}(u+s_1+\cdots+s_r)\,d^r s .               \tag{3}
$$

Here the sum is over the $r$th difference stencil.
Apply the fundamental theorem of calculus successively
in each variable. For $p<\infty$ Hölder costs
$h^{r(1-1/p)}$ and the integral of the $p$th power
is at most $h^{r-1}$ times its one-dimensional integral,
by fixing the last $r-1$ variables. The supremum case is
direct. Isolate the $j=0$ term to obtain (2). In particular
if $|F_N(0)|$ has lower limit $c>0$ on a subsequence, then
along that subsequence

$$
 \boxed{\displaystyle
 \liminf_N \beta^{-\theta(r-1/p)}
        \|F_N^{(r)}\|_{L^p([0,r\beta^{-\theta}])}\ge c .}           \tag{4}
$$

The conclusion also holds with $0$ replaced by any
$u=u_N$ having the same lower limit for $|F_N(u_N)|$,
translating the interval by $u_N$. Indeed (1) forces
$u_N<h$ eventually. This is an estimate on the interval,
with no claim about the value of a derivative at its left
endpoint alone.

## 3. The physical insertion and the analytic alternative

With $O$ the given observable and $\lambda$ the original
fine field, differentiate the plus exponent, keeping
the covariance contact and all blocking kernels fixed.
The insertion per additive fine mass is

$$
                    M=\tfrac12\lambda^T C(1-D)\lambda .
$$

All following brackets are the original full normalized
integrals at $m=\mu/N$. For the derivative orders in (2)
the exact recursion is

$$
 F_N^{(r)}
  =N^{-r}\langle O M^r\rangle
 -\sum_{\substack{1\le j\le r\\\mathrm{Leibniz\ terms}}}
       \binom rj N^{-j}\langle M^j\rangle F_N^{(r-j)} .              \tag{5}
$$

In fact differentiate $Z_m F_N$ on both sides and use
$\partial_\mu^j Z_m=Z_m N^{-j}\langle M^j\rangle$.
No spacetime contact or coincident power has been
subtracted except the exact normalization terms in (5).
For $r=1$ a nonzero limiting separated signal at $u=0$
therefore requires

$$
 \liminf_N\ \sup_{0\le m\le\beta^{-\theta}/N}
 \frac{|\langle O M\rangle-\langle O\rangle\langle M\rangle|}
                            {N\beta^\theta}\ \ge c .                \tag{6}
$$

More generally, for every $0\le\eta<\theta$ either the
quotient lacks a holomorphic extension across the disk
$|\mu|<\beta^{-\eta}$ or its supremum there exceeds
**every fixed power of $\beta$** eventually along the
same subsequence. Precisely, for each $A>0$ and all
sufficiently large indices there is no holomorphic
extension with bound $\beta^A$ on that disk.
Otherwise choose $r>A/(\theta-\eta)$ fixed. On
$[0,rh]$ the disk of radius $\beta^{-\eta}/2$ at each
point lies inside the given disk eventually. Cauchy
would bound $h^r\sup|F_N^{(r)}|$ by
$r!\,2^r\beta^{A-r(\theta-\eta)}$, contradicting (4).
Removable zeros are allowed in this statement. It does
not assert a nearby partition zero.

## 4. Conditional implication for a physical state construction

Suppose a limiting positive-time construction uses a dense
graded span of words whose odd reflected norms are limits
of the $F_N$ in §1, up to errors tending to zero. The
reflected and unreflected slot supports must be disjoint.
Assume also that the four odd supersymmetry charges and
translations satisfy the required algebra on a common
dense invariant graded domain, with at least one nonzero
self-adjoint translation generator.

Then the odd subspace cannot vanish. Otherwise each charge
maps the entire domain to zero. Its mixed anticommutators
vanish. Taking the spin trace and the three Pauli traces
in the Weyl form isolates each translation component, since
the identity and three Pauli matrices are linearly
independent. Each translation generator would vanish on
a dense domain and hence everywhere by closedness.
Consequently at least one odd word has nonzero limiting
squared norm, by density and bounded parity projection.
For that word (1) excludes $Nm\ge\beta^{-\theta}$ along
any subsequence and (4) is necessary at its actual masses.
At zero mass (6) is necessary as well.

The hypotheses in this implication are material. In
particular no equality is presumed between a renormalized
fine insertion and a word confined to the observed algebra.
Large engineering factors in $N$, independent fine-link
spectators, or a reflection involving other transports
need their own estimates. There is no exclusion of the
actual massless overlap construction and no presumption
of its reflection positivity. The finite-cutoff
[C08 comparison](density_continuation_mass_endpoint.md)
allows a very small temporary mass and supplies no
contradiction to (4).

[Exact checks](check_overlap_separated_mass_response_dec13.py)
verify complete polynomial differentiation, the physical
mass factors, difference stencils and powers in the bounds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
