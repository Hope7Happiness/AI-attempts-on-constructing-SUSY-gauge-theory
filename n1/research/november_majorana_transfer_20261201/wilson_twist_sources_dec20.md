# Wilson sources with fixed temporal links and changing static representations

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Input main
**d6806aaa503ba15f19d2b88d72c5a8fe678c0e01**.

Use [the static sum (1)–(5)](wilson_twist_charge_dec20.md)
at **53fdebba9f4738e347f6ccc1afb36fca0d40a4ff**.
Keep the full signed measure there, its original thermal
normalization $Z_\eta$ and all its parameter ranges.
Let $P_{\le K_*}$ retain the isotypic projections with total
doubled spin at most $K_*$. We estimate the error of
using this projection **at every time** before integration
of the temporal links. Sector projections do not commute
with all insertions.

## 1. An estimate with arbitrary temporal link tests

Keep an arbitrary array of temporal links $g_t$ fixed.
Use the unrestricted one-step operator $T'=B^{1/2}KB^{1/2}$
and site representation $G$ in static sum §1.
Insert bounded operators $A_t$ on the full spatial space,
including identity on any unmarked slices. Each may depend
measurably on **all** $g_t$, with norm at most $a_t$
uniformly in them. For multiplication operators the
remaining variable is the spatial link array of that slice.
Write
$$
  I(g)=\frac{1}{Z_\eta}
       \operatorname{Tr}\prod_{\substack{0\le t<N\\{\rm cyclic\ times}}}
                              A_t T' G(g_t).
$$
For the coherent prescription the product order and overall
permutation sign are those of [the complete transfer (8)–(15)](signed_pressure_dec12_inputs/source_transfer_theorem.md).
The bounds use its absolute value after the spatial integration
and Fock trace. They apply also with a unit scalar factor at
the prescribed temporal array.

For every $t$ let $h_t\ge0$ satisfy the selection rule
$$
     P_l A_t P_j=0\quad\text{if}\quad
                          \big||l|-|j|\big|>h_t,\qquad
            H=\sum_{t\ {\rm times}} h_t.                            \tag{1}
$$
For example, multiplication transforming in a list of
irreducible representations of total doubled spin at most
$h_t$, or a linear combination of such components,
satisfies (1). Indeed on multiplying a vector of type $j$,
the output types occur in the tensor products with $j$,
so at each site the doubled spin can change by at most
the additional doubled spin there. Coefficients depending
only on the fixed temporal array do not change this test
on the spatial Hilbert space.

Write $I_{\le K_*}(g)$ for the trace with every $T'$ replaced
by $P_{\le K_*}T'$. Then
$$
 \boxed{\begin{aligned}
 |I(g)| &\le \frac{Z_{\rm un}}{Z_\eta}\prod_{t\ {\rm times}}a_t,\\
 |I(g)-I_{\le K_*}(g)|
   &\le N\exp\left(C N^3\beta^{-1/32}
                      -cN(K_*-H)/\beta\right)
                              \prod_{t\ {\rm times}}a_t,\qquad K_*\ge H .
 \end{aligned}}                                                       \tag{2}
$$
In fact the first line follows directly from Schatten
Hölder with exponent $N$ on all transfer factors and
operator norm on the rest. Telescope the second difference
in $N$ steps. At the changed factor insert the projection
onto $|l|>K_*$. Along a contributing word every total spin
at every other cut then exceeds $K_*-H$ by (1). Thus
insert $P_{>K_*-H}$ at **every** transfer factor in this
summand. This argument can first truncate each factor to
a finite upper spin bound. On removing that bound,
Schatten convergence holds by (1) of the static sum.
Each transfer including its projections now costs at most
$(\operatorname{Tr}P_{>K_*-H}T'^N)^{1/N}$, since $G(g_t)$
commutes with these projections and $T'$. The full $N$
powers give the third bound of static sum (3), proving (2).
Charging only the first projection would lose a factor of
$N$ in the negative exponent.

If $K_*\ge H+A_0 N^2\beta^{31/32}$ with $A_0$ sufficiently
large, the second line costs at most
$e^{-c' N^3\beta^{-1/32}}\prod_t a_t$. Both statements
remain true after multiplying by **any** temporal-link
function of modulus at most one and integrating all temporal
links in product Haar. Thus they are also bounds in the
total variation norm of the induced complex measure on
these links. At no stage is $I(g)$ divided by a possibly
zero conditional coefficient.

## 2. Contacts, spatial sums and ordered transports

A joint insertion of $p_t$ original linear gluino rows
on a spatial slice, with coefficient norms bounded by
$r_i$ there, has
$$
          a_t\le\left(\sqrt{2/(1+m)}\right)^{p_t}
                         \prod_{i\ {\rm rows}}r_i .                 \tag{3}
$$
Indeed split each row into annihilation and creation
parts, sort each list with the Grassmann signs, and use
[the canonical metric (4)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md).
The sum of the two norms of each split row is at most
$\sqrt2$ times its whole norm. Use one centering for the
full word, as proved by the [single compression (3)–(4)](wilson_joint_odd_blocks_dec14.md).
The real spin signs preserve the shift bounds for every
$\eta$. Both half densities are equivariant, so a bare
site row has $h_t=2$ from its adjoint color. A deterministic
linear combination over arbitrary sites costs the same
total spin two, since each summand changes that total
by at most two. The joint insertion of $p_t$ such rows
has $h_t=2p_t$. Gauge signs and scalar spinor contractions
are unchanged. Spatially invariant scalar factors bounded
by one cost neither norm nor charge.

An entry of any spatial path in doubled spin $s$
contributes at most $2s$ to $h_t$ by the two endpoints,
irrespective of its length and bends. The assertion still
holds with repeated links since it uses the transformation
law, including cancellation of the interior site rotations.
All contacts and all same-time gluino rows are taken before
applying (1). In particular a field transported along a
spatial path to a chosen vertex on the same slice has
total charge cost two by cancellation at the field site.

For a spacetime linear field with coefficients at time $t$
depending on the temporal array and that slice, one may
sum (3) over the time of each row. If its spatial counting
norm there is at most $r_i(t)$, the product of the
$\sum_{t\ {\rm times}} r_i(t)$ replaces the product of
row norms. This uses the first line of (2) without (1).
For the second line use a uniform $H$ for each resulting
word. For example the physical factors $a^{5/2}$ on a mesh
of spacing $a$ with bounded coefficients of fixed compact
physical support give $r_i(t)\le C a$ at at most $C/a$
times per field, hence a bounded factor per field.
For $p$ fixed such fields the first line gives a constant
in all-antiperiodic units for the all-antiperiodic spin,
and in physical units whenever $Z_4/Z_1$ is bounded by the
[endpoint comparison (1)](wilson_spatial_endpoint_dec19.md)
or [subpole comparison](wilson_subpole_every_period_dec12.md).
For the unrestricted critical window the error estimate
on truncation uses $Z_1$ itself even though the full norm
in (2) may grow.

## 3. Every ternary path at prescribed temporal links

For $N=nb$, $b=3^j$, $n\ge2$, keep the actual
[transported mean (1) and digit order](wilson_forest_graph_dec19.md)
with factor $b^{-5/2}$, and $v=n^4$ terminal sites.
Do **not** apply the last spatial counting-norm argument
of §2 directly to these paths. Their spatial links may
occur on many earlier slices. At fixed temporal links
expand a component into its $b^4$ site terms. A path
has at most $3j$ spatial digit moves, each contributing
one spatial matrix at one time. Group temporal stretches
as fixed adjoint matrices. On expanding the joins and
last color each term is a product of at most $3j$
spatial adjoint entries of modulus at most one, one bare
site row, and temporal scalars of modulus at most one,
with at most $3^{4j+2}$ terms per site. This count also
covers the path ending with a temporal stretch.
Use the unchanged spin signs. By (1),(3) each such term
has charge cost at most $12j+2$, and including the sum
and the factor $b^{-5/2}$ the total norm cost per mean
is at most $C_J b^{11/2}$.

Take a product of arbitrary invariant scalar spatial
slice tests of norm one or less, and possibly specified
spatial terminal link entries with doubled spins of
total $D$. They contribute at most $2D$ to (1). For $p$
ordered mean components at any cells let $I_p(g)$
denote the normalized coefficient of this product, and
$I_{p,\le K_*}(g)$ the same expansion using the truncated
steps of §1. It follows from (2) that
$$
 \boxed{\displaystyle
 \sup_g|I_p(g)-I_{p,\le K_*}(g)|
   \le (C_J b^{11/2})^p e^{-c' N^3\beta^{-1/32}},
 \qquad K_*\ge 2D+(12j+2)p+A_0 N^2\beta^{31/32}.}                  \tag{4}
$$
The estimate holds also for repeated positions in the
site expansion, with zero terms kept or removed by the
Grassmann algebra. A sum of products of spatial tests
can be charged by its absolute coefficient sum.

For the full generating polynomial on $12v$ odd tags
at fixed radius $r>0$, with the same spectators, take
the last threshold with $p=12v$. In the sum of absolute
coefficient errors with radius weights the bound is
$$
          \exp\{-c' N^3\beta^{-1/32}+C_{J,r}v\log(2b)\}.             \tag{5}
$$
Indeed the sum before the exponential error factor
is bounded by $(1+r C_J b^{11/2})^{12v}$.
The very same form with enlarged $C_{J,r}$ applies to
the original terminal contact and the unintegrated
fermion polynomial of [forest density (3)–(5)](wilson_forest_density_dec19.md)
for $b\ge3$. The translation at fixed gauge gives the
same scalar $c_b=(1-b^{-1})/2$ and the same negative
quadratic in the left tags. Its exponential costs
$e^{C_r v}$ in this norm. In the unintegrated polynomial
each ordered subset coefficient $L_I$ there costs at
most $e^{432(r+1)|I|}$, with the original Gaussian prefactor
costing at most $e^{C_r v}$ since $1/c_b\le3$.
These are finite linear combinations before any charge
restriction on the individual terms. At fixed physical
terminal spacing the factor converting the field to
physical units is incorporated in the fixed tag radius.

For example if $v\log(2b)=o(N^3\beta^{-1/32})$ and
$D=O(N^2\beta^{31/32})$, the error (5) is exponentially
small and the least allowed integral $K_*$ is $o(N^3)$.
By the counting argument in static sum (5) the retained
representation matrix count at each transfer cut is
$\exp(o(N^3))$. The statement includes fixed $n$ and
all temporal gauge tests, without a cutoff on their
Fourier degree. Even in that case it gives no smallness
of the retained trace itself or its low-charge ratios.
Neither static truncation nor the norm in (4) truncates
the spatial link harmonics or assumes an inverse gluino
matrix on an exceptional history.

[Finite checks](check_wilson_twist_sources_dec20.py) cover
noncommuting insertions, moving spin labels, the simultaneous
spectral restrictions, the ternary counts and contact costs.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
