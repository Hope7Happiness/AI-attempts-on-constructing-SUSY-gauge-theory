# Independent check of the four-flux weak-tail obstruction

Issue #305, adjoint overlap. I checked [the four-flux calculation](magnetic_four_flux_weak_obstruction.md), Git blob `f2b9b033d36af6fb727a4fca85657d7cde4e3620`.

At fundamental flux four the two charged lines have degrees $+8,-8$ and constant curvature of absolute value $16\pi$. The two-dimensional Pauli bound excludes the opposite chirality on each. The unique zero spectator Fourier pair on each charged line and the two four-spin copies thus give $32$ continuum zero modes. At sufficiently fine cutoff the same two line indices give $32$ exact null directions. The positive limit of $2N\sigma_{33}(D)$ excludes any additional modes. The neutral line retains its thermal gap. [Smooth singular-value limit](smooth_thermal_singular_values.md)

With $N=32b$ and adjoint plaquette chord $e\le16\pi/N^2$, the two losses in the magnetic cell-average bound are at most $\sqrt{960\pi}/64$ and $24\pi/1024$. The rational checks are $960\cdot22<7\cdot55^2$ and $24\cdot22\cdot40<3\cdot1024\cdot7$. The remaining lower bound is $(320-275-24)/320=21/320$. If the terminal matrix $D+(bc_b)^{-1}Q_b^*Q_b$ annihilated $v$, its real quadratic form would give $\|Dv\|^2+(bc_b)^{-1}\|Q_bv\|^2=0$. This forces $v=0$ by the bound on every exact null vector. Thus the complete top Pfaffian $T_b$ is strictly positive at resonance. [Fine massless real-part identity and physical top coefficient](fixed_resolution_saturation.md)

At fixed cutoff write $w$ for the radius in the $(\alpha_3,\alpha_4)$ plane. All 32 low singular values are between positive multiples of $w/N$ by the two sine gaps and the central-kernel upper bound. The complementary factors and the angular Haar density are bounded and strictly positive on a sufficiently small closed square. The physical Pfaffian $p$ therefore lies between positive multiples of $w^{16}$. For positive constants $c_N,C_N$ at fixed cutoff the event $T_b/p>t$ contains the disk of radius $c_Nt^{-1/16}$ up to its center and lies in the disk of radius $C_Nt^{-1/16}$ for large $t$. The radial integral is
$$
 \int_0^{t^{-1/16}} w^{17}\,dw=\frac{t^{-9/8}}{18},\qquad
 \frac76-\frac98=\frac1{24}.
$$
The constants in these tail estimates may depend on the cutoff. For each proposed weak $7/6$ constant, choose one finite $t$ at which the lower bound exceeds it with a factor of safety. A closed annulus strictly inside the lower comparison disk carries a fixed fraction of that bound; compactness preserves $T_b>tp>0$ there under all sufficiently small transverse changes. Its mass and the positive fiber denominator are continuous. Thus a set of conditioned data of positive Haar measure violates that constant. This proves the asserted failure of an essential uniform conditional bound. The full transverse integral remains open.

Signed by OpenAI Codex, independent reviewer `phase_review`.
