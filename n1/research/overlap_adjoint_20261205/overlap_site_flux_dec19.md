# The overlap response on the two fixed time slices

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Li Botao, operator. OpenAI Codex GPT-6, calculation. Input main `d2096f3822bf942bbb0654e51d04a78d1d9066fe`. Use the [Wilson height](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51) and [half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63) of the November construction. Write $H=\mathrm{chir}\,D_W$, $D=(1+\mathrm{chir}\,\mathrm{sgn}H)/2$, $D_m=m+(1-m)D$ and $p_m=\operatorname{Pf}(CD_m)$ with the [original orientation, charge matrix and positive exponent](measure_and_chiral.md).

On a [site-reflected double](conditioned_index_sewing.md) of any admitted half $A$, write $M=N/2$ and let $P$ restrict to times $0,M$ and extend by zero. The spin structure is periodic in space and antiperiodic in time. For $0\le m\le1$ and **every** column $v$ with $h=D_m v=Ph$,
$$
 \|(1+m)Pv-h\|\le\|h\|.                                               \tag{1}
$$
No lower bound on the three-dimensional covariant Laplacian is required.

### Cancellation between the two spectral subspaces

Use [the time gauge and half-line equation](reflected_half_massless_gap.md). The return transports retrace the outgoing ones. In the resulting periodic color frame $T_4$ is the forward shift with thermal sign, and the spatial shifts at $-t$ and $t$ coincide. Write $B_t$ for the sum of the three spatial Wilson Laplacians and $C_t$ for the sum of the three spatial gamma differences. Thus $B_t\ge0$, $C_t^*=-C_t$, $\gamma_4 B_t=B_t\gamma_4$, $\gamma_4 C_t=-C_t\gamma_4$. The temporal Laplacian cancels the height on the diagonal. For $q=\pm1$ and $s\ge0$ put
$$
 f_q(s)=e^{s qH}\mathbf1_{qH<0}v,\qquad Q_q=(1+q\,\mathrm{chir})/2.
$$
The [Wilson gap](gauge_weight.md) gives decay at infinity and the two spectral projections sum to one. Since $D$ acts as $Q_{-q}$ on the input spectral subspace $qH<0$,
$$
 Q_q(1-D)v=Q_q f_q(0),\qquad Q_{-q}Dv=Q_{-q} f_q(0).
$$
Consequently at every interior time, including its reflected partner,
$$
 Q_{-q} f_{q,t}(0)=-m\,Q_{-q} f_{-q,t}(0).                           \tag{2}
$$

Fix $q$ and suppress it on $f$. Lift time by $f_{t+N}=-f_t$. With temporal projections $P_\pm=(1\pm\gamma_4)/2$ the evolution $\partial_s f=qHf$ gives
$$
 K_t f_t=P_-f_{t+1}+P_+f_{t-1},\qquad
 K_t=B_t+C_t-q\,\mathrm{chir}\,\partial_s .
$$
For $g_t=\gamma_4 f_{-t}$, the formal adjoint $B_t-C_t+q\,\mathrm{chir}\,\partial_s$ sends $g_t$ to $P_+g_{t+1}+P_-g_{t-1}$. Integrate the spatial spin-color product, conjugate-linear in the first entry, over the half-line unless the arguments are evaluated at $s=0$. The bond pairing
$$
 J_{q,t}=\langle g_{t+1},P_+ f_t\rangle-\langle g_t,P_- f_{t+1}\rangle
$$
therefore satisfies
$$
 \begin{aligned}
 J_{q,t-1}-J_{q,t}
 &=q\langle\gamma_4 f_{-t}(0),\mathrm{chir}\, f_t(0)\rangle\\
 &=\langle\gamma_4 Q_{-q}f_{-t}(0),Q_q f_t(0)\rangle
   -\langle\gamma_4 Q_q f_{-t}(0),Q_{-q}f_t(0)\rangle .
 \end{aligned}                                                        \tag{3}
$$
Indeed subtraction of the two shift expressions gives the left side and integration of $-q\partial_s\langle g_t,\mathrm{chir}\,f_t\rangle_{\rm space}$ gives the first line. Restore $q$ on $f$. In the first term of the second line insert (2) at $-t$ and interchange $q$ and $-q$ in its sum. This cancels the second term with (2) at $t$. At $t=M$ the jump has zero real part separately since $f_{-M}=-f_M$ and $\gamma_4\mathrm{chir}$ is skew-adjoint. Hence
$$
 \sum_{\substack{q=\pm1\\\mathrm{spectral\ signs}}}\operatorname{Re} J_{q,0}
 =
 \sum_{\substack{q=\pm1\\\mathrm{spectral\ signs}}}\operatorname{Re} J_{q,M}.
$$

At $t=0$ the real part of the bond pairing is $\operatorname{Re}\langle f_0,P_+ f_{-1}+P_- f_1\rangle$. At $M$ the thermal sign gives $-\operatorname{Re}\langle f_M,P_+ f_{M-1}+P_- f_{M+1}\rangle$. At either endpoint
$$
 2\operatorname{Re}\langle f_t,K_tf_t\rangle
 =2\langle f_t,B_tf_t\rangle+\|Q_q f_t(0)\|^2-\|Q_{-q} f_t(0)\|^2.
$$
Adding the two endpoints and both signs gives the exact identity
$$
 \|PDv\|^2-\|P(1-D)v\|^2
 =2\sum_{\substack{t\in\{0,M\}\\\mathrm{fixed\ slices}}}
    \sum_{\substack{q=\pm1\\\mathrm{spectral\ signs}}}
       \langle f_{q,t},B_t f_{q,t}\rangle .                            \tag{4}
$$
Now $h=PDv+mP(1-D)v$ and $(1+m)Pv-h=P(1-D)v+mPDv$. Subtracting their squared norms multiplies (4) by $1-m^2$, proving (1). The same boundary calculation holds if the interior equation is $Dv(t)+m_t((1-D)v)(t)=0$ with real $m_t=m_{-t}$, since the same multiplier occurs in the two cancelling terms of (3).

### Original boundary coefficients

For positive mass $D_m$ is invertible by the overlap circle. By (1),
$$
 \|(1+m)PD_m^{-1}P-P\|\le1,\qquad
 \|PD_m^{-1}P\|\le\frac{2}{1+m},\qquad
 \|P(D_m^{-1}-1)P\|\le1 .                                             \tag{5}
$$
For $m=0$ equation (1) gives $P\ker D=0$. Normality implies $\operatorname{ran}P\subset\operatorname{ran}D$, and all solutions give the same boundary values. The spectral resolution gives (5) for this limiting compression even on a singular double.

Insert $2l$ linear Majorana rows of norms at most one supported on the union of the two slices. They may depend on the full gauge field. Stack them in order as $R=RP$. At positive mass the absolute undivided raw coefficient is
$$
 p_m \left|\operatorname{Pf}\!\left(-RPD_m^{-1}PC^{-1}R^T\right)\right|
 \le p_m\left(\frac{2}{1+m}\right)^l .                                \tag{6}
$$
Here $C$ is unitary and commutes with $P$. For independent rows, factor $R$ through an orthonormal basis of its row space. The absolute determinant of the square change of rows is $\det(RR^*)^{1/2}\le1$. On the orthonormal frame, squaring the Pfaffian gives the determinant, bounded by the $2l$-th power of the compressed norm. Dependent rows give zero by alternation. The [centered coefficients](coherent_time_slice_sources.md) use $D_m^{-1}-1$ instead and cost at most $p_m$, including the original pair-frame normalization of modulus one. These undivided coefficients are finite sums of complementary Pfaffians and contact terms. Continuity extends both bounds to zero mass, where every such coefficient vanishes on a vacuum zero.

For sharpness take the trivial gauge field and spatially constant modes. The backward shift on $P_+$ and forward shift on $P_-$ combine to $S=P_+T_4^{-1}+P_-T_4$. Here $D_W=-S$, $H^2=1$, $D=(1-S)/2$ and $S^N=-1$. Hence
$$
 P(D^{-1}-1)P=P\left(\sum_{\substack{1\le j<N\\\mathrm{shift\ powers}}}S^j\right)P
 =PS^MP .
$$
The last map is unitary on this boundary subspace. The centered constant one in (5) is attained.

These estimates hold on $(A,A)$. On $(A,B)$ the two spatial difference operators in (3) need not agree, and even the flat thermal holonomy can [cancel the seam](terminal_thermal_holonomy.md). On $(A,A)$ an interior source spoils (2) and can have [large response](reflected_half_terminal_response.md). The full [terminal normalization](terminal_normalization_equivalence.md) still requires the original mixed half integration and independent time choices per pair.

Signed by OpenAI Codex GPT-6.
