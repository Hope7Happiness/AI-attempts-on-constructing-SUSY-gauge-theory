# Local changes in a Wilson parity trace with arbitrarily many nearby charges

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**06b428d2c213a334d72547509bcbdfd63708e6f3**.

Use [the two thermal sums](wilson_static_exterior_dec20.md)
at **f0e5c9615f37acf75c7736c98fc6ab792aa9d4a4**. Keep the periodic
spatial spin and links, antiperiodic time, negative Majorana
exponent and charge divisor. The side and period are $N$,
$m\in J\Subset(-1,\infty)$, $\beta/\log N$ stays in a compact
positive interval and $h=1/\beta$. Write $P(A)$ for the sum of
$a_l Z_l^{\rm stat}$ with odd sites precisely the even-cardinality
set $A$, using $a_l=d_l$ throughout or $a_l=1$ throughout.
In particular $P(\varnothing)=E$. All these sums are positive
by the path isometries of the cited proof.

## 1. Simultaneous comparisons at every site

Fix any sequence of sets $A$. One can select an input list $l$
of parity $A$ with the following properties.

* Its labels are bounded by 14. In an increasing neighborhood of
  the odd sites there are just the prescribed fundamentals.
* [Bounded deficit (1)](wilson_static_potential_dec20.md) holds
  about **every** site with $B_0=1$, in balls of radii tending to
  infinity.
* For any fixed local change to $l'$ of parity $A'$, uniformly
  over positions and the finitely many tables of any fixed size
  and label bound,
$$
 \frac1h\log\frac{\tau_{l'}}{\tau_l}
 \le \frac1{Nh}\log\frac{P(A')}{P(A)}+o(1),\qquad
                      \tau_l=(Z_l^{\rm stat})^{1/N}.                 \tag{1}
$$

Indeed use [exclusion (1)](wilson_static_exclusion_dec20.md)
at $p=2$ and each fixed radius, then take the radius increasing
slowly. The cap follows from [static sectors (1)](wilson_static_sectors_dec20.md).
For the second condition discard capped inputs admitting an
improvement by more than $e^{Nh}$ in multiplicity trace in a
ball of radius $\lfloor\log N\rfloor$. Choose one improvement
per input. For each output the count of preimages and each
weight ratio together cost at most
$N^3 15^{2(1+2\lfloor\log N\rfloor)^3}$, using no output cap.
The excluded probability tends to zero. For (1) use
[fixed sets (3)](wilson_static_rates_dec20.md) on each input
table, keeping its exterior unchanged. Its bound on failure
probability is $C e^{-\sqrt{Nh}}$ per table and position.
The extra $N^3$ choices of position are harmless at every
fixed size. Take a sufficiently slowly growing initial segment
of the countable family as there.

For a change to a tensor product of fixed local spins, (1)
holds for the $N$th root of the summed multiplicity traces
whenever the parities of all summands agree. The log cost of
the number of summands, including multiplicities, divided by
$Nh$ tends to zero.

## 2. Changing exactly two parities

For two distinct sites $x,y$ at any fixed displacement, writing
$\triangle$ for symmetric difference,
$$
 \boxed{\displaystyle
 \limsup_{N\to\infty}\sup_A
 \left|\frac1{Nh}\log\frac{P(A\triangle\{x,y\})}{P(A)}\right|
                         \le \tfrac32 R(x,y)<1 .}                   \tag{2}
$$
There is no condition on charges at or between the endpoints.
Take a selected list and append two fundamentals coupled to
a unit singlet at $x$. Move one to $y$ by a finite real
combination of paths with coefficient sum one. In the
[thermal comparison (4)](wilson_static_potential_dec20.md)
the spatial square tends to one. In
[current (2)](wilson_static_current_dec20.md) the compression
of the moving generator on the initial singlet is zero, so
the current vanishes in the limit by current (6).
The gradient cost after minimizing the flows is $2C_1 R(x,y)$
with $C_1=3/4$. Use (1) with the entire output tensor, then
reverse the parities for the opposite inequality. The argument
uses only §§1–2 of the bounded deficit proof and local flatness.
In particular the support of the limiting label list need not
be finite. Finally $R(x,y)=2[G_0-G(x,y)]\le 2G_0$ by
[the cubic Green function (2)–(3)](wilson_static_six_dec20.md)
and its random walk series. Thus the bound by one holds
eventually **simultaneously** at all displacements of distance
at most any fixed integer.

## 3. A comparison for removing local odd sites

Take any moving origins, stabilize the selected local lists
at fixed offsets and extract the polynomial readings as in
[matrix current §§1–2](wilson_static_matrix_dec20.md).
At a fundamental $x$ write $J_x$ for its generators. In
the common tree frame put
$$
 a_{xy}=\operatorname{Re}\operatorname{tr}(\rho J_x\cdot J_y),
 \qquad a_{xx}=3/4 .
$$
Here $\rho$ is the limiting kinetic density on the indicated
finite list of spins. Put $J_y=0$ at an empty site. Within
any fixed distance from $x$ all nonzero labels are fundamentals
by §1. The dot uses the adjoint metric.

Take $V_x$ to be the path sum of the current probing $J_x$,
with $V_x(x)=0$. The loop and Gauss calculations of matrix
current §1 give
$$
 \sum_{w:\,w\leftrightarrow y\ {\rm neighbors}}
                    [V_x(w)-V_x(y)]=-a_{xy},\qquad |V_x(y)|\le C .   \tag{3}
$$
In the bound use matrix current §2 through its estimates with
both signs, rooting the constant matrix $J_x$ at $x$ itself.
The norm, derivatives and spin are uniformly bounded.
Those estimates and the difference equation involve no sum
over the occupied set. We do **not** use the finite-source
Green representation there. This keeps the possible influence
of infinitely many other sites.

Fix a nonempty finite group $X$ of $n$ such fundamentals.
For the selected sequence suppose the upper limit in (1)
on the right, without $o(1)$, is at most $d$ for all of
the following choices of $A'$.

* For even $n$, remove $X$.
* For odd $n$, remove $X$ and toggle one site $z$ at any
  fixed offset, including sites already occupied.

For the total spin on $X$ denote by $k$ its doubled label.
Use its probabilities in $\rho$ for $\mathbb E_\rho$.
Let $\mu$ be any finitely supported probability on sites,
with
$$
 G_\mu(x)=\sum_{z\ {\rm sites}}\mu(z)G(x,z),\qquad
 G_{\mu\mu}=\sum_{x\ {\rm sites}}\mu(x)G_\mu(x).
$$
Then
$$
 \boxed{\begin{aligned}
 -d\ \le\ &
    2\sum_{x,y\in X\ {\rm sites}}G(x,y)a_{xy}
         +2G_0\mathbb E_\rho k\\
 &+4\sum_{x\in X\ {\rm sites}}\sum_{z\ {\rm sites}}\mu(z)V_x(z)
    + C n^2\left(G_{\mu\mu}+\max_{x\in X}G_\mu(x)\right).
 \end{aligned}}                                                     \tag{4}
$$

To prove this, split the tensor on $X$ orthogonally into
irreducible copies by simultaneous rotation. For each copy
use a partial isometry $L$ onto the highest spin in
$\lfloor k/2\rfloor$ adjoints and, for odd $k$, one
fundamental. Extend it by zero on the other copies.
Place the new factors at sites drawn independently from
$\mu$. Leave all spectator factors unchanged, also when
a new site coincides with a spectator or another new site.
The parity changes are exactly those prescribed above.
All operators act trivially on the Fock space.

Use the input and output transports of
[spin comparison (3)](wilson_static_intertwiner_dec20.md)
with common root $o$, allowing distinct factors at one site.
In the notation there $M_x=LJ_x-J'_xL$ with the input
generators just on $X$ and the output generators just on
the added factors. Unchanged slots use identity. The spatial
square tends to $\operatorname{tr}(\rho L^\dagger L)$.
By (1) the output norm ratio is at most
$\exp(h(d+\epsilon))$ eventually for any $\epsilon>0$.
The arithmetic Hölder inequality of spin comparison §3 gives
$$
 \liminf\mathcal D\ge -d\,\operatorname{tr}(\rho L^\dagger L),
$$
also on a copy of zero weight. Sum over copies and average the
finitely many placements. This gives $-d$ as the lower bound.

For the upper bound first take the cutoff limit at each fixed
trial, discard the nonpositive square of current (2), then
approach the minimizing flows. The gradient term is
$$
       2\sum_{x,y\ {\rm sites}}G(x,y)
          \operatorname{Re}\operatorname{tr}(\rho M_x^\dagger\cdot M_y)
$$
before summation over copies. Indeed $\sum_{x\ {\rm sites}}M_x=0$
and the root terms cancel. The input square sums to the first
term of (4) since $\sum_{L\ {\rm copies}}L^\dagger L=1$.
The output diagonal for individual factors costs
$4G_0\lfloor k/2\rfloor+(3/2)G_0\mathbf1_{k\ {\rm odd}}
\le 2G_0 k$ times the copy weight. For cross terms between
distinct output factors, averaging the coefficient gives
$G_{\mu\mu}$ even when the two independent draws coincide
with positive probability. Each product is bounded by a
constant times the copy weight since it sits between
$L^\dagger$ and $L$. The input-output products after the
draws have coefficients $G_\mu(x)$. Summing over copies
uses
$$
  \sum_{L\ {\rm copies}}L^\dagger
            \left(\sum_{z\ {\rm sites}}J'_z\right)L
                    =\sum_{x\in X\ {\rm sites}}J_x ,
$$
componentwise, by intertwining. The mixed terms are therefore
bounded in absolute value by $C n^2\max_{x\in X}G_\mu(x)$.
No reordering of $\rho$ with the generators is needed.

For the current term, the coefficients $O_y$ of spin
comparison (3) sum after both averages to
$$
   \mathbf1_{y\in X}J_y-\mu(y)\sum_{x\in X\ {\rm sites}}J_x
$$
in the common frame, by the same identity. The ordered current
is linear in these coefficients. The path from $x$ to $o$
has value $V_x(o)$ for the $J_x$ test. The path from $z$
to $o$ has value $V_x(o)-V_x(z)$. Taking the difference
with weights $\mu(z)$ gives precisely the third term of (4),
including its sign. This uses the agreement of the coefficient
on pure gauges from current (6). The terms need not be
separately gauge invariant away from the common frame.
This proves (4).

[Finite checks](check_wilson_static_patches_dec20.py) test
two parity toggles with repeated sites, spin compression
on all copies, independent placements including coincidences,
and the current sign.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
