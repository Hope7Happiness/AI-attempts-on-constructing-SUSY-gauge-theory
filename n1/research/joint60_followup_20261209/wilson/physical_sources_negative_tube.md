# Complete bounded-row physical sources throughout the shrinking negative-mass tube

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root`.
Date: 9 December 2026, Asia/Shanghai. Existing Issues #16 and #270;
Wilson–Majorana C14/C18 supplier. Input main:
`fc5e916a1e54ce8b706c9bd33968612c6573233f`.

## 1. Exact result and inherited objects

The earlier
[`conditional_density_and_full_sources.md`](../../stage35_followup_20261124/sources/conditional_density_and_full_sources.md)
proves complete physically normalized bounded-row source estimates at
nonnegative bare mass. Its companion
[`negative_mass_density_boundary.md`](../../stage35_followup_20261124/sources/negative_mass_density_boundary.md)
identifies two missing steps at negative mass: the original absolute-to-signed
partition comparison and the failure of a pointwise coercive inverse bound.
This note supplies both steps, after integration, on the entire prescribed
shrinking tube

\[
-\frac1{12V}\le m\le0.
\tag{1}
\]

The complete Wilson matrix, all four spinor and three color entries,
antiperiodic temporal fermions, periodic gauge history and integrated temporal
holonomy remain unchanged. Every physical source coefficient keeps the
original signed denominator `Z_m`. The gauge-history partition used below
is only an estimate of the complete integral; both parts are retained.

Use the notation of those two source notes: `V` is the number of spacetime
sites; `K=Re D_W(0)` is the full positive covariant form; `lambda_L` is
the lowest eigenvalue of its internal-edge form on a fixed `L^4` cube;
`F(U)` is a complete compatible list of the original physical source rows;
`P_{m,I}(U)` is its undivided source coefficient for an ordered even subset
`I` of size `2k`, with `k>=1`. The empty coefficient is bounded separately
by (6). All rows may depend on the entire gauge history. The
inherited deterministic row budget is

\[
\|F|_{\mathrm{cube}}(U)\|^2\le b_{\mathrm{cube}},
\qquad B_F=\sum_{\mathrm{cubes}}b_{\mathrm{cube}},
\qquad \|F(U)\|^2\le B_F.
\tag{2}
\]

The source-compatible completion, if needed, is exactly the four-row
completion in the earlier theorem, including its stated factor of at most
four in `B_F`. It does not replace any requested source. Choose a fixed
integer `L>=2`, with all lattice periods divisible by `L`, so that

\[
p_L=L^3(3L-4)>k+1.
\tag{3}
\]

The same explicit single-link density constant is

\[
M(g)=\frac{e\pi^2 4^{27}49^6}{32}
       \left(1+\frac{48\sqrt3}{g^2}\right)^3.
\tag{4}
\]

For every bounded measurable full-history gauge spectator `O`, the new
estimate is

\[
\boxed{\begin{aligned}
\frac1{Z_m}\int e^{-S_W/g^2}|O(U)P_{m,I}(U)|\,dU
\le{}&3\|O\|_\infty B_F^k M(g)^{4(L-1)L^3}\\
&\times\left[
2^k\frac{p_L}{p_L-k}(1024L^6)^k
 +\frac{e^6}{L^4}
       \left(\frac{1024L^6}{6}\right)^{p_L}
       V^{k+1-p_L}\right].
\end{aligned}}
\tag{5}
\]

Every constant and the full volume dependence in (5) are displayed.
Since (3) makes the last power at most `V^(-1)`, this bound has no
exponential or positive power loss in the ambient volume. It is a bound
for every degree of any fixed finite source list, after choosing one fixed
`L` large enough for its largest degree. All zero-mode saturated source
coefficients are included.

## 2. Exact suppliers and the two portions of the gauge integral

The companion
[`local_mass_history_bound.md`](local_mass_history_bound.md), equations
(7)–(13), proves the pointwise scalar-mass coefficient positivity and
the comparison

\[
1\le\frac{Z_{\rm abs}(m)}{Z_m}<3
\quad\hbox{on (1)}.
\tag{6}
\]

The separate [full-source companion](full_source_negative_mass_bound.md),
equations (11)–(13), proves the undivided exterior estimate
for any complete ordered list of `2k` rows:

\[
|P_{m,I}(U)|
\le B_F^k t^{-k}P_{|m|+t}(U),
\qquad t>0,
\tag{7}
\]

where the scalar `t` is the inherited positive mass increment in
[`full_block_source_probe.md`](../../stage35_20261124/sources/full_block_source_probe.md).
Here `P_{|m|+t}` is the normalized, undivided vacuum Pfaffian at the
indicated positive mass, on the original full field space. Equation (7)
uses an exterior coefficient norm and a positive matrix comparison. It
does not invert the original negative-mass matrix. Its proof and exact
verification are supplied separately in this packet; the original
nonnegative-mass exterior identity is attributed to the cited older note.

Partition the complete gauge integration into the event on which every
one of the `V/L^4` disjoint cubes satisfies

\[
\lambda_L>2|m|,
\tag{8}
\]

and its complement. No field or source is dropped from either integral.
All conditional estimates used below concern the original full compact
gauge law or an explicitly displayed comparison with its original
normalization.

## 3. On the event (8), the actual negative-mass inverse is controlled

The internal-edge cube forms sum to a form no larger than the full `K`.
The inter-cube edges and the thermal seam contribute nonnegative squares.
Thus (8) implies

\[
K>2|m|I,
\qquad
\operatorname{Re}D_W(m)=K-|m|I\ge\frac12K.
\tag{9}
\]

The full matrix is invertible on this event. Applying the same accretive
inverse argument as the earlier theorem, now with real part at least
`1/2`, gives

\[
\|K^{1/2}D_W(m)^{-1}K^{1/2}\|\le2,
\qquad
\|F D_W(m)^{-1}F^\dagger\|
\le2\sum_{\mathrm{cubes}}
       \frac{b_{\mathrm{cube}}}{\lambda_L}.
\tag{10}
\]

The full Pfaffian source identity bounds the degree `2k` coefficient
by the absolute vacuum Pfaffian times the `k`th power of the last norm.
The negative-mass density lemma proves, under the absolute-Pfaffian
comparison law, the unchanged local moment bound

\[
\mathbb E_{\mu_{\rm abs}(m)}\lambda_L^{-k}
\le M(g)^{4(L-1)L^3}
       \frac{p_L}{p_L-k}(1024L^6)^k.
\tag{11}
\]

The deterministic inequality

\[
\left(\sum_{\mathrm{cubes}}
  \frac{b_{\mathrm{cube}}}{\lambda_L}\right)^k
\le B_F^{k-1}\sum_{\mathrm{cubes}}
       b_{\mathrm{cube}}\lambda_L^{-k}
\tag{12}
\]

then gives, after extending the nonnegative comparison integrand to all
gauge histories and multiplying by the exact factor in (6),

\[
\frac1{Z_m}\int_{(8)} e^{-S_W/g^2}|O P_{m,I}|\,dU
\le3\|O\|_\infty 2^k B_F^k
 M(g)^{4(L-1)L^3}
 \frac{p_L}{p_L-k}(1024L^6)^k.
\tag{13}
\]

There is no assertion that the absolute-Pfaffian ensemble is the physical
theory. Equation (13) keeps its conversion back to `Z_m` explicitly.

## 4. The complementary event, including exact kernels

Use the undivided bound (7) with the positive mass increment `t=1/V`:

\[
|P_{m,I}(U)|\le B_F^k V^k P_{|m|+1/V}(U).
\tag{14}
\]

The existing local-mass transfer bound, followed by the uniform mass
comparison in the companion mass proof, gives

\[
\begin{aligned}
\frac{Z_{|m|+1/V}}{Z_m}
&=\frac{Z_{|m|+1/V}}{Z_{|m|}}
  \frac{Z_{|m|}}{Z_m}\\
&\le\left(1+\frac1{V(1+|m|)}\right)^{6V}
 \left(\frac{1+|m|}{1+m}\right)^{6V}
<3e^6.
\end{aligned}
\tag{15}
\]

At this shifted positive mass, the old conditional-density argument is
valid for every exterior configuration and is independent of the mass.
Its local Haar tail therefore implies

\[
\Pr_{\mu_{|m|+1/V}}(\lambda_L\le2|m|)
\le M(g)^{4(L-1)L^3}
       (2048L^6|m|)^{p_L}
\le M(g)^{4(L-1)L^3}
       \left(\frac{1024L^6}{6V}\right)^{p_L}.
\tag{16}
\]

The first bound remains valid when its right side exceeds one; the
underlying sharper tail is the minimum with one. At `m=0` the exceptional
event has zero probability by the same Haar tail and finite conditional
density. A union bound over all `V/L^4` cubes requires no independence
under the physical law. Equations (14)–(16) yield

\[
\begin{aligned}
&\frac1{Z_m}\int_{\mathrm{complement\ of}\ (8)}
            e^{-S_W/g^2}|O P_{m,I}|\,dU\\
&\quad\le3e^6\|O\|_\infty B_F^k
 M(g)^{4(L-1)L^3}
 \frac1{L^4}\left(\frac{1024L^6}{6}\right)^{p_L}
 V^{k+1-p_L}.
\end{aligned}
\tag{17}
\]

This estimate uses no negative-mass inverse. In particular, a background
on which the vacuum Pfaffian vanishes while a saturated source coefficient
is nonzero remains controlled by (14). Adding (13) and (17) proves (5).

## 5. Physical refinement and its precise obstruction

Keep the inherited physical sequence, at fixed physical period `ell`,
and fixed positive physical source sides `R_j`:

\[
V=N^4,\qquad a=\ell/N,\qquad
g_N^2=K/\log N,\qquad
-\frac1{12N^4}\le m_N\le0.
\tag{18}
\]

In (18), `K>0` is the existing scalar coupling parameter of the prior
physical sequence, distinct from the covariant matrix form denoted `K`
in Sections 1–3. This reuse follows the cited source; the expression
`g_N^2=K/log N` always refers to the scalar. The original compatible
hierarchical rows obey exactly the earlier deterministic estimate

\[
B_F\le\frac{\ell}{N}\sum_jR_j^{-4}.
\tag{19}
\]

The previously declared quantities
`E_L=4(L-1)L^3`, `P_L=3E_L`, `c_K=48 sqrt(3)/K`, and
`A_F=ell sum_j R_j^(-4)` retain their meanings in Section 6 of the
nonnegative-mass source theorem. Equations (3)–(5) and (19) give the
fully explicit bound

\[
\begin{aligned}
\frac1{Z_{m_N}}\int e^{-S_W/g_N^2}|O P_{m_N,I}|\,dU
\le{}&3\|O\|_\infty A_F^k
\left(\frac{e\pi^2 4^{27}49^6}{32}\right)^{E_L}\\
&\times\left[
2^k\frac{p_L}{p_L-k}(1024L^6)^k
+\frac{e^6}{L^4}\left(\frac{1024L^6}{6}\right)^{p_L}
\right]
N^{-k}(1+c_K\log N)^{P_L}.
\end{aligned}
\tag{20}
\]

For every positive source degree, the same explicit maximization used in
the older theorem gives

\[
N^{-k}(1+c_K\log N)^{P_L}
\le N^{-k/2}
\left[1+\sum_{s=1}^{P_L}\binom{P_L}{s}
 c_K^s\left(\frac{2s}{ek}\right)^s\right].
\tag{21}
\]

Thus every nonempty coefficient of every fixed finite compatible
bounded-row physical source list tends to zero in absolute gauge-integrated
norm, uniformly over bounded full-history gauge spectators, throughout
the complete negative tube (18). Every odd coefficient is exactly zero
by fermion parity. Choosing `L=3^q` sufficiently large retains a cofinal
subsequence of the original scale-three lattices and controls every nonempty
even coefficient of the fixed source list at once. The finite sum of these
bounds together with (6) controls its complete exterior source polynomial;
only its nonempty part is asserted to vanish.

Together with the already proved nonnegative-mass theorem, the same
vanishing conclusion holds for any sequence in the whole original
window

\[
-\frac1{12N^4}\le m_N\le\frac1{2592},
\tag{22}
\]

with the stated source normalization and compatible refinements.
Any fixed power of `log N` multiplying the source rows is absorbed by
the finite binomial estimate (21). A nonzero limiting coefficient in
this bounded-row algebra cannot be obtained while retaining all those
conditions.

This is an obstruction for the declared source algebra and mass window,
not a theorem that every possible gluino observable or interacting
continuum theory is trivial. Fine-curvature rows, current insertions,
cutoff-dependent composite counterterms and rows with additional powers
of `a^(-1)` are outside the bounded-row hypothesis. The theorem supplies
no new interacting critical trajectory and does not settle the original
full C14 criterion, C15 next-input closure, C16 physical tuning, or the
complete current hierarchy. The larger compact negative-mass intervals
are not covered by (5). No criterion, route, mass prescription or score
is changed here.

## 6. Review and reproduction scope

The analytic result is the complete argument (5)–(22), with the exact
upstream density, inverse-moment and physical-row inputs named above.
The two new companion proofs supply (6) and (7). Their finite exact
checks verify the scalar-mass polynomial and complete exterior algebra,
including vacuum-zero cases; those finite checks alone do not certify
the volume-uniform analytic argument in this note. A distinct internal
AI reviewer must review the source contraction, the two gauge portions,
all powers of `V`, and the exact limiting scope before publication.
