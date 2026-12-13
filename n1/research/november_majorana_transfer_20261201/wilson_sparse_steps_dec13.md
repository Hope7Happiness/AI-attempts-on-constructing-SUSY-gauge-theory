# Retaining the decay of selected steps in the signed Wilson integral

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles. Input main
**46949282b1886f485cb50bfdb0db12561ae2159f**.

## 1. An estimate for a list of steps

Use
[nested reflections (1)–(5)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/f52aac5e49829ac914c313cf88d1012bd9c9c769/n1/research/november_majorana_transfer_20261201/wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**
and
[the local inverse (1)–(8)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2da563b32b95fdd78b3fce8eaf5bd513a76911c0/n1/research/november_majorana_transfer_20261201/wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**.
Keep all their conventions and assume

$$
 0<\alpha<221/880,\quad a\beta^{-\alpha}\le u=|m|\le1/2592,
 \quad \alpha(1+\epsilon)<\ell<221/880,\quad L=\lfloor\beta^\ell\rfloor
$$

for fixed $a,\epsilon>0$. In particular the actual $R$ of
the inverse proof satisfies $R^{1+\epsilon}\log\beta/L\to0$
and $sL^4\to0$ for $s=\beta^{-221/220}$. Keep its
$0<\sigma<1/20$, $A\ge\max(10^8,1000/\sigma)$,
$E_*=|\log(1+m)|$, $S=\lceil A\log\beta/E_*\rceil$ and
$w=\lceil1/u\rceil$. The integral $I^\eta$ is the original
signed one and $Z_4$ the four-antiperiodic partition.
No auxiliary change is made to either.

Let $P$ contain $k$ ordinary external factors as in §1
of nested reflections and $p$ bounded-dimension unitary
transport entries with total length $\Lambda$. For
$0\le t\le\beta^2$ use any number of the following
additional scalar factors, allowing different $t$.
Each is assigned the indicated positive numerical bound.
Here $D=1-Q_S B^\eta(t)$, and in an element of $Q_S$
the two endpoint columns have norm at most one on sets
$X,Y$ each of radius at most $w$. Write $d=d(X,Y)$
in the maximum cyclic distance. Omit identically zero
steps. The factors may use deterministic unitary
spin changes and independent choices of the seam
in their matrices.

| Factor | Ordinary bound | Selected bound |
|---|---|---|
| Entry of $D$ | $\beta^{-A/50000}$ | $\beta^{-(1-3\sigma)A}$ |
| Element of $1_X Q_S1_Y$ | $C u^{-1}e^{-E_*d/40000}$ | $C_\sigma u^{-1}e^{-(1-2\sigma)E_*d}$ |
| Site potential $q_x$ | $\beta^{-30A}$ | — |

For the two matrix types use starting cubes of radius
$3R$ about the row site or a chosen site of $X$.
Select any sublist of those cubes with bounded fixed
overlap, meaning at most a fixed number cover any one
site. Ordinary matrix factors need no overlap condition.
For the $q_x$ list require bounded fixed multiplicity
per center, independently of the other lists. The
sublist and all supports are chosen before integration.

Denote the additional scalars by $F_i$ and their bounds
by $b_i$. For any $h$ ordered deterministic site rows of
norm at most one and fixed $\delta>0$, eventually

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left| I^\eta\left[
      P\prod_{i\ \mathrm{additional\ factors}}F_i
       \prod_{j=1}^h\lambda(r_j)\right]\right|
 \le e^{\delta k+C(p+\Lambda/L)}
   (C\sqrt\beta)^h
       \prod_{i\ \mathrm{additional\ factors}}(2b_i).}               \tag{1}
$$

For $t>\beta^2$ the onsite $Q_S$ and range-one $D$
entries may instead use $1/t,16/t$ respectively, without
any selection. All normalized such entries have fixed
support and link degree at most a fixed power of $\beta$.

## 2. Keeping the small bounds until a cut

For $t\le\beta^2$ first divide each matrix scalar by
$b_i$. Its global supremum is at most one in the
ordinary case. In the selected case its supremum is
at most one on its good starting cube and at most
$\beta^{C_A}$ everywhere by the local inverse proof.
Here the constants in power bounds may also depend on
$\alpha,\sigma,a$. In particular $E_*d\le E_*S\le
A\log\beta+2u$. The divided potential is bounded by
$\beta^{-10A}$ on its good radius-four cube and by
$\beta^{30A}$ everywhere.

Use the nested choice with initial band size the least
power of $M$ at least $R$, where $M$ is the branching
number of the reflection proof, independent of $\beta$.
For a still intact matrix factor, test its whole
radius-$3R$ cube at this initial band. Unless the test
succeeds, retain the entire divided factor through
this reflection. On success expand it as in §5 of
the local inverse proof. The sum of absolute coefficients
costs at most $\beta^{C_A}$, including division by $b_i$.
Each term uses at most two unit-bounded factors of the
nested reflection class with degrees at most $R$.
Use the actual hopping and link radii from the local
inverse proof. The Chebyshev support at degree $j$
is within $2j+r_0$ of its starting site for a fixed
$r_0$. All the resulting cubes thus lie in the original
radius-$3R$ cube for large $N$, including a start
displaced by at most $2w$ or a fixed-radius multiplier
at distance at most $S+1$.

At the **same initial band**, split the resulting
entries as in (2) of nested reflections, keeping
degree-one entries singly. Then refine. Again make
each choice of term in the uncut integral before
the next subband is drawn. The probability of this
initial hit is at most $C_M R/N$. Given the hit, the
children have degree at most the next band size,
and at most $2M$ children are present. The bound
on the number of possible next subbands per child
therefore applies unchanged. Equation (3) there gives
mean log price at most $C_\epsilon R^{1+\epsilon}
\log\beta/N$ per intact matrix factor in this step.
In the size sum of §4 there assign such an intact
factor $2R^{1+\epsilon}$ until first expansion.
The resulting sum still has nonincreasing mean.
For the divided potentials use the degree-one rule
with the additional $30A\log\beta$ paid only on
their first actual hit.

These modifications apply to all later reflected
copies. Until first expansion their exact suprema on
the reflected good cubes are preserved by the change
of link variables. The mean log price for $k'$ additional
factors from all expansions is at most
$C_\epsilon k' R^{1+\epsilon}\log\beta/L$. The terminal
pressure contribution from the additional factors is
at most $C k' sL^4$ since $3R\le L$ eventually.

It remains to justify the terminal estimate on intact
divided factors. For selected cubes still intact, the
overlap bound persists. The two copies of the retained
interior lie on opposite sides and their cubes miss the
mirrors. The potential centers retain their own multiplicity
bound by the same argument. For any $j$ surviving selected
cubes, choose at least $c j$ vertex-disjoint ones. Indeed
a cube meets only a bounded number of others, by the
overlap bound applied to the sum of their volumes
inside its concentric triple. If all $j$ are bad,
each of the disjoint cubes has a witness face.
Using [the pure face tail (6)](wilson_local_spectral_filter_dec13.md)
**25e55c61e8d90a18dfc293a1231bfcf28c83585e**
at deficit $\beta^{-1+\nu}$, $\nu=1/2-\alpha$, gives

$$
       (C R^4)^{j}\exp(-c j\beta^\nu)
                             \le \exp(-c' j\beta^\nu)               \tag{2}
$$

eventually. The same estimate holds for a sublist
of potential centers using the fixed radius.

Take fourth moments of the two lists separately under
the pure measure. For $j$ intact selected matrix
factors, expansion of the bad-cube indicators and (2)
give an upper bound $(1+\beta^{4C_A}e^{-c'\beta^\nu})^j$.
For $j'$ intact divided potentials the bound is
$(\beta^{-40A}+\beta^{120A}e^{-c'\beta^\nu})^{j'}\le1$.
No disjointness between the two lists is assumed.
Apply Hölder with exponents $2,4,4$ to the clipped
vacuum and these two products. The clipped second
moment and row cost are exactly those of §5 of nested
reflections. The mean intact selected count is at most
$k'$ by the fair retention. Thus the extra log cost
is $o(1)k'$ uniformly. The empty word still costs one.
Together with the two vanishing prices above, this
proves (1).

## 3. Choosing the steps of a long path

We now estimate products of the numerical bounds in (1).
For a specified term write each inverse as a sequence
of residuals $D$ followed by one $Q_S$, in the order
of the expansion of $G$. A path here is a concatenation
of these sequences joined by onsite edges. All steps
have maximum displacement at most $S+1$ on their
short lift. The following argument uses coordinate
endpoints first. A direct single $Q_S$ between two
blocks may also simply be selected.

Put $\tau=1-8\sigma$. Suppose in some signed coordinate
the final lift has displacement at least $d_*\ge0$,
where $d_*\le N$. Choose the first step reaching or
passing each of the levels

$$
         j(S+1),\qquad 1\le j\le\lfloor d_* /(S+1)\rfloor ,
$$

relative to the start of that lift. They are distinct
since a step has displacement at most $S+1$. Select
the $D$ steps among these choices. Add up to **two**
further $D$ steps, taking all remaining ones if there
are fewer than two. Also select the last $Q_S$.
In a path with $b$ inverse sequences, assign distance
$S+1$ to every selected $D$ and to each of the first
$b-1$ occurrences of $Q_S$. Give the last $Q_S$ its
actual maximum displacement. Then

$$
                     \text{total assigned distance}\ge d_* .       \tag{3}
$$

Indeed if all residuals have been selected, the triangle
inequality suffices. Otherwise the level choices include
at most $b$ steps of type $Q_S$. The number assigned
$S+1$ is then at least
$\lfloor d_* /(S+1)\rfloor-b+2+b-1$.
The two extra steps here avoid any loss of an entire
step at the last incomplete interval.

The radius-$3R$ cubes of the selected steps have bounded
overlap. In the chosen projection the start of a level
step lies within $S+1$ below its level. The levels are
spaced by $S+1$, and lie in an interval of length at
most $N$. An arc of length $6R$ can contain starts from
at most $C(1+R/(S+1))$ levels even after projection
modulo $N$. The other selected steps add at most three
cubes per path. This bound is uniform for every walk,
including backtracking and multiple winding. It applies
simultaneously to any fixed number of paths, and is
independent of the number of unselected paths.

## 4. Summation bounds

For $t\le\beta^2$ charge a selected residual an extra
$e^{\tau E_*(S+1)}$ and charge the final selected
$Q_S$ an extra $e^{\tau E_* d}$ with its true end
distance $d$. Charge each earlier $Q_S$ the full
$e^{\tau E_*(S+1)}$ without selecting it. The assigned
weights dominate $e^{\tau E_* d_*}$ by (3). For any
number of other paths use only ordinary bounds and
weight each step by $e^{\gamma E_*d}$ with its own
maximum displacement, where $\gamma=1/200000$.
This gives the following simultaneous numerical
estimates, including the factors two of (1).

* Either kind of $D$, from a fixed coordinate summed
  over all next coordinates, costs at most $\beta^{-100}$
  after the weights. Indeed $e^{E_*(S+1)}\le C\beta^A$,
  with a bounded constant. There are at most $C(S+1)^4
  \le\beta^3$ choices. The selected bound leaves a power
  $-5\sigma A$, the ordinary one at most
  $-A(1/50000-\gamma)$. Even allowing both labels
  at every step fits this estimate. Thus the bound holds
  also if selection is made after the full walk is given.
* The final weighted $Q_S$ costs at most $C_\sigma/u$
  at fixed ends. A direct selected two-block element
  between unit columns costs at most $C_\sigma/u$
  after $e^{\tau E_* d(X,Y)}$. The ordinary weighted
  $Q_S$ costs at most $C/u$ at fixed ends. A weighted
  $Q_S$ of any type summed over all ends costs at most
  $\beta^{2A}$, allowing the full $S+1$ for earlier
  occurrences. For an ordinary path the stronger sum
  $C u^{-5}$ holds by summing the four-dimensional
  exponential with exponent $(1/40000-\gamma)E_*$.
* Any onsite shift pair costs $2\beta^{-30A}$.
  When inserting also $(1-\mathrm i q_x\lambda_1\lambda_2)$
  for this pair in the original action, the additional
  factor costs at most $1+2\beta^{-30A}C^2\beta\le2$
  by the row price in (1). This applies whenever all
  listed shifts together have bounded fixed multiplicity.

For $t>\beta^2$ use the actual distance weight with rate
$\tau E_*$ on every step. The residual row sum costs
$C/t<1/2$, the onsite last entry $2/t$. With at least
one residual, an inverse row costs $C/t^2$ in total.
These estimates are integrable at infinity for the
nontrivial winding terms.

For clarity, the following are consequences for an
oriented open path at $t=0$ with $b-1$ internal
shift pairs and the corresponding possible extra
row insertions just described. Use the two coordinates
of each pair in a fixed onsite charge basis, so that
arriving at one determines the next coordinate.
Use $d_*$ equal to the maximum shortest cyclic distance
between external sites, choosing the axis and sign
of the lift to reach this distance. With fixed start
and finish, summing the weighted bounds over all
internal choices gives at most

$$
 \frac{C_\sigma}{u}
       (C\beta^{-28A})^{b-1}.                                       \tag{4}
$$

Indeed for each nonfinal inverse one may sum the
whole last step over its ends. The charge for each
remaining onsite pair, including reinsertion, is at
most $4\beta^{-30A}$. For the final inverse the end
is fixed. Sum the residual counts by the geometric
bound above. The selection rule only needs at most
three extra cubes per complete path, irrespective of
$b$. When $b=1$ and there is at least one residual,
(4) gains $\beta^{-100}$ up to a fixed factor.

For endpoints on sets of radius $w$, use the block
bound directly at $b=1$ with no residual. Otherwise
expand the two unit columns in coordinates, with
product cost at most $C w^4$ by Cauchy–Schwarz.
This is absorbed by the residual or internal pair
gain since $w^4\le\beta^2$ eventually. After summing
over $b$ and removing the weight we obtain a total
numerical bound per path

$$
             \boxed{\displaystyle
                  C_\sigma u^{-1}
                    e^{-\tau E_* d(X,Y)} .}                          \tag{5}
$$

Bilinear endpoint pairings use the conjugate of the
row coefficients in the first test column. No
Hermitian operation on the Majorana covariance is
implied. All multiplications of these numerical
estimates refer to a single application of (1) to
each complete product. Dropping exclusions on internal
pairs to sum the numerical bounds is legitimate only
after checking the multiplicity on the original terms.

[Finite checks](check_wilson_sparse_steps_dec13.py)
test the selection on lifted walks, losses, repeated
cubes and the powers in the step estimates. The exact
restoration and the physical denominator are separate.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
