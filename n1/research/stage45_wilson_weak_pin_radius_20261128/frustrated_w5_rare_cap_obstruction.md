# Fully frustrated center field obstructs the prescribed Wilson W5 rare cap

This scoped result is from [#205’s original proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9c5249324a0c35bd9fd2523cf151bba1052fb0a4/n1/research/stage45_wilson_weak_pin_radius_20261128/wilson_w5_global_rate_and_cap.md), Li Botao/Codex, with [prior independent review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/205#issuecomment-7253366933). We use just the leading scalar rate, at \(0\le m\le m_0\) fixed compact and positive \(\kappa\), rather than the finer finite-coupling estimate. Here \(g\) is the entering coupling, \(g_1\) the one in the proposed reference, and \(V_c\) the coarse site count.

## An explicit fully frustrated field and a flat fine trial

Index coarse directions by \(\mu=1,2,3,4\), and use even coarse periods in all directions. Let
$$
 s_\mu(x)=(-1)^{\sum_{\nu<\mu}x_\nu},\qquad
              V^{\rm fr}_{x,\mu}=s_\mu(x)\mathbf1 .
$$
For each \(\mu<\nu\), translating the \(\nu\) link by \(e_\mu\) flips exactly its sign, and translating the \(\mu\) link by \(e_\nu\) changes none. Hence every plaquette in all six orientations is \(-\mathbf1\). In the [prescribed positive reference][reference] every face vector \(-i(P-P^\dagger)\) is zero, including on center plaquettes. Both the local square and its entire transported square-root convolution vanish. The remaining exact stabilizer contributes \(2(1-\tfrac12\operatorname{Tr}(-\mathbf1))^2=8\) per face. This gives \(S_1^+(V^{\rm fr})=48V_c\).

Use the 16 parity labels \(x\bmod2\). Among the eight even parity vertices there are four antipodal pairs under \(x\mapsto x+(1,1,1,1)\) modulo two. Assign a different standard unit quaternion \(1,\mathbf i,\mathbf j,\mathbf k\) to each pair, with the same value \(h_x\) at both of its vertices. The four even neighbors \(x+e_\mu\) of any odd vertex belong to distinct antipodal pairs, since any two differ in exactly two coordinates. Define the odd quaternion by
$$
              h_x=\tfrac12\sum_{\mu=1}^4
                               s_\mu(x)h_{x+e_\mu}.
$$
Its norm is one by orthogonality. Since \(s_\mu(x)\) is unchanged under translation in direction \(\mu\), every directed edge, from either parity, satisfies
$$
                   s_\mu(x)\, h_x\cdot h_{x+e_\mu}=\tfrac12 .
                                                               \tag{5}
$$
All \(h_x\) are periodic since the periods are even.

On the fine lattice extend the gauge \(h\) constantly over each \(3^4\) cell. Take its exact pure gauge \(U_{y,\mu}=h_{c(y)}h_{c(y+e_\mu)}^{-1}\). All original intra-cell forest links equal identity. The fine field is flat. Every original literal 81-path transporter from a retained root to the next root equals the same flat connector \(h_xh_{x+e_\mu}^{-1}\), independent of route. Therefore each \(q_e\) has norm one and
\(\tfrac12\operatorname{Tr}[(V_e^{\rm fr})^{-1}q_e]=1/2\)
by (5). The fine Wilson action is zero. The gauge-kernel classical action is \(4\kappa(1-1/2)\) per link, hence \(8\kappa V_c\). This proves (3) directly in the actual W5 geometry.

For completeness, this alignment is optimal among flat pure gauges with arbitrary periodic unit-quaternion potentials for this center pattern. On scalar fine-parity-extended functions on the coarse lattice set
\((T_\mu f)(x)=s_\mu(x)f(x+e_\mu)\).
The four signed shifts anticommute with one another and with the adjoints of each other. The symmetric operators \(A_\mu=(T_\mu+T_\mu^*)/2\) therefore anticommute and satisfy \(A_\mu^2\le I\). Hence \(\|\sum_\mu A_\mu\|\le2\). Applying this to all four real coordinates of any periodic unit-quaternion potential bounds \(\sum_{x,\mu}s_\mu(x)h_x\cdot h_{x+e_\mu}\le2V_c\). Formula (5) saturates the bound. The compact minimum in (1) also allows nonflat fine fields.

## Leading scalar comparison in the normalized kernel

The one-step version of the [compact positive polynomial proof](wilson_w5_two_level_global_rate.md) applies directly: the internal matrix is \(D_W+Q^\dagger Q\), the real form dominates \(m\|x\|^2\) and the covariant Wilson difference energy. At the identity the cell Poincaré bound and \(\|Qx\|^2\) give a volume-uniform gap even at zero mass. The normalized Pfaffian is nonnegative by reality, accretivity at positive mass and continuity at zero. The one-link degree bound is still 12. There is now one original constant \(3^{-6V_c}k_t^{4V_c}\), one link entropy sum and \(244V_c\) fine nonforest links. Product Haar balls of radius \(g^2\) about an actual minimum cost \(O(V_c[1+\log(1/g)])\) in the logarithm by the same fixed-degree polynomial estimate. Comparing to the identical flat scalar normalization gives
$$
\frac1{V_c}\log\frac{\rho_g(V^{\rm fr})}{\rho_g(\mathbf 1)}
   \ge -\frac{8\kappa}{g^2}-C(1+\log(1/g)).
$$
This is enough for the leading cap comparison, without an order-one error claim at finite coupling.

## Comparison to the actual proposed rare allowance

Any absolute global rooted input cap bounds its scalar value by the cap times \(V_c\) at every real compact field. With the exact common flat scalar vacuum, the leading scalar inequality above forces
$$
 \liminf_{g\downarrow0}g^2B_{\rm global}(g)
       \ge 48\liminf_{g\downarrow0}(g/g_1)^2-8\kappa .
$$
Allowing a different field-independent vacuum can divide this lower bound by at most two. Indeed the same cap at both the identity and \(V^{\rm fr}\) bounds the difference of their scalar values by twice the cap, and the vacuum cancels from that difference.

The published [coupling-scaled extension][cap] permits \(B_{\rm global}(g)\le B_0+B_2/g^2+B_{\log}(1+\log(1/g))^4\) only for \(B_2<hr^2/(162\pi^2)\), with \(h=\alpha/(722\cdot13632)<1\) and \(r\le1/4\) by the [original component][component]. Thus \(B_2<1/(2592\pi^2)\). For \(\kappa=1\) and \(g_1/g\to1\) the lower bound is \(40\) with the common flat vacuum, and \(20\) even allowing an arbitrary field-independent vacuum. An \(O(g^{-2})\) cap with this specific rare allocation cannot admit the actual scalar for \(S_1^+\). This obstruction concerns the stated reference and next coupling. It says nothing against an independently derived rough-field treatment or a different positive reference matched to the compact rate.

[reference]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1393f147044ca7e3357b55e805cbdd4beca172c6/n1/research/stage40_20261124/reference/positive_compact_reference.md
[cap]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1393f147044ca7e3357b55e805cbdd4beca172c6/n1/research/stage45_interface_20261124/compact/coupling_scaled_global_envelope.md
[component]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1393f147044ca7e3357b55e805cbdd4beca172c6/n1/research/stage40_connected_20261124/compact/uniform_interacting_compact_component.md

The [exact parity checker](verify_frustrated_w5_trial.py) checks the finite geometry and overlaps. It does not evaluate the full gauge integral.
