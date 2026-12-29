# The joint measured coefficient at intersecting physical supports

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **e7db1f6d2b0de9b82d78787e7297ec7be25505a0**.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic gauge links, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturations and one original signed vacuum division. Use the
almost-every-coupling and zero-energy selections of the increasing
schedule. Take the cutoff limit at fixed selected period before the
period limit. Assume the hypotheses of the cited adjoint results,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7, pp. 954–955.

* [Registry §§1–3](overlap_collision_registry_dec28.md)
  **83d1e2117f7a077d4a060be1e04f6446dfe6a533**.
* [Numbers §§1–3](overlap_collision_numbers_dec28.md)
  **14a67341612bd4fc85a2af28399f8f97ed5a08b6**.
* [Local (1)](overlap_collision_local_dec28.md)
  **a3fd7fa824880797a5f6365857712b812c2504fe**.
* [Averages (1) and §3](overlap_collision_averages_dec28.md)
  **aa41eaf2c711b2c2e00d93df95cd6ac2a6d46d05**.
* [Terminals (1) and §§2–4](overlap_collision_terminals_dec28.md)
  **d68eb15dcf4a7dc647e71e778c2013fb599f8c3e**.
* [Singlets (1)](overlap_collision_singlets_dec28.md)
  **620df1fb147ddb32333107c16c7fad3d9828ae4d**.
* [Triples (1)–(2) and §§2–5](overlap_hybrid_triples_dec28.md)
  **3a3c9abc70c7fe396764cedc84e07621e01185c5**.
* [Limit §1](overlap_hybrid_limit_dec28.md)
  **a4cebaacb6687b71e8fd285aad995f0b4b28ef44**.
* [Double (1) and §§2–3](overlap_hybrid_bilinear_dec28.md)
  **9c2a18ae70b7cb9f6d476ba1745c86b9eda1cb95**.
* [Projection §§1–6](overlap_cubic_projection_dec28.md)
  **4c37fdd332e5340d13ac04b75fa64ee323406e7e**.
* [Count §4](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Local cubic §3](overlap_local_cubic_rows_dec28.md)
  **79cf508da1577186b163aab2caf39d550ecbc2d9**.
* [Rays §3](overlap_breaking_rays_contacts_dec28.md)
  **f49dbe7b9e69e638c3c9f44890d7ba02c853df76**.
* [Table §§1,4](overlap_joint_schedule_table_dec26.md)
  **e740066ac9bbe1c41b68ec70286c9397fefc5486**.
* [Mixed §§4–5](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.
* [Products §§4–5](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.

## 1. The measured coefficient in the negative-field convention

Use the full list of Terminals. Fix $\delta,\theta$
independently in $\{0,1\}$. As there $\delta=0$
cancels the **literal** two-path shifts at the
active bilinears inside the integral. We also
permit removing the numerical local double at
a bilinear, by $\theta=1$. This latter operation
is **after** integration and uses the number
with the original columns in Numbers §1.

Use $E_<,E_\ge,\bar E_<$, probability
product Haar $dH$ and the actual graph $W$
of Averages (1). Use the following notation
for the exterior factors.

* $\nu(V)$ is Local §1 on the original
  physical list, with no elementary sources
  and no extra observations, retaining the
  full output and history $A$.
* $S(H)$ and $D_{\rm tr}(H)$ are the path
  exponent and projected triple polynomial of
  Triples §§1–2 for the available positions.
  The latter requires the original physical
  occurrence $U$ and exactly three equations,
  at least two transported.
* Split Double (1) into its two-local part
  $Q_{\rm tab}$ and its two-transported part
  $Q_{\rm path}(H)$. Its mixed part is zero.
  Only **active** positions contribute. Keep
  each of the two $a^{-1/2}$ factors canceled
  by the $a$ of that position. The signed
  spin matrix is $\Gamma_i$ of Double (1),
  including for two identical path choices
  with different spin labels.
* $B_{\rm tab}$ is the discrete local
  equation-to-ordinary form of Limit §1.
  Use $B_{\rm loc},Q_{\rm loc},T,K$ from
  Numbers §§1–3, with either allowed choice
  of $K$, including the numerical pair.

Take the tensor product of the indicated
measures and the disjoint-label product in
the original source algebra including the
relative order with the output. Put
$$
 \begin{aligned}
    F_{\delta,\theta}
        &=e^{-d_B-K-\theta Q_{\rm loc}}X[\delta],\\
    G_{\delta,\theta}
        &=\bar E_<\,e^{B_{\rm loc}+(1-\theta)Q_{\rm loc}+T}\\
        &\quad\cdot W_*\left(
             E_\ge e^{S(H)+\delta Q_{\rm path}(H)+D_{\rm tr}(H)}
                   \,dH\right)\otimes\nu(V),\\
    \mathfrak m_N^{\delta,\theta}
        &=\bar E_<\,W_*\left(
          E_\ge e^{B_{\rm tab}+S(H)+(1-\theta)Q_{\rm tab}
                             +\delta Q_{\rm path}(H)}\,dH\right).
 \end{aligned}
$$
Here a physical label used in an exterior
factor is **deleted** from the other factors,
including from every physical subtraction
on the complement. Thus $\mathfrak m_N^{0,1}$
is the ordinary discrete elementary comparison.

For each fixed coefficient $I$ at fixed
sufficiently large $d,t$ and cutoff $N$,
$$
 \boxed{\begin{aligned}
    \|[F_{\delta,\theta}-G_{\delta,\theta}]_I\|_{\rm TV}
                     &\le C e^{-c y^{1/40}},\\
    \|[F_{\delta,\theta}-
          \mathfrak m_N^{\delta,\theta}\otimes\nu(V)]_I\|_{\rm TV}
                     &\le C y^{-1/60}.
 \end{aligned}}                                                    \tag{1}
$$
The physical reference vectors for the
bilinears may move in bounded sets. In
particular the fixed basis estimates in
this note do not assume a rate for their
convergence. No factor involving an
assigned single hit on $U$ occurs in (1)
because the input was $X$.

## 2. Geometry and rotations

First take $\theta=0$ and apply Terminals (1).
A remaining position either participates in
a listed scalar, in the possible designated
cubic or in the unshifted physical product.
The latter includes all its compact
position terms when $U$ is still available.
The proof uses the geometry of Triples §§3–4
with the bilinear extension Double §3.
We verify the changes in its hypotheses.

1. At fixed relative offsets retain the
   longer truncations of Terminals and
   exclude the exceptional geometries in
   Projection §§2–5. Use the union at
   every intermediate stage, testing both
   faces of each intermediate ternary
   subcell as in Triples. Restrictions
   are imposed only on the listed scalar
   or cubic positions with the other
   such data fixed. At a cubic the loss
   is a fraction at most $C y^C M^{-1/4}$.
   Use Projection §3 at scalar sites with
   the scalar budgets of Terminals §2.
   Those include $Cz$ for a two-path
   shift on a bilinear on a site fraction
   $z$. The ray counts of Count §4 apply
   also to its two paths. Because the
   unshifted physical positions have no
   exposed ends they are **never** put
   on a forbidden list for these fractions.
   The restricted bound of Terminals §4
   gives total error $C M^{-1/5}$.

2. Every unshifted physical entry, also
   a diagonal term in the exponent, has
   the singlet transformation under the
   restricted rotations of Projection.
   Using several labels on the same
   site or link just multiplies the
   corresponding identities. Only in the
   arbitrary-power stretch errors expand
   the remaining physical placements, as
   in Averages §3. They allow avoiding
   those boundedly many windows by the
   same bond selection, with all of the
   polynomial costs, even of the numbers.
   The physical coefficient after a
   numerical choice uses precisely its
   remaining labels. In particular a
   scalar consuming $B_i$ and a compact
   $L_i$ are disjoint alternatives.
3. Apply Projection §§3–6 and Rays §3.
   At a path scalar this gives its ordered
   color comparison, retaining a joint
   birth where prescribed. At two path hits
   on an active $B_i$ use the same two
   **color maps** with the external spin
   matrix held fixed as in Double §3.
   There is no birth or ordinary half form
   on this pair. Equal-anchor copies of a
   ray cancel in that color contraction.
   Use initially only coincident smaller
   nested roots below the auxiliary grid
   $h'$ of Projection.
4. At the cubic, when present, use the
   unexposed-root rotation or the common
   stretch as in Triples §3. The unpaired
   small root and the lone third factor
   on an exposed stretch give zero. With
   three factors a metric averaged over
   just two incoming indices of an
   alternating tensor gives zero as well.
   The tree face tests, reduced run orders
   and ray coincidences therefore give
   the same permitted incoming connectors.
   Two paths use the metric with divisor
   three, three the alternating volume
   with divisor six. The third local shift
   at two paths transforms like the filled
   letter by Local cubic §3, without
   supplying another open end. This leaves
   the invariant local group of Singlets.
   In particular these rules concern the
   actual last common vertex, including
   the root rotation at a common part of
   length zero.

The rotations and comparisons use all
other connectors, the large gauge positions
and the observation $W$ together. Projection
§6 gives the one exterior Haar experiment.
The small windows are still inside the
physical integration. Use Singlets (1)
on the good geometries with the cubic,
if present. It removes the one-letter case
and retains exactly the means of Triples
§2 on two paths with the extra local hit
or on three paths. Its errors allow all
the fixed polynomial budgets at this
step. For the assignments with no cubic
the scalar comparisons are the same.
This argument needs no lower bound on
the distance from the cubic to the
unshifted bilinears.

## 3. Summation with the observation

The fully shifted means have the site bound
$C a^4\beta_N^{-1/2}$ after their relative
offset sums by Triples §4. In particular
with one local cohit use the mean of its
norm against the divided bounded kernel
and unitary tails and apply Table §4.
The bound includes the inverse segment
choices in the exterior connector, all
orthogonal. The unshifted coefficient
at fixed small windows now costs at
most $C_\epsilon M^\epsilon$ by Local (1)
with $p=J=0$. Thus one can restore the
auxiliary exclusions on the *numerical*
expressions using the same conditional
fractions, with loss $C M^{-1/5}$.
Keep exactly the internal rules of
Triples §2, even where the proof had to
choose an auxiliary working stretch.

Restore also the smaller noncoincident
nested roots on the common Haar space.
By Triples §4 an exposed end of another
factor is necessary at a smaller root
for a nonzero Haar integral of that
entry. With the other choices fixed
the bound for all such sites is
$C y^C a^{15/4}(h')^4$ at the prescribed
widths. This applies also to the
bilinear scalar by Double §3. Telescope
on that same graph. Neither the original
integrated physical product nor the
smaller window positions supply any
exterior end in this calculation.

All remaining numerical factors are now
independent of the small site choices.
Use the first line of Averages (1) on
the actual sum over them. Charge all
the other bounded coefficients and
their fixed-order permutations. Every
scalar monomial consumes its own labels
and is even including those labels.
The exponential counts each unordered
choice once. In particular the sum over
cubic shifts already contains the ordered
slot permutations, and the half in the
double gives the full skew coefficient.
This proves the first line of (1) at
$\theta=0$. Since $Q_{\rm loc}$ is bounded
on the stated bases by Table §4 and
Double §3, multiplication by its negative
exponential proves the assertion also for
$\theta=1$.

## 4. Reduction to a bounded discrete comparison

Each $\nu(V)$ is uniformly bounded on
the original tests. When $U$ occurs, use
its prescribed expansion with **all**
incident terms and apply Mixed §§4–5,
including (6) and the translation correction.
When it does not occur, use Products
§§4–5 and the same physical correction.
These estimates are on the whole product
and every restriction. In particular they
apply on a term containing two unshifted
positions with identical supports.
The upper bounds on a fixed basis give
the assertion on bounded reference vectors
by multilinearity. We have made no estimate
by separately integrating the positions of
the expanded product in absolute value.

By Triples (2) discard $D_{\rm tr},T$ with
cost $C(\beta_N^{-1/2}+y^{-1/30})$.
Use Table §4 as in Limit §1 and Double §3
to replace $B_{\rm loc},Q_{\rm loc}$ wherever
still present by $B_{\rm tab},Q_{\rm tab}$
with cost $C y^{-1/60}$. The bilinear
comparison has only one extra smooth
site factor and the bounded matrix
of Double (1). The prescribed gauge and
scalar budgets on the Haar side give
uniform bounds on all the other factors.
This proves the second line of (1)
since $\beta_N\asymp y$. In particular
the two local entries of an active
bilinear may not simply be set to zero
on the grounds that the pure elementary
equation square was corrected. No
convergence rate for $\nu(V)$ has been
deduced from (1).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
