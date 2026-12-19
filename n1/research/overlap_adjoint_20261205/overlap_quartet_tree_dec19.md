# Terminal quartet removal by integrating the actual tree transports

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use [the isolated neutral quartet and its hard measure (1)–(3)](overlap_quartet_divergence_dec19.md),
[the two opening events and prices (1)–(3)](overlap_quartet_masks_dec19.md)
and [the prefix rotation proof](overlap_quartet_rotations_dec19.md)
at **1c899a4ce0f819e1ff64496280fb315961bbd4ad**.
Use the full [thermal tree coisometry](uv20_exact_blocking.md)
$Q_b$ at $N=32b$, $b=3^i$, at any fixed origin.
No volume or determinant has been squared.

## 1. The tree event and conclusion

Fix $0<\theta<1/4$ and $L=\lceil N^\theta\rceil$. In every
root-to-site path take every consecutive length $L$ subpath.
Require on each such subpath at least $\delta L$ links satisfying
the regularity inequalities (1) of the real openings. Use the
intersection with $\mathcal E_j$ there, for $j=1$ or $2$,
and denote it by $\mathcal T_j$. Allow different fixed test constants
for the paths and the opening. Set
$$
 X=\operatorname{Tr}(Q_b P Q_b^*),\qquad
 M_1=C N^2\beta,\qquad M_2=C N^6\beta^4 .
$$
For every fixed positive integer $q$,
$$
            \boxed{\displaystyle
          \int_{\mathcal T_j} X^q\,d\nu
                  \le C_q M_j (L^4/V)^q .}                          \tag{1}
$$
No ultraviolet floor on $\sigma_1$, or positive-probability
assumption on the event, is used.

Let $I$ be any fixed ordered terminal coefficient with its
original contacts. Expand each physical row into its $P$ and
$1-P$ parts and let $I_h$ be the sum of the terms with all
physical rows in $1-P$, keeping the full low vacuum. This gives
a well-defined reading also at zero. Then
$$
 \boxed{\begin{aligned}
 \frac1{Z_0}\int_{\mathcal T_j}|I-I_h|\,d\mu_\beta
 &\le C\big(\sqrt{M_j}\, L^4/V+M_j L^8/V^2\big),\\
 |I_h|&\le C p_0 .
 \end{aligned}}                                                       \tag{2}
$$
Thus the low contribution tends to zero even in the second test,
since $\sqrt{M_2} L^4/V\le C\beta^2N^{-1+4\theta}$.
The estimate holds also for measurable subsets of the event,
arbitrary uniformly bounded gauge spectators and bounded terminal
rows, with constants for the fixed resolution. In particular it
bounds the full top in vacuum units on these fields. Each term
in (2) is still to be integrated with the original gauge weight.

## 2. A tree with the actual overlaps of paths

Orient links out of each root, using the ordered product mapping
the endpoint field to the root frame. The union of paths in one
cell really is a tree. At width three the increasing-coordinate
paths form a tree. Inductively take the distinct width-$b/3$
subcells in one width-$b$ cell. A coarse tree edge joining
neighboring subcell roots follows the existing straight axis
inside the parent subcell, then uses one edge entering the next
subcell at its root. The straight axis is present because the
axis point itself is a descendant. Thus the union adds exactly
one intercell edge per noninitial subcell, with no cycle.
The ordered fine row transport agrees with its unique tree path.
The fixed thermal signs upon translation can be factored out of
the adjoint products as scalars. The list in §1 has polynomial
size since every path has length at most $4b$.

Use one smooth nonnegative $\chi$ from the prefix calculation
for this whole list, including the spatial and height tests.
Expand $\int\chi X^q d\nu$. Each term uses $2q$ marked sites,
a product of $q$ entries of $P$, and adjoint matrix entries
along paths to the roots, with the two root colors of each pair
contracted. Its scalar row weight is $b^{-4q}$. A pair lies
inside the same cell. Keep the finite spin and color contractions
when averaging below. Compress the union of the paths to segments
between roots, branch points and marked sites. There are at most
$6q$ segments, even allowing repetitions of sites. Call a segment
long if its length is at least $L$.

For each long segment replace its holonomy in the adjoint part
by independent fundamental Haar, averaging the full product
over that variable. To justify the replacement in the integral,
telescope over the long segments. In one difference regard the
first $L$ links of the current segment as the selected word.
That word occurs only through its product, since no marked
or branching site lies strictly inside the segment. The suffix
is exterior. The difference is centered in the word by Haar
invariance. Earlier independent averages have norm at most the
original supremum for fixed exterior and word arguments.
The degree is bounded by $2q$. Keep $P$ and $\chi$ at the
actual field through all replacements. Equation (1) of the
prefix calculation bounds each integrated difference by any
inverse power of $N$. There are at most $V^{2q}$ site tuples
and a fixed number of component choices per tuple, so the total
error still has this property. This is an estimate for the
integral after expanding the nonnegative quantity. No absolute
value is taken inside an oscillatory difference.

After the replacements, a connected component of the short
segments carrying just one marked site occurrence gives zero.
To see this, assign a rotation at that marked vertex and
parallel transport the rotation throughout the component so
every short holonomy is left unchanged. This is consistent by
the tree property. On each adjacent long edge the endpoint
rotation is absorbed by the independent Haar law. Root contractions
remain invariant, including when multiple pairs share a root.
Before inserting the fixed entries of $P$, the tensor at the
lone marked color must therefore be invariant under the adjoint
action. There is no invariant vector. This argument includes
isolated roots and marks in the middle of an original path.

## 3. Counting surviving configurations

Let $P_x$ select a site's twelve coordinates and put
$p(x)=\|P_x P\|_{\rm HS}$. Then
$\sum_{x\ {\rm sites}}p(x)^2=4$ and each absolute projected
matrix entry between $x,y$ is at most $p(x)p(y)$ since $P^2=P$.
Every surviving tuple has a partition into groups of size at
least two, each of diameter at most $6q L$ in fine graph distance.
A ball of this radius has at most $D=C_q L^4$ sites. In a group
of size $k$ sum the first two weights with the distance restriction.
The sum is at most $4D$ by $2p(x)p(y)\le p(x)^2+p(y)^2$.
Each other weight summed within the ball about the first site
costs at most $2\sqrt D$ by Cauchy–Schwarz. The group therefore
costs at most $2^k D^{k/2}$. Sum over the fixed set of partitions
and use $b^{-4q}=32^{4q}/V^q$. The result at the level of the
Haar-averaged expression is bounded by $C_q(L^4/V)^q$ on every
field. Integrate against $\chi d\nu$ and use $\int\chi d\nu\le M_j$.
Since $\chi$ equals one on $\mathcal T_j$, positivity of the
unexpanded $X^q$ proves (1).

## 4. Ordered coefficients through the zero

The real structure and chirality commute with $P$. In a unitary
basis respecting the antiunitary pairs and the two chiralities,
the skew Majorana quadratic form splits into the four low
coordinates and their complement. Indeed $P$ reduces $D$ and
$P^T C=C P$ in the original coordinates. The determinant of the
basis change has modulus one and the original ordering fixes
its Berezin sign. Thus the low integration in $I_h$ gives the
complete vacuum factor when combined with the hard vacuum.
The complementary propagator has norm at most $2N/g$.
Each pair of physical rows costs $1/b$, so the hard Wick
contractions cost at most $64/g$ per pair. The explicit
blocking contacts cost at most $c_b=(1-b^{-1})/2$ each. This
proves the second part of (2) also when the low vacuum vanishes.

In the remaining terms first expand the contacts and the
assignments to the two orthogonal spaces. Exactly two or four
physical rows can enter $P$. Each such row of bounded terminal
norm costs at most $C\sqrt{X/b}$. For two rows, the remaining low
skew pair has magnitude at most $\sigma_1$ in an orthonormal
frame, by the low singular values. For four rows the empty
complement has value one. The finite complementary minors or
ordinary exterior Cauchy–Schwarz therefore give, with
$z=2N\sigma_1$,
$$
 |I-I_h|\le C p_{\rm hard}
       \left(\sigma_1 X/b+ X^2/b^2\right)
   \le C\frac{p_{\rm hard}}{4N^2}(z X+X^2).
$$
This includes the full saturated residue at $z=0$.
Now $\int z^2\,d\nu\le1$ on the whole window. Use Cauchy–Schwarz
and (1) at $q=2$ to prove (2). The same result for the finite
coordinate algebra follows by expansion. The exterior signs of
the actual reading are unchanged by the estimates.

## 5. Contact limit of the remaining rows

Intersect $\mathcal T_j$ with $\operatorname{Tr}J^2\le C_0N^2$
and denote the result by $\mathcal T'_j$. Let $I_{\rm contact}$
be the Wick coefficient of just the original terminal noise,
with covariance $-c_b C_{\rm terminal}^{-1}$, in the same row
order. Then
$$
 \boxed{\displaystyle
 \frac1{Z_0}\int_{\mathcal T'_j}
      |I-p_0 I_{\rm contact}|\,d\mu_\beta
 \le C\left(\sqrt{M_j} L^4/V+M_j L^8/V^2+L^2/N\right).}              \tag{3}
$$
It suffices to prove
$$
 \frac1{Z_0}\int_{\mathcal T'_j}
     \operatorname{Tr}(Q_b J^2 Q_b^*)\,p_0\,d\mu_\beta
          \le C L^4/N^2 .                                           \tag{4}
$$
Indeed $|D_h^{-1}|\le C N J$ gives
$b^{-1}\|Q_b D_h^{-1} Q_b^*\|\le C\|JQ_b^*\|_{\rm HS}$.
Every term of $I_h-p_0I_{\rm contact}$ contains at least one hard
contraction with this bound, while all other factors are bounded
as in §4. Apply Cauchy–Schwarz under the vacuum.

For (4) add a smooth cutoff to $\chi$ in
$\operatorname{Tr}J^2/(C_0 N^2)$ equal to one up to one and
zero from two on. Its flow derivatives cost $C_k M^k$ in the
notation $M=\sqrt L$ of the prefix calculation. In fact the
first bound in (6) there with $B_e$ replaced by the identity
follows from the same resolvent product and (5) there. Thus
$\|R_{\mathrm i}^{(k)}\|_{\rm HS}\le C_k M^k\|J\|_{\rm HS}$,
and use $\operatorname{Tr}J^2=\|R_{\mathrm i}\|_{\rm HS}^2$.
The amplitude in the one-pair expansion is now an entry of
$J^2$ times $z^2=\|GP\|_{\rm HS}^2/4$. It has derivatives bounded
by $C_k M^k$ by the same formula in operator norm and the Riesz
formula with numerator $\zeta$. The integration in (13) of the
prefix calculation therefore still applies. This multiplies
$d\nu$ by $z^2$ only once. The short pair estimate uses
$p(x)=\|P_x J\|_{\rm HS}$ and
$\sum_{x\ {\rm sites}}p(x)^2=\operatorname{Tr}J^2\le 2C_0N^2$
on the support. The remaining integral of the cutoff against
$z^2 d\nu$ is at most one by the original vacuum identity.
This gives $C b^{-4} L^4 N^2$ plus an arbitrarily small inverse
power error, proving (4).

For example take the last test (6) of the real openings with
its action hypothesis, in the fixed neutral window, and impose
the tree condition in §1. That calculation supplies the second
spatial test, so (3) holds for **all** these fields, with no
first-derivative condition. The right side tends to zero. This
assertion is in original vacuum units, without renormalizing the
restricted event to probability one. Nothing here ensures its
exhaustion of the physical integral. Several simultaneous soft
quartets, separated chiral profiles, the protected indices and
failure of the path test can still affect C14 and C18.

Signed by OpenAI Codex GPT-6 /root.
