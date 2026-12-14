# A uniform power error for the full Wilson mass interval at arbitrary times

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

## 1. Point words at the original thermal period

Take [path steps §1](wilson_path_steps_dec13.md)
**fc94b110e8a765562ffae527b05a644d3c209c3b**.
Thus $N^4$, $4\le\beta=4/g^2\le B_0\log N$,
$\beta\to\infty$, real $m\in J\Subset(-1,\infty)$.
Use periodic space and gauge fields, antiperiodic
gluino time, the complete negative Majorana exponent
and the original charge division. Let $O$ be the
ordered product of a fixed number of local invariant
polynomials of bounded lattice diameter, degree and
coefficients in canonical gluinos and **unscaled**
links and conjugates. All spatial and temporal
placements, including all coincidences, are allowed.

Use the expectation $\langle O\rangle_m$ in this
signed law and the [free rule of patch §1](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**.
Here the latter sets links to identity and uses
the ordered Wick contractions $D_m(1)^{-1} C^{-1}$
with the original charge matrix $C$ and spin seams.

Let $d$ bound the total number of gluinos, and
$q\ge1$ bound the sum of time widths in slices of
the original local boxes, including all gaps inside
each box. Take

$$
 \theta=\frac1{8(q+1)},\qquad
 r=\frac1{128(d+1)} .
$$

Then

$$
 \boxed{\displaystyle
 \sup_{m\in J,\ {\rm placements}}
 |\langle O\rangle_m-\langle O\rangle_{\rm free}|
                            \le C_{J,O,B_0}\beta^{-\theta r/2}.}           \tag{1}
$$

The time support of the whole product can span the
thermal circle. There is no restriction involving
the sign or size of $m$ within $J$. We will only
move fermion rows in the direction in which their
retained free coefficients contract. An omitted row
is first estimated on the neutral thermal state.

## 2. Unitary frames and the left thermal norm

Use the [spatial Fock estimate (3)–(9)](../joint65_20261211/wilson_fock_limit_dec12.md)
**f16b0bda11775e81fbec2a49f78dcd4f758888c7**,
including its randomly translated spatial tree
frame. Write $\omega$ for expectation on the
diagonal of $\rho'$ of path steps in that frame,
including the translation average. Write $F$
for the canonical Fock density at the given links,
$F_0$ for its value at identity, and $S,S_0$ for
their conjugations on the column of all annihilators
and then creators. In the frame, uniformly for
each specified spatial bond $e$, coordinate row
$u$ of that column and fixed real $s$,

$$
 \begin{aligned}
  \omega(\|U^{\rm tr}_e-1\|^2)&\le C\beta^{-1/4},\\
  \omega(\|u(S^s-S_0^s)\|_2^2)&\le C_s\beta^{-1/4},\\
  \|S^s\|+\|S_0^s\|&\le C_s .
 \end{aligned}                                                       \tag{2}
$$

The first line is the chord bound two times
[all periods (8)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**
after translation averaging. The second follows
by the same averaging in Fock (9). The last is
the [canonical conjugation (1), (3)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
**91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9**.
We use operator norms for matrices except that
the subscript $2$ on coefficient rows denotes
Euclidean length.

For a row of coefficients the associated linear
canonical operator has norm at most its length by
its scalar anticommutator with its adjoint. Split
a flat site row conjugated by any fixed power of
$F_0$ into an annihilation $b$ and a creation
$b'^\dagger$ for the free modes of Fock (6).
At zero energy take the ordinary annihilators.
For $\nu=\omega$ or the flat Fock state
$\omega_0$ with density $F_0^N/\operatorname{Tr}F_0^N$,

$$
       \nu(b^\dagger b)+\nu(b'^\dagger b')
                            \le C_s\beta^{-3/40}                     \tag{3}
$$

by Fock (8). In particular an expression with
$b'^\dagger$ at its **left** and a uniformly bounded
product to its right has small left quadratic norm,
the square root of the expectation of the product
times its adjoint. This remains true after conjugating
the expression by $F_0^{1/2}$. Indeed the first
operator is still the creation part of a site row,
now with the power increased by $1/2$.

## 3. Localizing the surviving rows

For the free modes use the spatial momentum cube,
periodic grid of mesh $2\pi/N$ and energy $E_m(k)$
of Fock (4). Let $P_+(k)$ project onto the
annihilation rows, with the zero-mode choice of §2.
Away from the possible zero,

$$
        P_+(k)=\frac{S_0(k)-e^{-E_m(k)}1}{2\sinh E_m(k)} .
$$

A surviving row created from a site row $u$ at one
slice, with fixed initial conjugation power $s$,
has coefficients at age $j\ge0$ given by

$$
              u S_0^s P_+ e^{-j E_m}.                               \tag{4}
$$

The last two factors are momentum multipliers.
In fact $F_0^{-1} b F_0$ multiplies the annihilation
component of energy $E$ by $e^{-E}$. In (4) and
below the site row includes its spatial translation.

Uniformly in integer $0\le j\le N$ the length of
(4) is at most $C(1+j)^{-3/2}$. Truncating the
coefficient vector to periodic maximum distance
$R$ from the source site costs at most $C/R$ in
length, $1\le R\le N/4$. The same truncation holds
for the initial creation part, using $1-P_+$ at
age zero.

To check these claims, Fock (4)–(5) give
$E_m(k)\ge c_J|k|$ and $E_m(k)\le C_J$.
Thus the squared norm is at most a constant times

$$
 \frac1{N^3}\sum_{k\ {\rm spatial\ momenta}} e^{-2c_J j |k|}
                    \le C\big((1+j)^{-3}+N^{-3}\big)
$$

by multiplying three geometric sums for $j\ge1$.
For the spatial tail, the symbol of $S_0$ has
bounded first derivatives and its spectrum is
in a fixed compact positive interval. So does
$S_0^s$ have bounded first derivatives, by the
finite matrix divided differences of the power on
that interval. From the formula for $\cosh E_m$
in Fock (5) its derivative is at most $C_J |k|$.
Thus $|\partial E_m|\le C_J$ off zero. In the
formula for $P_+$ the numerator has norm
$2\sinh E_m$, whence $\|\partial P_+\|\le C_J/|k|$.
Also $j e^{-j E_m}\le C_J/|k|$ there. These are
estimates on the untranslated symbols.

For a forward grid difference divided by the mesh,
the mean square is therefore bounded. Within two
mesh lengths of zero use the bounded symbol, costing
$C N^2/N^3$ per such point. In shells of grid
radius $n\ge2$ there are at most $C(n+1)^2$ points
and the squared difference quotient costs
$C N^2/n^2$, also across a periodic boundary using
the torus distance. Summing with $N^{-3}$ gives a
constant. Discrete Parseval weights the spatial
coefficients in direction $i$ by
$|e^{2\pi\mathrm i x_i/N}-1|/(2\pi/N)$, at least
$2|x_i|/\pi$ in principal representatives relative
to the source site. The three weights give the
claimed tail. In particular the estimate treats
$m=0$ and $m$ tending to zero without a spectral
gap bound at zero.

## 4. A finite list of color contractions

Use temporal gauge inside a cut leaving the seam
in an unused gap, with the original continuation
and sorting signs. Apply the [joint slice formula (3)](../joint65_20261211/wilson_pointwise_contacts_dec12.md)
**331a0442da9136c7ff1f396ff487ad2bb89d8a99**.
Each local polynomial may first be averaged under
its site actions. Its temporal legs on an internal
gap form bounded static clusters with even total
doubled spin by the center sign on one side.
Tensor all required legs on that gap and transmit
their indices unchanged. Thus the slice from its
right static space to its left one has multiplication
$C_i$, including $B=vF$. Before the exterior kinetic
halves its relative multiplication on the right is

$$
                         D_i=B^{-1} C_i .
$$

By the [coherent integral (8)–(10)](signed_pressure_dec12_inputs/source_transfer_theorem.md)
**75324f1cb1179284b54652d2eb2dc8f16e2087a5**
this is a fixed sum of unscaled spatial link
coefficients times the ordered list of $F^{-1} c F$
for all left annihilators followed by the original
right creators. The coefficient includes the
Grassmann permutation sign. It can have open static
indices. In particular a coincident slice is a
single joint map. A fully blank slice has $D_i=1$.
Use $D_i^0$ for evaluation at identity with $F_0$.

Put $R=\lfloor\beta^r\rfloor$.
Collect the original local boxes into spatial
components by joining two boxes if their spatial
projections are within maximum distance $4R$.
There are boundedly many boxes, so a component
has diameter at most $C R$. Different components
have their original supports separated by more
than $4R$. No time restriction enters this grouping.

Here is the rule for a flat prefix, meaning the
operator accumulated up to and including its last
processed slice. Its initial value before all marks
is the identity. Store a finite sum of products
of the full rows (4), with coefficients and static
contractions. To advance one step perform

$$
          W^0\ \longmapsto\ (F_0^{-1} W^0 F_0)D_i^0 .               \tag{5}
$$

A surviving row increases its age by one. Split
each new row in $D_i^0$ as in §2. Move every new
creation to the left, using $b b'^\dagger
=\{b,b'^\dagger\}-b'^\dagger b$ with the scalar
anticommutator. Keep the signs. Drop terms with a
creation at the far left and set cross-component
anticommutators to zero. Keep the exact scalar
for all other contractions. The remaining rows
have form (4). The number of terms, the coefficient
bounds and the number of rows stay bounded solely
in terms of the original data. In fact branching
occurs only at the bounded number of new marked
slices. The unchanged gluino order and permutations
in the coherent map precede this second sorting.

The cost of a dropped scalar is at most $C/R$.
Truncate both participating rows in their own balls
by §3. The anticommutator there is zero by disjoint
support. The error uses the two Euclidean tails and
the bounded lengths. The dropped left creations in
the flat computation cost $C\beta^{-3/80}$ in the
left quadratic norm by (3) and the finite product
bound. Both statements allow a bounded sum of
products and static entries.

All retained coefficient tensors are equivariant
under separate constant color rotations for the
spatial components. Initially the site tensors
have that property after setting the links to
identity, with all static legs transformed too.
The flat mode split and evolution preserve each
row's color and the retained anticommutators pair
colors inside a single component by invariant
tensors. In this assertion the row slots are
labelled by their **source** components before
realizing the rows as Fock operators. Rows with
tails in different components need not transform
independently on the actual Fock space.

## 5. Realizing the prefix in the interacting law

At the last slice of a prefix realize its retained
tensor as a multiplication $W$. Truncate each row
to the ball of radius $R$ in §3. For each spatial
component choose a common site. From every used
site in its enlarged support transport the color
to that common site by a fixed spatial path of
length at most $C R$, using the same path for a
given site in that component. Do this also for the
open static indices in their actual representations.
Use inverse or dual transports according to the
slots. Then contract the tensor in that frame.
The balls of different components are disjoint.
By the last paragraph of §4 this prescription
intertwines the exact site actions, also when
paths share bonds. In particular it maps from
the current static sector to the neutral one.

This is a multiplication of uniformly bounded norm,
also under conjugation by any fixed power of $F$.
For each row the transported coefficient list has
Euclidean length at most its untruncated length,
since each site rotation is unitary on the color
index. Use the canonical row inequality and (2).
Expanding in coordinate rows for the kinetic
estimate, each row costs at most $C R^{3/2}$
in absolute coefficients by Cauchy–Schwarz.
Each path remains a matrix. The total length per
term is at most $C R$ since only a bounded number
of static and row factors occur. This is at most
$\beta^{1/16}$ eventually. The coefficient sum
is at most $C R^{3d/2}$.

For a left neutral prefix in the trace write its
operator as $T^a L B W L$ with the notation of
path steps, $a\ge\theta N$. On adjoining the next
slice, [path steps (7)](wilson_path_steps_dec13.md)
gives at normalized trace cost at most
$C_\epsilon\beta^{-1/4+\epsilon} R^{3d/2}$ the new
operator $T^{a+1} L B X L$ with

$$
                       X=(F^{-1} W F) D_i .                          \tag{6}
$$

Here and below the remaining marked factors are
the original, unmodified ones. They carry only a
bounded number of charged gaps. A first slice
starting after a blank prefix uses $X=D_i$ directly.

Let $\widetilde W$ be the realization just described
of the new retained tensor of §4. Set
$H=F^{1/2}(X-\widetilde W)F^{-1/2}$.
We claim

$$
 \begin{aligned}
 \|H\|_\infty&\le C,\\
 (\operatorname{Tr}\rho' H H^\dagger)^{1/2}
     &\le C\left[R^{-1}+\beta^{-3/80}
                  +(1+R^{5/2})\beta^{-1/8}\right]
      \le C'\beta^{-r}.
 \end{aligned}                                                       \tag{7}
$$

The first line follows from the uniform row bounds.
For the second take the random frame of (2) on
this **single** slice. The quadratic form on the
left is unchanged under the rotation of the neutral
vectors and the unitary rotations of all right static
indices. It can thus be evaluated by $\omega$ in
that frame. We compare the two terms separately
to their full flat expressions with the same
outside half conjugation by $F_0$.

* For an individual path of length at most $C R$
  the root mean squared norm of its deviation
  from identity is at most $C R\beta^{-1/8}$ by
  telescoping unitaries and (2). This applies to
  any of the fixed representations by tensor
  products and invariant subspaces.
* For a single truncated row there are at most
  $C R^{3/2}$ absolute coefficients. For each
  coordinate term, remove its transport using the
  preceding estimate, and replace the actual
  fixed conjugation power of $F$ by that of $F_0$
  using (2). The row length bounds the operator
  error. By the triangle inequality the total
  root mean squared operator error is at most
  $C R^{5/2}\beta^{-1/8}$. Restoring the full
  flat tail costs $C/R$ by §3 and (2). The required
  conjugations on old rows on the two sides of
  (7) are by $F^{-1/2}$ and $F^{1/2}$ respectively.
  In both comparisons the argument uses only
  these **fixed** powers. The age in (4) is
  already part of the deterministic coefficient
  list.
* On the incoming $D_i$ use (2) with its fixed
  exponents and path lengths, at cost $C\beta^{-1/8}$.
  In telescoping the whole products all other
  factors have bounded operator norm. The path
  estimate is never multiplied across the $d$
  different rows. Thus these comparisons cost
  $C(R^{-1}+(1+R^{5/2})\beta^{-1/8})$ in the left
  quadratic norm. Static index sums cost a constant.
* In the full flat difference the transformation
  is exactly (5), including the newly sorted
  terms. The omitted scalar contractions cost
  $C/R$ and the left creations cost $C\beta^{-3/80}$
  by §4, now for $\nu=\omega$. This proves (7).
  The random tree did not enter the operator
  passed through the kinetic cut. Only the short
  deterministic paths were used in (6).

After (6) we can consequently replace $X$ by
$\widetilde W$ at normalized trace cost at most
$C_\epsilon\beta^{-2\theta r+\epsilon}$ by
path steps (2), since $\gamma\ge 2\theta$.
For clarity, (2) there bounds the entire new prefix
in Schatten index $N/(a+2)$. Each remaining
original slice costs its $N$ norm, so that Hölder
uses $(a+2)/N+(N-a-2)/N=1$. The powers of $t$
cancel against $Z_1$. The same calculation with
prefix width $a+1$ applies to the initial slice.
Distribute the allowed $\epsilon$ between the
bounded number of charged steps. The leading term
is always evaluated with its **original** scalar
coefficient. None of these error bounds is a factor
iterated on the succeeding leading terms.

## 6. Blanks, period and the common scalar

Place the seam in a longest vacant gap. The union
of the marked time boxes occupies at most $q$ slices,
so this gap has length at least $(N-q)/q$ for a
nonempty list. Start with at least $\theta N$
neutral slices on the left and reserve at least
$\theta N$ at the end on the right, possible for
large $N$. This choice permits a fixed number of
additional operations at the beginning and end
even when some boxes straddle the original seam.
Take $h_0=\lfloor\beta^{\theta r/2}\rfloor$. Since
$\beta\le B_0\log N$, at the end also reserve
$h_0$ blank slices immediately after the last box.

Apply (5)–(7) to all marked slices including the
whole of each box, and process up to $h_0$ blank
slices immediately following each consecutive
run of marked slices. When a gap has at least
$h_0$ such blanks, erase all still surviving
positive-degree products after these $h_0$ steps.
Every remaining row then has age at least $h_0$.
Its realized operator norm also after half
conjugation is at most $C h_0^{-3/2}$ by §3.
The right cut here is neutral. Using the operator
bound in path steps (2) and the same remaining
slice estimates costs at most
$C_\epsilon\beta^\epsilon h_0^{-3/2}$
in normalized trace. With no static legs the
retained degree-zero operator is a scalar times
identity, so $L B W L$ is that scalar times $T$.
Absorb it and all remaining blank slices of this
gap into the prefix. Continue with this scalar
coefficient. After the final erasure there is
just a scalar times the full thermal trace.

For the free reading apply the same operations
to the exact flat coherent trace in
[patch §4](../joint65_20261211/wilson_patch_limit_dec12.md).
Equivalently take the Fock trace with $T=F_0$,
$L=1$, $B=F_0$, static indices contracted at
identity, and normalize by $\operatorname{Tr}F_0^N$.
The open finite indices may be expanded in
components throughout. Formula (6) is then exact
with the full untruncated rows. The replacements
in (5) cost $C(\beta^{-3/80}+R^{-1})$ in the
left quadratic norm for $\omega_0$ by §4, and
the operator norms are bounded. Use the Jensen
calculation of path steps (2) on this finite Fock
space, with exponent at least $2\theta$ on the
quadratic norm. Remaining marked slices have
bounded relative matrices by (2). The erasures
cost $C h_0^{-3/2}$. Hence the final scalar is
identical for the two computations, with identical
continuation signs. In particular we did not
replace the original free thermal rule by an
infinite-time vacuum rule.

The number of processed slices is at most
$q(1+h_0)$ and there are at most $q$ erasures.
All advances have room on the right and the
neutral prefix on the left never decreases.
Summing both sets of errors gives

$$
 C_\epsilon\beta^\epsilon
 \left[(1+h_0)(\beta^{-1/4} R^{3d/2}
                        +\beta^{-2\theta r})+h_0^{-3/2}\right]
                          \le C'\beta^{-\theta r/2}
$$

with $\epsilon=\theta r/8$. Here $3dr/2<3/256$ and the erasure term
costs at most $C\beta^{-5\theta r/8}$.
This proves (1) with the original full period,
including arbitrary internal gaps and overlaps.

The bound uses unscaled links in the unprocessed
part of the trace. It gives no such rate for
$\sqrt\beta(U_f-1)$ inserted there, no spatial
sum of the errors and no choice of critical mass.

[Exact checks](check_wilson_spacetime_rows_dec13.py)
test the bra order, full thermal trace, independent
color components, signed contacts, deletion after
blank steps and the powers in the error.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
