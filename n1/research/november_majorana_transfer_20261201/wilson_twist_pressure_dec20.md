# A vanishing surface coefficient for the physical signed Wilson spin cost

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Input main
**d6806aaa503ba15f19d2b88d72c5a8fe678c0e01**.

Use the following inputs in order.

* [Kinetic comparison](wilson_twist_kinetic_dec20.md),
  **bb15ba6ca92339f9f19f9456989a2b985fecfe10**.
* [Local rotation](wilson_twist_frame_dec20.md),
  **a8d7cc2ff86888c889d0a8682e433522ee9b2ab5**.
* [Flat vacuum estimate](wilson_twist_energy_dec20.md),
  **fe999912f776d9bcca40d066a117c8fbd27eff1b**.

On every sufficiently large integer torus $N^4$, retain the
periodic $SU(2)$ gauge field and antiperiodic gluino time.
Keep the full signed adjoint Majorana integral and its
original charge divisor as in kinetic §1. Let $Z_4$ have all
spatial spin signs antiperiodic and $Z_\eta$ any spatial
spin signs, including $Z_1$ with periodic space. Let
$m\in J\Subset(-1,\infty)$ and $\beta=4/g^2\to\infty$,
$\beta\le B_0\log N$ with fixed $B_0$. Then
$$
 \boxed{\displaystyle
      0\le\log\frac{Z_4}{Z_\eta}
          \le C_{J,B_0}N^3\beta^{-1/32}.}                           \tag{1}
$$
In particular for $g^2=1/\log N$ the estimate includes
the whole window left between the two
[one-loop endpoint estimates](wilson_spatial_endpoint_dec19.md).
No critical mass has to be selected. The comparison is on
the original logarithms, before any division by volume.

## 1. Occupation in the all-antiperiodic physical state

Use $A=N^2$, $V_s=N^3$, $L=\lfloor\beta^{1/32}\rfloor$,
$P=L^2$ and the rotation of frame §4. For multiplication
operators take the positive diagonal Fock measure of
$\rho_s$ in kinetic (1), as in
[local contractions §1](../joint65_20261211/wilson_fock_limit_dec12.md).
Use the spatial tree frame in
[all periods (8)](../joint65_20261211/wilson_all_periods_dec12.md)
with its uniform translation and side lengths between
$\lfloor\beta^{1/4}\rfloor$ and twice that length.
Write $\omega$ for expectation including this frame change
of both links and Fock vectors and $\mathbb E$ for its
scalar marginal. Gauge-invariant expectations are unchanged.
The comparison rotation itself uses its own smaller
disjoint patches at the fixed spin seams.

Spatial translations followed by the site signs restoring
the spin seams leave this ensemble invariant. The tree
translation is uniform and the color frame commutes with
the signs. In particular in this frame, for every spatial
bond $e$,
$$
          \mathbb E\|1-U_e\|_{\rm op}\le C\beta^{-1/4}.                 \tag{2}
$$
Indeed (8) there with kinetic (5) bounds the mean total
chord by $C V_s\beta^{-1/4}$, and the marginal is translation
invariant. Adjoint chords satisfy the same bound by
tensoring the fundamental matrices.

Write $S=S_4(1)$, $P_\pm=(1\pm Q)/2$ with
$Q=\operatorname{sign}(\log S)$ and $n$ for the matrix with
entries $n_{ij}=\omega(\Psi_j^\dagger\Psi_i)$ for the full
canonical column of energy (2). By anticommutation
$0\le n\le1$ and exchange conjugation sends $n$ to $1-n$.
We claim
$$
               \operatorname{tr}P_+ n\le C V_s\beta^{-3/40}.         \tag{3}
$$
For clarity, in [local contractions (2)–(3)](../joint65_20261211/wilson_fock_limit_dec12.md)
use the all-antiperiodic $F_4$ and the same $v,K$.
The Schatten tangent at power one gives
$$
 \begin{aligned}
 \omega(\log F_4(U))
  &\ge N^{-1}\log[Z_4/(2^{6V_s} Z_{\rm g})]\\
  &\ge\log\|F_4(1)\|-C V_s\beta^{-1/10}.
 \end{aligned}                                                       \tag{4}
$$
For the first line the zero power removes $F_4$, giving
the same holonomy bound as there. For the second use
$Z_4\ge Z_1$, [all periods (6)](../joint65_20261211/wilson_all_periods_dec12.md)
and $\operatorname{Tr} F_1(1)^N\ge\|F_1(1)\|^N$ on Fock
space. The log norms of $F_4(1)$ and $F_1(1)$ differ by
at most $C A$. Indeed interpolate each of the at most
$3 A$ spatial seam bonds through real weights of modulus
at most one. The complete canonical bound in
[signed pressure (8)](wilson_signed_pressure_dec12.md)
gives $-C_J F\le\partial F\le C_J F$ on each such bond.
Integrate the form bounds. Here $A/V_s=1/N$.

Likewise (2) and all periods (7) replace $\log F_4(U)$
by $\log F_4(1)$ in (4) at cost $C V_s\beta^{-1/4}$
since signed shifts preserve the same form bounds.
By the occupation identity and count in local contractions
(5)–(7), the number of input modes of energy at most
$\delta=\beta^{-1/40}$ is bounded by $C V_s(\delta+1/N)^3$,
using the shifted grid. The others cost at least $\delta$
in the expected log-norm deficit per occupied mode.
Thus (3) follows from
$(\delta+1/N)^3+\delta^{-1}\beta^{-1/10}\le C\beta^{-3/40}$.

For any projection $\Pi$ onto $r$ complete sites, with all
spin and color slots, it follows that
$$
       \|(n-P_-)S^{-1/2}\Pi\|_{\rm HS}^2\le C r\beta^{-3/40}.          \tag{5}
$$
Indeed $n^2\le n$ gives
$(n-P_-)^2\le P_+ nP_+ +P_-(1-n)P_-$.
These two positive matrices have the same trace by exchange
conjugation. Sandwich by $S^{-1/2}$ and take the trace.
Every site has the same diagonal block trace by translation
with restoring signs on the input grid, giving the factor
$r/V_s$. No projection on the physical state or factorization
of its occupied modes is made here.

## 2. Localization and the cost of the actual links

From now on take $\Pi$ to retain the sites within distance
$4L+8$ of the changed seam planes on either side. It contains
all rotation patches, and $r\le C A L$. With $\Delta(U)$ and
$Y(U)$ from energy (1) one has
$$
 \|\Delta(U)-\Pi\Delta(U)\Pi\|_1\le C A L e^{-cL}.                   \tag{6}
$$
This is deterministic. To see the surface factor, write
$S_\eta(U)$ by the cited canonical product, with the
inverse spatial Wilson matrix expanded as in energy §1.
Truncation after degree $L$ has operator error at most
$C e^{-cL}$. In the difference of the two spin matrices
at any degree $j$, telescope the two nearest-neighbor
triangular factors and the $j$ normalized hopping factors.
Each changed factor has rank at most $C A$ with both
endpoints at the seams. The remaining normalized hops
have norm at most $3/(4+\min J)<1$. Thus the trace norm
tail of this **difference** is at most
$C A\sum_{j>L\ {\rm degrees}}(j+2)[3/(4+\min J)]^{j-1}
\le C A L e^{-cL}$. The extra terms
$R(U)^\dagger S_\eta(U)R(U)-S_\eta(U)$ have at least
one $R(U)-1$ or adjoint, of rank at most $C A L$.
Use the operator error for their tails. In all retained
terms both endpoints are in $\Pi$, since paths have length
at most $L+2$ outside seam or patch sites. Subtracting
the compression can at most double the tail. This proves
(6), including at identity links.

For any spin signs $\xi$ and $s=1,-1/2$,
$$
 \mathbb E\|(S_\xi(U)^s-S_\xi(1)^s)\Pi\|_{\rm HS}^2
                                      \le C r\beta^{-1/4}.          \tag{7}
$$
By the inverse difference formula and the bounded finite
stencils, [local contractions (9)](../joint65_20261211/wilson_fock_limit_dec12.md)
bounds the mean full squared norm by $C V_s\beta^{-1/4}$
using (2). The real-power estimate follows by comparing
the two eigenbases there. In this scalar mean the law of
links is translation invariant. Translate the two matrices
with the same site signs restoring $\xi$, which no longer
need to be the input signs. The squared norm per site is
therefore constant. This proves (7).

Within every patch the tree transport to its corner uses
at most $3P$ bonds. The expected squared chord of the
transport is bounded by $C P\beta^{-1/4}$ by telescoping,
(2) and the bound two on the chord. Thus by frame §4,
$$
       \mathbb E\|R(U)-R\|_{\rm HS}^2\le C r P\beta^{-1/4}.              \tag{8}
$$
This argument uses the actual transports, including links
crossing the boundaries of the large translated frame boxes.

Write $\Delta_0=\Delta(1)$ and $Y=Y(1)$. Then
$$
 \begin{aligned}
  \mathbb E\|\Pi(\Delta(U)-\Delta_0)\Pi\|_1
       &\le C A L\sqrt P\,\beta^{-1/8},\\
  \mathbb E\|\log(1+Y(U))-\log(1+Y)\|_1
       &\le C A L(\sqrt P\,\beta^{-1/8}+e^{-cL}).                    \tag{9}
 \end{aligned}
$$
For the first line telescope (1) of the energy proof
inside $\Pi$, using $R(U)\Pi=\Pi R(U)$ and the same for
$R$. Apply (7)–(8) with the uniform one-body operator
norms and the trace norm bound by $\sqrt{12r}$ times
Hilbert–Schmidt norm. For the second use (6) in both
congruences defining $Y(U),Y$. For either outside
inverse square root difference repeat (7) and the rank
bound, since the difference is applied next to $\Pi$.
All compressed middle factors are bounded in operator
norm. This gives the indicated trace bound first for
$Y(U)-Y$. Finally expand the difference of matrix logs
by the resolvent formula on $t\ge0$. Both outer inverse
norms are bounded by $1/(c_J+t)$ by energy (1). Their
product is integrable. No trace norm of the full Fock
operator occurs in (9).

## 3. Combining the two readings

At each field the conditional covariance is a positive
contraction by the canonical relations. In (2) of the energy
proof we can therefore replace the quadratic matrix by its
flat value at expected cost at most half the second line
of (9). Bound the scalar by $C V_s e^{-cN}$. To compare
the flat quadratic reading in $\omega$ and in the free
vacuum use energy (3), then (6) and (5):
$$
 \begin{aligned}
 |\operatorname{tr}(n-P_-)\log(1+Y)|
 &\le C A/L+C A L e^{-cL}
    +\|(n-P_-)S^{-1/2}\Pi\|_{\rm HS}
           \|\Delta_0\|_{\rm HS}\|S^{-1/2}\|\\
 &\le C A(L^{-1}+L e^{-cL}+\beta^{-3/80}).
 \end{aligned}                                                       \tag{10}
$$
Here $\|\Delta_0\|_{\rm HS}^2\le C A/L$ by frame (4).
This is a product of two one-body norms, with the factors
$L^{1/2}$ and $L^{-1/2}$ cancelling. Applying the flat
vacuum estimate energy (9) now gives
$$
        |\langle\log X\rangle_s|
            \le C A(L^{-1}+L^2\beta^{-1/8}+\beta^{-3/80}).
$$
The scalar and exponential errors were absorbed using
$V_s/A=N$.

There are at most $3 A/P^2$ patches of at most $L^5$ sites
and the degree on each internal bond is at most $24L^5$.
Thus kinetic (1)–(2) yields
$$
 \begin{aligned}
 0\le\frac{\log(Z_4/Z_\eta)}{N A}
   &\le C\left(
    L^6\beta^{-1/2}\log\beta+L^{-1}
                 +L^2\beta^{-1/8}+\beta^{-3/80}\right)\\
   &\le C'\beta^{-1/32}.
 \end{aligned}                                                       \tag{11}
$$
This proves (1) in the original physical units of the
partition function.

## 4. A consequence at growing terminal resolution

Take $N=nb$, $b=3^j$ with $n\ge2$ and use the original
transported means, Grassmann signs, Gaussian contact and
Haar densities of [forest density (3)–(7)](wilson_forest_density_dec19.md).
For the two polynomials called $P$ there and $v=n^4$,
at fixed radius $r\ge1$ and $0<\theta<1/2$,
$$
  0\le v^{-1}\log\|P\|_r
   \le C\,\frac{b^4}{N\beta^{1/32}}
                     +C_r\beta^{C_r} b^{-1+2\theta},\qquad
                        b\ge A_0\beta.                              \tag{12}
$$
Indeed insert (1) for the single normalization factor
$S=Z_4/Z_\eta$ of forest density (7). The count in that
equation retains contractions into the scalar body and
all outgoing gauge labels. For any fixed $0<\delta<1/4$
this log density tends to zero throughout
$$
         b\ge N^\delta,\qquad b^4=o(N\beta^{1/32}).
$$
For example on $N=32\cdot3^i$ with $g^2=1/\log N$ take
the largest ternary power below or equal to
$N^{1/4}\beta^{1/256}$. It divides $N$ eventually,
$b^4/N\to\infty$ but $b^4/(N\beta^{1/32})\to0$.
The earlier surface comparison in forest density (8)
does not give this consequence. For the tail of its
count $k\ge\alpha v$ with fixed $\alpha>0$ one may use
the larger range $b^4=o(N\beta^{1/32}\log b)$ at the
same polynomial lower bound. Its total is at most
$\exp[-\alpha\theta v\log b/2]$ eventually by that weighted
estimate.

At fixed $n$, (1) still permits $S$ to grow faster than
any power of $b$. In particular it does not establish
$S\beta^{C_r}/b\to0$ at the critical masses, a bound for
every physically normalized composite, the original Ward
numerator sign, or a full blocking induction. The
numerator and denominator in (1) are vacuum coefficients.
There is no comparison of absolute Pfaffians to the signed
integral in this argument.

[Exact checks](check_wilson_twist_pressure_dec20.py) test
occupation, matrix compression, spin restoration, locality
and the powers of $\beta$ and $N$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
