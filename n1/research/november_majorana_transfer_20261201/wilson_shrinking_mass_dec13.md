# Signed Wilson propagation and a necessary upper bound on the critical mass displacement

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18 and the physical mass interface. Human operator
Li Botao. OpenAI Codex GPT-6 /root, derivation. 12 December
2026, Los Angeles. Input main **5a30a25aeb748d2d64b7ccd8c702c519a2b53093**.

## 1. A shrinking exclusion region for the original sources

Use [the local filter (1)–(8)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ce84f36373360af785998112ddee5b72903f0ddc/n1/research/november_majorana_transfer_20261201/wilson_local_spectral_filter_dec13.md)
**25e55c61e8d90a18dfc293a1231bfcf28c83585e**, with fixed $a>0$,

$$
 a\beta^{-1/8}\le |m|\le1/2592,\qquad
 R=\lceil\beta^{1/8}(\log\beta)^4\rceil,\qquad
 L=\lfloor\beta^{441/1760}\rfloor .
$$

Keep all integer sides $N$ sufficiently large,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval, periodic gauge fields and all spin signs $\eta$.
Use $I^\eta$ for the original signed integral, $Z_\eta=I^\eta[1]$
and $Z_4$ for four antiperiodic signs. In particular the
physical thermal partition has antiperiodic time only.
Then

$$
                 0\le1-Z_\eta/Z_4\le e^{-N/(2R)} .                  \tag{1}
$$

For $2h$ deterministic unit or smaller Majorana rows at
specified sites let $D$ be the minimum total shortest
cyclic lattice distance in a matching of the $2h$ slots.
Distance here is the sum of the four absolute shortest
coordinate displacements. Take $D=0$ for the empty list.
Let $P$ be a product of $k$ ordinary factors as in (8)
of the local filter, and allow also $p$ entries of gauge
parallel transports in fixed unitary $SU(2)$ representations
of bounded dimension along arbitrary paths. Each entry
uses deterministic endpoint vectors of norm at most one.
Let $\Lambda$ count their total number of links with
multiplicity. Then

$$
 \boxed{\displaystyle
 \frac1{Z_\eta}\left|I^\eta\!\left[
          P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
   \le 2\,e^{\delta k+C(p+\Lambda/L)}
                         (C\beta)^h e^{-D/R} .}                    \tag{2}
$$

Here $P$ includes the transport entries, $\delta>0$ is any
fixed number and $C$ is independent of positions, paths,
list sizes and the cutoff. An unnormalized trace can be
expanded at its dimension cost. Neither $P$ nor the rows
are required to be gauge invariant. The estimate concerns
the complete integrated reading, including coincidence.
Odd total degree vanishes. In particular at separation at
least $\rho N$ in time, $\rho>0$, two odd groups force
$D\ge\rho N$ even if each group has local contacts.

We adapt the [signed winding expansion (4)–(10)](wilson_spin_winding_dec12.md)
**77c39ee6a5701bd7ec8ddbc682a0029ff592ea37**
and [open matching identity (3)](wilson_open_paths_dec12.md)
**158fea1001cad51a35a30f47b3ea6d5f6c13babd**.
Their shift pairs were fixed on each site. Here the pairing
itself varies and undoing the shift on the complementary
coordinates leaves **all** shift edges incident to the
marked vertices.

## 2. Extra path factors in the reflection estimate

First (8) of the local filter allows the additional
transport factors with cost $e^{C(p+\Lambda/L)}$.
For the coherent and gauge halves use
[the unprojected cut (§2)](wilson_straight_reflections_dec12.md)
**d4f62c93c370f7f14c65bad77694bb991abe225d**.
The following accounting permits turns and arbitrary repeats.

At a crossing bond insert a basis between the two half-link
matrices for that occurrence. At a slice mirror assign links
in the slice to one side by a fixed rule. Split matrix
products also between consecutive links assigned to
different sides at a shared vertex. There are at most
a bounded number of splits per link occurrence incident
to either mirror, each costing at most the dimension in
the absolute sum. Thus the two-half inequality can use
a maximum over products of ordinary subpath entries, with
no internal color expansion away from the planes.
A path staying on one side is left whole.

After adjoining the reflected half, a split crossing bond
has two independent retained half variables and their
product with one inverted as the new link. Use this product
and one auxiliary Haar variable as coordinates, as in
signed reflections §3. At fixed auxiliary variable one
half is constant and the other is the new link or its
inverse multiplied by a constant unitary on one side.
These half occurrences are at subpath ends. If the fixed
unitary lies toward the interior, allow it as a deterministic
matrix between links in the path. The same cut rule works
with arbitrary such unitary matrices, absorbing them at
a cut into an endpoint. A path with no variable link left
costs at most one. Take the supremum over the auxiliary
variables after the absolute integral bound. All occurrences
of the same bond use the same new link and the same
auxiliary variable.

Each ordinary link occurs twice or zero times on the
two choices of retained half. A crossing occurrence
leaves one new link in either choice. Hence the expected
total length never increases. At each step the conditional
expected log cost is at most $C$ times the present length
divided by $N$. The total cost is at most $C\Lambda/L$.
For the terminal nonempty probability cover each original
path by at most $1+\Lambda_j/L$ cubes of radius $2L+2$
for length $\Lambda_j$, splitting into segments of at
most $L$ links. The fold image estimate of the filter
gives an extra probability at most $C(p+\Lambda/L)L^4/V$.
The additional pressure cost is bounded by $C(p+\Lambda/L)$
since $\beta^{-221/220} L^4\le1$. Terminal path entries
have modulus at most one. This proves the asserted extension.

## 3. Bounds for series with specified seam signs

At fixed links let $A_\eta=JH=CD_W(m)$ and $K_\eta=Jq(H)$
with the seam in $H$. Write

$$
 F_\eta(t)=\operatorname{Pf}(-A_\eta-\mathrm i K_\eta-\mathrm i tJ)
                       /\operatorname{Pf}(C),\qquad
 G_\eta(t)=(B^\eta(t))^{-1}.
$$

Only $F_\eta$ with all shifts present is divided out at
fixed links. Charge an ordinary internal factor twice
its supremum bound from (5) of the filter. Charge a
$K$ entry $2\beta^{-60}$ as a distinguished factor,
and each additional coordinate row $C\sqrt{\beta}$.
For any product allowed in (8) these numerical charges
bound the integral in $Z_4$ units, apart from the external
price in (2), using the smaller of $\delta$ and $\log 2$.
The bounded multiplicity of the distinguished centers
will be checked **before** summing. A reversed entry
uses its skew sign. The following estimates sum products
of the charges, without a second gauge integral.

For each step introduce also the weight $e^{|z|_1/R}$
for its lifted displacement $z$. It is at most $e$ by
the short range. For a fixed starting coordinate at most
$C R^4$ ends occur in a single step. In (5) of the filter
the weighted row sum of the residual $1-QB^\eta(t)$
is at most $C R^4\beta^{-80}$ for $t\le\beta^2$ and
$C R^4/t$ otherwise, hence below $1/2$ eventually.
The whole inverse series has weighted row sum of charges
at most

$$
 \begin{cases}
 C R^4 u^{-1}\log\beta\le\beta,& 0\le t\le\beta^2,\\
 C/t,&t>\beta^2 ,
 \end{cases}                                                         \tag{3}
$$

where $u=a\beta^{-1/8}$. In the second case the part with
at least one residual costs $C R^4/t^2$ because $Q$ is
then on site. One distinguished step has weighted row
cost $C R^4\beta^{-60}\le\beta^{-59}$.

Each term of the inverse has the seam factor of its
concatenated lift. For the ratio of fully shifted
Pfaffians, the common leading coefficient at infinity
and logarithmic differentiation give

$$
 \frac{F_\eta(0)}{F_{\eta'}(0)}=\exp(\mathcal L),\qquad
 \mathcal L=-\frac12\int_0^\infty
       \operatorname{Tr}[(G_\eta(t)-G_{\eta'}(t))\mathrm iJ]\,dt .
                                                                         \tag{4}
$$

The trace closes a path. Terms with no changed winding
cancel, and a remaining term has total step length at
least $N$. The on-site term for $t>\beta^2$ cancels.
Integrating (3) therefore bounds the sum of charges in
$\mathcal L$ by $C V\beta^3 e^{-N/R}$, including the
$12V$ possible starts. Only ordinary factors occur in
this series. The exponential costs the exponential of
this last bound, and subtracting one costs that exponential
minus one. All estimates are after fixing a common orientation
of each path before expanding it.

## 4. Restoring an arbitrary skew perturbation

At fixed links let $S$ be a set of individual coordinates
among the $12V$. An edge is an unordered pair of distinct
coordinates, written $i<j$ in the original Berezin order.
Let $K_\eta[S]$ retain each entry of $K_\eta$ having **at
least one** index in $S$, with all other entries zero.
Set

$$
 P_\eta(S)=\operatorname{Pf}(-A_\eta-\mathrm i K_\eta[S])
                                      /\operatorname{Pf}(C).
$$

For a matching $M$ write $v(M)$ for its vertices and
$[M]$ for the list of consecutive pairs in increasing
order within each edge. The order of the two-slot blocks
does not affect a sign. With $G_\eta=G_\eta(0)$,

$$
 P_\eta(S)=F_\eta(0)
       \sum_{\substack{M\ \mathrm{matchings}\\v(M)\cap S=\varnothing}}
          \left(\prod_{(i,j)\in M}\mathrm i K_{\eta,ij}\right)
          \operatorname{Pf}(G_\eta)_{[M],[M]}.                      \tag{5}
$$

Indeed multiply the complete shifted exponent by
$\prod_{i<j,\ i,j\notin S}(1+\mathrm i K_{\eta,ij}\lambda_i\lambda_j)$.
Only matchings survive. For the negative exponent the
ordered covariance is $G_\eta$. This proves (5), including
the empty matching. To integrate any remaining $P_\eta(S)$
**return to the original exponent** and insert

$$
          \prod_{\substack{i<j\\\{i,j\}\cap S\ne\varnothing}}
                        (1-\mathrm i K_{\eta,ij}\lambda_i\lambda_j).
                                                                         \tag{6}
$$

Only disjoint edges of this additional expansion survive.
For the cost, anchor each used edge to one of its endpoints
in $S$ by a fixed rule. Each anchor is used at most once.
There are at most $C R^4$ choices for the other endpoint,
and two additional ordered coordinate rows. Ignoring
their displacement gain, the sum of charges for (6) is
at most

$$
                    (1+C R^4\beta^{-60}\beta)^{|S|}
                                \le 2^{|S|}.                         \tag{7}
$$

The primary matching contributed at most twelve distinguished
centers per site, since it has disjoint vertices. The additional
matching contributes at most another twelve even if the two
matchings touch each other. The first site of either orientation
of an edge is an allowed center for (3) of the filter. Thus
the bounded multiplicity hypothesis is valid in every term.
Dropping disjointness for a numerical upper bound in (7)
takes place only after this application of (8) of the filter.

## 5. Periodic and antiperiodic vacua

Apply (5) at $S=\varnothing$. Draw the edges of $M$ and
the edges of a chosen Wick pairing for its Pfaffian.
They form alternating cycles, allowing two parallel edges.
Expand every inverse in the direction of traversal, reversing
an entry with its sign when needed. Start a cycle at its
smallest coordinate and take its Wick edge first. This
choice is independent of other cycles. The endpoints
of an edge of $M$ determine a unique short lift when
the entry is nonzero. For a Wick edge use the lift of
the particular series term. The relative seam factor
$s_\gamma$ of a cycle $\gamma$ is the product of the
changed seam signs to its winding numbers. This holds
even for a cycle with nonzero displacement on each
of its two types of edge.

Let $w_{\eta'}(\gamma)$ include the Wick sign, series
coefficient and all $\mathrm i K_{\eta'}$ factors of
that cycle. The signs factor over cycles, since moving
two-slot blocks so that cycles are adjacent is an even
permutation. In (5) express each relative seam factor
as $1+(s_\gamma-1)$. For a chosen set $\Gamma$ of
marked cycles let $S(\Gamma)$ be all its vertices.
The remaining sum is precisely the sum in (5) on the
complement of these vertices. Consequently

$$
 P_\eta(\varnothing)=e^{\mathcal L}
   \sum_{\Gamma\ \mathrm{vertex\text{-}disjoint\ marked\ cycles}}
      P_{\eta'}(S(\Gamma))
             \prod_{\gamma\in\Gamma}(s_\gamma-1)w_{\eta'}(\gamma).
                                                                         \tag{8}
$$

In particular simply retaining the entries **internal**
to $S(\Gamma)$ in (6) would give a different identity.
All unmarked windings are still summed.

A nonzero $s_\gamma-1$ requires length at least $N$.
For each inverse step the row sum in (3) costs at most
$\beta$, followed by a choice of a shift edge at cost
at most $\beta^{-59}$. This last choice accounts for
the varying matching. For $j$ shift edges the remaining
price (7) is at most $4^j$. The traversal fixes all
choices without any extra permutation count. The cost
for one marked cycle is at most

$$
     24V e^{-N/R}
     \sum_{\substack{j\ge1\\\mathrm{alternating\ lengths}}}
                     (4\beta^{-58})^j\le C V e^{-N/R}.
$$

For $l$ marked cycles use its $l$th power divided by
$l!$ by counting the possible orders. The empty term
in (8) after subtracting $P_{\eta'}(\varnothing)$ uses
$e^{\mathcal L}-1$. Equations (4), (6)–(8) now give

$$
         |Z_\eta-Z_{\eta'}|/Z_4
                 \le \exp(C V\beta^3 e^{-N/R})-1
                 \le e^{-N/(2R)} .
$$

All expansions at a fixed cutoff are finite in the
Grassmann labels and absolutely summable in the inverse
steps before integration by (5) of the filter. The
logarithmic integral at infinity has the integrable
majorant of §3. This justifies the rearrangements also
at singular original histories. With $\eta'$ all
antiperiodic, the reality of the original orientation
and the empty-word upper bound $|Z_\eta|\le Z_4$
from (8) of the filter prove (1).

## 6. Open paths

First insert $2h$ ordered coordinate rows at fixed links.
A repeated coordinate makes the whole product zero.
Otherwise their coordinate set $E$ has size $2h$.
Expand the full restoration as in (5), now on the
coordinates outside $E$ because every restoration
touching the external list vanishes before pairing.
The Wick pairing on the external list followed by
$[M]$ yields paths between external endpoints and
closed cycles. Specify all open paths with their
inverse terms, calling this system $\mathcal P$.
Write $S(\mathcal P)$ for all its vertices including
$E$. Move the remaining restoration pairs after
the path pairs, keeping all external coordinates
in the original order. The permutation of pair
blocks is even. No Wick edge connects the remaining
pairs to the path slots. Thus summing over the rest
gives exactly

$$
     \sum_{\mathcal P\ \mathrm{open\ systems}}
                w_\eta(\mathcal P) P_\eta(S(\mathcal P))             \tag{9}
$$

for the original oriented coefficient, with
$w_\eta$ including the full sign of the open matching
in that order. In particular a path with no restoration
edge still retains its endpoints in (6).

Start each path at the first unused external coordinate.
For $j$ internal restoration edges there are $j+1$ Wick
edges and $2j+2$ vertices. Summing even the final step
over its allowed endpoints costs at most the unrestricted
row bound because the external coordinates are distinct.
Thus including (7) costs at most

$$
      4\beta
      \sum_{\substack{j\ge0\\\mathrm{internal\ edges}}}
                           (4\beta^{-58})^j\le 8\beta
$$

per path. Removing the step weights gives $e^{-D/R}$
by the triangle inequality. For general site rows,
expand in coordinates at cost at most $\sqrt{12}$
per row. Divide by $Z_\eta/Z_4\ge1/2$ using (1).
Together with §2 this proves (2).

## 7. Consequences at physical separation

Suppose the physical limit on the cap has a dense graded
word span whose odd reflected norms are limits of sums
of (2) with two odd groups separated by at least $\rho N$,
up to errors tending to zero. Allow any fixed row degree,
any fixed number of ordinary factors and paths per term,
total path length $O(N)$ per term and a polynomial
bound in $N$ on the sum of absolute coefficients.
The support and constants can depend on the word.
Suppose further that the four odd supercharges obey
the required mixed algebra on a common dense invariant
graded domain with at least one nonzero self-adjoint
translation generator.

Then necessarily

$$
                     \boxed{\ \beta^{1/8}|m_N|\longrightarrow0.\ }   \tag{10}
$$

Otherwise some fixed $a>0$ gives a subsequence in (1)
of the filter. Since $R/L\to0$ and $N/R$ dominates
$\log N$, (2) makes every such odd norm zero on that
subsequence. Bounded parity projection and density
would give a zero odd subspace. All four odd charges
would vanish on the invariant domain, so the mixed
algebra would annihilate every translation there by
the independence of the identity and Pauli matrices.
Closedness gives zero generators, a contradiction.

Under also the hypotheses of the
[positive and strict subpole exclusion](wilson_critical_endpoint_supplier_audit_dec12.md)
**c735cfa577e30c7e31b0bc34a751e1fb113b63e9**
on $\beta=4\log N$, with the
[all-period extension](wilson_subpole_every_period_dec12.md)
**e0e8de1200d4d29ab6c524701ae97ccd132639bb**, (10) accompanies
$\liminf_N(-\beta m_N)\ge b_{\rm pole}$, where
$b_{\rm pole}$ is the original positive constrained
coefficient. These are necessary bounds only.

In particular take any zeros on the cap in the
[signed interval and displacement theorem (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c6e1e4da59d024631077291324e3b5b3f378c1ee/n1/research/november_majorana_transfer_20261201/wilson_signed_clock_roots_dec13.md)
**4b2d1a8a98464eb35baac35a75947aeca4881e90** with $t_N\to\infty$ there.
For (10) to hold one must have $t_N/\beta^{1/32}\to\infty$.
In the nonempty diverging range additionally limited by
$t_N\le\beta^{1/32}$ the zeros instead satisfy
$\beta^{1/8}|m_N|\ge 10$ eventually. On those zeros
the physical odd readings above vanish. For any
$t_N=O(\beta^{1/32})$ in that interval, (2) also
applies to its zeros with a suitable fixed $a>0$.
This excludes them as a nontrivial trajectory under
the stated word and domain hypotheses. The prescribed
$t=N/3$ tuning itself remains open.

[Exact checks](check_wilson_shrinking_mass_dec13.py)
test nonlocal restoration, complementary incidents,
winding signs, open systems, seam factors and power
bounds. The theorem is a signed estimate, with no
claim about the corresponding integral of absolute
values or construction of the limiting charges.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
