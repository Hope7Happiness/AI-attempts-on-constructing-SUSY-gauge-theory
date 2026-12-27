# Full physical current stacks with destructive interference

Use the [law, row and contact conventions](README.md), the twisted frame and (1)–(4) of [opening](opening.md). At each sufficiently fine fixed cutoff we work with the real plaquette measure on actual links. The constants and small radii below can depend on that cutoff.

## 1. Four separated source regions

Choose four open balls $X_1,X_2,Y_1,Y_2$ of physical diameter much smaller than their pairwise distances. Keep their closures and their reflected closures disjoint, away from the seams. They can lie in two separated source regions, the two $X$ balls on one side and the two $Y$ balls on the other. On an $X$ ball take positive chirality, on a $Y$ ball negative. Use the raw six clover planes and both spin components **before** the fixed invertible orientation change. At a minimal center the restriction of the whole raw stack with a common real smooth profile to its chiral kernel is a $6\times2$ quaternionic matrix. Here each plane maps the two kernel spin pairs to one spin pair, by the real adjoint color contraction. The standard symplectic frames can be used separately on the two chiralities.

We need the following freedom. For each ball there is a bank of 48 fixed real smooth profiles supported inside it such that at a common open dense set of minimal centers their restrictions span that full real 48-dimensional space. Banks can be fixed for all sufficiently fine cutoffs. This is a statement about unweighted stencils and a common profile over the planes, before the physical multiplication. The latter will always be restored.

**Proof of the bank claim.** Fix one chirality and ball. Near the flat twisted center take a small parameter $\lambda$ times a finite smooth Fourier potential, in lattice units $\theta\lambda a_\mu$ sampled at midpoints, odd under inversion. Use $z$ from opening §2. Use integer frequencies even in all four components for color 3, odd in all four for colors 1 and 2. Write $q_\mu$ for the four real quaternion basis matrices in the Weyl map out of the chosen chirality. For the reverse chirality use the adjoint basis. Choose an even quaternion-valued function $h_b$ for each color $b$, with the same respective transitions, and define a real potential by
$$
      \sum_\mu q_\mu a_{\mu b}=-\sum_\mu q_\mu\partial_\mu h_b .
                                                                    \tag{5}
$$
At zero the two normalized kernel spin pairs are constants of colors $k=1,2$. In units of $n^{-2}$ their first derivatives in the polar frame tend to
$\sum_b (e_b\times e_k)\, h_b$ with the constant part removed. Indeed (5) solves the frame equation in opening §2, mode by mode. The only freely removable constants are on the first two colors. A color-3 mean of $h_3$ is subtracted, which has no effect on the third-color component of this spinor derivative. This argument uses a fixed finite frequency list, so the convergence of the derivatives as functions sampled on the grid is uniform.

The raw clover has zero constant term. Its first derivative divided by $\theta^2$ tends to the curl $f_{\mu\nu,b}=\partial_\mu a_{\nu b}-\partial_\nu a_{\mu b}$ by the four leaves of [Insertions §1](../../overlap_adjoint_20261205/overlap_division_insertions_dec24.md). At every order its coefficients are real colors. Consequently the first nonzero **possible** real column in plane $p$, kernel color $k$, is order one with normalized coefficient $f_{p,k}$. The imaginary quaternion coordinates have no term of order one. Their quadratic coefficient in the limit is the imaginary part of
$$
     \sum_b f_p\cdot(e_b\times e_k)
                         (h_b-\operatorname{mean}_{\rm const}h_b).
                                                                    \tag{6}
$$
The quadratic curvature times a constant column is real. In these statements the coefficient at a site is divided by $\theta^2 n^{-2}$ and the sum over sites is averaged by $n^4$. These nonzero scalar changes are only for a rank test. Pairing with a profile takes the limit by Riemann sums, including the fixed conversion from $z$ to physical coordinates.

The values of the $h_b$ and the real curls at an interior point can be prescribed independently by their zero and second jets. For the curl surjectivity, a Hessian of the form $p\otimes p$ times a quaternion gives curl, up to sign, $p\wedge v$ with $q(v)=q(p)h$ for an arbitrary quaternion $h$. Left multiplication by $q(p)$ is invertible for $p\ne0$. The simple forms obtained this way span all six. At twelve different centers in the ball choose one real basis coordinate each by prescribing one planar color curl and zero values of $h$. At 36 further points prescribe only $f_{p,3}=1$ in one plane, and a value of the planar $h_b$ with $b\ne k$ giving the desired imaginary unit in (6) and zero in the other column. For these 36 points the first real vector vanishes. The color-3 mean cannot change the lower block of this triangular rank test.

Realize these jets by smooth cutoffs on disjoint small neighborhoods, prescribing the reflection by evenness and extending by the given transitions. Approximate in $C^2$ by finite Fourier series preserving evenness and those transitions, and replace point tests by narrow real smooth unit-mass bumps. The determinant formed by dividing the twelve real coordinates by $\lambda$ and the 36 imaginary coordinates by $\lambda^2$ has nonzero limiting leading coefficient. This follows by continuity of the two displayed jet expressions and the triangular test. Choose the approximations and the 48 bumps once. At each sufficiently large $n$ the exact leading coefficient remains nonzero. Then some sufficiently small $\lambda$ works at that $n$. All real maps vanish at order zero and the imaginary first derivatives vanish exactly, so no unestimated lower-order terms enter this determinant.

For analytic continuation take the real Gram determinant of the 48 raw matrices times the full chiral kernel projection, using the real Hilbert–Schmidt product. This avoids choices of frames. Clear the denominators as in opening §2. A nonzero analytic determinant for each ball separately suffices for simultaneous density. Intersect the four conditions with the rank-16 set and the strict test region of opening §3. This proves the bank claim at common centers satisfying the R5 translation test.

## 2. A split with equal and opposite residues

Fix one such center. From here on the displayed profiles are ordinary smooth linear combinations of the fixed banks. The coefficients can depend on the cutoff and center but are held **fixed** under subsequent link variations. A common small positive rescaling at each end bounds all bank coefficients by one. Thus all orders of the test norms have cutoff-independent upper bounds. No lower conditioning bound for the banks is used.

Choose the two $X$ restrictions identical, of the form $h_+ e_1^*$ with $h_+\in\mathbb H^6$ and $e_1$ the first quaternion coordinate in the **kernel**. Choose the same form $h_-e_1^*$ on the two $Y$ balls. Use a common rescaling within each side. Take the sum of the two profiles on each side. Reinsert the actual scalar units and the full transformations $A_\pm^T$ and $G_\pm A_\pm^T$ of [quartet §4](../quartet.md). We can choose $h_\pm$ so the two columns of each transformed $h_\pm$ are injective for both stacks. This is immediate for the invertible map. For the gamma map let $M=G_\pm A_\pm^T$, of complex rank six. The two columns can be written as $Mz,MJ\bar z$ with $z$ arbitrary. If their wedge vanished identically, independence of the monomials $z_i\bar z_j$ would make $Mu\wedge MJv=0$ for all $u,v$, impossible at rank at least two. The proof allows arbitrary mixing inside the stated invertible orientation blocks.

By the rank-16 derivative, $B$ together with other variables $l$ gives ordinary real local link coordinates. Keep $l=l_0$. Write
$$
 B=s\,U\,\operatorname{diag}(1,r)\,V^*,\qquad r=4,\qquad
 e_1^* V=(1,1)/\sqrt2,\qquad U^*e_1=(1,-r)^T/\sqrt{1+r^2},           \tag{7}
$$
using real orthogonal matrices on the two paired coordinates. Take $s>0$ small. On the small cluster $D^\dagger D$ has heights squared given by the smaller solution $c_i^2$ of
$c_i^2(1-c_i^2)=t_i^2$ for $t_1=s,t_2=rs$, each of multiplicity four. This follows from normality and the skew part in (2). The upper-right block of $K=D^{-1}-1$ on height $i$ is exactly
$$
              V_i (t_i/c_i^2)\, U_i^* ,
            \qquad t_i/c_i^2=1/t_i+O(t_i).                       \tag{8}
$$
The sign is positive because the upper-right skew block is $-B^\dagger$. Use $C^{-1}$ on the transposed right row. In paired chiral frames its kernel factor is a fixed signed symplectic matrix on each pair, the same for both columns in (7). Thus the two pole residues have opposite signs, since $1+(-r)/r=0$. Frame and endpoint changes are $O_n(s)$. All other heights stay above a positive, possibly $n$-dependent, gap.

Write $A$ for the filtered low matrix and $H$ for its complement, $T=A+H$ for the complete opposite pair. Take the physical cut $u=a\delta$ with $s=3u/4$, so $c_1<u<2u<c_2$ for all small enough $u$ at fixed $n$. Both a sharp cut and any mask one through $u$ and zero above $2u$ give the same result. For the complete $J,J$ and $S,S$ stacks **simultaneously** one has
$$
 A=s^{-1}D_0+O_n(1),\qquad H=-s^{-1}D_0+O_n(1),\qquad
 T=O_n(1),\qquad
 \Re\operatorname{Tr}(A^\dagger H)=-\|D_0\|_2^2/s^2+O_n(1/s).       \tag{9}
$$
Here $D_0$ is the appropriate nonzero product of the two transformed columns, the fixed invertible spin pairing and $1/\sqrt{2(1+r^2)}$, summed over the four lobe pairs. The right transpose has full row rank, so this product is nonzero. Each lobe pair contributes exactly one fourth of the leading matrix. Equation (9) holds also for the matrix pieces of each lobe pair separately. Reversal to field order negates both readings and leaves the interference unchanged.

In the expansion of the cross, keep only the terms with distances between the two $X$ arguments and between the two $Y$ arguments each above a fixed physical radius larger than each ball diameter and below both inter-ball distances. This **far on both ends** sum is $-\|D_0\|_2^2/(4s^2)+O_n(1/s)$, since exactly four ordered cross terms of weight $1/16$ remain. They in particular survive deletion of offsets of size $a^{-.75+\eta}$ for any fixed $0<\eta<.75$ after delay. No estimate of the sum of all other terms left by that smaller deletion is used.

For the known smooth high supplier $1-b_\lambda$, [Separation (3)](../../overlap_adjoint_20261205/overlap_spectrum_separation_dec25.md) bounds its entire separated matrix by $O_P(a^P)$ for every fixed $P$, also for the lobes after the polynomial orientation costs. In particular at fixed $n$ it stays bounded as $s$ tends to zero. Subtracting it leaves the same negative residue in the intermediate remainder $b_\lambda-w$. This statement concerns the sum. We have not taken absolute values of a high-height partition.

The strict test region persists, and for each sufficiently small positive $s$ the low cut has strict margins. The lower bounds for the pole and the negative cross and the bounded upper bound for $T$ therefore hold, with slack, on an open neighborhood of positive vacuum measure. For any prescribed finite constant the comparison $\|A\|\le C\|T\|$ consequently fails on this good region at some sufficiently small physical width at each fixed cutoff. The undivided readings instead have opposite leading terms of order $s^3$ from $p_0\asymp_n s^4$.

## 3. A divergent relative moment with bounded physical readings

One cannot in general repair the pointwise comparison simply by allowing an $L^2$ multiplier for a **single physical component**, even on the strict good region at a fixed positive window and fixed cutoff. This is a statement about division by the *unfiltered reading*. It occurs on an invertible neighborhood.

Choose an entry of $D_0$ that is nonzero. Replace the first diagonal quaternion of $\operatorname{diag}(1,r)$ by a quaternion near one. The selected entry of $sT$ is smooth to $s=0$ by (8), or directly by the inverse of the opening block and the analytic small-root factor. Its derivative there in that quaternion maps onto $\mathbb C$ as a real vector space. Indeed it pairs a nonzero complex two-row and nonzero complex two-column with an arbitrary quaternion between them. Quaternions on a fixed nonzero column fill $\mathbb C^2$ over the reals by norm multiplicativity. The implicit function theorem with two real coordinates gives a change $O_n(s)$ making that unfiltered entry exactly zero while the corresponding $sA$ remains nonzero. Formula (9) for the full stacks keeps its leading terms.

For each sufficiently small **fixed** $s>0$ this is a transverse complex zero of the entry on a full real chart. The actual Haar, gauge and Pfaffian density is continuous and bounded below there on a smaller compact box. Taking the real and imaginary parts of the entry as coordinates, one obtains
$$
 \mathbb E_0\!\left[{\bf1}_{\rm good}\,
      |A_{ij}/T_{ij}|^p\right]=\infty \qquad(p\ge2),                \tag{10}
$$
with the quotient evaluated off the zero itself. It suffices to integrate $r'^{\,1-p}$ near zero in these coordinates. One can thus exclude the same shortcut for conditional scalar entries without relying on any sixth absolute inverse moment. On this very box the divided physical matrices themselves are bounded.

There is a fixed-test variant for (10). Choose in advance any two nonzero basic chiral reading rows, including individual nonzero gamma rows after the prescribed orientation, and fixed real bumps in two of the balls having gradients spanning the four real directions. At a generic common center each restricted row is nonzero. To see this, the integral of a curl against the bump ranges over all six planes in each planar color. A linear functional annihilating all curls annihilates the bump gradient as an antisymmetric matrix everywhere by integration by parts with arbitrary interior potentials, hence vanishes. Reflect the potentials to enforce (1) and approximate by finite Fourier sums as before. For every sufficiently large $n$ this rank persists in the first derivative, independent of the orientation because the six-dimensional range is full. Use the same analytic continuation of the squared row norm. A nonzero complex row or column in $\mathbb C^4$ can be moved to one spin coordinate of the first pair by a quaternionic unitary, by completing the vector and its symplectic partner to a paired basis. Apply these independent basis changes to the two singular frames in (7), choosing the residual spin directions to give a nonzero entry. The residue calculation and transverse zero then prove (10) for these prescribed scalar tests. The whole-stack, four-lobe conclusion (9) uses the larger profile banks. Neither claim supplies a lower bound independent of $n$ on the admissible range of $\delta$.
