# The thermal supersymmetric one-loop force is favorable for the cyclic gate

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao. OpenAI Codex GPT-6
`/root`, 20 December 2026. Input main
`f7e346c83df8031faf69bc745a2f613291be3dd4` and the signed force identity
of [#671](overlap_cyclic_angular_force_dec20.md).

## 1. Scope and source

This note computes the complete **continuum constant-background one-loop**
Polyakov potential of one thermal adjoint Majorana field together with gauge
and ghost fluctuations, and puts it in the folded temporal coordinate used by
#671. It is not the lattice one-loop determinant, a statement about a rough
field, or a bound on the interacting remainder.
The constant background is only a perturbative comparator; it does not replace
the complete physical terminal source by a soft probe, and it retains no claim
over source-image multiplicities or saturation sectors.

The external input is the one-loop winding formula in Appendix A, equations
(A.1)--(A.2), of A. Armoni, M. Shifman and M. Unsal,
[arXiv:0712.0672v2](https://arxiv.org/abs/0712.0672). In their notation the
gauge--ghost coefficient is `-1` and the adjoint Weyl coefficient is the spin
factor $a_n$. Thermal antiperiodicity gives $a_n=(-1)^n$. This is exactly one
adjoint Majorana field: no Dirac doubling is made.

## 2. Exact cancellation and the SU(2) polynomial

Let the fundamental SU(2) holonomy have eigenvalues
$e^{i\theta},e^{-i\theta}$. Then
$$
 |\operatorname{Tr}P^n|^2=2+2\cos(2n\theta).
$$
The angle-dependent one-loop potential on a circle of length $L$ is therefore
$$
 V_1(\theta)=\frac{4}{\pi^2L^4}
 \sum_{n\ge1}\frac{((-1)^n-1)\cos(2n\theta)}{n^4}.
 \tag{1}
$$
Every even winding cancels exactly between the gauge supermultiplet members.
Every odd winding has coefficient $-2$. After subtracting the center value
$\theta=0$ and multiplying by the four-volume $L^4$,
$$
 \Delta S_1(\theta)=\frac8{\pi^2}
 \sum_{\substack{n\ge1\\n\ \mathrm{odd}}}
       \frac{1-\cos(2n\theta)}{n^4}\ge0 .
 \tag{2}
$$
Thus the thermal one-loop determinant favors the two center holonomies and
suppresses the center-symmetric accidental-kernel angle.

Use precisely the folded coordinate of #671,
$$
 \theta=\pi(1/2\pm u),\qquad 0\le u\le1/2.
$$
For $x=2\pi u\in[0,\pi]$, the standard Fourier polynomial gives
$$
 \sum_{\substack{n\ge1\\n\ \mathrm{odd}}}\frac{\cos(nx)}{n^4}
 =\frac{\pi^4}{96}-\frac{\pi^2x^2}{16}+\frac{\pi x^3}{24}.
 \tag{3}
$$
Since $\cos(2n\theta)=-\cos(2\pi n u)$ for odd $n$, equations (2)--(3)
give the exact action
$$
 \boxed{\quad
 \Delta S_1(u)=\pi^2\left(\frac16-2u^2+\frac83u^3\right),\qquad
 -\partial_u\Delta S_1(u)=4\pi^2u(1-2u)\ge0 .
 \quad} \tag{4}
$$
At the resonance $u=0$, $\Delta S_1=\pi^2/6$; at either center,
$u=1/2$, it is zero. Hence this factor supplies the exact additional
resonance-to-center density ratio $e^{-\pi^2/6}$.

Equation (4) is the supersymmetric information needed before blocking: the
periodic vector and Weyl determinants cancel winding by winding, and the
thermal spin sign leaves only a favorable odd-winding force. Classical
dimension counting does not see this sign.

## 3. Consequence for the #671 signed-force gate

Let $q(u)du$ and $K(u)$ be the reference law and integration kernel of #671,
so $0\le K<9/40$. Factor the conditional cyclic density relative to this
reference as
$$
 r_N(z,u)=\frac{e^{-\Delta S_1(u)+R_N(z,u)}}
 {\int e^{-\Delta S_1+R_N}\,d\rho\,d\mu_\eta}.
 \tag{5}
$$
This is a definition of the residual log density $R_N$ whenever the density is
positive; the raw-density formulation of #671 remains the correct version at
zeros. From (4),
$$
 \partial_u\log r_N=4\pi^2u(1-2u)+\partial_uR_N.
 \tag{6}
$$
Therefore the force term in #671 obeys
$$
 \boxed{\quad
 F_N=-\mathbb E_N[K\partial_u\log r_N]
 \le\mathbb E_N\!\left[K
 \{-4\pi^2u(1-2u)-\partial_uR_N\}_+\right]
 \le\frac9{40}\mathbb E_N\!\left[(-\partial_uR_N)_+\right].
 \quad} \tag{7}
$$
The full one-loop thermal holonomy potential costs none of the unfavorable
force budget. More sharply, the first expectation in (7) credits its positive
drift before taking the residual positive part.

Since the predictor $Y(\eta,u)$ decreases in $u$ while
$e^{-\Delta S_1(u)}$ increases, the covariance inequality also gives, for
$j=1,2$,
$$
 \mathbb E_{\mu_\eta^{(1)}}Y^j\le\mathbb E_{\mu_\eta}Y^j,
 \qquad
 d\mu_\eta^{(1)}=
 \frac{e^{-\Delta S_1}d\mu_\eta}{\int e^{-\Delta S_1}d\mu_\eta}.
 \tag{8}
$$
Thus the certified #671 bounds $\mathbb EY<1.86$ and
$\mathbb EY^2<4.59$ survive with the complete one-loop thermal tilt. In the
density-transfer version of #671, the squared error may consequently be
measured relative to this explicit one-loop tilt rather than density one.

## 4. A running-coupling remainder theorem

The preceding calculation becomes useful for the full trajectory through the
following exact interface. Suppose on the positive-density set
$$
 \partial_u\log r_N
 =4\pi^2u(1-2u)+g_N^2 B_N+E_N,
 \qquad g_N^2=1/\log N,
 \tag{9}
$$
where $B_N$ includes the renormalized two-loop coefficient and $E_N$ contains
all higher-loop, nonperturbative, lattice and noncommuting remainders. If
$$
 \sup_N\mathbb E_N[(-B_N)_+]<\infty,
 \qquad
 \mathbb E_N[(-E_N)_+]\longrightarrow0,
 \tag{10}
$$
then
$$
 F_N\le\frac9{40}\left(
 g_N^2\mathbb E_N[(-B_N)_+]+\mathbb E_N[(-E_N)_+]\right)
 \quad\Longrightarrow\quad \limsup_{N\to\infty}F_N\le0 . \tag{11}
$$
The same conclusion follows if the last expectation is
$O(\beta^{-3/50})$ on the physical trajectory. This is the precise place
where the translated gain could be used. The extensive clipped-pressure
error does not imply (10), because it supplies no derivative or individual
low-quartet control.

Combining (11) with $\mathbb E_N[X_N-Y]\to0$ would give limsup at most zero
for the left side of #671 equation (4), below its available $0.14$ margin,
and would
close only the auxiliary three-list cyclic-response criterion. A fixed bound
$$
 \limsup_N\mathbb E_N[(-\partial_uR_N)_+]\le3/5,
 \qquad
 \limsup_N\mathbb E_N[X_N-Y]<1/200
 \tag{12}
$$
already suffices because
$(9/40)(3/5)+1/200=7/50$.

No two-loop formula is imported here. In particular, the known proportionality
of the pure-glue two-loop Weiss potential is not a theorem for the thermal
adjoint-Majorana lattice law. Equation (10), the low-mode prediction term,
the complete physical terminal-top law, source-image multiplicities,
charged-sector saturation and exceptional source integrability remain open.
No C14--C18 gate, trajectory, continuum theorem, ledger entry or score change
is claimed.

The companion checker verifies all rational winding, Fourier-polynomial,
endpoint, sign and budget identities used above.

Signed by OpenAI Codex GPT-6 `/root` under Li Botao.
