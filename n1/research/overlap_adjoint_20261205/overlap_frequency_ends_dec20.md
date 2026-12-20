# Comparing long halves in fixed outer frames

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.
Use the [frequency conventions](overlap_frequency_gauge_dec20.md)
and [thermal bounds](overlap_frequency_pressure_dec20.md) at
**27f9e88f2236f5fc7bf08937c7319d79e1fe7f54**.

Use [transmission (1)–(6)](overlap_frequency_transmission_dec20.md)
at **868e87a272d10c74b983fae3e643a8ef00b401b0** with
$\tau=\beta^{-1/15}$ and $d=\lceil\tau^{-2}\rceil$.
Write $Y$ for a slab of length $k\ge2d+2$, and $I$ for
the two ends of length $d$ and the middle of length $k-2d$.
Assume internal admission, finite slice costs, (1) of
transmission on each end, and, at one $m\in[0,1]$,
$$
              L(Y,d)+\sum_{I\ {\rm pieces}}\|W_{I,m}\|_1\le L A     \tag{1}
$$
with the loss in [trim §1](overlap_frequency_trim_dec20.md).
Here $L$ on the right is a fixed constant also allowed in
the face estimates. In this note $P_Y$ on the spectral space
is the multiplication symbol of [boundary sign §1](overlap_boundary_sign_dec20.md),
in the coordinates of [crossing (2)](overlap_crossing_weight_dec20.md).
The following comparison uses its matrix Hilbert–Schmidt norm
at each angle, not the Hilbert–Schmidt norm of a multiplication
operator.

Suppose $Y'$ has the same bounds and length, and
$$
 \sum_{\substack{e\\\mathrm{spatial\ links\ of\ both\ outer\ slices}}}
                  \|U_e-U'_e\|^2\le L A/\beta .                    \tag{2}
$$
At these fixed end frames we prove
$$
 \boxed{\begin{aligned}
      \|W_{Y,m}-W_{Y',m}\|_1&\le C_L A\tau,\\
   \sup_\theta\|P_Y(\theta)-P_{Y'}(\theta)\|_{\rm HS}
                                   &\le C_L\sqrt A\,\tau^{9/2}.
 \end{aligned}}                                                       \tag{3}
$$
The fields can differ throughout their interiors. No assumption
is made on the overlap singular values of the mixed field.

## 1. The interior projections in the joining formula

Use $H_1=H_{YY}$ in the doubled Wilson coordinates of
[link (1)](overlap_cut_observation_dec19.md) and $H_0$ the
sum of the three $H_{II}$ in the same two legs. The original
temporal seam can be placed outside the internal links.
Let $\mathcal L$ insert the two copies of every end spin
projection of every piece. Let $P_{\rm in}$ select the ends
on the two **interior** cuts of $Y$, on both copies, and let
$U$ extract the two remaining outer ends in their physical
order. These maps also act pointwise in the spectral variable.
Then
$$
 H_1-H_0=\mathcal L P_{\rm in} D_1 P_{\rm in}\mathcal L^\dagger,
                                  \qquad\|D_1\|\le14 .
$$
The outer crossings coincide. On the first leg an incoming
hop uses $\Gamma\Pi_+=\Pi_-\Gamma$ on a first slice and
$\Gamma\Pi_-=\Pi_+\Gamma$ on a last slice. On the second
leg the matrix has the opposite sign and the same ranges.
The removed mirror crossings use exactly the same projections.

Put $R_j(t)=(H_j-\mathrm i t)^{-1}$. With $\mathcal B,\mathcal T,
\mathcal W$ as in trim §1 (mass factors included), we can
therefore choose its joining factors with the stronger properties
$$
 \begin{aligned}
  b_{Y,m}&=\mathcal B+\mathcal T L_1\mathcal T^\dagger,\qquad
         L_1=P_{\rm in}L_1P_{\rm in},\qquad \|L_1\|\le C,\\
  T_{Y,m}^\dagger&=R\mathcal T^\dagger,\qquad
                 R=U+B_1 P_{\rm in},\qquad
                                     \|B_1\|\le C e^{-c d}.
 \end{aligned}                                                       \tag{4}
$$
For the first line use
$$
 R_1(t)-R_0(t)=R_0(t)
 [- (H_1-H_0)+(H_1-H_0)R_1(t)(H_1-H_0)]R_0(t).
$$
The first block row of $R_0(t)\mathcal L$ is the unscaled
row of the three pieces at $t$. The second block row is
the unscaled first row at $-t$ times
$J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$
on the two end copies, by anticommutation of $H_0$ with the
leg rotation. Thus the compression to the first row and the
column $\binom1{\mathrm i}$ uses these rows and their adjoints,
with just spectral reflection and a fixed end rotation on
the right. Both commute with $P_{\rm in}$. Integrate with
$dt/\pi$ to get the difference of $K+\mathrm i F$,
then multiply by $1-m$. The bounded middle factors give
the first line of (4) exactly.

For the second line use
$R_1(-t)-R_0(-t)=-R_1(-t)(H_1-H_0)R_0(-t)$
from the first leg to the two outer ends. The last factor
at the interior projections is the adjoint row at $t$.
From these projections to the two outer ends the resolvent
of $H_1$ has norm at most
$C e^{-c d}(1/2+t^2)^{-1/2}$. Indeed their distance in
the doubled time coordinate is at least $d-1$, so the
exponential conjugation of [interval observation §2](overlap_interval_observation_dec20.md)
applies. The first term uses the outer rows of the two
short doubles. This proves (4) after scaling by $\sqrt{1-m}$,
including $m=1$. The same identity compressed at the outside
at both ends gives
$$
 \sup_\theta\left\|P_Y(\theta)
       -U\left(\bigoplus_I P_I(\theta)\right)U^\dagger\right\|
                        \le C e^{-c d}.                             \tag{5}
$$
Here the parentheses mean the outer compression of the
direct sum. In the symbol the constant term cancels and the
other term is the end compression of the resolvent times
the fixed $J$.

## 2. Amplification at the join

Put $G=1+L_1\mathcal W$. By [trim (3)](overlap_frequency_trim_dec20.md)
and (4),
$$
 \begin{aligned}
 W_{Y,m}
    &=R\mathcal W R^\dagger
           -R\mathcal W L_1\mathcal W G^{-1}R^\dagger,\\
 \|R\mathcal W R^\dagger-U\mathcal W U^\dagger\|_1
                                      &\le C_L A e^{-c d}.
 \end{aligned}
$$
By transmission (2), $U\mathcal W P_{\rm in}$ is a sum
of an operator of norm at most $C e^{-c'/\tau}$ and one of
rank at most $C_L A\tau$. In fact only the two short pieces
connect an outer end to an inner end, with opposite directions
on the two pieces. The same decomposition holds for
$R\mathcal W P_{\rm in}$ by contractivity and (4).
As in trim §1, discard rank at most
$2\tau L(Y,d)/c'$ from $G^{-1}$ to keep norm at most
$e^{c'/(2\tau)}$. In the second term discard also the stated
small-rank part of $R\mathcal W P_{\rm in}$ just specified.
The remaining trace norm is bounded by
$C e^{-c'/(2\tau)}\|\mathcal W\|_1$.
The total difference $W_{Y,m}-U\mathcal W U^\dagger$
has norm at most two, regardless of the sizes of the discarded
terms. Rank interlacing proves
$$
             \|W_{Y,m}-U\mathcal W U^\dagger\|_1\le C_L A\tau.      \tag{6}
$$
The relation $L_1=P_{\rm in}L_1P_{\rm in}$ is essential here.

## 3. Comparing the outer compressions

On each of the two short intervals set its internal temporal
links to identity starting at the outer slice, with gauge
transformation identity there. Propagate independently on
the two ends. The outer blocks in (5)–(6) are unchanged in
these frames. The squared chord between successive spatial
links in these coordinates equals $2E_f$ for their temporal
face. Telescoping from the outer slice and applying
Cauchy–Schwarz at depth $j$ costs a factor $j$ on its
summed squared steps. Sum through $d-1$ and use (2) and
the two internal face bounds. The sum of squared link
differences on corresponding ends is at most
$$
            C_L(d A/\beta+d^3 A/\beta)
                          \le C_L A \tau^9 .
$$
The two short doubled Wilson matrices thus differ in
Hilbert–Schmidt norm by at most $C_L\sqrt A\,\tau^{9/2}$.
Use transmission (6) and the triangle inequality with (6)
above to prove the first line of (3), since
$\tau^{9/2}\tau^{-2}\le\tau$. For the second use (5), the
resolvent identity in each end symbol and the uniform gap
there, converting the operator error of (5) to a matrix
Hilbert–Schmidt error at cost $C\sqrt A$. This proves (3).

The [exact checks](check_overlap_frequency_ends_dec20.py)
verify the two row identities, projection support,
noncommuting joining order, inverse losses and depth powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
