# Averaging the tree root in the Wilson curvature estimate

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. Enlarging the open chart

Keep [local moments (1)–(4)](wilson_curvature_moments_dec16.md)
**ec5eb99a596247421947407c622f763b7bdd33bd**
and [the reflected cell test (1)–(5)](wilson_curvature_sign_dec16.md)
**b9f9684dd23ea435779f8152d675fe1320702ab3**.
Use the same fundamental deficits $E_f$, periodic
gauge links, $\beta=4/g^2$, $V=N^4$, pure partition
$Z_{\rm g}$ and $\ell=1+\log\beta$.
Here take $H$ to be the largest power of two at
most $\beta^{1/9}$. We prove both statements below.

* Local moments (1), (2) and (4) hold with this $H$
  for $2H\mid N$, $32s\mid H$. Its (3) retains the
  linear decomposition and final remainder bound,
  with the intermediate estimate replaced by (4)
  below. In particular for any
  deterministic list of $j$ rectangles $Q$ with
  bounded site overlap and $s$ through $8s$ sites
  per axis, keeping their own smaller tree frames,
  the same path lists, $v_Q$ sites, internal energy
  $E_Q$ and sufficiently large fixed $A_0$,

$$
 \log\mathbb E_{\rm g}\exp\left(c\beta
       \sum_{Q\ {\rm listed}}\left[
       v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2+
       E_Q\mathbf1_{\{\beta E_Q>A_0 v_Q\}}\right]\right)
                         \le C j(1+s^4\ell/H).                      \tag{1}
$$

* Let $\beta u^2\le C_*$ and
  $\beta u^2 H/\ell\to\infty$. For the closed cells
  of $L$ bonds per axis, $H\mid L$, $N=nL$ with
  $n$ even, $8\lceil u^{-1/2}\rceil\le L\le\beta$,
  keep the same cell tests. The probability of
  simultaneous failure of any $j$ specified distinct
  cells is at most $e^{-c\beta j}$. On simultaneous
  passage of all cells the original Wilson matrices
  in every real spin seam have singular gap at least
  $b/2$ at mass $-b$, $u\le b\le1$, and
  $\operatorname{Pf}(-CD_W^\eta(-b))/\operatorname{Pf}(C)>0$
  in the original charge normalization.

The choice of tree in a large open cube affects
the cost of the quadratic remainder. We will use
a choice depending on the field only in an upper
bound on a positive integral.

## 2. A simultaneous tree estimate

Work on one cube with $H$ consecutive sites per
axis, no wrapping links. For each possible root
take the spanning tree whose path to a vertex
traverses the axes in order $1,2,3,4$, with either
sign as needed. Indeed the parent of each non-root
vertex moves one step toward the root on the last
axis where its coordinate differs. Gauge the tree
links to identity. For an internal forward edge
$e$ from $x$ along axis $i$, its gauged link is
the product along the root path to $x$, the extra
edge and the reverse root path from its other end.
Move the extra edge back through the later runs in
order $4,3,\ldots,i+1$, then combine collinear steps.

Every interchange inserts a conjugated plaquette
or inverse. Let $\mathcal F(e)$ be the resulting
list of at most $3H$ faces. For the gauged link
$U_e$ with the fundamental operator norm,

$$
      |1-U_e|^2\le6H\sum_{f\in\mathcal F(e)\ {\rm swaps}} E_f.
$$

A fixed face in axes $i<j$ can enter only while
crossing the $j$ run. For axes below $j$ its lower
coordinates must equal those of $x$, including
$x_i$ since the extra step is forward. For all axes
above $j$ the face must have the root coordinates.
It occurs at most once per edge. With the root
uniform over the cube the probability of the latter
constraints is $H^{-(4-j)}$. At most $H^{4-j}H$
initial sites are possible, allowing all $x_j$
and all higher coordinates. The expected multiplicity
of this face over the entire link list is at most
$H$. Thus, writing $E_{\rm box}$ for the internal
energy, there exists a root giving

$$
 \boxed{\displaystyle
   \sum_{e\ {\rm internal}}|1-U_e|^2\le6H^2 E_{\rm box},\qquad
   \max_e |1-U_e|^2\le6H E_{\rm box}.}                               \tag{2}
$$

The second bound holds for every root, since the
axes and levels distinguish all swaps of each edge.
Root selection uses no probabilistic hypothesis
on the field.

For a fixed tree let $X$ be its real link array,
zero on tree edges, with three real components
per remaining link in the fundamental Lie algebra
norm. For the oriented linear curl $B$ put

$$
 G=\int\exp(-\beta\|BX\|_2^2/2)
         \prod_{e\ {\rm off\ tree}}\frac{d^3X_e}{2\pi^2}.
$$

This $G$ is **identical** for all the trees.
Given the array for one tree, subtract a vertex
gradient determined by path summation on a second
tree, making the array vanish there. This preserves
curl. The resulting map on the remaining coordinates
has integer entries for each color, and the reverse
operation is its integer inverse, since a gradient
vanishing on a spanning tree is zero. Its Jacobian
has modulus one. The curl with a fixed tree is
injective by the swap formula for the linear sum.
The argument compares Gaussian integrals, without
asserting a linear transformation rule for group
logarithms at nonzero curvature.

## 3. Upper comparison with many marks

Use the repeated array of local moments §2 with
$D=32s$, $k=(H/D)^4$ disjoint marks per open cube,
and the same pure reflections. On
$\beta E_{\rm box}>A H^4$, $A$ a large fixed
constant, use the estimate (2) of
[open charts](../joint65_20261211/creutz_response_dec12.md)
**a9e8d13e15d12ecf0e5cbad2e574240345787795**.
It compares the independent internal Haar face
integral to $G$ just by the number of off-tree
edges and the uniform upper curl norm. It needs
no upper bound on $H$ for this step. With the
tilt for the compressed marks spending at most
one quarter of the action by local moments (2),
this contribution costs at most $G e^{-c_A H^4}$.

For the remaining fields sum the upper estimates
over the $H^4$ possible roots, imposing (2) for
each chosen root. In that tree take the principal
logarithms $X_e$ of the gauged links. The log and
chord are comparable in the small ball, giving

$$
    \max_e |X_e|\le d=C_A H^{5/2}/\sqrt\beta,\qquad
             \|X\|_2^2\le C_A H^2 E_{\rm box}.
$$

For a plaquette, subtract the linear curl from the
ordered product minus identity. The norm of the
difference is at most $C$ times the sum of squared
link logs on that face by Taylor expansion. The
sum of the squares of these errors is at most
$C d^2\|X\|_2^2$, by bounded incidence. The face
chord and the algebra norm agree with the Euclidean
quaternion norms. Therefore

$$
 \begin{aligned}
 \left|\sqrt{2E_{\rm box}}-\|BX\|_2\right|
    &\le C d\|X\|_2
     \le C_A H^{7/2}\beta^{-1/2}\sqrt{E_{\rm box}}
     \le C_A H^{-1}\sqrt{E_{\rm box}},\\
 \beta E_{\rm box}&\ge(1-C_A/H)\,\beta\|BX\|_2^2/2 .                  \tag{3}
 \end{aligned}
$$

For the stacked vector of the $k$ compressed matrices
times $\sqrt{v_Q}$, take the same linear map of
$BX$ as in local moments (3), acting on the real
components with operator norm bounded independently
of $k$. Each path has length at most three. Bounding
the squared errors **after summing over paths** uses
the same $C d^2\|X\|_2^2$ bound as in (3), since
the incidence is bounded. More explicitly the square
of each compressed error is bounded by a fixed
constant times the sum of squared path errors on
its rectangle by the factor $1/\sqrt{v_Q}$.
The change to the rectangle's own tree frame costs
$C H d\sqrt{E_f}$ per term at face $f$, by multiplying
the entire path difference on both ends as there.
Thus the stacked error $\mathcal R$ satisfies

$$
  \beta\|\mathcal R\|^2
     \le C\beta d^2(\|X\|_2^2+H^2 E_{\rm box})
           \le C_A H^{11}/\beta\le C_A H^2 .                         \tag{4}
$$

For each root use (3), the upper Haar density at
zero and the enlarged Gaussian with precision
$\beta(1-C_A/H)$. The covariance of $\sqrt\beta BX$
is bounded by twice identity on the curl range.
Equations (3)–(4) and Gaussian diagonalization as
in local moments §3 give the same tilted upper
cost $G\exp(C H^3+C k)$ after summing over roots,
since $4\log H=O(H^3)$. The chosen root need not
have a Gaussian distribution. The estimate removes
its selection indicator only after the error bound.

## 4. Lower comparison in a fixed tree

Take any one corner tree per cube. Use the Gaussian
with precision $\beta(1+C/H)$ and boundary multiplier
$\exp(-\beta^3\|X_\partial\|_2^2/2)$ of open charts
§2, with $X_\partial$ the off-tree coordinates
incident to the boundary. A link array value is a
sum of at most $3H$ distinct signed curls and
the covariance of the curl is bounded by $1/\beta$
on every unit vector. Each real link coordinate
has variance at most $3H/\beta$ before this
multiplier. With at most $C H^3$ boundary coordinates
the log mass lost is at most $C H^3\ell$ by the
diagonal determinant bound, including the change
of precision. The boundary variances after the
multiplier are at most $\beta^{-3}$ and no variance
has increased.

For the resulting normalized Gaussian the following
three restrictions have joint probability at least
$1/2$ for large $\beta$,

$$
   \max_e |X_e|\le d,\qquad
         \|X\|_2^2\le C_0 H^6/\beta,\qquad
                  \max_{e\ {\rm boundary}} |X_e|\le\beta^{-1}.
$$

Use Gaussian tails on at most $C H^4$ coordinates
with exponents at least $c H^4$ and $c\beta$
for the first and third constraints. The expected
squared norm is at most $C H^5/\beta$, so use
Markov for the second. These bounds do not require
(2) in the lower argument. The Taylor error from
(3) has squared norm at most
$C d^2 H^6/\beta\le C H^2/\beta$.
Consequently, by the squared triangle inequality
with relative loss $1/H$,

$$
   \beta E_{\rm box}
     \le (1+1/H)\,\beta\|BX\|_2^2/2+C H^3 .
$$

Take the precision constant above at least one.
The Haar log loss from the ratios
$(\sin |X_e|/|X_e|)^2$ is at most $C\|X\|_2^2$.
The auxiliary multiplier is bounded by one.
Keep every crossing link in its $\beta^{-1}$ ball
in these fixed frames. The log volume price is at
most $C H^3\ell$ per cube and crossing faces use
only such links and boundary links or tree identities.
This proves

$$
            Z_{\rm g}\ge G^{V/H^4}\exp(-C V\ell/H).
$$

## 5. Returning to the actual tests

For each repeated array the upper and lower estimates
give log price $CV(\ell/H+D^{-4})$. Local moments
§§2,4 give (1) after the power $D^4/V$, Hölder over
the bounded splitting of the list, and the separate
large-energy moment there. The subsequent exceptional
estimate uses only
$\beta u^2\min(s^4,H)/\ell\to\infty$ exactly as there.

For the reflected cell test keep its internal $s$
the largest power of two at most $\beta^{1/32}$,
so $s^4\ge H$ eventually. Its deterministic form
uses the small rectangles of size $s$, for which
$32s\le\beta^{1/12}/2$ eventually. Thus its (3)
continues to apply. The only changed inequalities
in its §§3–5 are

$$
    r=\lceil u^{-1/2}\rceil,\qquad
    r^4=o(\beta H/\ell),\quad r^3=o(\beta),\quad
    s^4/\beta=o(u),\quad s/r\to0 .
$$

Indeed $u^{-1}=o(\beta^{5/9}/\sqrt\ell)$ and
$u\le C_*^{1/2}/\sqrt\beta$. The log cost of a
list of $i$ witnesses is still at most
$-c\delta\beta i+C i r^4(s^{-4}+\ell/H)$ for the
rectangle sums and $-c\delta\beta i+C i(1+r^3)$
for the other witnesses, with the same fixed
threshold $\delta$. These estimates, (3) of that
test and its unchanged allocation prove the
second claim in §1. The sign uses the same pinned
untwisted index input. The tree manipulation is
entirely within the pure comparison. It does not
modify the Wilson matrix or the Pfaffian.

[Exact diagnostics](check_wilson_tree_roots_dec16.py)
test the actual swaps, integer basis changes and
both chart budgets.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
