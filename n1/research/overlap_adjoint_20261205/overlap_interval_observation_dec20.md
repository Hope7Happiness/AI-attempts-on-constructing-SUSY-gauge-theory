# Observation of disjoint time intervals inside one Wilson sign

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use [link (1)–(5)](overlap_cut_observation_dec19.md),
[mixed (1)–(3)](overlap_cut_mixed_dec19.md) and
[slab (1)–(2)](overlap_cut_slabs_dec19.md) at the input main.
The physical operator is the full
[November overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64)
$D=(1+\Gamma\,\mathrm{sign}(H))/2$, where
$\Gamma=\mathrm{chir}$ and $H$ is the Hermitian Wilson matrix.
Keep the original adjoint, real antiperiodic temporal seam,
periodic spatial spin and [smooth gauge support](gauge_weight.md).
All intervals have the whole periodic spatial slice.
The field on the full time circle is admitted. We work at fixed
links, with no equality imposed between spatial links near a cut.

## 1. The simultaneous compression

Take disjoint consecutive intervals $I$ of at least two time
slices, possibly adjacent, in a time circle. Internal bonds and
the Wilson diagonal on each $I$ define $H_I$. Carry any internal
thermal sign along, or move it to a boundary by site signs.
Write $L_I$ for insertion of the $\Pi_-$ spin at its first slice
and $\Pi_+$ at its last, $P_I=L_I L_I^\dagger$, and use the
reflected double of link (1) with diagonal $H_I,-H_I$ and
off-diagonal $P_I$. Its sign has first row $K_I,F_I$,
with $F_I=T_I T_I^\dagger$ for the integrated row $T_I$ of
link §2. The double has all new crossing faces identity.
The full and doubled Wilson matrices have spectra in
$1/\sqrt2\le|\lambda|\le7$, also for unequal lengths by
[the same closed-support gap](plaquette_low_mode_count.md).
No Dirichlet gap is needed.

Let $i$ include the direct sum of the interval fields in the
physical torus, with the site signs if used. Put
$\mathcal T=\bigoplus_I T_I$. Then with an absolute constant
independent of all lengths and of the number of intervals,
$$
 \boxed{\begin{aligned}
 i^\dagger\mathrm{sign}(H)i-\bigoplus_I K_I
                &=\mathcal T C_1\mathcal T^\dagger,\\
 (1-ii^\dagger)\mathrm{sign}(H)i
                &= C_2\mathcal T^\dagger,\qquad
                       \|C_1\|+\|C_2\|\le C .
 \end{aligned}}                                                      \tag{1}
$$
Here the operators $C_1,C_2$ are bounded factors on the
indicated auxiliary function spaces. One may take $C_1$
Hermitian by averaging with its adjoint.

To prove (1), attach one auxiliary mirror copy to each selected
interval. On this enlarged space let $H^{(0)}$ be the direct sum
of their doubles and identity on unselected physical sites.
Take $H^{(1)}$ to be the full physical matrix and identity
on the mirror copies. Write $\Delta=H^{(1)}-H^{(0)}$ and
$R_j(t)=(H^{(j)}-\mathrm i t)^{-1}$ for $j=0,1$. Let $P$
project onto all auxiliary copies, all unselected sites and
the subspaces $P_I$ in the selected physical intervals.
Then $\Delta=P\Delta P$, $\|\Delta\|\le14$.
In fact the incoming backward Wilson hop at the first slice
has range $\Gamma\Pi_+=\Pi_-\Gamma$ and the incoming forward
one at the last has range $\Gamma\Pi_-=\Pi_+\Gamma$,
with the respective unitary transports and seam signs.
This also checks an interface between two selected intervals
by Hermiticity. Removing the auxiliary couplings uses exactly
the same end projections.

For the pointwise row $\mathcal T(t)=\bigoplus_I T_I(t)$ we have
$$
 P R_0(t)i=B(t)\mathcal T(-t)^\dagger,\qquad \|B(t)\|\le C .         \tag{2}
$$
Indeed in each double the physical end component is $L_I$
times the first component of $T_I(-t)^\dagger$. The mirror
component is $(R_{II})_{21}(t)=T_I(-t)T_I(-t)^\dagger$
by the adjoint of the boundary square at $-t$.
The unselected component is zero. The direct sum norm uses
the maximum of the component bounds.

Use the two orders of the resolvent identity:
$$
 \begin{aligned}
 R_1&=R_0-R_0\Delta R_0+R_0\Delta R_1\Delta R_0,\\
 R_1 i&=R_0 i-R_1\Delta P R_0 i .
 \end{aligned}
$$
By (2) the compressed difference in the first line is
$$
 \mathcal T(t) B(-t)^\dagger
       (-\Delta+\Delta R_1(t)\Delta)B(t)\mathcal T(-t)^\dagger .
$$
The middle multiplier has uniformly bounded norm. Integrating
with $dt/\pi$ yields the first line of (1), with reflection
of the argument in the right function. The off-interval
physical output in the second resolvent line has only the
second term. Its left factor has norm bounded by
$C(1/2+t^2)^{-1/2}$, square integrable. This gives the
second line of (1) by Cauchy–Schwarz. Both differences are
absolutely integrable since the row norm has that same decay.
The diagonal signs use symmetric truncation as in link §2.

## 2. Strictly smaller intervals

Use the preceding proof in the full **reflected double** of
an interval $Y$, with the selected $I$ inside its first leg.
Suppose all $I$ are separated from the two ends of $Y$ by
at least $d$ layers, meaning at least $d$ omitted slices
on the left and the right. Write $i$ now for inclusion
into the first leg. Then
$$
 \boxed{\displaystyle
      T_Y^\dagger i=B\,\mathcal T^\dagger,\quad
      \|B\|\le C e^{-c d},\qquad
      i^\dagger F_Y i\le C^2e^{-2cd}\bigoplus_I F_I .}               \tag{3}
$$
This includes $d=0$ at a touching end.

For $d\ge1$, use $R_1(-t)i$ in the second resolvent line and
read its two end components with $\mathrm{diag}(L_Y,L_Y)^\dagger$.
They are $T_Y(t)^\dagger i$. The unperturbed term vanishes.
In $\Delta P R_0(-t)i$ the physical output is supported on
the selected ends and their nearest neighbors, since
$R_0(-t)i$ has no unselected physical component. The auxiliary
mirror output does not reach a physical row of $R_1$.
Every contributing site therefore has distance at least
$d-1$ from the two observed ends of the double, measured
along its time circle. Conjugate the full stencil by the
exponential of $c$ times this distance, choosing either sign.
Only the two temporal shifts change and the norm difference
is at most $2(e^c-1)$. Choose $c>0$ so that this is less
than $1/(2\sqrt2)$. The inverse identity gives a conjugated
resolvent norm at most $2(1/2+t^2)^{-1/2}$. The desired
boundary row thus costs $C e^{-cd}$ uniformly in $t$.
Use (2) with time argument $-t$ and take the direct function
space multiplier for $B$. At $d=0$ the first resolvent term
at a touching end is itself a component of the selected end
observations, since a touching first or last slice has the
same time projection there. The second term needs only the
unweighted gap. Squaring the factorization gives (3).

A useful consequence of (1) on the same double is
$$
 i^\dagger K_Y i-\bigoplus_I K_I=\mathcal T C_3\mathcal T^\dagger,
                      \qquad \|C_3\|\le C .                         \tag{4}
$$
In contrast, applying (1) on the original circle uses the
physical sign on that circle. The interior operators $K_I$
are identical in both comparisons. These statements involve
no singular-value cutoff on $D$ and no integral over links.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
