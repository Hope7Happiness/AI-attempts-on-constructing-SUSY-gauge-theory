# Massless overlap current errors and the excess quadratic mass coefficient

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **b9c82d1090e4070ee938f74c128929838f6ef85e**.
[Current transport](overlap_current_transport_dec12.md) **368dd235e2b1d1af6392bb7b2739d539c1abb839**.

The [first-two-coefficient proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7655927040)
by ChatGPT GPT-6.2 at input main
**60365c80717ba44e5690508e63f7606e742e666f** supplies the
inverse-square trace observation used in §1. Its rank-two
case was conditional. Here we impose the proved untwisted
index congruence, remove the extensive hard contribution
and isolate the two-current error, including the effect of
the original rough faces.

## 1. The actual quadratic coefficient

Use the complete original law, symbols and logarithmic family
of the current transport proof at $m=0$. Write $P_j=[m^j]Z_m$
for the vacuum coefficients at the same bare coupling and
$p_j(U)=[m^j]\operatorname{Pf}(CD_m(U))$ in this note for
$j=0,1,2$. In particular $P_0=Z_0$. Then

$$
           p_1=0,\qquad
      \frac{P_2}{VP_0}=
      \frac{\int_{\dim\ker D=4}p_2\,d\mu_\beta}{VP_0}
           +\frac{1}{4V}\mathbb E_0
            \operatorname{Tr}\big[(D^\dagger D)^{-1}-1\big].         \tag{1}
$$

Indeed [the index theorem](../overlap_adjoint_20261205/nonabelian_center_index.md)
and [spectral factorization](../overlap_adjoint_20261205/spectral_mass.md)
as in current transport §2 give nullity divisible by four,
so there is no field of nullity two on this support. A
quartet of squared singular value $u$ contributes
$u+m^2(1-u)$. The nonreal conjugate multiplicities are
equal and even. The remaining unit multiplicity is a
multiple of four by subtraction from $12V$. Hence on
invertible fields $p_2/p_0$ is one fourth of the trace
in (1), and on nullity four $p_2$ is the product of the
positive quartet factors at zero. Above nullity four the
quadratic coefficient vanishes. This includes accidental
kernels of either chirality as well as topological sectors.
All terms in (1) are nonnegative.

Set $h=\beta^{-1/2}$, use the spectral projection
$\Pi_h=\mathbf1_{\{|D|\le h\}}$, where
$|D|=(D^\dagger D)^{1/2}$, and keep the [free thermal
coefficient](../overlap_adjoint_20261205/mesoscopic_mass_sector_odds.md)

$$
               \alpha_N=\frac1{4V}
                    \operatorname{Tr}\big[|D(1)|^{-2}-1\big]
$$

with $D(1)$ here the massless matrix at identity **links**.
Write $\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$ as in
[the averaged count (1)–(2)](averaged_curvature_count_dec12.md).
Then

$$
 \boxed{\displaystyle
 \frac{P_2}{VP_0}-\alpha_N =
 \frac{\int_{\dim\ker D=4}p_2\,d\mu_\beta}{VP_0}
 + \frac1{4V}\mathbb E_0\operatorname{Tr}
                (\Pi_h |D|^{-2}) + O(\eta).}                         \tag{2}
$$

In particular these two nonnegative contributions vanish
together if and only if the left side tends to zero. We
need no hypothesis for the error in (2).

To prove it, let $n(t)$ count all complex singular slots
through $t$ divided by $12V$. Apply the averaged count with
the massless vacuum, dominated by its clipped product.
Including the exceptional event by $0\le n(t)\le1$ gives

$$
         \mathbb E_0 n(t)\le C_0(t^4+\eta/\beta),
        \qquad \mathbb E_0 n(h)\le C_0\eta/\beta .                    \tag{3}
$$

The [sorted singular-value comparison (1)](../overlap_adjoint_20261205/running_overlap_spectral_density.md)
with cell side the largest ternary power at most $\beta^{1/3}$
gives mean squared distance of interacting and free lists
at most $C_0\beta^{-1/3}$, using (6) of current transport
for the mean energy. The free normalized count is at most
$C_0 t^4$ by the momentum bound there and the thermal gap.

For clarity we adapt the [hard-quartet comparison (2)](../overlap_adjoint_20261205/mesoscopic_mass_sector_odds.md)
to this lower threshold and the entire coupling interval.
Cap inverse squares at $a^{-2}$ for $a=\beta^{-1/18}$.
In either list the mean of $\max(\sigma,a)^{-6}$ over slots
and fields is at most
$C_0(1+a^{-2}+(\eta/\beta)a^{-6})\le C_1 a^{-2}$ by integrating
the counts against $6t^{-7}$ on $[a,1]$. For matched singular
values $s,t$,

$$
 |\max(s,a)^{-2}-\max(t,a)^{-2}|
 \le 2|s-t|(\max(s,a)^{-3}+\max(t,a)^{-3}).
$$

The capped inverse-square means thus differ by at most
$C_0\beta^{-1/6}/a=C_0\beta^{-1/9}$ by Cauchy–Schwarz.
The free uncapping costs $C_0 a^2$. Replacing the interacting
cap by $\sigma^{-2}\mathbf1_{\{\sigma>h\}}$ costs at most

$$
 a^{-2}\mathbb E_0 n(h)+
 \int_h^a 2t^{-3}\mathbb E_0 n(t)\,dt
       \le C_0\big(a^2+\eta/(\beta h^2)\big).
$$

For the integral bound, a slot in $(h,a)$ contributes
$\sigma^{-2}-a^{-2}$, and slots at or below $h$ have
already been charged separately. The subtraction of one
in the trace is unchanged on both lists. This proves (2).

## 2. Bounds for the unsuppressed soft coefficient

Put $\Delta_\beta=(P_2/(VP_0)-\alpha_N)_++\eta$ with
$z_+=\max(z,0)$. In current transport (3) use $m=0$ and the
above $h$. Then the term kept there satisfies, at arbitrary
positions including coincident sites,

$$
 \boxed{\displaystyle
 \mathbb E_0|\langle\Pi_h u,A^{-1}\Pi_h v\rangle|
 \le C_0\sqrt{\Delta_\beta}
 \begin{cases}
       \sqrt{\eta/\beta},&\text{two bounded site rows},\\
       (1+\log\beta)/\sqrt\beta,&\text{one bounded row and one current},\\
       1+\log\beta,&\text{two currents}.
 \end{cases}}                                                        \tag{4}
$$

Here $A=\mathrm{chir}\,D$. A bounded row has deterministic
norm at most one, including any gauge dependence, and
a current row is any of the complete $S_\mu/g$ components
tested at unit norm. The bounds are absolute inside the
original probability. In particular the two-current error
in (1) of current transport at $m=0$ is bounded by

$$
                  o(1)+C_0(1+\log\beta)\sqrt{\Delta_\beta} .          \tag{5}
$$

This uses $h+\varepsilon_\beta/h\to0$ for our $h$. For
general bounded rows the corresponding leading term is the
transported field-dependent term of §4 there, kept inside
its gauge expectation.

For the proof let $\operatorname{tr}_x$ denote the trace of
the twelve-coordinate diagonal site block. Write

$$
  L_x=\operatorname{tr}_x\Pi_h,\qquad
  J_x=\operatorname{tr}_x(\Pi_h |D|^{-2}),\qquad
  Y_x=1+\sum_{f\ \mathrm{clover\ leaves\ at}\ x}X_f .
$$

Here $X_f$ is the scaled deficit from current transport,
and $Y_x$ includes all six planes. By covariance under
translation with a site-sign change at the thermal seam,
(2)–(3) give

$$
 0\le L_x\le12,\qquad
 \mathbb E_0 L_x\le C_0\eta/\beta,\qquad
 \mathbb E_0 J_x\le C_0\Delta_\beta .
$$

Since $X_f\le2\beta$, integrating (6) of current transport
gives $\mathbb E_0 X_f^2\le C_0(1+\beta\varepsilon_\beta)$.
Thus $\mathbb E_0Y_x^2\le C_0(1+\log\beta)^2$. Also
$\mathbb E_0(Y_x L_x)\le C_0\varepsilon_\beta$ by splitting
each face at $(2/c)\log\beta$, using (3) below this threshold
and (6) of current transport above it.

The block of $\Pi_h A^{-1}\Pi_h$ between $x$ and $y$ has
norm at most $\sqrt{J_x L_y}$ since $A$ is Hermitian.
The roles of $x,y$ can be reversed. Bound the squared row
norm at a current endpoint by $C_0 Y$ there. For two bounded
rows Cauchy–Schwarz costs
$\sqrt{\mathbb E_0 J_x}\sqrt{\mathbb E_0 L_y}$.
For one current put it on the $L_y$ side and use
$\mathbb E_0(Y_y L_y)$. For two currents the second squared
factor is at most $C_0\mathbb E_0(Y_xY_y L_y)\le
C_1(1+\log\beta)^2$. This proves (4).

## 3. Localizing the remaining logarithm with the physical mass

There is a more selective sufficient condition when the
total susceptibility stays bounded. At the same gauge field
use the original [physical mass profile](../overlap_adjoint_20261205/local_mass_spurion_full_sources.md)
$M$ acting by the scalar $m_x$ on the entire site block at
$x$. Write

$$
 p(M)=\operatorname{Pf}\!\left[
     C\{M+(1-M)^{1/2}D(1-M)^{1/2}\}\right],\qquad
 B_x=\left.\partial_{m_x}
     \sum_{z\ \mathrm{sites}}\partial_{m_z}p(M)\right|_{M=0}.
$$

By [local coefficient positivity (1)](overlap_local_response_cofactors.md),
$B_x\ge0$, and $\sum_{x\ \mathrm{sites}}B_x=2p_2$ by
constant specialization. On invertible fields we have exactly

$$
 \left.\partial_{m_x}\partial_{m_y}p(M)\right|_{M=0}
       =\tfrac12 p_0\,\|(D^{-1}-1)(x,y)\|_{\rm HS}^2,\qquad
 B_x=\tfrac12 p_0\,\operatorname{tr}_x(|D|^{-2}-1).                    \tag{6}
$$

Indeed $K_D=D^{-1}-1$ is skew-Hermitian and anticommutes with
chirality by the half-overlap identities. Conjugating the
mass profile by $(1-M)^{-1/2}$ and taking determinants gives
$p(M)^2/p_0^2=\det(1+K_D M)$. In the log near zero the
linear term vanishes since $K_D$ is chirality odd, and
the quadratic term for $p(M)/p_0$ is
$-\operatorname{Tr}(K_D M K_D M)/4$. Differentiating gives
the first identity including the doubled derivative at $x=y$.
Since $K_D K_D^\dagger=|D|^{-2}-1$, summing gives the second.
Thus $B_x$ can be evaluated without an inverse, including on
null sets of the vacuum density.

For $H=(2/c)\log\beta$ as in the preceding estimates, use
the event $E_x$ that at least one of the clover leaves at
$x$ has $X_f\ge H$. Define the positive reading

$$
        b_\beta=\frac1{VP_0}\int
          \sum_{x\ \mathrm{sites}}\mathbf1_{E_x} B_x\,d\mu_\beta,
               \qquad 0\le b_\beta\le\frac{2P_2}{VP_0}.
$$

This tests rough faces **at the differentiated site**. For
two current rows the last bound in (4) can be replaced by

$$
 \boxed{\displaystyle
 C_0(1+\log\beta)\left[
        \sqrt{\Delta_\beta\,\eta/\beta}+\sqrt{b_\beta}
                   \right].}                                        \tag{7}
$$

On neither event the two row norms together cost $C_0(1+H)$,
so use the first line of (4). On $E_x$, (6) implies

$$
 \mathbb E_0[\mathbf1_{E_x}J_x]
     \le \frac{2}{1-h^2}\frac1{P_0}
                 \int\mathbf1_{E_x}B_x\,d\mu_\beta
     = \frac{2b_\beta}{1-h^2},
$$

because $s^{-2}\le(s^{-2}-1)/(1-h^2)$ for $0<s\le h$.
The inequality uses positivity on singular fields, and the
equality uses translation of both mark and event. Put this
indicator in the $J_x$ factor of the last Cauchy–Schwarz
bound and use the old second factor. On $E_y$ reverse the
two sites. This gives (7) even for $x=y$.

For instance a bounded $P_2/(VP_0)$ together with
$(1+\log\beta)^2 b_\beta\to0$ suffices for the full massless
two-current limit (1) of current transport. Alternatively
$(1+\log\beta)^2\Delta_\beta\to0$ suffices by (5).
These are sufficient hypotheses. Equations (1)–(7) do not
supply either upper bound on the original massless family.
An estimate for a uniformly chosen face in the vacuum alone
does not control a face chosen by $B_x$.
