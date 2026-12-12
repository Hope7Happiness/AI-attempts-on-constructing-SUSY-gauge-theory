# An exact zero of the two-level thermal Wilson pin

Scoped obstruction from [#205](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/205), preserving the Li Botao/Codex result in [Section 1, Eq. (10), and the rough joint pin subsection](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9c5249324a0c35bd9fd2523cf151bba1052fb0a4/n1/research/stage45_wilson_weak_pin_radius_20261128/wilson_w5_exact_two_level.md). The [independent cross-family review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/205#issuecomment-7253366933) covers the exact two-level normalization and this example.

Use ratio-three cells at both stages, compatible periodic gauge fields and the fine antiperiodic spin seam. The fields at levels zero and one are separately integrated; their transports must not be identified.

Write the original gauge and Majorana kernels at levels \(j=0,1\) as \(K_j^{\rm g}\) and \(K_j^{\rm f}\), with gauge fields \(U_0,U_1,U_2=V_2\) and Majorana coordinates \(\psi_0,\psi_1,\psi_2=\chi\). The exact Majorana link of the history is
$$
 K_j^{\rm f}=3^{-6V_{j+1}}
 \exp\!\left[
 -\frac32\big(\psi_{j+1}-Q_j(U_j)\psi_j/\sqrt3\big)^T
 C_{j+1}\big(\psi_{j+1}-Q_j(U_j)\psi_j/\sqrt3\big)
 \right].
$$
Here \(V_j\) counts sites on lattice \(j\) and \(C_j\) denotes the stipulated site-diagonal charge matrix. The two operators \(Q_0:\mathcal H_0\to\mathcal H_1\) and \(Q_1:\mathcal H_1\to\mathcal H_2\) are the original full \(1/9\) block sums on their respective gauge graphs. Each is a coisometry, \(Q_jQ_j^\dagger=I_{\mathcal H_{j+1}}\), independently of the other gauge field, and each intertwines the fixed charge pairings. Thus \(Q_1Q_0\) is a coisometry, but no uniform lower bound for the corresponding actual rough two-level pin is inferred from this observation.

The exact quadratic precision on the two internal spinors (before any inversion) is:

$$
 M(U)=
 \begin{pmatrix}
 D_W(U_0,m)+Q_0^\dagger Q_0 & -\sqrt3 Q_0^\dagger\\
 -\sqrt3 Q_0 & 3I+Q_1^\dagger Q_1
 \end{pmatrix}.                                                \tag{10}
$$

Both normalization prefactors are retained in the composite integral. The quadratic blocks follow by directly expanding the two even Gaussian exponents with terminal spinor fixed at zero. Charge pairing is intertwined by both coisometries.

## Exact finite-volume obstruction

At \(m=0\), the joint precision can have an exact zero on a compact history. Set \(U_1=I\). In each layer-zero cell with root label \(X\) let \(R_X=\exp(i\pi(X_1\bmod3)\sigma_3/3)\). Take the fine gauge site frame \(R_{c(y)}\), and use its pure gauge links \(R_{c(y)}R_{c(y+e_\mu)}^{-1}\) except across the temporal seam, where insert the common diagonal holonomy \(\Omega=\exp(i\pi\sigma_3/2)\) between the two frames. The frames are periodic because the intermediate periods are multiples of three. The field is compact and flat, with a nontrivial temporal holonomy. Intra-cell forest links at both layers stay identity. If a real adjoint vector \(\xi\) is perpendicular to the third color axis, then \(\operatorname{Ad}\Omega\,\xi=-\xi\). For any fixed spinor \(s\) all actual covariant fine shifts, including their antiperiodic temporal sign, therefore fix the fine field
$$
                     x_0(y)=\operatorname{Ad}(R_{c(y)})\xi\otimes s .
$$
In particular \(D_W(U_0,0)x_0=0\). The first coisometry gives \(Q_0x_0(X)=9\operatorname{Ad}(R_X)\xi\otimes s\). In every terminal cell \(Q_1\) averages exactly \(27\) copies of each of the three rotations by \(0,2\pi/3,4\pi/3\) in this color plane. Their sum vanishes. Setting \(x_1=Q_0x_0/\sqrt3\) gives \(Q_1x_1=0\) and a zero first pin residual. At \(m=0\), both rows of (10) annihilate this nonzero pair. At negative mass the same test pair has negative real quadratic form by \(m\|x_0\|^2\). The actual joint compact history thus has no all-compact accretive gap at the required signed masses, even though the smooth reference used in the proof has one.

Run `python3 -I -B verify_two_level_thermal_pin.py`. This verifies the adjoint transport and spin signs, the two coisometries and the joint zero mode in exact arithmetic. The example is an individual compact history with $U_1=I$; it does not assert prevalence, obstruct an averaged gap, or establish an all-source rate or membership for interacting W5.
