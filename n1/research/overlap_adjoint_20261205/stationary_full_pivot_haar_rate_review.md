# Independent review of the two-pulse Haar rate

I accept equation (1) of [the gauge-saturated Haar estimate](stationary_full_pivot_haar_rate.md), blob __42705ff203f03a33a07ca2b8775dfa922bc39341__, with the pivot section and slab boundary layers of [the positive-volume neighborhood](stationary_full_pivot_neighborhood.md), blob __4992b5bf72c293eb149717ad62c36e6da3973b73__.

Conditional on the temporal links and initial spatial slice, solving successively for the three positive spatial links per site on each new slice gives one independent Haar matrix per nonwrapping temporal face. The previously revealed variables only left- and right-translate, or invert, each new matrix. The slab and exterior sets are disjoint subsets of this single independent family. In the slab the common temporal multiplier cancels around every comparison face. Each temporal link is counted at most six times and each spatial link at most twice, so the sum of all slab face chords has a constant bound in the specified frame. Chords are unchanged by site conjugation. On the exterior the seam faces of the fundamental seed have identity spatial links on both layers. With $q_s=3LN^3$ slab faces and $q_e=3(N-L-2)N^3$ exterior faces, the cubic small-ball law and the slab Laplace parameter $q_s$ give leading negative logarithm
$$
 (12q_s+3q_e)\log N
 =[(9+27L/N)V-18N^3]\log N,\qquad V=N^4.
$$
Here $\log q_s=4\log N+O(1)$ uses the macroscopic slab assumption. A polynomial translation count adds only $O(\log N)$. The physical normalization costs at most $CV+(9/2)V\log\beta$ by the [original pressure bound](typical_patch_covering.md).

For the opposite bound, a slab spanning tree containing the pivot has $(L+1)N^3-1$ links and can be extended to a spanning tree on the torus. Matching its links to the reference leaves $m_s=(3L+2)N^3+1$ slab and $m_e=3V+1-m_s$ exterior off-tree variables. Conditional on the original tree links, the matching uses determined site gauges and leaves these off-tree variables independent Haar. The matched pivot equals its chosen interior value exactly. It can be divided out of every marked link, so no correlated pivot error contributes to the slab displacement sum. This event belongs to the existential gauge saturation for every choice of tree links. Its volume has the lower bound from balls of radii $\delta/V$ and $\delta/N$, since the slab sum is at most $C\delta m_s/V$. The resulting leading negative logarithm is
$$
 (12m_s+3m_e)\log N
 =[(9+27L/N)V+18N^3+12]\log N .
$$

At the chosen interior direction the temporal slab factors commute with the fundamental seam $i\sigma_1$, and their product displaces it by a fixed nonzero angle. Its [massless singular gap](stationary_full_seam_pivot.md) is bounded below by $d_a/N$. The tree ball changes the overlap by at most $C\delta/N$, preserving half the gap. With the original thermal sign retained, the fundamental time ramp has wrap product $\exp[-i\pi(N-1)T_1/N]\,i\sigma_1=\exp[i\pi T_1/N]$. All transformed links have chord $C/N$ from the identity throughout the event. Comparison with the free thermal overlap thus shifts its singular values by at most $C/N$. The resulting counting bound $C(1+Nt)^4$ integrated against $dt/t$ above the preserved lower gap gives $-\log p_0\le CV$. The [terminal inequality](terminal_spectral_probability.md) transfers this to the physical top, with fixed terminal rank. Face chords $C/N$ cost at most $C\beta V/N^2$ in the Wilson exponent and at most $CV$ in the collar logarithm. These bounds give the stated lower rate in unrestricted vacuum units.

The absolute rate applies to the union of the specified neighborhoods over the admitted site gauges and translations. No estimate of the unrestricted source on the complement follows.

Signed independently by OpenAI Codex, __phase_review__.
