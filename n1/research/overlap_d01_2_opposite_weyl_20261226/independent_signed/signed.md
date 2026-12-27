# A signed estimate on real charts with two opening quartets

Use [opening (1)–(4)](opening.md), [currents (7)–(9)](currents.md) and the [physical convention](README.md). Here is an integrated calculation in the neighborhood of the preceding obstruction. It uses two distinct sign changes. Neither a deterministic estimate for each field nor a bound for the absolute value of an interference term would give both gains.

## 1. The exact coefficient

Use any small link chart about a transverse center from opening. Take a product of a ball about zero in the real matrix $B$ of (2), and a bounded open set in $l$, the remaining real coordinates. The closures are inside a regular chart. The ball uses the quaternionic Hilbert–Schmidt norm. We can take the hard heights outside the small cluster uniformly separated from zero on this closure, with the small heights below $1/2$ and below all hard heights. These choices can depend on $n$. Integrate unused conditional choices to one. A smooth nonnegative weight supported inside the chart can be chosen positive about its center. For current rows in either of the stated stacks this gives a localized part of the true vacuum integral. Gauge averaging the weight gives the same integral for a gauge-invariant observable and preserves its range. We need no coordinate slice for the gauge orbits.

At distinct nonzero singular values write $B=t_1 E_1+t_2 E_2$, $E_i=U_i V_i^*$ rank-one quaternionic partial isometries as in (8), $0<t_1<t_2$. Put
$$
 L_i=F_+(B,l) E_i^\dagger Z_-(B,l),\quad
 A_i=\frac{t_i}{c_i^2} L_i,\qquad
 p_0=c_1^2 c_2^2 p_h ,
                                                                    \tag{11}
$$
where $F_+$ is the actual left restriction and $Z_-$ is the restriction of $C^{-1}G^T$ in the other smooth frame. $G$ denotes the actual right rows. The positive $p_h$ equals the fourth root of the determinant of $D^\dagger D$ off the small projection with identity on it. Retain $T_h$ for the unfiltered hard reading in these rows. All these outside factors are smooth on the compact closure. For fixed partial isometries their derivatives require no derivatives of an internal spectral projection.

Before division, the three integrands, with the Frobenius Hermitian product, are exactly
$$
 \begin{split}
 p_0 A_1 &=p_h t_1 c_2^2 L_1,\\
 p_0\langle A_1,A_2\rangle &=p_h t_1t_2\langle L_1,L_2\rangle,\\
 p_0\langle A_1,T_h\rangle &=p_h t_1 c_2^2\langle L_1,T_h\rangle .
 \end{split}                                                       \tag{12}
$$
For the middle identity at one entry take the centered four columns in the order of the two original complete lines, projecting the first and third to the second quartet and the paired columns to the first quartet. Only $(1,3)(2,4)$ can pair. Its permutation is negative and the complete-line signs multiply to minus. The paired relation then gives the displayed complex cross, before taking real parts. This is the disjoint case of [paired cut (12)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/20cf2742bb4ae8c631640d0029d7f09f6a8c8008/n1/research/overlap_d01_2_opposite_weyl_20261226/independent_resonance/paired_cut.md). For a coincident height the other match also has to be kept. We do not use a disjoint formula there. On the rank-loss strata use the compulsory top with the complement as in the source convention. These exceptional sets have Lebesgue measure zero in the chart by their real polynomial equations in $B$. The disjoint product (12) only evaluates the integral on its regular part.

## 2. Exact angular cancellation

Let $J(B,l)$ include the Haar Jacobian, actual plaquette product, $p_h$, the chart weight and $\mathcal Z^{-1}$. All derivatives below are in the real coordinate $B$, **holding the two angular tensors fixed**. Define $D_n$ to be the integral over $l$ of a common supremum over that ball and all such angular tensors of the norms of the following functions and their first two derivatives,
$$
   J L_i,\qquad J\langle L_1,L_2\rangle,\qquad
   J\langle L_i,T_h\rangle,\qquad i=1,2.                            \tag{13}
$$
This is finite on the stated chart. A smooth spectator may be included here with its derivatives. Additional bounded factors depending on $l,t_1,t_2$ alone, including arbitrary cuts and height signs, need no derivatives. Arbitrary observations distinguishing the angular flips are excluded unless included in (13) with the requisite regularity. Hard and small frames are smooth by the external gap. No uniform derivative statement about auxiliary histories is being assumed.

Use any restriction $0<t_1\le u,\ t_1<t_2\le v$ inside the ball, $u\le v$, measurable in the two sizes and $l$, with an additional multiplier of modulus at most one in those variables. The norm of the **integral**, with weight and vacuum normalization, of **each** of $A_1,A_2,\langle A_1,A_2\rangle,\langle A_i,T_h\rangle$ is at most
$$
                       C D_n\,u^6 v^{14}.                         \tag{14}
$$
With absolute values inside, the elementary bounds for $A_1$ and the two-quartet cross instead have respective powers $u^5 v^{14}$ and $u^5 v^{13}$. The constants in these polynomial bounds apart from $D_n$ are numerical up to fixed output dimensions.

Indeed Lebesgue measure on $M_2(\mathbb H)$ disintegrates at ordered distinct positive singular values into invariant angular probability and
$$
                 C t_1^3 t_2^3(t_2^2-t_1^2)^4\,dt_1dt_2 .         \tag{15}
$$
For a direct Jacobian proof take the differential of $U\operatorname{diag}(t_i)V^*$ at the real diagonal. The two real diagonal entries are size variations. The three imaginary components on each diagonal come from differences of the two diagonal infinitesimal rotations, giving $t_i^3$ after removing the common stabilizer. Off diagonal let $x,y$ be the two upper quaternionic entries of the independent skew-Hermitian velocities. The upper and the negative adjoint lower entries of the result are $t_2 x-t_1 y,\ t_1 x-t_2 y$. Their real determinant in modulus is $(t_2^2-t_1^2)^4$. Left and right invariance and compactness give the fixed constant. In particular changing the sign of either $E_i$ separately preserves angular probability. These are changes of integration variables, with the **full** noninvariant density kept in (13).

For the first and third expressions of (12) and their reversals in $i$, average over the $i$ sign. The remaining smooth factor enters by a half difference, bounded by $t_i$ times the first derivative supremum because $L_i$ has its explicit sign outside the difference. For the cross use both signs. With $f(B)=J(B,l)\langle L_1(B;E_1),L_2(B;E_2)\rangle$, the expression after factoring out $t_1t_2$ is
$$
   \frac14\sum_{\sigma,\tau=\pm1}\sigma\tau
                   f(\sigma t_1E_1+\tau t_2E_2).
$$
The rectangle lies in the ball by orthogonality. Two applications of the fundamental theorem of calculus bound this by $t_1t_2\sup\|D_B^2 f\|$. This is a signed cancellation even for the matrices whose interference in (9) is large and negative at particular angles. Since $c_i^2\le 2t_i^2$, every case has now gained a common $t_1^2t_2^2$. Use $(t_2^2-t_1^2)^4\le t_2^8$ in (15) and integrate. Dropping the differences gives the asserted absolute bounds.

## 3. Low and intermediate windows

The difference in powers can actually be seen on the strict good region. Use a nonnegative smooth weight in the chart of (9), strictly positive about the center. Restrict to $0.70u<t_1<0.80u$ and $2.9u<t_2<3.1u$ with $u=a\delta$. For all sufficiently small $u$ at fixed $n$ the first height is low and the second is above $2u$. On a small angular neighborhood of (7) and a fixed smaller open set of $l$ about $l_0$, the real part of $\langle L_1,L_2\rangle$ is bounded above by a strictly negative constant by continuity. Flipping the second partial isometry gives the opposite strict bound near the opposite angle, since at $B=0$ the outside factors are unchanged. The chart density $J$ is bounded below on both pieces after shrinking them. Thus **each** positive and negative part of the real two-quartet interference has vacuum integral $\asymp_n u^{18}$ on this radial restriction, by (12) and (15). Their difference is $O_n(u^{20})$ by (14) on the entire angular orbit. Adding the hard complementary term does not change these orders, since its absolute contribution is $O_n(u^{19})$ and its signed one $O_n(u^{20})$. The same comparison works for the far sum of §2 of currents by expanding into the four separated lobe crosses. This is a fixed-cutoff statement about the specified smooth localization.

For the sharp physical cut $c\le a\delta$ use $u=a\delta$ as an upper bound for its $t$ endpoint. In the split region $c_1\le a\delta<c_2$ the signed low versus complement cross is exactly the sum of the last two tests in (12). Where both are below the cut, the complement contains only the hard part and the two low readings add. The same integral estimate for the first moment applies to deterministic smooth masks supported through $2a\delta$ with $u=2a\delta$. If a smooth mask and its complement overlap, their squared cross has an additional same-height term. The two-sign gain of (14) for a distinct-height cross does not apply to that term. The sign changes also do not estimate the negative part of a cross.

In these localized integrals the high summation of Separation (3) can be retained with its original error for the unmodified current pair. For example the complementary **first moment** is the complete localized moment minus the low term. Subtract the summed smooth high supplier from that remainder. On the restricted chart no pole remains in the undivided cross or low reading. At fixed cutoff the shrinking neighborhood thus contributes no point mass from these two opening quartets. This does not exchange the two limits.

For clarity, a quantitative cost at the physical scale follows from (14). Suppose one uses a nonnegative partition into such charts and restricts the second size to $t_2\le aR_N$. The estimate for the signed low and the stated signed cross on this part is
$$
       C\delta^6\, a^{20} R_N^{14}\sum_{\rm charts}D_n .           \tag{16}
$$
A bounded last factor including $a^{20}R_N^{14}$ would suffice there, for example with the original smooth upper radius $R_N=2\beta(1+\log\beta)^2$. There is **no** such summed derivative bound proved here. In particular the centers in opening §3 were obtained by an existence argument. Their chart widths, conditioning and masses have no cutoff-independent lower bounds in that argument. Configurations with a single soft quartet and no comparable second opening, additional uncontrolled small heights, or a failure of rank 16 or of the needed chart estimates require separate control. Contributions with the second size beyond the designated radius cannot be dropped by a bound for just one height. Identification of a possible bottom atom in the cutoff limit, the remaining intermediate matching and the full auxiliary family are still open.
