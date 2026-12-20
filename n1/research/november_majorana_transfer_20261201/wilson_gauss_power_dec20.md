# A power bound for the static Wilson adjoint at either mass sign

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8f76a235da8bde4c8f3b8ff063ad57cd7026c0c**.

## 1. Result in original units

Use [the walk comparison (1)–(2)](wilson_gauss_walk_dec20.md)
at **33d4d62f0446fbdee556fe6c9bfdb8dfbbc7bb2b**,
[kinetic comparison (1)–(7)](wilson_gauss_window_dec20.md)
at **a1a57c17f398947e0f678f2ee6e55f1e2437c997**,
[the growing cube (1)–(3)](wilson_gauss_patch_dec20.md)
at **b23ea06fd5225e1232ec570fa5ade9f2a520b499** and
[the spectral test (1)–(3)](wilson_gauss_spectrum_dec20.md)
at **ff4565a0223f92586dce0788ab5ae67ddd77edae**.

Keep $N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a compact
positive interval, $h=1/\beta$, real $m\in J\Subset(-1,\infty)$,
periodic gauge and spatial spin, antiperiodic time spin,
negative Majorana exponent and original charge divisor.
For any nonzero static sector $S$ with a fixed cap on total
doubled spin at each site, let $S+x$ append one adjoint at
any $x$. With $\tau_S^N=Z_S$ the **original** transfer trace
on singlets, including multiplicities and all temporal Haar
integrals, we prove, uniformly for large $N$,
$$
 \boxed{\displaystyle
  -2\beta^{-1/4416000}
       \le \frac1N\log\frac{Z_{S+x}}{Z_S}
       \le 2\beta^{-1/24000}.}                                      \tag{1}
$$
The number of occupied sites is unrestricted. Both norms are
positive by the [Clifford isometry (1)](../joint65_20261211/wilson_clifford_static_dec12.md).
The exponents are chosen to absorb the explicit powers below.

## 2. Testing the hypothetical gap

Take $L\to\infty$ integral with $h\le L^{-24000}$,
$M=2\lceil L^{90}/2\rceil$, and $I$ all internal bonds
in the cube of $M$ sites per side about $x$ (choose either
central site on each axis). If the input $R$ satisfies
$$
       \sum_{e\in I\ {\rm bonds}}
        \left\langle h^2(1+l_e)^2\right\rangle_{R,k}
                                            \le C h L^{1200},      \tag{2}
$$
then **both** alternatives of spectral test (1), each with
its indicated input, are impossible for large $L$.
Here $k$ is the original kinetic cut and $l_e$ is doubled
electric spin. We first prove this assertion with (2)
as a hypothesis.

Use the auxiliary convolution $K_1$ of kinetic comparison
only in §§2–3. Fix the deterministic cube of $L^6$ sites
per side supplied by growing cube (3) for the modified
spatial input. Take $n=L^5$ and the symmetric Hessian $H$
and $P_n(z)=(1-z^2/B_0^2)^n$ of the spectral test.
Choose three positive bonds of direction one in this
cube, with mutual and boundary distances exceeding
$30n+60$. This is possible for all large $L$. Select
their three components each from $P_n(H)b$, where
$b_i=h D_i\log v$ in the three generator directions on
the spatial bonds. Transport each selected vector to
$x$ along a fixed simple coordinate path inside the
large cube. Form the real three-by-three matrix $F_n$
of these row vectors at $x$. This matrix acts on the
extra triplet for the first alternative. For the second,
each row transposed gives a separate triplet output.

The squared column norm, summing over the three selections
and using the modified spatial input probabilities, is at
most $C L^{-3988}$ **after division of the matrix by**
$\sqrt h$ by spectral test (3). Indeed $P_n(H)$ is
symmetric in the bond-direction metric. The path lengths
are at most $3M$, and their derivatives on any one bond
are bounded independently of those lengths by simplicity.
The same columns have the following lower bound.

## 3. Nine angular variations

Take the nine invariant derivatives on the three selected
bonds, one per orthonormal generator direction at each
start. Write $\mathcal J$ for the real Jacobian of the nine
entries of $F_n$ in these directions. On $E_*\le L^{-64}$,
where $E_*$ is the internal cube deficit of growing cube §3,
we claim
$$
             \sigma_{\min}(\mathcal J)\ge c L^{-7}.                 \tag{3}
$$
Compute the derivatives at fixed links before using the tree
of that proof. A fixed gauge rotation used to evaluate the
result just rotates the three output vectors at $x$ and the
three derivative frames at the bond starts orthogonally.

At identity links the Hessian is
$\operatorname{curl}^*\operatorname{curl}$ in each color
by [static limit §2](wilson_static_limit_dec19.md), using
the quadratic deficit $|\operatorname{curl}A|^2/8$.
The principal nine-coordinate block of $P_n(H)H$ is
diagonal by finite propagation and the separations above.
Each entry is the infinite-lattice diagonal because the
whole propagation lies inside this cube. With
$d_i(k)=e^{\mathrm i k_i}-1$ in the three spatial axes and
$|d(k)|^2$ the Euclidean squared norm, its value is
$$
 \int_{[-\pi,\pi]^3} (|d(k)|^2-|d_1(k)|^2)
           (1-|d(k)|^4/B_0^2)^n\,\frac{d^3k}{(2\pi)^3}
                              \ge c n^{-5/4}.
$$
Use the box with each $k_i$ between
$n^{-1/4}/4$ and $n^{-1/4}/2$.
The two transverse squares sum to at least $c n^{-1/2}$,
the volume is $c' n^{-3/4}$ and the last factor is bounded
below by a positive constant by Bernoulli's inequality.
The rest of the integrand is nonnegative.

On the event in (3) all internal links in the tree frame
have chord at most $C L^{-20}$. Replace the exterior links
in this frame by identity for the local computation of
$H P_n(H)$ and its selected derivatives. All required
entries agree by the propagation range. The extended Hessian
differs from the flat operator in norm by $C L^{-20}$ by
bounded incidence and degree. Both $1-H^2/B_0^2$ and its
flat value have norm at most one. Telescoping gives an error
at most $C(n+1)L^{-20}$ on $H P_n(H)$.

In the Jacobian the derivative on $b$ gives $-P_n(H)H/4$
up to a same-bond skew term linear in $b$, before the final
orthogonal transports. This follows from $-4D_j b_i$
and its symmetric part. On the internal bonds used here,
$\|b\|_2\le C\sqrt{E_*}\le C L^{-32}$ by the derivative of
the plaquette half trace and bounded incidence. Each derivative
of $P_n(H)$ has operator norm at most $C n$ by differentiating
the product of contractions, since $D_i H$ has bounded
row and column sums. Thus all other differentiated terms,
including the transports and the skew term, cost at most
$C(n+1)L^{-32}$. Only the internal components of $b$ can
enter by finite propagation. Since $n=L^5$ and
$n^{-5/4}=L^{-25/4}$ these estimates give (3).

Here are the uniform small-value bounds. Let $w$ be the
full modified spatial probability density on the links.
By kinetic comparison (7) every selected direction satisfies
$$
                      \int |D_i w|\le C h^{-1/2} L^{600}.            \tag{4}
$$
The entries of $F_n$ have sup norm at most $CL^{300}$ on
all configurations by the support and the polynomial
operator norm. Their degree is at most $L^{100}$ for large
$L$. Thus the Jacobian and its first derivatives are bounded
by $C L^{500}$ by the rotation-frequency bound in kinetic
comparison §2.

For one row take a measurable unit normal to the other two
rows. Use the vector in the nine entry coordinates which is
this normal on the selected row and zero elsewhere. Lift it
by $\mathcal J^{-1}$ to the nine derivative directions.
Multiply by a smooth cutoff in
$L^{-16}\|\mathcal J^{-1}\|_{\rm HS}^2$ equal to one on
$[0,1]$ and zero on $[2,\infty)$, extending by zero at
singular matrices. Here the Hilbert–Schmidt norm is the
Euclidean norm of all entries. By (3) the cutoff is one
on the specified event for large $L$. The lifted vector
has norm at most $C L^8$ and Haar divergence at most
$C L^{520}$. Indeed $D\mathcal J^{-1}=-\mathcal J^{-1}
(D\mathcal J)\mathcal J^{-1}$ on the support, costing at most
$C L^{516}$. The derivative of the cutoff costs at most
$C L^{508}$. Terms differentiating a smooth normal depending
only on the other rows cancel in the divergence since the
lift sends every other row to zero, for each individual
component direction of the selected row.

For $t>0$ clip the scalar product of the selected row and
the normal at $\pm t\sqrt h$. Integrate the divergence of
this scalar times the lift and $w$. For a smooth normal
of norm at most one the derivative of the scalar product
along the lift is the cutoff times the squared normal
length. Approximate the measurable normal by such smooth
functions in the pushforward probability of the other rows,
then take an almost-everywhere converging subsequence.
One can first smooth the clip with derivative one on a
smaller open interval and nonnegative elsewhere, then
exhaust the open interval. The uniform divergence bound
and (4) give
$$
 \Pr\{ E_*\le L^{-64},\
        \text{absolute scalar product}<t\sqrt h\}
        \le C t\sqrt h\,(L^{520}+L^8 h^{-1/2}L^{600}).
$$
Take $t=L^{-700}$ and sum over the three rows. Growing
cube (3) bounds the remaining exceptional probability by
$C L^{-8}$. Outside the union, each row has distance at least
$t\sqrt h$ from the span of the other two, since its normal
projection has at least this magnitude. Thus the inverse has
three columns of length at most $1/(t\sqrt h)$, and
$\sigma_{\min}(F_n/\sqrt h)\ge t/\sqrt3$.

On this set the sum of the three squared output norms
of $F_n/\sqrt h$ on any input triplet is at least $t^2/3$
times the input square. On a scalar input the transposed
outputs give at least this much by the Frobenius norm.
The set has probability at least $1/2$ eventually. The
thermal squared column sum is therefore at least
$L^{-1400}/6$, contradicting $C L^{-3988}$.
This excludes (1) of the spectral test under (2).

## 4. Both original estimates

First take $L=\lfloor h^{-1/24000}\rfloor$.
If along a subsequence some log norm gain is at least $1/L$,
take a maximizing site $x$. For $R=S+x$ the walk estimate
(1) with $\gamma=1/L$ gives
$$
  \sum_{e\in I\ {\rm bonds}}\langle h^2(1+l_e)^2\rangle_{R,k}
          \le C h M^3 (1+M)^{10} L^2\le C' h L^{1172}.
$$
Indeed $h^2(1+l_e)^2$ has mean $4E_e(R)+h^2$.
This implies (2), which has just excluded this comparison.
Since $1/L\le 2 h^{1/24000}$ eventually, this proves the
upper bound uniformly. This argument works for every fixed
spectator cap separately.

For the reverse result use [static pairs (4)](wilson_static_pairs_dec19.md)
at **1905ed950036c2bfd340026045ba70ef193b6871** and the
upper bound twice, with enlarged fixed cap. For every
bounded-cap input $R$ and bond $e$ with ends $y,z$,
$$
 E_e(R)\le h^2+\frac38(\tau_{R+y+z}/\tau_R-1+4h)
                                      \le C h^{1/24000}.            \tag{5}
$$
Move one triplet from $y$ to $z$ using the real matrix of
that bond as in [static transport (1),(3),(6)](wilson_static_transport_dec19.md).
Its original kinetic $W$ column differs from the unitary
multiplication by at most $C h^{1/48000}$ in thermal norm
by (5) applied to $S+y$. Its square is at most
$\tau_{S+z}/\tau_{S+y}$. Reverse the move using $S+z$.
This proves
$$
             |\log(\tau_{S+z}/\tau_{S+y})|\le C h^{1/48000}.
$$

Now take $L=\lfloor h^{-1/4416000}\rfloor$.
If $\log(\tau_{S+x}/\tau_S)\le-1/L$, every site $y$
of the large cube has
$$
        \log(\tau_{S+y}/\tau_S)\le -1/L+C M h^{1/48000}
                               \le -1/(2L)
$$
eventually, since $4416000=92\cdot48000$.
Apply walk estimate (2) with $\gamma=1/(2L)$ at every such
$y$ to the *same* $R=S$. It gives (2) with the right side
bounded by $C h M^3 L\le C' h L^{271}$.
The gap at the original $x$ again contradicts §§2–3, now
with transposed outputs. This proves the lower side of (1).

For the [ordered interval (4)](../joint65_20261211/wilson_clifford_static_dec12.md)
of $d$ time steps, $0\le d\le N$, the resulting upper bound
is $\exp(2d\beta^{-1/24000})$. In particular it is uniform
for $d\le\beta^{1/24000}$. At $d=N$ the upper exponent
still grows. The argument does not determine the sign of the
isolated adjoint energy, the strict two-parity endpoint,
or the complete physical source bound at critical tuning.

[Exact tests](check_wilson_gauss_power_dec20.py) verify finite
Hessian and Jacobian algebra, coefficient signs, singular
value tests and the cutoff powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
