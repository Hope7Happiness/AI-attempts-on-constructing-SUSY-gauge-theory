# A local Ward calibration at both original physical separations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, B09 and C16.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **ae488a8fc812ecec4a2e87af6e2953581db3f38d**.
OpenAI Codex GPT-6 /root/heat_audit derived the independent
spatial-momentum sign argument and the continuum axis identities.
OpenAI Codex GPT-6 /root checked the derivations, supplied the
exceptional contact calculation and integrated the calibration.

## 1. One local weight and the full difference

Use [the complete prescription (1)–(4)](overlap_antiperiodic_ward_dec25.md),
blob **6ef50c5fd45efc5c925354a156d48a4df93dede7**,
with the four negative spin signs. On the centered lift of a cube of
even side $N$ in sites and spacing $a$, put the unit weight at
the one site $t e_4$ and zero elsewhere. Use the common factor
$a^4$ of (1) in all six readings. In §§2–4 below the displayed
residues are per site, with this common factor outside, hence
$a^8$ outside a product of two readings. The fit is unchanged
by this convention. The physical separation is $at$. Use
$$
                  2\le t<N/2.
$$
The support condition $\rho\le\ell/4$ of that proof was sufficient
for a whole ball of weights. For the present singleton one needs
only disjointness of the changing variables and the probe.
The nonvanishing theorem below covers $3\le t<N/2$,
with a separate $t=2$ calculation only for $N=6$.
The probe clover uses links with both endpoints at times
$-1,0,1$. The link change is zero unless one endpoint is at
$t$. The gluino shift at the probe is zero. The shifted gluinos
in the divergence have times $t,t-1,t+1$, all distinct from
zero modulo $N$. At an endpoint on a cut use its signed value
on the lift. This proves the same contact assertions even at
$N=6,t=2$. In particular
$$
 s_i+2m c_i+b_i=0,\quad
 \delta=c_1\tau_2-c_2\tau_1,\quad
 P=s_2\tau_1-s_1\tau_2,\qquad
 \mathfrak m=P/\delta\quad(\delta\ne0).
$$
Every spatial difference of both currents is present. At zero
bare mass the separated contact and the quaternionic kernel
argument of [the independent reading §1](overlap_ap_ward_dec25.md),
blob **5545602909174af6e775806f92bcb4189b855a31**,
give $c_1=s_2=\tau_2=P=0$. The physical domain is $\beta>0$, $0\le m\le1$.
Use $Z\ne0$ for normalized readings and also $\delta\ne0$
for the two fitted coefficients. The physical mass is
$\mathfrak m/a$. Require $N\mathfrak m_N\to0$ at fixed
side and $\mathfrak m/a\to0$ on the expanding families.
Both quantities below vanish identically at the selected root. We will use $t=N/3$ and, in the expanding
families, $t=(3a)^{-1}$, both integers on the specified grids.

## 2. Signs for $3\le t<N/2$

Keep the [compact central residue](ward_mass_compact_residue.md),
blob **07ae48c4ee037b91b210932b6d5b2c05734268b9**,
and [the time transforms](ward_mass_thermal_signs.md),
blob **9f793a490aa6be6d54071f1882c6fe4d77d57d98**.
The limit $g\downarrow0$, $\beta=4/g^2$, is taken at fixed
$N,t$. The open cofactors at each of the sixteen central
orbits have the same positive free vacuum, canceled after
the compact localization. The contraction sign is positive
in front of the spin trace of sink, inverse and probe.

Use **independent** spatial momenta $k$ on the periodic gauge
mesh and $\mathbf p$ on the AP mesh. Each is averaged with
$N^{-3}$. At a gauge momentum $k\ne0$ keep
$d_i=2\sin(k_i/2)$, $h_i=\cos(k_i/2)$,
$u_b=1+\sum_{i\ {\rm spatial\ axes}}(1-\cos k_i)$.
Use the periodic $G,V$ of the time transforms at this $u_b$.
At $\mathbf p$ use their positive spectral measure for the
vector part, now at the actual momentum $\mathbf p$.
For spectral point $u=\cosh\omega$, write $H_u,U_u$
as there. In particular
$$
 u>1,\quad
 \sinh^2\omega\ge\sum_{i\ {\rm spatial\ axes}}\sin^2p_i,\qquad
 Y_4=U_u,\qquad Y_i=-\mathrm i\sin p_i\,H_u .
$$
Here $Y_\alpha$ are the coefficients of $\gamma_\alpha$
before integration in $u$. These facts follow from the pole
and cut both being at or above
$\sqrt{1+\sum_{i\ {\rm spatial\ axes}}\sin^2p_i}$.
All three $p_i$ are odd multiples of $\pi/N$ with $N$ even.

For the color-traced clover tensor $X$ of the time transforms
resolve their $A,B,L$ into the following summands. For
distinct spatial directions put
$$
 \begin{aligned}
 \alpha_i&=\frac{3(1+u_b)}4 h_i^2
                  \sum_{\substack{j\ne i\\\rm spatial\ axes}}d_j^2,
 &B_{ij}&=\frac32 h_i^2 h_j^2(d_i^2+d_j^2),\\
 B_i&=\sum_{\substack{j\ne i\\\rm spatial\ axes}} B_{ij},
 &L_i&=\frac32\sin^2 k_i
                  \sum_{\substack{j\ne i\\\rm spatial\ axes}}h_j^2 .
 \end{aligned}
$$
Thus $A=\sum_{i\ {\rm spatial\ axes}}\alpha_i$,
$B=\sum_{i<j\ {\rm spatial\ planes}}B_{ij}
=\sum_{i\ {\rm spatial\ axes}}L_i=L$.
Since $h_j^2\le1\le(1+u_b)/2$, $0\le B_i\le B\le A$ and
$|B_i-\alpha_i|\le A$. At $2\le s\le N-2$ the elementary
electric, magnetic and mixed entries give
$$
 \begin{aligned}
 \sum_{\nu\ {\rm axes}}X_{4\nu,4\nu}&=-A G,&
 \sum_{\nu\ {\rm axes}}X_{i\nu,i\nu}&=(B_i-\alpha_i)G,\\
 \sum_{\nu\ {\rm axes}}X_{i\nu,4\nu}
    &=\frac{3\mathrm i}{2}\sin k_i\,V
                    \sum_{\substack{j\ne i\\\rm spatial\ axes}}h_j^2 .
 \end{aligned}                                                       \tag{1}
$$
For example in the last line the common edge of the two curls
is in direction $\nu$ and the other two legs contribute
$\sin k_i\sin k_4$. The time transform of the second sine
over $u_b-\cos k_4$ is $\mathrm iV$. On an electric diagonal
the numerator is quadratic in $\cos k_4$. Division leaves
a linear contact supported at $0,\pm1$ and the value at
$u_b$ divided by $u_b-\cos k_4$.

For the first trace of $T_\mu$ the Clifford trace divided by
four is
$\sum_{\nu,\alpha\ {\rm axes}} X_{\mu\nu,\alpha\nu}Y_\alpha$.
This follows from the four gamma trace and the ordered antisymmetric
probe. Average independently over the spatial coordinate reflections
of the two momenta. At the axis only $Y_4$ survives. The second
trace of the clover divided by four is then
$-(A+B)GU_u$, since a temporal plane anticommutes with
$\gamma_4$ and a spatial plane commutes. The first trace
of $T_4$ divided by four is $-AGU_u$. Its centered difference
uses
$$
 -\tfrac12[(G U_u)(t+1)-(G U_u)(t-1)]
          =u V U_u+u_b\sinh^2\omega\, G H_u .
$$
Indeed the two shifted $G$ values are $u_b G\mp V$,
and the shifted $U_u$ values are $u U_u\mp\sinh^2\omega H_u$.
The range $t\ge3$ keeps both electric contacts out.

A centered spatial difference in direction $i$ multiplies
the **product** by $\mathrm i\sin(k_i+p_i)$. In (1) the
$\alpha=4$ part retains $\sin k_i\cos p_i$ in the difference
and contributes $-L_i\cos p_i\,V U_u$. The $\alpha=i$ part
retains $\cos k_i\sin p_i$, contributing
$(B_i-\alpha_i)\cos k_i\sin^2p_i\,G H_u$.
For other spatial $\alpha$, oddness in $p_\alpha$ kills the
term. Thus per $k,\mathbf p,u$ the first divergence trace
divided by four is
$$
 \begin{aligned}
 &\left(uA-\sum_{i\ {\rm spatial\ axes}}L_i\cos p_i\right)V U_u\\
 &\quad+\left(u_b A\sinh^2\omega+
   \sum_{i\ {\rm spatial\ axes}}(B_i-\alpha_i)\cos k_i\sin^2p_i
                \right)G H_u\\
 &\hspace{1cm}\ge (u-1)A V U_u+
                   (u_b-1)A\sinh^2\omega\,G H_u\ge0 .
 \end{aligned}                                                       \tag{2}
$$
Reflection averages are valid also on the fixed $0,\pi$
gauge components. Those reflected summands that require an odd
sine then vanish.

At **gauge** momentum zero the electric diagonal is $-2/N$
and the magnetic diagonal $1/N$, including the commutator.
Thus the spatial diagonal sum vanishes, and the mixed one
vanishes. The two traces for $c_2,\tau_1$ divided by four
are $-9U_u/N$ and $6\sinh^2\omega H_u/N$ respectively.
Both signs are strict. Integrating the positive spectral measure
and averaging the two meshes gives at every indicated pair
$$
        \lim_{g\downarrow0}g^{-2}c_2<0,\qquad
        \lim_{g\downarrow0}g^{-2}\tau_1>0 .                         \tag{3}
$$
All terms in (2) are finite since the original transforms are
at separated times, with $t-1\ge2$. The spin sum has no zero
spatial mode.
## 3. The exceptional contact

At $N=6,t=2$, use the full tensor before division by the
time denominator. The [interval program](check_overlap_spin_axis_dec25.py)
uses $2^{-112}$ as the unit for integer endpoints with outward
rounding. All cosines and sines needed are signed values in
$\{0,1/2,\sqrt3/2,1\}$. For each of the nine positions
$2e_4,2e_4\pm e_\mu$ it sums the 1296 gauge Fourier tensors and
1296 fermion Fourier vectors independently. At zero gauge
momentum insert the identity on planes. The curl of plane
$(i,j)$ at a nonzero four-momentum has entries
$h_i h_j d_i,-h_i h_j d_j$ at $j,i$. Take three times the
Gram matrix divided by the sum of squares of all four $d_i$.
Use the sine transform of the vector numerator divided by
$r+b-1$ of Ward §2 and the cosine transform of the squared
vector length for the scalar mass derivative. The even tensor
and odd vector parities make these real transforms exact.
The trace program anticommutes equal gamma factors together
and uses the spin dimension four. All three spatial differences
and both temporal neighbors enter before multiplying any two
normalized readings.

In units with $g^{-2}$ taken before the limit for one
reading and $g^{-4}$ for $\partial_m P$, the resulting strict
integer enclosures for $10^{12}$ times the per-site limits are

| Quantity | Lower | Upper |
|---|---:|---:|
| $c_2$ | $-17156727102$ | $-17156727101$ |
| $\tau_1$ | $-56722432663$ | $-56722432662$ |
| $\partial_m P$ | $-1599303838$ | $-1599303837$ |

Here the mass derivative uses the undivided differentiated
cofactors in [charged residue §1](overlap_charged_residue_dec25.md).
The scalar part of $\partial_m D_m^{-1}$ at zero is
$-(D^{-1}-1)^2$. Its vector part drops out of both differentiated
second traces. The first traces multiply undifferentiated
second traces equal to zero where their own derivative would
enter. In particular the contact at $t-1=1$ changes the sign
of $\tau_1$ without making it zero.

## 4. The slope at the two distances

Use the continuum terms of Ward (5), **including** the smooth
torus terms, with physical side $\ell$ and physical time
$y_4=at$. Write $G$ in this section for the periodic scalar
Green function with zero Fourier coefficient removed. Write
$G_{\rm AP}$ for the inverse Laplacian kernel with all four negative
spin signs. The limiting tensors off the periods are the two
curls of $3G$ plus the constant commutator,
$Y=-2\gamma\cdot\partial G_{\rm AP}$ and $W=4G_{\rm AP}$.
On the time axis the clover matrix is diagonal by the three
spatial reflections. Denote its equal electric and equal magnetic
entries by $A,B$ in this section, and the temporal component
of $Y$ by $u$. The other components vanish there. Then
$$
 \begin{aligned}
 A-B&=-3(\partial_4^2-\partial_1^2)G\\
 &=-3\left[\ell^{-4}+
 \ell^{-3}\sum_{\substack{k\ne0\\\mathrm{periodic\ spatial\ modes}}}
 \frac{(|k|^2+k_1^2)(e^{-|k|y_4}+e^{-|k|(\ell-y_4)})}
      {2|k|(1-e^{-|k|\ell})}\right]<0,\\
 u&=\ell^{-3}\sum_{\substack{\mathbf p\\\mathrm{AP\ spatial\ modes}}}
 \frac{e^{-|\mathbf p|y_4}+e^{-|\mathbf p|(\ell-y_4)}}
      {1+e^{-|\mathbf p|\ell}}>0,\qquad
                  \partial_4u<0\quad(0<y_4<\ell/2).
 \end{aligned}                                                       \tag{4}
$$
The modes are $2\pi\mathbb Z^3/\ell$ and
$\pi(2\mathbb Z+1)^3/\ell$ respectively. For each nonzero
spatial mode sum the two geometric image series of the
one-dimensional kernel $e^{-|k||y_4|}/(2|k|)$ with its
time character. For the zero periodic spatial mode use
$\ell^{-3}(\ell/12-y_4/2+y_4^2/(2\ell))$. The commutator
cancels in $A-B$. Both series and their needed derivatives
converge absolutely in the open interval.

In physical residue units as in Ward (8), the second clover
trace is $12(A-B)u$. For $\tau_1$ the differentiated clover
gives zero by contraction of the curl tensor against the
derivative. Indeed $\Delta G$ is constant away from the
periods. By the same fact for $G_{\rm AP}$ with zero right
side, the three spatial diagonal derivatives of the vector
coefficients of $Y$ each equal $-(\partial_4u)/3$ on the
axis. The trace formula above gives
$$
 \tau_1=4[3A-(A+2B)]\partial_4 u=8(A-B)\partial_4u .
$$
For $S_\mu$ the derivative of the clover contraction
vanishes as well. In
$\sum_{\mu,P\ {\rm axes,\ planes}}(\partial_\mu X_{P,Q})P\gamma_\mu$
the totally antisymmetric part vanishes by the curl identity,
and the vector part is a derivative of $\Delta G$.
In the other term
$\gamma\cdot\partial Y=0$ and
$\gamma\cdot\partial W=-2Y$. Consequently the continuum
residues satisfy
$$
     s_1=0,\qquad s_2'=-2c_2,\qquad
     s_2'\tau_1-s_1\tau_2'=-2c_2\tau_1>0 .                           \tag{5}
$$
Primes are mass derivatives, taken in the physical units
of Ward (8). All right sides of (4)–(5) concern the
fixed-regulator weak-coupling residue after passing to the
continuum kernels, never an interacting Ward identity at
nonzero coupling.

Scale $y_4$ to one. The ratio $y_4/\ell$ lies in $(0,1/3]$
for both choices. On every compact subinterval, (4) gives
strict signs and continuity. At zero the smooth image
bounds in Ward (5) give, after multiplying $c_2$ by $y_4^7$
and $\tau_1$ by $y_4^8$, the respective limits
$-72/\pi^4,144/\pi^4$. The mass derivative $\tau_2'$ times
$y_4^7$ remains bounded. Thus after this scaling the
strict product in (5) has a positive lower bound.
The pointwise errors in Ward (5) on the enlarged stencil
are bounded after scaling by $C(a/y_4)^2$. A centered
difference divided by $a/y_4$ costs at most one power.
The same difference of the smooth products has derivative
error bounded by $Ca/y_4$, using their uniform second
derivatives on that stencil. Hence there is a single
$t_*$ such that
$$
 \lim_{g\downarrow0}g^{-4}\partial_m P(0)>0
                   \quad(t\ge t_*,\ N\ge3t).                        \tag{6}
$$
Only the large-$t$ slope is needed on the fitted family.
For nonvanishing of the two original factors themselves
(3) and §3 already include every required $6\mid N$.
## 5. Three distinct coupling families

**Absolute scale on the logarithmic family.** In
[calibrated domains](ward_mass_calibrated_domains.md),
blob **847d363ac6a1bc8c273dcc58bf1f90abe32a4275**,
use the singleton per-site coefficients before the common
$a^4$ weight. As there a hat now means an undivided coefficient
with the common gauge exponential removed. On the collar a
clover color vector has length at most $1/60$. Each row of
$\chi_{\rm cl},S_\mu$ has norm at most $6/60$ and each row
of $T_\mu$ at most $3/60$. The absolute coefficient sum of
the four centered differences is four. The four-term spin
trace and the complementary two-row norm bound one give
total variations at most $1/25,4/25,2/25$ for $c_i,s_i,\tau_i$
respectively. The shifted vacuum is at most one at $m=0$.
Thus the derivative bound $4N(1+N^3)(1+N^4)$ in that note
still works for all three cubatures on $1\le K\le2$ at
$\beta=4\log N/K$, $t=N/3$. Every massless undivided
coefficient is entire in $\beta$ by compact integration.
The two required nonidentities follow from (3) and §3.

At stage $N/6$ use the same ordered rational search for
$\widehat Z,\widehat c_2,\widehat\tau_1$ in the preceding
coupling interval. Use the signed hopping matrix on all four
axes in the Bernstein polynomial and all independent Haar
variables. Its uniform error, the collar enclosures and the
finite Pfaffian polynomials are unchanged. Hence every search
terminates, including the first stage. Use its dyadic
$\eta_N$ below half the least certified distance from zero
and the same closed subinterval radius. This defines one
computable $K_0$ for all $N=6,12,\ldots$ for AP. For the
actual weighted determinant at zero mass this gives
$$
 |\delta_N(0)|\ge a^8\eta_N^2 .
$$
No numerical values of $\eta_N$ are assumed. With $n=6N^4$,
$M_N=2^{2n+2}(1+N^3)^2$ as there, each per-site shifted
reading and the per-site shifted determinant are bounded
by $M_N$ on $|m|\le1/2$. Indeed the complementary coefficient
for $2j$ rows costs at most $2^{n-j}$ times their row norms
since $\|D_m\|\le3/2$, and the trace and difference factors
above suffice. On
$|m|\le r_N=\min(1/4,\eta_N^2/(8M_N))$ Cauchy's estimate
therefore gives
$$
 |\widehat Z|\ge\eta_N/2,\quad
 |\delta_N|\ge a^8\eta_N^2/(2M_N^2),\quad
 |\partial_m\delta_N/\delta_N|
              \le 8M_N/\eta_N^2+16M_N/\eta_N .
$$
Each product has separate integrations. For the complete
responses use [the original derivative](ward_mass_response.md)
blob **bfeb3590a2e32586bb552a71563ea9ea547b0acd**
on each shifted row with its signed weight. Differentiating a
normalized coefficient gives the derivative of its insertion
plus its connected pairing with
$$
 \tfrac12\dot m\,\lambda^T C(1-D)\lambda+
 \tfrac12\dot\beta\sum_{p\ {\rm plaquettes}}\operatorname{Tr}U_p .
$$
For transported rows this differentiates both the map and
all of its direct pair contractions. A reference change
includes the compensating density. These are finite polynomial
identities under each Haar integration, including the higher
saturated degrees. Their differentiated forms apply on their
own regular parameter domains. At $m=0$ the numerator is
identically zero before incurring any finite inverse cost,
so the calibrated domains suffice for the exact-root alternative.

**Fixed bare number across volumes.** In
[fixed distance](fixed_distance_ward_volume.md),
blob **de226220e090f1900c02f9c4ab9d61177ef32bfa**,
retain $a_n=(32\cdot3^n)^{-1}$, $n\ge1$, side $3^j$,
$j\ge0$, and
$$
 \beta_n=\frac3{\pi^2}\log(1/a_n)
                 +\xi\exp[-(32\cdot3^{2n})^8] .
$$
Use (3) for every $3\le t<N/2$ at $N=3^j/a_n$.
The product of the two shifted coefficients has isolated
zeros in $0<\xi<1$. Remove their countable union over
$n,j,t$. This chooses one $\xi$ for all three indices.
In particular $t=(3a_n)^{-1}$ and $t=N/3$ are present.
The reweighting estimate in fixed distance applies to the
two **AP** laws before and after this displacement. Its
link-ball radius uses the same lower bound from the sine
of time momentum. The cost of the normalized reweighting
for each fixed compact test of polynomial microscopic norm
is therefore at most $\exp[-(32\cdot3^{2n})^8/2]$ for $j\le n$
and sufficiently large $n$. Choose the original diagonal
subsequence afresh for AP. There is no passage from one
spin law to the other by a deterministic sign on sites.

**Fitted sequence.** In [the four-direction target](overlap_ap_target_dec25.md)
keep all previously selected weights and add the two
singletons at $1/3$ and $3^i/3$. Take $n_0$ large enough
that $n_0/3\ge t_*$. This is before varying the real target.
At each regulator the three required entire functions are the
two above and $\partial_m(Z^2P)|_{m=0}$ with the common
exponential removed. Nonidentity follows from (3) and (6).
The bare number varies nontrivially and analytically by
[trajectory (5)–(6)](overlap_occupied_trajectory_dec24.md).
Remove the countable union of preimages of their isolated
zeros along with the earlier exclusions. On this one
full-measure target set use
[the charged scalar comparison §4](overlap_ap_ward_dec25.md).
The two kinetic readings can be fixed, the same-chirality
local scalar has the original nonzero response and
$$
    \mathfrak m(0)/a_N=0,\qquad
    \partial_m\mathfrak m(0)=\partial_mP(0)/[-c_2(0)\tau_1(0)]\ne0 .
$$
This is the local conversion of [calibration (3)–(5)](overlap_charged_calibration_dec25.md)
at both original distances, with the **local** weight.
For an absolute scale on the fitted sequence itself, enumerate
the pairs of regulator and distance by $r\ge1$. Use the same
shifted, per-site, undivided readings as for the cubature.
For every integer $h\ge1$ choose for each $r$ the first
$q\ge2$ for which the set where
$\min(\widehat Z,|\widehat c_2|,|\widehat\tau_1|)\le2^{-q}$
has measure at most $2^{-r-h}$ times the length of the fixed
target interval. Such $q$ exists by nonidentity and continuity
of measure from above. Outside the union over $r$ at this
$h$, use $\eta=2^{-q}$ in the per-regulator determinant
and fixed-coupling disk bounds above. For the fixed AP target
interval the excluded fraction is at most $2^{-h}$. Taking
the union of the good sets over $h$ gives full measure.
Thus almost every selected target admits one such $h$ for
the whole family with scales specified in advance for that
$h$. This argument, suggested by /root/folded_review, uses
no effective estimate on the size of an analytic sublevel set.
The full-measure selection does not assert computability of
the target. No cutoff-uniform interacting slope or analytic
radius follows. Neither the bare $K_0$ nor the displaced
logarithmic sequence was substituted for the fitted trajectory.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
