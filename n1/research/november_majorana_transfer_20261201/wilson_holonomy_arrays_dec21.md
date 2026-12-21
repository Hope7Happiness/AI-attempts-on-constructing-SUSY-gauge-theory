# Fixing every temporal link in the complete terminal Wilson density

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main
**a4065830a63d45ff15c18121d1506483eef66137**.

Use [the terminal forest (1)–(4)](wilson_holonomy_forest_dec21.md)
at **c9f43b73b11546e891d957f1c3a731bcd170e004**, with exactly
the divisors and parameter ranges there. Thus on $N=nb$,
$n\ge2$, $b=3^j\ge\beta^4$, the original physical thermal numerator
is divided by $Z=Z_1$ when
$\log(Z_2/Z_1)\le c_1 N/(2\beta)$, or by $Z=Z_2$ unconditionally.
Keep the negative exponent, charge divisor, spin signs, contact
factors and all $12v$ terminal mean coordinates with $v=n^4$.

## 1. Two different observations

Let $g$ denote all $N^4$ temporal links, $W_0(g)$ their $v$
terminal temporal products, and $W_s$ the $3v$ terminal spatial
products. Take $P=H$ or $U$ in terminal forest (2) with its
explicit Gaussian removed. Write $P(g,W_s)$ for the corresponding
density retaining **all** temporal links, and $P(W_0,W_s)$ for
the old density, relative in each case to product probability
Haar. In the following difference evaluate $W_0$ at $W_0(g)$.
Use the same sum of coefficient sup norms at fixed radius $r>0$,
taking the supremum over $g,W_s$.

For some $c,C_r>0$ independent of the grid and all sufficiently
large $N$,
$$
 \boxed{\begin{aligned}
 \|P(g,W_s)-P(W_0(g),W_s)\|_r
 &\le C_r\left[
   N^3e^{-cN/\beta}
   +n^3\left(C_r e^{-cb/\beta}
                  +C_r\frac{\beta^{24}}{b^{15}}\right)^n
                   \right] e^{C_r v\beta^4/b}.
 \end{aligned}}                                                      \tag{1}
$$
For the part with fewer than $6n$ mean insertions the second
term in square brackets can be replaced by $C_r v e^{-cb/\beta}$.
For $U$, the count is taken **before** forming the contractions
into its scalar. The result concerns the actual divided signed
density, without normalizing at the prescribed array.

## 2. Which extra Fourier variables occur

Let the spatial origin of the terminal grid be zero in the lift.
Call the spatial sites $bX$ with three coarse spatial coordinates
root columns. At each fine vertex except the terminal roots make
an independent gauge rotation. Its Jacobian on the original
Majorana variables is one. The mean transport cancels the
rotation of the field at its end, and every $W_s$ is unchanged.
Spin signs commute with the rotation. Thus on a root column
only the $n$ products between successive roots matter. At any
other spatial site $x$ only the conjugacy class of the full
temporal holonomy matters. In fact successively setting each
link but the last of an interval to identity proves the first
assertion. On a circle the remaining rotation conjugates the
last link, proving the second.

These products on disjoint intervals and circles are independent
Haar under the **reference** measure. The densities are continuous
by solving a last spatial link per prescribed spatial edge and
integrating the remaining compact variables. Expand in terminal
edge matrix entries as in terminal forest §2 and in characters on
the extra circles. By character orthogonality each extra coefficient
inserts the character in doubled spin $k_x$ on that circle, at
inversion cost at most $1+k_x$. The part with all $k_x=0$ is
exactly $P(W_0(g),W_s)$ by Haar disintegration. We estimate the
rest before summing any mean subsets or terminal labels.

## 3. The cuts of an additional circle

In local spatial coordinates $x\in\{0,\ldots,b-1\}^3$ of a
nonroot column let $d$ be the largest power of three dividing all
its coordinates. Thus $1\le d\le b/3$. A mean path visiting
this column in one cell uses only time bonds within **one** of
the sets
$$
        \{a d,\ldots,(a+1)d-1\},
                   \qquad 0\le a<b/d.                              \tag{2}
$$
Indeed at the place $d$ some spatial digit of $x$ is nonzero.
The time move at this place precedes it. For any time $t$ in
(2), the original path to $(t,x)$ passes through $(ad,x)$ and
then travels straight in time. This follows from the prefix rule
of [forest graph §2](wilson_forest_graph_dec19.md). A path cannot
leave a spatial column and return. No temporal bond across a
boundary of (2) is used there. The tree path between vertices of
this column in two different sets (2) has length at least $2d$.
Their time digits differ at or above place $d$, so each branch
after the common prefix contains at least the nonzero spatial
move of length at least $d$ at that place. Within one set the
tree path between such vertices is straight in time.

Resolve the original forest into arms **first**, retaining its
intertwiners and their internal selection rule even when extra
circles are present. The decomposition is an identity of the
original matrix product. For $k_x>0$ split at the ends of every
common stretch of the circle with an active arm. Decompose the
two representations on each stretch once. If the original
label is $l'$ then the new label is between $|k_x-l'|$ and
$k_x+l'$. Keep the index sums at the split points. A whole
winding can also be split into two arcs, so each open path
advances by less than a period. Each new part of an arm is
again a subpath between two points of the ternary path and has
a straight piece of at least a fourteenth of its length by
forest graph (3). Apply [paths (5) or (6)](wilson_holonomy_paths_dec21.md)
at **92279d9f356b0f74e4c3d5662d16669b942cae02** once on the
resulting disjoint paths. Keep the original rows at unit norm.
Use no absolute value inside the signed gauge integration.

Only the $p\le12$ mean occurrences of a cell can use time bonds
of a nonroot column there. Its terminal edges share no such bond.
There are at most $2(p+4)$ original arms and each meets a given
column in at most one time stretch. The original label on an
overlap is at most $2p\le24$, even on a path with an arbitrarily
large terminal Fourier label elsewhere. An arm carrying a terminal
factor runs along that terminal edge. Thus splitting costs at most
$(1+k_x)^{C n}$ per nonzero circle, including the changes of
basis, endpoint sums, the factors from paths (5), closure and
inversion. Indeed each added endpoint costs a fixed power of
$25(1+k_x)$ and there are at most $C n$ endpoints. The costs
of original arms and of terminal Fourier inversion are as in
terminal forest §2.

For $d\le b/27$, at most $12d\le4b/9$ bonds of this column in
a cell belong to means. The other bonds retain $k_x$ in full.
For $k_x>48$ every bond retains at least $k_x/2$ irrespective
of $d$. In both cases the sum of resulting label times length
in the column is at least $Nk_x/2$. It also controls up to a
fixed factor the original **unweighted** active length there,
which is at most $N$. Consequently, after reserving damping for
that original length, the price per such circle summed over its
allowed positive labels is at most
$$
       \sum_{k\ge1\ {\rm doubled\ spins}}
             (1+k)^{Cn}e^{-cNk/\beta}\le C'e^{-c'N/\beta}.          \tag{3}
$$
This uses $b/\beta\to\infty$ and $\log(1+k)\le k$. One may sum
these options freely over all nonroot sites, even overcounting
choices excluded by a different label there.

## 4. Six forced occurrences on the remaining columns

It remains to handle columns with $k_x\in\{1,\ldots,48\}$ and
$d=b/3$ or $b/9$. Call just these selected columns marked. In
each coarse spatial cell there are at most $9^3-1$ candidates,
independent of $b$. Their spatial positions differ by at least
$b/9$ from each other and from every terminal spatial vertex.

Fix a nonempty choice in one coarse spatial cell. In each of
its $n$ spacetime cells let $T$ count the following lengths:
the original active bonds **off** the marked temporal lines,
and the bonds **on** them with nontrivial resulting label after
fusion. The cost after (3) includes $e^{-cT/\beta}$ in each
cell. The terminal labels greater than $4p$ still give the
additional summable factor $e^{-c b l_e/\beta}$ since none of
their edges meets a marked line in bonds. All bounded terminal
labels, the bounded extra choices and their splitting costs
can be paid by $C^n$ per such coarse spatial cell. This includes
empty spacetime cells.

Suppose $T<b/40$. For each marked $x$ and each of its $b/d$
sets (2) the first and last **original active** time bonds
there exist. Indeed every bond not originally active has
resulting label $k_x>0$, so at most $T$ such bonds occur.
The tail of the first and head of the last are within time
distance $T$ of the first and last vertices in (2), respectively.
They are distinct for large $b$.

Delete the original active time bonds of all marked columns from
the original active forest, including isolated vertices in the
remaining graph. Each of those two endpoints was incident to
exactly one deleted active bond. Its remaining component contains
no other vertex on a marked column. For the same column and set
(2) the unique path would use deleted or originally inactive
time bonds. In another set it would have length at least $2d$.
A different marked column or a terminal vertex would require
at least $b/9$ spatial steps. All these alternatives are
impossible since the remaining length is at most $T$.

Each endpoint component therefore contains an occurrence.
For an isolated endpoint this is the internal intertwiner
rule with its one deleted active bond restored. Otherwise
another leaf of that component has just one active incident
bond in the original graph and must carry a site. It follows
that the $2b/d$ endpoint components are distinct and each
has a site within distance $2T$ of a specified endpoint of
(2). In particular $d=b/9$ is impossible since $18>12$.
Already one marked column forces **six distinct components**
with specified sites in this sense. This conclusion allows
the original active intervals to be almost entirely canceled
by the inserted character.

## 5. Counting after the deletions

For $T\le t<b/40$ choose six such components and one site in
each. Every site in each of these six components is within
$2t$ of the designated grid endpoint. There are boundedly many
ways of assigning the ordered occurrences to components.
For the other components with sites use the following counts.

* A component at a fixed terminal vertex costs at most
  $C(1+t)^4$ per occurrence.
* At a marked line the first position costs at most
  $Cb(1+t)^3$, using its free time and the three spatial
  coordinates. Every further position costs at most $C(1+t)^4$.
* A component with neither type of vertex has at least two
  occurrences by the original selection rule. The first has at
  most $b^4$ choices and the rest at most $C(1+t)^4$ each.

With $u$ components of the last kind and $a$ further ones on
lines, this gives
$$
 C b^{4u+a}(1+t)^{4p-4u-a},\qquad
       2u+a\le p-6,\qquad 4u+a\le2(p-6).                           \tag{4}
$$
The bound also holds for sublevel counts truncated at the
strict $b/40$ threshold by taking the smaller radius. Summing
in intervals of width $\beta$ as in terminal forest §3 and
including the factor $b^{-5p/2}$ gives
$$
 C b^{-5p/2}\beta^{4p}(b/\beta)^{2(p-6)}
     = C\beta^{2p+12}b^{-p/2-12}
     \le C\beta^{24}b^{-15},\qquad p\ge6 .                          \tag{5}
$$
For $T\ge b/40$ simply bound the number of tuples by $b^{4p}$
and absorb $b^{3p/2}$ into half the exponential, since
$b\ge\beta^4$. Summing the twelve degrees with their fixed radii
and the exact coefficients of (2) of terminal forest now costs
at most
$$
           C_r(e^{-c b/\beta}+\beta^{24}/b^{15})
$$
per spacetime cell of a marked spatial block. The same bound
holds for the sum of actual absolute Fourier entries with
inversion factors, by using the counts before summing the
representation choices. All estimates are products of
majorants after the one common path inequality.

For an unmarked spatial block retain the original length in
each cell, including on circles paid by (3). Thus terminal
forest (4) gives at most $(1+C_r\beta^4/b)^n$ for that block.
There are $n^3$ spatial blocks. Sum (3) freely and the two
block choices by the binomial theorem. The sum of the terms
with a circle from (3) costs an extra $C N^3 e^{-c N/\beta}$,
and choosing at least one marked block costs an extra
$n^3[C_r(e^{-cb/\beta}+\beta^{24}/b^{15})]^n$, both times at
most $e^{C_r v\beta^4/b}$ after increasing $C_r$.
For fewer than $6n$ mean insertions a marked block must have
at least one cell with $T\ge b/40$. Choose that cell in at most
$v$ ways, bounding the other cells by the preceding unrestricted
bounds. This proves both assertions of (1). Absolute summability
proves pointwise inversion by uniqueness on the finite product
of groups, using central functions on the additional circles.

Consequently the terminal forest conclusion for $P-Z_1/Z$
holds with the additional error (1) at every prescribed temporal
array. When $Z=Z_1$ and $v\beta^4/b\to0$ both errors vanish,
so the scalar bodies are uniformly positive eventually and the
same logarithm and conditional bounds follow with the sum of
errors. Multiplying by any Borel test of the temporal array of
modulus at most one and integrating costs no more than (1).
No gap in the fine fermion spectrum, sign of an individual
Pfaffian, or physical comparison in the remaining critical
window is inferred.

[Exact checks](check_wilson_holonomy_arrays_dec21.py) cover the
time sets, separation, simultaneous cuts, nearly canceled lines,
character insertion and powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
