# Signed temporal moments and time integrability of all Wilson current products

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **596e349550ee9921d83db491597bdb181b0ce8cb**.
[Tail estimate](wilson_thermal_tails_dec12.md)
**d59f7ea738c37cbe26752c930706c735d6f50430**.
[Static comparison](wilson_static_frames_dec12.md)
**79465371a5d961a3e1645a9cab0297e2ad1f219a**.

## 1. Signed temporal plaquettes on one transition

Keep the original Wilson–Majorana law and notation of the tail
estimate with $N=32\cdot3^j$, $\beta/\log N$ in a fixed compact
positive interval, $\beta=4/g^2\ge4$, and real $m$ in a compact
interval $J\subset(-1,\infty)$. Spatial spin is periodic and
temporal spin antiperiodic. Write $\langle\cdot\rangle_m$ for
the full oriented gauge and Berezin integral divided by $Z_1$.
Use $k$ distinct temporal plaquettes $f_i$ of a **common**
transition at arbitrary spatial locations and with arbitrary
spatial directions, keeping $k$ fixed. Let $P_k$ be the principal
matrix of the one-color periodic linear curl projection at these
faces. Use the diagonal matrix $Z=\operatorname{diag}(z_i)$ of
their complex source parameters, distinct from the scalar partition
$Z_1$. For some $c_k>0$,

$$
 \boxed{\displaystyle
 \sup_{\max_i|z_i|\le c_k}
 \left|\left\langle
    \exp\left(\sum_{i\ \mathrm{faces}}z_i\beta E_{f_i}\right)
       \right\rangle_m
       -\det(1-P_k Z)^{-3/2}\right|\longrightarrow0 .}                \tag{1}
$$

The branch equals one at the origin. Convergence as $j\to\infty$
is uniform in the faces and masses. Thus every joint polynomial
moment, including arbitrary fixed powers on the same face, has
the corresponding Gaussian limit in the sense of (1).
The deficit $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ is a
spacetime insertion and the absolute value is **outside** the
oriented expectation.

For example for any nonnegative integer $d$, with
$(3/2)_d=\prod_{r=0}^{d-1}(3/2+r)$, the difference

$$
 \left\langle(\beta E_f)^d\right\rangle_m
   -(3/2)_d\left(\frac{V-1}{2V}\right)^d
$$

tends to zero. Here $V=N^4$ and the curl has rank three per
nonzero momentum, shared equally on average among six planes.
This gives $3/4$ and $15/16$ for the first two limiting moments.

## 2. Complex control of the marked kernel

The [single-gap spectral identity (2)–(3)](../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md)
uses the positive joint kinetic measurement $Q$ of the doubled
spins $l_i$ on the corresponding bonds. Replacing the central
weights exactly gives

$$
 \left\langle e^{\sum_{i\ \mathrm{faces}}z_i\beta E_{f_i}}\right\rangle_m
 =\mathbb E_Q\prod_{i\ \mathrm{bonds}}
       \frac{\lambda_{l_i}(\beta(1-z_i))}{\lambda_{l_i}(\beta)}.       \tag{2}
$$

The character series of each modified kernel converges in
convolution trace norm at fixed cutoff by the factorial Bessel
series on compact sets. This justifies (2) by finite truncations
even with complex arguments. To obtain a uniform estimate put
$\nu=l+1$, $R=\nu/\sqrt\beta$, $B=\sqrt{\beta^2+\nu^2}$ and
$\phi_\nu=B-\beta$. Here $B$ is a scalar. For $|z|$ sufficiently
small we claim

$$
 \left|\frac{\lambda_l(\beta(1-z))}{\lambda_l(\beta)}\right|
 \le C e^{C |z|\phi_\nu}.                                           \tag{3}
$$

In the Fourier coefficient
$e^{-\beta} I_\nu(\beta)=\int_{-\pi}^\pi
 e^{\beta(\cos\theta-1)-i\nu\theta}\,d\theta/(2\pi)$
move the contour to $\theta=u-i a$,
$a=\operatorname{arsinh}(\nu/\beta)$. The vertical sides cancel
by integer periodicity. After removing the common exponential
$e^{\phi_\nu-\nu a}$ the denominator integral becomes

$$
 \int_{-\pi}^\pi e^{-B(1-\cos u)}
         \cos\big(\nu(\sin u-u)\big)\,\frac{du}{2\pi}.
$$

It is bounded below by $c B^{-1/2}$. The unsigned integral has
this lower bound by restriction to $|u|\le B^{-1/2}$.
The loss is at most $C\nu^2 B^{-7/2}\le C B^{-3/2}$ since
$1-\cos u\ge2u^2/\pi^2$ and $|\sin u-u|\le|u|^3/6$.
For bounded $B$ use compactness and strict positivity of the
original series at $\beta\ge4$ with only finitely many $\nu$.

In the numerator the additional exponential has exponent
$-z\beta(\cos(u-i a)-1)$, with

$$
 \beta|\cos(u-i a)-1|
 \le\phi_\nu+B u^2/2+\nu|u|
 \le 2\phi_\nu+B u^2 ,
$$

using $\nu^2/B\le2\phi_\nu$. For small $|z|$ the Gaussian
integral gives $C B^{-1/2}e^{2|z|\phi_\nu}$. The remaining
factor $1/(1-z)$ is bounded. This proves (3).

For $R$ in a fixed compact set one can instead stay on the real
contour and set $u=x/\sqrt\beta$. Dominated convergence with
a common integrable bound $C e^{-c x^2}$ gives

$$
 \frac{\lambda_l(\beta(1-z))}{\lambda_l(\beta)}
 -(1-z)^{-3/2}\exp\left(-\frac{R^2z}{2(1-z)}\right)
 \longrightarrow0 .                                                \tag{4}
$$

Indeed the scaled integrals tend to the Fourier transforms of
$e^{-(1-z)x^2/2}$ and $e^{-x^2/2}$ at $R$, uniformly there,
and the latter transform is bounded below on that compact set.

## 3. Transforming the kinetic covariance

By (2) and §5 of the tail estimate, for $c_k$ sufficiently small
the product in (2) has a uniformly bounded second absolute moment
under $Q$. Use (3) and scalar Hölder. Along any sequence take a
subsequence with $P_k$ and the parameters convergent. The actual
$R_i$ converge jointly in distribution along it to the radii
of centered three-vectors with independent color columns having
covariance equal to the limit of $1-P_k$, by
[the original thermal law (1)](electric_thermal_law_dec12.md).
Use (4) on a bounded set of radii, then the second moment bound
and tightness on its complement. This replacement is made
**after truncation**. A positive exponential of $R_i^2$ need
not be integrable in the original kinetic law at fixed cutoff.

For the Gaussian integral at any of the principal matrices
the result with $Z$ as in §1 is

$$
 \det(1-Z)^{-3/2}
 \det\big(1+(1-P_k)Z(1-Z)^{-1}\big)^{-3/2}
                 =\det(1-P_k Z)^{-3/2}.
$$

This follows by Gaussian integration in the three independent
columns, first at small positive real parameters and then by
analyticity, allowing a singular covariance by its square root.
This proves (1) by the subsequence criterion. Cauchy's formula
gives the moments. In particular these are the moments of half
the squared lengths with covariance **$P_k$** per color.

## 4. The original current at arbitrary time separations

Keep the four-leaf clover with factor $1/8$ and the complete
spinor current $S_\mu/g$ of [the Wilson Ward identity (4)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md).
Use any $k\ge1$ fixed components $O_i$ of this current or of the
corresponding clover–gluino probe divided by $g$. Their spatial
locations can be arbitrary. Put
$A(t_1,\ldots,t_k)=\langle O_1(t_1)\cdots O_k(t_k)\rangle_m$,
keeping the original order, with each center time taken modulo $N$.
For distinct center times let $d_i$ be the successive positive
cyclic gaps in lattice steps, including the last gap through
the seam. For one center the only gap equals $N$. Then

$$
 \boxed{\displaystyle
 |A(t_1,\ldots,t_k)|\le C^k
 \prod_{i\ \mathrm{gaps}}
       \min\{\sqrt\beta,\sqrt{N/d_i}\},
                      \qquad \min_i d_i\ge3 .}                       \tag{5}
$$

Including every time tuple, **also coincidences**, we have
for each $1\le p<2$

$$
 \boxed{\displaystyle
 \frac1{N^k}
   \sum_{\substack{0\le t_1,\ldots,t_k<N\\\mathrm{center\ times}}}
            \sup_{\mathrm{spatial\ locations}}|A(t_1,\ldots,t_k)|^p
       \le C_{J,k,p} .}                                              \tag{6}
$$

Constants here also depend on the fixed bounds for $\beta/\log N$.
The supremum is taken separately at each time tuple. The part of
(6) with any cyclic distance at most $\epsilon N$ between two
different labels has limit superior at most
$C_{J,k,p}\epsilon^{1-p/2}$ for $0<\epsilon<1/k$.

## 5. Operators at the two sides and the middle of a time step

Take the kinetic-centered transfer $T=K^{1/2}v F K^{1/2}$
with $F=F_m^{\rm can}$ the canonical density and $v$ the
spatial Wilson factor. Put $\rho=T^N/Z_1$ on the physical
space. We show that each canonically scaled current is a
bounded-length sum of placements $X$ with

$$
 \begin{aligned}
 \big(\operatorname{Tr}\rho|X|^q\big)^{1/q}&\le C\sqrt q,
                         &&2\le q\le\beta,\\
                    \|X\rho^{1/N}\|_N&\le C\sqrt\beta . &&
 \end{aligned}                                                       \tag{7}
$$

Here $|X|=(X^\dagger X)^{1/2}$ and $\|\cdot\|_q$ is the
Schatten norm. The placements are at offsets $0,1/2,1$ in a
single transfer step.

In detail, use the [original temporal clover identity (1)](../wilson_temporal_clover_sources/README.md)
and [the two coherent rows](../wilson_physical_flux_current/current_review.md).
Write $D_i^r$ for the sum of the left and right skew derivatives
on the outgoing and incoming spatial bonds at a site in direction
$i$, with generator $-i\sigma_r/2$. For a coherent annihilation
component $c^r$ the scaled electric insertion is

$$
 \frac1{g\beta}\sum_{r\ \mathrm{colors}}
       \left(2 c^rD_i^r T-c^r[D_i^r,T]\right).
$$

For the creation component it is

$$
 \frac1{g\beta}\sum_{r\ \mathrm{colors}}
       \left(2 T D_i^r c^{r\dagger}+[D_i^r,T]c^{r\dagger}\right).
$$

These identities include both adjacent time transitions.
The full components are fixed linear combinations with the
original spin matrices. Each **contracted** term preserves the
physical space. Terms with the generator outside $T$ are at
the two ends of the step. Since $g\beta=2\sqrt\beta$,
their operators $X$ preserve the joint bond labels and have
norm at most $C(R_1+R_2)$ on them, where
$R_i=(l_i+1)/\sqrt\beta$ for the two bonds.

The commutators are $K^{1/2}(D_i^r(vF))K^{1/2}$. For the
annihilation term their relative slice matrices use
$F^{-1/2}c^r[(D_i^r\log v) F+D_i^r F]F^{-1/2}$, with the
adjoint ordering for creation. The factors
$F^{-1/2}c^r F^{1/2}$ and $F^{-1/2}(D_i^r F)F^{-1/2}$ are
uniformly bounded. This follows by the [complete relative
one- and two-row bounds (7)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
on the full mass interval, since a derivative differentiates
only two spatial hopping bonds. The scalar derivative costs
$C\beta$ times the sum of the incident spatial imaginary
plaquette lengths. Each of these lengths is at most
$\sqrt{2 E_f}$. The magnetic part uses the same bounded
relative row times the four spatial leaves divided by $g$.
Consequently these placements are
$T^{1/2}X T^{1/2}$ with $X=U^\dagger H U$ where
$(vF)^{1/2}K^{1/2}=U T^{1/2}$ is the physical polar
decomposition. Here the slice multiplication $H$ satisfies

$$
                    \|H\|_{\rm pointwise}\le
                    C\left(1+\sum_{f\ \mathrm{incident}}
                                 \sqrt{2\beta E_f}\right).
$$

$U$ is unitary between the two centerings since the factors and
their adjoints are injective with dense ranges at fixed cutoff.
In particular the spatial thermal expectation controls
$\operatorname{Tr}\rho|X|^q$. The algebra up to here works for all
$m\in J$ because $B_m\ge(1+m)1$ in the canonical density.

By (2) of the tail estimate the spatial $q$-norm is at most
$C\sqrt q$ for $q\ge2$. For an electric radius split at
$l=\beta$. On the lower range use the bounded exponential moment
of $l^2/\beta$ there. On the upper one use the bounded exponential
moment of a fixed positive multiple of $l$. Maximizing $x^q e^{-c x}$
or $x^q e^{-c x^2}$ gives
$\|R_i\|_{L^q(Q)}\le C(\sqrt q+q/\sqrt\beta)$.
This proves the first part of (7).

For the second, $\|H\|_\infty\le C\sqrt\beta$ suffices.
For the angular terms keep labels at most $A\beta$ first,
at cost $C_A\sqrt\beta$. On a shell where the maximum label
is $l>A\beta$, the shell projection $P_l$ satisfies

$$
 \frac{\|P_l T\|_N}{\|T\|_N}
 \le\frac{\|P_l T^{1/2}\|_{2N}}{\|T\|_N^{1/2}}
 \le C e^{-c l\log(1+l/\beta)} .
$$

The first step is Hölder. The second is the two-bond union
bound in [the static comparison (3)](wilson_static_frames_dec12.md)
at the actual threshold $l$, from screening (29). Sum with
weight $C(l+1)/\sqrt\beta$ and use $\rho^{1/N}=T/\|T\|_N$.
This proves (7).

## 6. Exact gaps and collisions

For $q\ge2$ the Schatten three-lines inequality gives

$$
            \|X\rho^{1/q}\|_q\le
            (\operatorname{Tr}\rho |X|^q)^{1/q} .                     \tag{8}
$$

Indeed apply it to $|X|^{q z/2}\rho^{z/2}$ at $z=2/q$.
On the imaginary line the operator norm is at most one, and
on the line with real part one the Hilbert–Schmidt norm is
$(\operatorname{Tr}\rho|X|^q)^{1/2}$. Use polar decomposition
and truncate the spectrum of $|X|$ first. Applying the same
estimate to the discarded parts gives convergence in the stated
class. No commutativity of $\rho$ with $X$ is required.

If $\min d_i\ge3$, the original time strips are disjoint.
In cyclic order each term is the trace of a product of factors
$X_i\rho^{s_i/N}$ up to the actual order and seam signs.
Here $s_i$ is $d_i$ plus the next offset minus the present
one, so $s_i\ge d_i-1$ and their sum is $N$. This follows by
multiplying the original time transfers with their three
placements, keeping the kinetic convolution between adjacent
slices. For $2N/d_i\le\beta$ spend the power $d_i/(2N)$
to the right of $X_i$ and apply (8) with $q=2N/d_i$. For
$2N/d_i>\beta$ spend $1/N$ and apply the second bound in (7).
Each paid norm is at most
$C\min(\sqrt\beta,\sqrt{N/d_i})$ after increasing $C$ by
$\sqrt2$. For every unused power $\rho^a$ take exponent $1/a$
at cost one, omitting zero powers. Hölder on the whole trace
gives (5).

For $p<2$ the normalized sum of $(N/d)^{p/2}$ over $1\le d\le N$
is at most $(1-p/2)^{-1}$ by the integral test. On $d\le\epsilon N$
the same argument gives $\epsilon^{1-p/2}/(1-p/2)$.
In summing (5) fix a cyclic ordering, a starting time and the
index of a largest gap. This one costs at most $k^{p/2}$ and
is determined by the other $k-1$ gaps. Drop constraints in
their positive upper sum. The number of starting times is $N$
and the number of choices of ordering and longest gap depends
only on $k$. If there is a close pair then a non-largest gap
is at most $\epsilon N$ for $\epsilon<1/k$. This proves the
uniform sum and its small-distance estimate on the separated
part.

The remaining time tuples have fraction at most $C_k/N$.
Use (9) of the static comparison on the entire original ordered
word. Expand into individual clover leaves of temporal extent
at most one. Each current contains one gluino row and at most
two temporal fundamental matrices in that leaf. Therefore
$\sum_{t\ \mathrm{transitions}}s_t\le k$ and the explicit
$g^{-k}$ costs $2^{-k}\beta^{k/2}$. The contribution is bounded
by $C_{J,k,p}\beta^{5kp/2}/N$, tending to zero. This keeps the
actual joint contact even on a shared kinetic bond. Applying
a product of separately mapped one-row matrices at coincident
times would not justify this step.

This proves (6) on the simultaneous logarithmic family.
The estimates concern the complete bare currents divided by $g$
and counting averages of the center times. They do not pay
the inverse-spacing power for a dimension-$7/2$ physical current,
prove a renormalized contact subtraction, or supply Ward
cancellation on an interacting trajectory.

[Finite checks](check_wilson_temporal_products_dec12.py) test the
kernel, determinants, contacts, placement and summation identities.
