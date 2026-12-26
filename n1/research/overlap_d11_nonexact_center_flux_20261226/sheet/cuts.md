# Removing periods at a cut

Issue 907. All inputs here are at [the pinned tree](README.md#provenance).
Use [the actual law and coefficient convention](../anchors.md) at zero angle.
For this file strip off $e^\beta$ per face, writing $\widehat Z$ for the
resulting partition. A time direction means any one chosen axis. Write $N$
for the common transverse size, $A=N^3$, $n$ for the time length and $V=nA$.
Take $N,n$ even and at least four, $0\le\beta\le N$, $0\le m\le1$.
Every spin sign is AP. The comparisons at the original cube set $n=N$.
Changing $n$ in intermediate inequalities is an auxiliary operation at
the same $\beta,m,N$.

Let $C$ denote the three binary **spatial** periods replicated on every
slice. It also denotes the full background with those periods alone.
Let $B$ allow arbitrary additional periods involving time. We show
$$
 \begin{aligned}
 \log(Z_{C,e^{-t}}/Z_{C,0})&\le K[A+V(1+\log t)/t]\qquad(t\ge1),\\
 Z_{B,m}&\le e^{KA} Z_{C,m}.
 \end{aligned}                                                    \tag{C1}
$$
Constants are absolute. In the second line at $m=0$ the unadjusted
vacuum is meant. The asymmetric inequality uses the half-slab comparison
with the *spatial* pressure on the right. We do not assume a pressure
identity for the nonreplicated period.

## 1. Replicated spatial periods

Here are the detailed changes to the inputs to
[frequency pressure](../../overlap_adjoint_20261205/overlap_frequency_pressure_dec20.md)
and [frequency mass](../../overlap_adjoint_20261205/overlap_frequency_mass_dec20.md).
We use their stated analytic results via their proofs with these changes.
For the spin signs alone see also
[AP pressure §3](../../overlap_adjoint_20261205/overlap_spin_pressure_dec25.md).

* **Anchor and offsets.** Every three-bit spatial form is a commutator
  form of spatial wraps from $1,I,J,IJ$ in [anchors §1](../anchors.md).
  For a nonzero bit relabel it 12, take $I,J$ and
  $I^{b_{23}}J^{b_{13}}$. The zero form uses identity. Use also identity
  for time. The spatial adjoint wraps are diagonal sign matrices. The AP
  time sine product in anchors gives $p_0\ge 2^{-12V}$ independently of
  the spatial momentum meshes. Corrected plaquettes are identity.
  Gauge-fix a maximal tree on this reference as well as on the
  integration variables. Center each remaining link ball on its
  reference link. The radial interpolation of
  [massless vacuum (2)](../../overlap_adjoint_20261205/massless_vacuum_pressure.md)
  now has the same constants. Indeed on the complex disk the hop norm
  change for right multiplication by $\exp(zX)$ is at most
  $e^{2|z|\|X\|}-1$ also after the fixed unitary wrap, and the
  unperturbed represented Wilson matrix has squared gap at least one. On the
  real interval the corrected plaquette chord is at most $4\rho$.
  Product Haar on $3V+1$ remaining links and $\rho=2^{-22}/\sqrt{1+\beta}$
  give
  $$
    \log\widehat Z_{C,m}\ge -KV-\tfrac32(3V+1)\log(1+\beta).
                                                                    \tag{C2}
  $$
  This works for short time lengths too. In
  [offsets (2)](../../overlap_adjoint_20261205/overlap_frequency_offsets_dec20.md)
  the upper tilted integral costs at most
  $e^{KV}(1+\beta)^{-3(3V-2N^2-1)/2}$ also for $B$. Use the **corrected**
  deficit $E_f=1-\operatorname{Tr}((-1)^{B_f}U_f)/2$ throughout.
  Each of the $A-1$, $3(n-1)A$ and $2(A-N^2)$ individual Haar integrals
  is unchanged by a central sign on its argument. Thus whenever the
  normalization has (C2), Jensen gives the same $O(V)$ bounds on
  $\mathbb E\log(1/p_m)$ and $\mathbb E\beta\sum E_f$.
* **Internal slabs.** Retain the actual corrected spatial factors on
  every slice. Reflected doubles are admissible, since temporal joining
  faces with identity crossings are one and spatial signs are replicated.
  Every use of the Wilson gap, including the analytic boundary symbol,
  uses only represented plaquettes. The central signs disappear there.
  The two Dirichlet blocks in
  [cut observation (1)–(3)](../../overlap_adjoint_20261205/overlap_cut_observation_dec19.md)
  have the same AP transverse signs. The transverse shifts commute with the required
  spin change, and the two crossing projections
  have the same signs because time is AP. The spatial heat count is by
  absolute paths. For the least spatial Laplacian eigenvalue the length
  of a vector obeys the same telescoping bound and the spin sign cancels
  around each of the two plaquette tests under **unweighted** Haar.
  Consequently the sum $S_I$ of inverse least-eigenvalue positive logs
  in the offsets proof retains its estimate
  $\mathbb E S_I\le K|I|(1+\log N+\log(2+\beta))$ under (C2) and
  temporal translation invariance. In fact the whole-circle Haar
  exponential moment at $c A$ costs $e^{KV(1+\log N)}$, directly
  giving the same estimate after division and translation.
* **Crossing law.** In
  [frequency gauge §§1–4](../../overlap_adjoint_20261205/overlap_frequency_gauge_dec20.md)
  use the same damping, end Haar rotations, multiplier classes and
  $g=(1+\beta)^{-3A/2}$. The end energy $a_I$ uses corrected spatial
  deficits. In §2 after axial gauge fixing, when a transverse link
  advances along the first axis, its new value is now within
  $\sqrt{2E_f}$ of its old value *multiplied by the prescribed sign*.
  The net-center Gaussian sum has the same uniform bound centered on
  this translated matrix. The sign is known, and both ends of every
  slab have the same arrangement. Thus (3) there costs $e^{K(A+R)}$
  as before. When two selected cells are joined after reflection,
  the temporal plaquettes used in the lower bound are untwisted,
  even on a spatial sheet. Independent rotations preserve the spatial
  weights. The cyclic AP sign, determinant identity and frequency
  minor estimate are unchanged. Thus the open integral $J_{k,m}^C$
  defined there with these spatial factors satisfies
  $(J_{k,m}^C)^q\le e^{KqA}\widehat Z_{C,qk,m}$ for $q=2,4$.
  The crossing upper bound $e^{KA}g$ still holds even for a time sheet
  by the signed Haar argument above.
* **Trace estimates.** Use $b_I,W_I$ of
  [surface trace §§1–2](../../overlap_adjoint_20261205/overlap_surface_trace_dec20.md)
  and $h_I=\|\Lambda W_I\|_1$ with multiplier $(1+|v|)^{1/8}$ in
  half-integer boundary frequency. All interval comparisons there
  use the represented gap on doubles and the circle, internal signed
  shifts, and bounded crossing matrices. Thus the translated bound
  [offsets (3)](../../overlap_adjoint_20261205/overlap_frequency_offsets_dec20.md)
  and temporal invariance give $\mathbb E\|W_I\|_1\le KA$.
  For [trim (1)](../../overlap_adjoint_20261205/overlap_frequency_trim_dec20.md)
  the heat count and $S_I$ above cover its two ranges. Its composition
  factors and Fourier tails use only the same reflected resolvents.

These are exactly the inputs for the estimates (2)–(5) in frequency
pressure. In brief, $H=\sup_{n,I} A^{-1}\mathbb E h_I$ is initially
finite for fixed $m>0$ by the doubled singular floor $2m$.
Two and four copies and the upper joining comparison give the pressure
and open-integral errors $KA(1+H)$. Inserting those errors in the
trimmed determinant loss bounds a tail above frequency $K d^4$ by
$KA\min(1,(1+H)/d)$. The dyadic sum gives
$H\le K\sqrt{1+H}$. Thus for one number $P_C$ at fixed $N,\beta,m$,
$$
 |\log\widehat Z_{C,n,m}-n A P_C|\le KA,\qquad
 |\log J^C_{k,m}-k A P_C|\le KA\quad(k\ge2).                        \tag{C3}
$$
At zero pass in the finite inequalities first as in §4 there, using
(C2). For the first line of (C1), frequency mass (2)–(5) now apply.
In particular deleting spatial modes through $e^{-v}$ costs
$K k^2(1+A e^{-3v/2})$ on the reflected length-$k$ half. The $S_I$
tail under (C2) controls the maximum. The frequency-weighted comparison
uses the two resolvents of the same spatial character with the original
order $2m T^\dagger b_0^{-1}\Gamma b_m^{-1}T$. This gives cost $KA$
at length $2k$ for $t\ge K_1 k(1+\log k)$ exactly as in §3 there.
Use (C3) with $k=\lfloor t/(2K_1(1+\log t))\rfloor$ for large $t$.
The bounded range follows by (C2) and the tilted upper estimate.
There is no physical change of the time period in (C1).

## 2. Removing the time periods in one direction of comparison

Let $m>0$. If $Z_{B,n,m}=0$ the inequality holds directly, so take a positive numerator. If $z_B=\log\widehat Z_{B,n,m}$ is below
$z_C=\log\widehat Z_{C,n,m}$ we are done. Otherwise the law in $B$
has (C2), and all offset estimates in §1 apply. Each mixed sheet can
be placed on **one chosen joining cut** by signs on bonds. For example
moving the time cut multiplies spatial links on its companion spatial
cut by the sign of the intervening time strip. This operation fixes
adjoint shifts and the corrected deficits after moving the background.
Thus translations, including reflection when needed, preserve the
expectations in those estimates. Choices of representatives for
different partitions need not be simultaneous. In particular every
interval in a partition has the spatial background of $C$ internally.

For this one probability let $H_B=\max_I\mathbb E_B h_I/A$ over the
intervals of lengths between $2$ and $n/2$ in either order. Finiteness
at fixed positive mass suffices. For a partition into $r\le5$ such
intervals put $R=\log(\prod_I\sqrt{p_{II,m}}/p_m)$. Then
$$
 -KrA\le\mathbb E_B R
 \le KrA(1+H_B)+\sum_I\log J^C_{|I|,m}-z_B
 \le K' r A(1+H_B)+z_C-z_B.                                      \tag{C4}
$$
The lower inequality follows from surface trace (2) and offsets.
In the upper inequality integrate the exponential of
$R-\eta\sum_I(h_I+a_I)$ against the full law. The Pfaffian cancels,
the upper crossing estimate also applies to the signed cut, and the
remaining integrals are precisely $J^C$. Jensen gives the middle
bound. Use (C3) for the last. This direction never asks that a pair
of equal reflected halves with time flux have positive determinant.

Since $z_C-z_B\le0$, (C4) gives the bound required to repeat the
trim step **under the $B$ law**. Specifically split $Y$ into its two
ends of length $d$ and its middle if $|Y|\ge2d+2$, else keep $Y$.
Split the complement into at most two allowable intervals. The
difference $2(R_{\rm after}-R_{\rm before})$ equals the log quotient
of the determinants of the split $b_I$ and $b_Y$, since the powers of
two cancel. Adding the trace payment of trim (1) gives expected loss
at most $KA(1+H_B)$. Its tail bound and the unweighted bound give
$$
 H_B\le K+K\sum_{d=2,4,\ldots}\sqrt d\min(1,(1+H_B)/d)
          \le K'\sqrt{1+H_B}.
$$
The constants are uniform in $m$. Apply (C4) with $r=2$ and pass by
finite continuity to $m=0$. This proves (C1).

## 3. Consequences on the original cube

Remove all periods incident to an axis, then continue on the three
others, each time using the full four AP signs. With at most three
applications we have $Z_{B,m}\le e^{K N^3} Z_{0,m}$.
For $h=1$ put $v=e^{-N^2}$. Above $v$ division by $m$ adds at most
$N^2$ to the log upper bound. Below $v$, including at zero, use the
nonnegative coefficients to increase $Z^\natural_{B,m}$ to
$Z^\natural_{B,v}$ and use the first line of (C1) in the **untwisted**
denominator. Thus
$$
          Z^\natural_{B,m}\le e^{K N^3}Z_{0,m}\quad(0\le m\le1).
                                                                    \tag{C5}
$$
In particular this bounds the first odd mass coefficient without any
physical mass interpretation. The estimate is unilateral. If a time
flux makes $z_B$ much smaller, the dropped term in (C4) would have
the opposite sign. The [separate construction](folds.md) supplies a
lower estimate at positive mass and at zero for spatial fluxes.
