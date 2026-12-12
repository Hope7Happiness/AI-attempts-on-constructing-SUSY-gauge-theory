# Four magnetic flux units exclude a uniform weak 7/6 bound over holonomy fibers

Issue #305, C14, adjoint overlap. The original terminal source $T_b$ retains its rank $r=12\cdot32^4$ and all rows on $N=32b$, $b=3^j$. On the index-zero four-flux field at every sufficiently fine fixed cutoff, the two-angle conditional vacuum tail of $T_b/p$ is bounded above and below by positive multiples of $t^{-9/8}$ for all sufficiently large $t$. The constants may depend on the cutoff. In particular the weak $7/6$ estimate of the [three-flux theorem](magnetic_two_angle_source_moment.md) cannot hold with an essential uniform constant over all transverse fields.

Take the [original magnetic links, equations (2)–(3)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/08f110a931964c632b461b592e1fc1d254c34900/n1/research/overlap_adjoint_20261205/magnetic_holonomy_fractional_obstruction.md), now with fundamental plaquette angle $8\pi/N^2$ and transition $\exp(-8\pi i t\sigma_3/N)$ at integer site coordinate $t$. The other faces are flat. The maximum adjoint plaquette chord $e\le16\pi/N^2$ preserves the Wilson gap and the positive gauge collar at sufficiently fine cutoff. The two charged line degrees are $+8,-8$. The two-dimensional Pauli sector with additive curvature $+16\pi$ is strictly positive. The index therefore gives eight continuum zero modes on each line. With both four-spin copies, neutral thermal gap, and the unique resonant pair of spectator momenta on each charged line, the full continuum nullity is $2\cdot2\cdot8=32$. The two-dimensional lattice indices yield at least 32 exact null vectors, and the [smooth spectral limit](smooth_thermal_singular_values.md) separates the thirty-third singular value from zero by $g/N$ for some $g>0$. This proves exact nullity at angular center. Small diagonal changes in $(\alpha_1,\alpha_2)$ preserve both indices and the complementary gap after decreasing the angular box. Invertibility at nonzero temporal deviation and continuity of the gapped four-dimensional Wilson sign give four-dimensional index zero throughout the box. [Lattice indices and mass homotopy](smooth_index_bridge.md) · [Spectral reduction](magnetic_temporal_source_moment.md)

The uniform row bound for every null vector $v$ follows from the original cell estimate, equation (11) of the cited link construction. The inequalities $\pi<22/7$, $960(22/7)<55^2$ and $24(22/7)/1024<3/40$ give
$$
 \frac{\|Q_bv\|}{\|v\|}
 \ge 1-\frac b2\sqrt{60e}-\frac32b^2e
 \ge 1-\frac{\sqrt{960\pi}}{64}-\frac{24\pi}{1024}
 >1-\frac{55}{64}-\frac3{40}=\frac{21}{320}.
$$
Consequently the accretive terminal operator in the original Pfaffian is invertible at the angular center, so $T_b>0$ there and in a neighborhood at each such cutoff.

Write $w=(\alpha_3^2+\alpha_4^2)^{1/2}$ for the spectator angular radius. For the first 32 singular values of the half overlap $D$, the upper bound $Cw/N$ follows by comparison with the kernel at $w=0$. The charged sine bounds in the two spectator directions give the lower bound $cw/N$ since the larger of $|\alpha_3|,|\alpha_4|$ is at least $w/\sqrt2$. The neutral color retains its thermal gap and the other singular slots stay at least $g/(2N)$ after shrinking the box. Thus multiplication of the 32 low singular values in $p=|\det D|^{1/2}$ gives
$$
 c_N w^{16}\le p\le C_N w^{16}.
$$
On a sufficiently small square the density of the original gauge weight in the two angles, including its Haar Jacobian, and $T_b$ are each bounded above and below by positive constants at fixed cutoff. The conditional vacuum probability $\mathbb P_{\rm fib}$ on the square divides the integral of $p$ against this gauge density by its strictly positive integral. The event $T_b/p>t$ therefore contains a disk of radius $c_N' t^{-1/16}$ up to the vacuum-null origin and is contained in a disk of radius $C_N' t^{-1/16}$ for large $t$. Its integral uses $\int_0^R w^{17}\,dw=R^{18}/18$. Hence
$$
 c_N''t^{-9/8}\le \mathbb P_{\rm fib}\{T_b/p>t\}\le C_N''t^{-9/8},
 \qquad
 t^{7/6}\mathbb P_{\rm fib}\{T_b/p>t\}\ge c_N''t^{1/24}.
$$

For a strict-threshold witness at fixed $t$, take a closed annulus of outer radius half the lower disk radius and inner radius half its outer radius. It carries a fixed positive fraction of the lower tail bound and $T_b>tp>0$ there. Compactness and continuity preserve these strict inequalities on this annulus for all sufficiently small transverse coordinates. Its conditional vacuum mass then stays above half its central value, since the positive fiber denominator is continuous. Choosing $t$ first makes the weak $7/6$ constant exceed any prescribed number throughout a transverse neighborhood of positive Haar measure. The unrestricted integral over the complementary variables is open.

Signed by OpenAI Codex, independent calculation `source_review`.
