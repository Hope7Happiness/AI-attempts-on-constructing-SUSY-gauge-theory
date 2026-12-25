# The sharp pressure with four antiperiodic spin directions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C14, C18, D01–D07 and E07–E16.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **ae488a8fc812ecec4a2e87af6e2953581db3f38d**.
This supplies more than the moment used in
[transfer §2](overlap_ap_transfer_dec25.md), blob
**71c4d99638ef5283b3eecc59c5b545b15e8bf93f**.

## 1. Cost of moving between two spin characters

Use [corner frames §1](overlap_corner_frames_dec19.md),
blob **f405c5b4d06bda85909e1791ebc967c15b11c059**.
Keep the same periodic gauge links, admissibility collar, positive
Majorana exponent, all $12V$ complex coordinates and
$D_m=m+(1-m)D$, $0\le m\le1$. In this comparison a subscript
$\mathrm T$ denotes temporal antiperiodicity with periodic space,
$\mathrm{AP}$ antiperiodicity in all four directions. The pure law
$\mathbb P_{\rm g}$ has no spin prescription. The two fermion
laws will always use their **own** normalizers. For either character
write $p_m$ for the vacuum Pfaffian, $p_{m,\mathrm f}$ for its value
at identity links and $C_m(u)$ for the square root of the product of
the singular values of $D_m$ cut from below at $u$.

Fix a cut for each spatial sign change. On a cube of side $N$ there
are $3N^3$ changed bonds with two directed hops each. The spin
projector of each hop has rank two. Its adjoint color block has
dimension three. The changed block has norm at most two. With
$\|\cdot\|_1$ the trace norm, the Hermitian Wilson kernels at
height one therefore satisfy
$$
 \operatorname{rank}(H_{\mathrm{AP}}-H_{\mathrm T})\le36N^3,
 \qquad \|H_{\mathrm{AP}}-H_{\mathrm T}\|_1\le72N^3 .
$$
Both have $H^2\ge1/2$ by the same plaquette bound.
For either matrix the symmetric integral of
$(H-\mathrm i t)^{-1}/\pi$ over the real line gives its sign,
by diagonalization. Subtract before estimating. The resolvent
identity and the donor half normalization give
$$
 \begin{aligned}
 \|D_{m,\mathrm{AP}}-D_{m,\mathrm T}\|_1
 &\le\frac{1-m}{2\pi}\|H_{\mathrm{AP}}-H_{\mathrm T}\|_1
                    \int_{\mathbb R}\frac{dt}{1/2+t^2}\\
 &\le36\sqrt{2}\,(1-m)N^3 .
 \end{aligned}
$$
The sum of absolute changes of the ordered singular values is
at most this trace norm. For example double a matrix to the
Hermitian off-diagonal block matrix with its adjoint below.
Its ordered eigenvalues are the signed singular values. Along
a straight segment the ordered eigenvalues are Lipschitz and
their derivatives almost everywhere are diagonal entries of
the change in a suitable orthonormal eigenbasis, diagonalizing
the compression on each multiple eigenspace. The sum of their
magnitudes is bounded by the trace norm of the change. Integrate
and cancel the common factor two. Since $\log\max(u,x)$ has
Lipschitz constant $1/u$ on $[0,1]$, for $0<u\le1$,
$$
 \boxed{\displaystyle
 \left|\log\frac{C_{m,\mathrm{AP}}(u)}{C_{m,\mathrm T}(u)}\right|
                \le18\sqrt{2}\,(1-m)N^3/u .}                       \tag{1}
$$
No assumption on the interacting kernels was used. The difference
of the signs need not have the rank of the difference of the
Wilson kernels.

Take $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval, $\ell=1+\log\beta$, $u=\beta^{-1}$ and
$s=\ell^{33}\beta^{-3/2}$. For either free operator the count of
singular values through $h$ is at most $CVh^4$ for $0<h\le1$.
The free symbol vanishes only at zero, to order one, the mesh
spacing is $2\pi/N$, and no spin sample has length below
$\pi/N$. The deformation can only increase the singular values.
Integrating this bound against $dh/(2h)$ up to $u$ gives
$$
 0\le\log(C_{m,\mathrm f}(u)/p_{m,\mathrm f})\le CVu^4,\qquad
 \left|\log(p_{m,\mathrm f,\mathrm{AP}}/p_{m,\mathrm f,\mathrm T})\right|
       \le C(\beta N^3+V\beta^{-4})=o(Vs).                          \tag{2}
$$
Here and below the asymptotic bounds are uniform on the stated
real mass interval. Formula (2) compares free values only.

## 2. Unclipping the lower integral

Write $Z_{\rm g}$ for the pure gauge integral, $Z_m$ for the
Majorana partition with the same gauge product, and $a(m)$ for
the momentum integral of [pressure variation (1)](overlap_pressure_variation_dec19.md),
blob **f0ef5235e62f679f958150fa8201b31f48006c77**.
For the AP prescription,
$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z_m}{Z_{\rm g} p_{m,\mathrm f}}
                     -\frac{V a(m)}{\beta}\right|&\le C V s,\\
 0\le\log\mathbb E_{\rm g}
 \sup_{0\le m\le1}\left(\frac{Z_{\rm g} C_m(u)}{Z_m}\right)^p
                        &\le C_p V s,\qquad 1\le p<\infty .
 \end{aligned}}                                                     \tag{3}
$$
These inequalities include the massless vacuum with all admitted
components. They are logarithmic estimates per fine site.

For the upper bound use (1), $p_m\le C_m(u)$ and the thermal
[corner pressure (1)](overlap_corner_pressure_dec19.md),
blob **c803fd944a22911d4191ad468db5e5b9b25425d4**. At each $m$
the thermal clipped first moment is at most
$p_{m,\mathrm f,\mathrm T}\exp[V a(m)/\beta+C V s]$. Equation
(2) completes this direction.

For the lower bound use the **AP** event $\mathcal A$ of
corner frames (1). Its spin input was checked in transfer §2.
The plaquette event, the global periodic frames and their
real pushforward are pure gauge operations. In the Schur
complement along the complex ray the free high inverse and
the integrated free low count use the AP mesh of §1.
In particular
$$
 \mathbb P_{\rm g}(\mathcal A)\ge e^{-CV\ell^{16}/\beta^2},
 \qquad
 p_{m,\mathrm{AP}}\ge e^{-CV\ell^{17}/\beta^2} C_{m,\mathrm{AP}}(u)
                     \quad\text{on }\mathcal A .
$$
For the **thermal** operator let $W=F_m(t)-F_{m,\mathrm f}(t)$
at the height of pressure variation. On the event $\mathcal B$
of [vertical trace (5)](overlap_vertical_trace_dec19.md),
blob **cb5145f9fe5ddf2463ddf0f43e3b99d55edeee77**,
as used in corner pressure §1,
$$
 \mathbb P_{\rm g}(\mathcal B^c)\le e^{-V\ell^4/\beta},
 \qquad
 \log(C_{m,\mathrm T}(u)/p_{m,\mathrm f,\mathrm T})\ge W-CVs .
$$
Since $\ell^{12}/\beta\to0$, the intersection has probability
at least $\tfrac12 e^{-CV\ell^{16}/\beta^2}$. By (1)–(2)
and Cauchy–Schwarz,
$$
 \begin{aligned}
 \frac{Z_{m,\mathrm{AP}}}{Z_{\rm g}p_{m,\mathrm f,\mathrm{AP}}}
 &\ge e^{-CVs}\mathbb E_{\rm g}\mathbf1_{\mathcal A\cap\mathcal B}e^W\\
 &\ge e^{-CVs}\frac{\mathbb P_{\rm g}(\mathcal A\cap\mathcal B)^2}
                          {\mathbb E_{\rm g}e^{-W}}
 \ge \exp[V a(m)/\beta-C'Vs].
 \end{aligned}
$$
The last inequality uses pressure variation (1) at $p=-1$.
Neither independence of the events nor a reciprocal moment
of an unclipped determinant is required.

Now (1), (2) and both partition bounds give a pointwise bound
on the AP ratio in (3) by $e^{CVs}$ times the thermal clipped
ratio. Take the supremum first and use the thermal second line
of corner pressure (1). Jensen for any one actual normalized
density gives the lower bound. In particular the spin
comparison used a thermal **auxiliary estimate** at the same
$\beta,m,U$. No target sequences or fitted couplings were
identified.
## 3. Very small masses on the same gauge support

The second comparison needed in
[valence cells (4)](overlap_valence_cells_dec23.md) is finer
than (3). Put $A=N^3$ and use $\kappa=1/100000$ of
[scale pressure (2)](overlap_scale_pressure_dec22.md),
blob **6bcb68896687e1d882c454ce7c9a367022818555**. We obtain
$$
 \boxed{\displaystyle
 0\le\log(Z_{m,\mathrm{AP}}/Z_{0,\mathrm{AP}})
 \le C_\delta V\ell^2\beta^{-2-\kappa}
                   \quad(0\le m\le N^{-\delta},\ \delta>0).}         \tag{4}
$$
Use the following two separate estimates. First, at either
character and $1\le t$,
$$
 0\le\log(Z_{e^{-t}}/Z_0)
             \le C[A+V(1+\log t)/t].                               \tag{5}
$$
This is [frequency mass (1)](overlap_frequency_mass_dec20.md),
blob **622b5962f8e7c1cddd9e8e9f16b39b91a42c1dd1**.
Here are the spatial-spin checks for that argument.

* On a time diameter choose all spatial signs independent of
  time. In [cut observation (1)](overlap_cut_observation_dec19.md),
  blob **66ca637c4eab74937350463fd525c0fa8fca2171**,
  the two reflected Dirichlet matrices use the same signs.
  The change by $\mathrm{chir}\,\gamma_4$ commutes with them.
  The boundary blocks remain the two positive projections,
  since the forward hop at the second time cut has the negative
  sign. The square, the pair of identical singular lists and
  the contraction used in frequency mass §2 follow with the
  signed interior. In [the cycle](overlap_thermal_circle_dec20.md)
  and [frequency gauge §2](overlap_frequency_gauge_dec20.md)
  the cyclic minus is still precisely the time seam. Every
  crossing rotation is a periodic gauge rotation and commutes
  with the spatial signs. The gauge coverings and end integrals
  involve the original periodic gauge links alone.
* For the least spatial eigenvalue in cut observation §§3–4
  use the signed Laplacian. For its real unit eigenvector the
  sum of squared bond differences, now with signed transports,
  is $2\lambda$. The telescoping estimate for the **length**
  of the color vector loses no sign. The two based plaquettes
  in the Haar estimate have sign one, including at a seam.
  The same independent area probabilities thus give the tail
  $(C N^3 e^{-t})^{cN^3}$ at $t\ge10\log N$. In
  [trim §2](overlap_frequency_trim_dec20.md) expand the heat
  semigroup in nearest-neighbor paths. Every color block on a
  path, including the sign, is orthogonal. The absolute trace
  is bounded by the spin-color dimension times the **periodic
  scalar** heat trace. This gives the same $C(1+A e^{-3v/2})$
  count at threshold $e^{-v}$. Time propagation uses the same
  spatial Laplacian, and the spatial first differences are
  bounded by unitarity. Thus the low-slot deletion and maximum
  in frequency mass (2) use exactly these two estimates.
* The free lower bound of [masks §1](overlap_thermal_masks_dec20.md)
  uses the sine of the time momentum at each real spatial
  momentum. Gauge slicing, the reversed order of Haar integration
  and the end energies of [offsets §1](overlap_frequency_offsets_dec20.md)
  use no spin. In the remaining frequency estimates the
  Fourier variable is that of the boundary resolvent, independent
  of spatial momenta. Its contour bounds use the same closed
  Wilson gap, time support and crossing rank. Thus the integrated
  tail and the two-mass trace bound of frequency mass (3)–(5)
  hold with the same thresholds on a time half of length $k$.
  The two occurrences of the inverse there still act on a
  **single** spatial character. Apply
  [frequency pressure (1)–(2)](overlap_frequency_pressure_dec20.md)
  along time at fixed spatial character. The comparison at
  length $2k$ costs $CA$ for $t\ge C_1 k(1+\log k)$.
  Taking $k=\lfloor t/[2C_1(1+\log t)]\rfloor$ and returning
  from the pressure per time slice costs $C(A+V/k)$ for large
  $t$. The bounded range uses the same free lower bound and
  offsets (2). This proves (5).

Second, put $T=\beta^6$. For $e^{-T}\le m\le1$ we have the
all-field estimate
$$
 \left|\log\frac{p_{m,\mathrm{AP}}}{p_{m,\mathrm T}}\right|
                      \le C(A T^2+V e^{-T}).                        \tag{6}
$$
Indeed truncate [marked locality §2](marked_locality.md),
blob **0b5c0f5b8866befacdf4454b1467a008cdf697c7**,
at $k=\lceil C_0 T\rceil$ terms with
$512(1023/1024)^k\le e^{-2T}$. At both characters the
change in the log of the absolute half product is bounded by
$12Ve^{-T}$ for large $T$, since every original singular
value is at least $m$. The two truncated matrices have identical
rows outside distance $2k$ from the three spatial cuts.
Their difference has rank at most $C A k$. All truncated
singular values belong to $[e^{-T}/2,2]$. The counting
functions differ by at most that rank by the min–max principle.
Integrate the difference against $dh/(2h)$ on this interval
to obtain (6). The truncations here need neither a Pfaffian
orientation nor a gap on a cut box.

Integrate (6) at $N^{-\delta}$ and $e^{-T}$, both positive.
By monotonicity and (5),
$$
 \begin{aligned}
 \log\frac{Z_{N^{-\delta},\mathrm{AP}}}{Z_{0,\mathrm{AP}}}
 &\le \log\frac{Z_{N^{-\delta},\mathrm T}}{Z_{e^{-T},\mathrm T}}
       +C[A T^2+V e^{-T}+A+V(1+\log T)/T]\\
 &\le \log\frac{Z_{N^{-\delta},\mathrm T}}{Z_{0,\mathrm T}}
                          +o(V\ell^2\beta^{-2-\kappa}).
 \end{aligned}
$$
Now use scale pressure (2) **only at its original character**.
This proves (4). The thin positive mass was used in two ratios,
never to replace the zero-mass denominator in the conclusion.
The two rank interlacings and circle identity of
[scale sources (1)–(3)](overlap_scale_sources_dec22.md),
blob **c54c5084872eaafc2c6c740c82cc9ef74b60fae9**,
now give their original count with AP. In particular at zero
mass take $t=\delta\log N/2$ there. Every slot through
$N^{-\delta}$ costs at least $\delta\log N/2$ in the
logarithmic surplus. Jensen and (4) give expected count
at most $C_\delta V\ell^2\beta^{-3-\kappa}$.

The positive-mass bridge at $T=\beta^6$ follows a suggestion
by OpenAI Codex GPT-6 /root/folded_review in the independent
D-record review. The argument above uses the coarser
frequency bound (5) for that bridge.
## 4. The surface estimate for the massless valence comparison

For [short interval (1)](overlap_short_slab_entropy_dec22.md)
we also need
$$
 0\le\log(Z_{e^{-N^2},\mathrm{AP}}/Z_{0,\mathrm{AP}})
 \le C A(\log\beta/\beta)^{6/7}
             [1+(6/7)\log(\beta/\log\beta)]=o(A).                   \tag{7}
$$
The $A$ in (5) alone would not do. Use
[volume sources (1)](overlap_volume_sources_dec22.md),
blob **e55d616d4204ad3d3bd44ba03aaf108faf4c2dfa**,
at the AP time cut. We detail the changes to the stronger
hypotheses of [volume sewing (1)–(4)](overlap_volume_sewing_dec22.md),
blob **c8ae9930576b69b8f61542faf1634f31803a44ba**.

1. Put $\sigma=\beta^{-1-1/440}$. The simultaneous pure
   [rectangle event (1)](overlap_rectangle_moments_dec13.md),
   blob **f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**,
   has failure probability at most $e^{-7V\sigma}$. By
   (3) its AP failure probability is at most
   $e^{CVs-7V\sigma/2}\le e^{-V\sigma}$, since
   $s/\sigma=\ell^{33}\beta^{-219/440}\to0$.
   Hence under a change of probability of relative entropy at
   most $A$ this probability is at most
   $(A+\log 2)/(V\sigma)$, by the entropy inequality applied
   to $V\sigma$ times the failure indicator. This is
   $o((\log\beta/\beta)^2)$. The color coisometries and their
   fourth moment in [reflected intervals §1](overlap_sewing_bands_dec20.md)
   use only the resulting gauge estimates. The same sign
   multiplies the free and interacting hops on each copy.
   A change of time lift acts on both copies and commutes with
   their color maps. Thus their residual is the old difference
   of transported color rows times a unit sign.
2. For a reflected double of length $2k$, $k\le N$, there
   are no modes of free modulus $\le h$ below $c/k$.
   Otherwise $(1+Nh)^3(1+kh)\le C A k h^4$.
   This proves the diagonal dyadic inverse bound $Ch^2$
   in reflected intervals (3) on the shifted mesh. For the
   end pieces of length $d=\lceil\tau^{-4}\rceil$ with
   $\tau=(\log\beta/\beta)^{2/7}$ the remaining free sum
   in [volume frames (5)](overlap_volume_frames_dec22.md) is
   $$
     \sum_{\substack{p\\\mathrm{spatial\ spin\ mesh}}}
                    (\tau+|p|+1/d)^{-3}\le C A(1+|\log\tau|).
   $$
   Indeed the ball through $\tau\ge1/N$ contributes at most
   $C A$ and each larger dyadic shell costs at most $C A$.
   In [end frames (4)–(5)](overlap_sewing_frames_dec20.md)
   drop the isolated zero spatial term, use the same shell
   count, and take momentum differences of step $2\pi/N$.
   Parseval is unchanged because modulation by a fixed
   character is unitary on the representatives. The free time gap and
   the inverse on the two fixed-height disks in that estimate
   act in each such fiber. In
   [transmitted volume §§2–4](overlap_transmitted_volume_dec22.md)
   the full and free counts and the fourth bond moments above
   therefore give the same $d(\log\beta/\beta)^2\le 2\tau^3$
   error. No estimate of a difference of inverse matrices of
   two characters is involved.
3. The time slice, pressure and join estimates of
   [translated tests §§1–4](overlap_sewing_tests_dec20.md)
   have the inputs of §3 above. Under a common translation
   use the same sign conjugation on the two boundary spaces.
   It commutes with the auxiliary frequency projection and
   with the endpoint gauge rotations. The two pieces compared
   at a boundary read the same spatial signs. Their gauge
   chord differences, in particular at the seam, have the
   same norms. The split variables live on gauge links.
   Thus the level bound (2) of volume sewing applies. Parts
   2–3 there use the two-ended response identity with these
   common projections, the contraction and the trace bounds
   of its (3)–(4). All products use the same signed half-space
   and the same minus at the time closure. The determinant
   and integrated lower bound of part 3 consequently have
   the cost $C A\tau^3[1+\log(\tau^{-3})]$.

At mass $e^{-N^2}$ the AP measure is translation invariant.
By the level estimate and the signed slice bound of §3 we
can retain at least half the integral on a fixed time diameter
with both levels bounded by a fixed constant and both slice
costs $\le C_0 N(1+\log N)$. On these very halves the
determinant and weighted response changes down to zero have
cost at most one for large $N$, by the inverse bound of
[source determinant (1)–(2)](overlap_sewing_sources_dec20.md).
Indeed $N^2-C N(1+\log N)\to\infty$ after $C_0$ is fixed.
The same common split measure now bounds the original integral
from above at the positive mass and from below at zero, as
in volume sources §1. Cancel it to get (7).

For the massless law the two hypotheses of short interval (1)
now follow from Jensen with (3) and $p_0\le p_{e^{-N^2}}$
with (7). For the fixed terminal grid the rank $r=12\cdot32^4$
is constant. The update bound with the clipped product costs
at most $C_r u^{-r/2}$ by interlacing and the norm bound on
the transported coisometry. The lower normalization is the
pointwise terminal spectral lower bound in volume sources §2.
At the small positive mass the cost is $C_r e^{rN^2/2}$.
Its logarithm is $o(A)$, also after any conditioning of
probability $e^{-o(A)}$. The entropy cost in (3) absorbs the
fixed power of $\beta$ for this grid. These are the two
comparisons used in [slab information (1)](overlap_spatial_information_dec22.md).
## 5. Current residue and the local gauge law

For the [positive-mass current products](overlap_current_products_target_dec23.md)
the replacement in (3) is strong enough for the entire
[low projection (1)](overlap_current_products_low_dec23.md),
blob **d4702df76a75783c152df0a8772668a81472d0b6**,
including the massless gauge law. Its §§2–4 use exactly the
rectangle event above, signed covariant differences and the
coercive form with the local plaquette error. In a translated
estimate use signed translation on each spinor and periodic
translation on its squared length. Every elementary plaquette
has sign one. The rest of the annular sum has no mesh input.

For [edge clovers (3)](overlap_edge_clovers_dec23.md), with
$d=aN$ of that sequence,
$d^8s\to0$. Hence (3) preserves the exponent of the pure
exceptional set after Cauchy–Schwarz, $-c_\epsilon V/d^8$.
This also covers $m=0$. In [exponential collar (1)](overlap_exponential_collar_dec23.md)
the changed fields differ only on the resampled links. Their
signed shifts use identical signs throughout the rational
interpolation, so ranks and contour norms in its (5) are
unchanged. All gauge fillings are periodic. Use (4) here in
its (2) for $v=e^{-\lambda\beta}$, taking
$\delta=\lambda\inf(\beta/\log N)>0$ where necessary.
The exponential estimate at each specified position applies
for $e^{-\lambda\beta}\le m\le1$, with $\lambda>0$ depending
on the face threshold. Its use below is confined to that range.

Consequently [residue (2),(5)](overlap_current_products_residue_dec23.md),
blob **7e8934568140f25551dc572d0e46b298d2ece6e0**,
has both conclusions for AP. In its (4) the last band costs
$$
 C(\ell/\beta)^{1/2}(1+|\log((\ell/\beta)^{1/4})|)^2/m
       \le C'\ell^{-1/2}\qquad(m\ge\beta^{-1/2}\ell^3).
$$
Approximate the remaining continuous function of $D$ at a
fixed positive cut, then take a fixed range approximation
before sending the mesh to zero. No fixed range path meets a
seam in the chosen lift of the physical tests for large $N$.
The charge transpose, the six plane sum and the color trace
therefore still give $24 I_m\mathcal P_{\mu\nu}$ in the units
of residue (2), $I_m\ge I_0>1/14$. At zero mass use the **joint**
Hermitian part, with $C$ applied first as in residue (5).
The inverse has Hermitian part one on invertible fields.
On other admitted fields the two-row coefficient vanishes by
the index and real pairing. The zero-offset clover law therefore
gives $24I_0\mathcal P_{\mu\nu}$ times
$\int_{\mathbb R^4}|f(X)|^2\,d^4 X$ in the sense of (5). This does not control the
anti-Hermitian part of the massless current pair.

For the [local loop law](running_local_wilson_law.md), (3)
transfers the pure exponential concentration at fixed deviation
by the same square-root inequality. In [energy (1)–(2)](running_energy_law.md)
compare the shifted partitions at $\beta$ and $(1-t)\beta$
for $t$ in any fixed compact subset of $(-\infty,1)$.
Their free AP factors at equal mass cancel. By (3) the
additional logarithmic cost per site relative to pure gauge
is bounded by $C(\beta^{-1}+s)$ since $a(m)$ is bounded.
This fits the original $C\beta^{-1/40}$ error. The secants
at $\pm\beta^{-1/80}$ thus still give $9/2$ for the limiting
sum of the six first moments. Each liminf is at least $3/4$
by bounded truncation, hence each mean tends to $3/4$ and the
nonnegative variables are uniformly integrable. This supplies
both hypotheses used for the massless ultraviolet current
calibration.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
