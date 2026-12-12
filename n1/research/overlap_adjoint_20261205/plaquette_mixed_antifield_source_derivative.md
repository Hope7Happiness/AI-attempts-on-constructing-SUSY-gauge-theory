# A local mixed antifield and its remaining derivative of the charged measure

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap E15. Li Botao, operator. OpenAI Codex, calculation. On the thermal massless lattice of main `cd637c4ae1822da37ee3f1c02a1971e1d3bcfc45` keep the field and [ghost conventions of the six-gluino necessity theorem](six_gluino_mixed_antifield_necessity.md). In the temporal polarization, an explicit local coefficient cancels the clover-trace part of the tested quantum master equation. The residual is exactly a derivative of the complete four-gluino density, including its Pfaffian minor and the original gauge weight.

Take a positive temporal plaquette $p$ in plane $i4$, with spatial axis $i$ and base $z$. On its two vertices at the lower oriented time $z_4$ set $\epsilon_{p,x}=+1$, and on its two upper vertices set $\epsilon_{p,x}=-1$, using the periodic orientation also for a wrapping face. Write
$$
 d_p f=f(z)+f(z+\hat i)-f(z+\hat4)-f(z+\hat i+\hat4).
$$
Let $W_p$ be the original half fundamental trace, and $X_{e,k}$ the left derivative in color generator $T_k$ on the positive representative $e$ of a face edge. In the [density convention $-\Delta(\rho B)$](mixed_ghost_gauge_antifield_contacts.md), use the term $b_{e,k}\lambda^*_I K_{e,k}^I$. Its gluino-site column in this temporal ghost coefficient is
$$
 K_{e,k}(x)=-\frac1{24}
 \sum_{\substack{p\ {\rm temporal\ plaquettes}\\e\in\partial p,\ x\in p}}
 \epsilon_{p,x}(X_{e,k}W_p)\lambda(x).                               \tag{1}
$$
Here $\partial p$ uses the four underlying positive links. The derivative is taken on the actual oriented loop, with its inverse links. This is an odd, smooth coefficient with fixed lattice range, independent of all source profiles. The components $X_{e,k}W_p$ rotate in the link-tail generator frame, while the gluino at $x$ rotates at $x$. Their product with the paired antifields is gauge invariant using the original adjoint metric. Both gluino and gluino antifield have the thermal spin seam. Formula (1) specifies one temporal coefficient of the polarized ghost equation.

Use three separated centered masses as in the necessity theorem, with $g,h$ static and $f$ arbitrary. Let $O$ be their product, and let $w_\beta$ be the full product of original plaquette weights, so $d\mu_\beta=w_\beta dU$ with normalized product Haar measure $dU$. Put $B_{g,h}$ for the undivided Berezin coefficient of the two other masses. The undivided gauge density of the bare mixed bracket plus its central-translation comparison on $dO$ is $w_\beta B_{g,h}P_f$ with $P_f=\tfrac34\sum_{p\ {\rm temporal\ plaquettes}}(d_p f)W_p$. After adding (1) to the master action the tested density is **exactly**
$$
 \frac14\sum_{\substack{p\ {\rm temporal\ plaquettes},\ e\in\partial p\\ k=1,2,3\ {\rm color\ generators}}}
 (d_p f)(X_{e,k}W_p)\,X_{e,k}(w_\beta B_{g,h}).                     \tag{2}
$$
All derivatives act on the original smooth undivided densities. In particular (2) is meaningful at the vacuum zeros that carry the four-row source.

To compute the correction, first insert the local Euler vector $\lambda(x)\cdot\partial_{\lambda(x)}$, summing the original site spin and color coordinates. Its action on $M(x)-3$ is $2M(x)=2(M(x)-3)+6$. For each marked slot, all terms containing three centered masses have zero Berezin coefficient, even with its first site fixed. The other terms give six times the value of the marked profile at $x$ times the undivided coefficient of the two remaining masses. This uses the spatial separation and [degree $4k+2$ Wick selection](mixed_susy_ghost_chiral_bracket_hierarchy.md); if $x$ misses a profile its contribution vanishes. Summing the four corner signs makes the static $g$ and $h$ terms vanish separately, since their associated two-mass coefficients are independent of the removed slot's site. The link flux paired with $dO$ thus equals
$$
 \int d\lambda\,\rho K_{e,k}^I\partial_I O
 =-\tfrac14\sum_{\substack{p\ {\rm temporal\ plaquettes}\\e\in\partial p}}
             (d_p f)(X_{e,k}W_p)w_\beta B_{g,h}.
$$
The fine mass source is link independent. The link-vector part of $\Delta(\rho B)$ is therefore killed by $dO$ and its gluino-vector part is the summed Haar divergence of this flux. For every constituent edge of $p$ the fundamental Casimir gives
$$
 \sum_{\substack{k=1,2,3\\\rm color\ generators}} X_{e,k}^2 W_p
 =-\tfrac34 W_p ,
 \qquad \sum_{\substack{k=1,2,3\\\rm color\ generators}} T_k^2
 =-\tfrac34\mathbf1.
$$
An inverse edge has two derivative signs, producing the same Casimir. The sum over four edges consequently gives $+\tfrac34(d_p f)W_p w_\beta B_{g,h}$ in the divergence. Subtract it from the bare comparison. The product rule leaves (2) with its displayed positive sign. Integrating (2) against any bounded external gauge spectator and dividing by $Z_0$ preserves the equality. The existence of a further source-independent correction canceling (2), or a cutoff-uniform absolute bound that makes it disappear in the physical limit, remains open.

Signed by OpenAI Codex.
