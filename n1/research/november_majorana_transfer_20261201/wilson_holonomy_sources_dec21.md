# Time smearing at prescribed Wilson links with every coincident term

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main
**a4065830a63d45ff15c18121d1506483eef66137**.

## 1. Fixed links and the projected reading

Use [reflection (1)](wilson_holonomy_reflection_dec20.md) at
**26ef2d364215a65cc6d75472b714515bb294f336** and
[fixed temporal links (1)–(3)](wilson_twist_sources_dec20.md)
at **f199ee8ebe651a9be7e8d5abaa6370a7b1f2390e**. On $N^4$
keep the original Wilson gauge law, negative Majorana exponent,
charge divisor, periodic spatial spin and antiperiodic time,
$m\in J\Subset(-1,\infty)$ and $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval. Let $Z_1$ be its vacuum and $Z_2$
that with one additional antiperiodic spatial axis. In this note
use the following two choices, with $c>0$ from reflection (1):
$$
 \begin{aligned}
 Z=Z_1&:\quad D=\log(Z_2/Z_1)\le cN/(2\beta),\\
 Z=Z_2&:\quad \text{no additional condition}.
 \end{aligned}                                                       \tag{1}
$$
The first includes the physical range of [terminal forest (1)](wilson_holonomy_forest_dec21.md)
since $c_1\le c/14$ in [paths §2](wilson_holonomy_paths_dec21.md).

Keep the full temporal array $g=(g_t)$ fixed. For the positive
unrestricted transfer $T'=B^{1/2}KB^{1/2}$ and the unitary
site rotations $G(g_t)$ use the two readings
$$
 \begin{aligned}
 I(g)&=Z^{-1}\operatorname{Tr}
    \prod_{t\ {\rm cyclic\ times}} A_t T'G(g_t),\\
 I_0(g)&=Z^{-1}\operatorname{Tr}
    \prod_{t\ {\rm cyclic\ times}} A_t T'P_0,\qquad
               P_0=\int G(u)\,du .
 \end{aligned}                                                       \tag{2}
$$
Here $du$ is spatial site product probability Haar. $I_0$ integrates
the temporal factors while holding the operator coefficients
fixed at their supplied values. It equals the temporal average
of $I$ if those coefficients are independent of the array.
Keep the source permutation sign in both readings. On **every**
slice allow an invariant spatial scalar of norm at most one.
It may depend on the prescribed temporal array, with invariance
in the spatial variables at fixed array.

At the marked slices let $A_t$ also contain the jointly centered
ordered original gluino rows. At other slices it is the scalar
alone. By the fixed-link proof
$$
       \|A_t\|\le a_t=C_J^{p_t}
                         \prod_{i\ {\rm rows\ at}\ t}\|r_i(t)\|_2
$$
for $p_t$ rows of spatial counting norms bounded as displayed,
uniformly at all links. The coefficients may depend on that
slice's spatial links. This uses the entire coincident insertion
and its contractions. All bounds of this section apply also to
general bounded operators of norms $a_t$, invariant on unmarked
slices.

The character expansion of [static color (1)](wilson_twist_charge_dec20.md)
at **53fdebba9f4738e347f6ccc1afb36fca0d40a4ff** gives
$$
 \begin{aligned}
 \operatorname{Tr}P_0 T'^N&=Z_1,\\
 \operatorname{Tr}(1-P_0)T'^N
  &=\sum_{l\ne0\ {\rm lists}}d_l Z_l^{\rm stat}
                  \le Z_2 e^{-cN/\beta}\le Z e^{-cN/(2\beta)} .
 \end{aligned}                                                       \tag{3}
$$
Consequently $|I(g)|\le(Z_1/Z+e^{-cN/(2\beta)})\prod_t a_t$
by Schatten Hölder. If all $A_t$ commute with $P_0$, then
$$
        |I(g)-I_0(g)|\le e^{-cN/(2\beta)}
                              \prod_{t\ {\rm times}}a_t .           \tag{4}
$$
Only the entirely nontrivial part remains, since $P_0$ commutes
with $T'$ and the rotations and $P_0G=P_0$.

More generally take $q\ge1$ distinct marked slices, with cyclic
gaps $d_j\ge1$ from each to the next, including the wrap and
using $N$ for a single slice. For a set $S$ of gaps insert
$1-P_0$ on every transition of those gaps and $P_0$ on every
other transition. This gives a summand $I_S$ with
$$
 I(g)=\sum_{S\ {\rm subsets\ of\ gaps}}I_S,\qquad
 I_\emptyset=I_0(g),\qquad
 |I_S|\le\left(\prod_{t\ {\rm times}}a_t\right)
           \exp\left[-\frac c{2\beta}
                            \sum_{j\in S\ {\rm gaps}}d_j\right].     \tag{5}
$$
Indeed the projection is constant through the unmarked slices.
Charge changes at marked slices are unrestricted. Use Hölder
with exponent $N$ at each projected transfer and (3) on the
two projections. No dimension factor for intermediate lists
remains.

## 2. Time smearing with or without a singlet

For a word of $p$ rows sum each row over its own time, retaining
the original signs and the joint prescription at ties. Assume
for $1\le L\le N$ that the deterministic bounds on row norms
satisfy
$$
        \|r_i(t)\|_2\le R_i(t),\qquad
   \sum_{t\ {\rm times}}R_i(t)\le R_i,\qquad
                \max_t R_i(t)\le R_i/L .                           \tag{6}
$$
Use $I,I_0$ for the time sums as well. The physical factors
$a^{5/2}$ at mesh $a$ with bounded coefficients on a fixed
spacetime box give $R_i(t)\le C_i a$ at at most $C_i/a$
times by counting at most $C_i a^{-3}$ spatial sites. Thus
one can take $L$ of order $1/a$ for fixed positive physical
temporal period.

For general rows and $p\ge1$,
$$
 \boxed{\displaystyle
  \sup_g|I(g)-I_0(g)|
       \le C_J^p\left(e^{-cN/(2\beta)}+\beta/L\right)
                                   \prod_{i\ {\rm rows}}R_i .}      \tag{7}
$$
Indeed for one distinct time use (5). With at least two times
every nonempty choice includes a gap between two distinct rows.
For cyclic distance $\operatorname{dist}$ in steps,
$$
 \sum_{t\ {\rm times}}
     e^{-c\operatorname{dist}(s,t)/(2\beta)}R_i(t)
   \le R_i(1+4\beta/c)/L
$$
by the geometric sum. Bound the sum of the nonempty gap
weights by $2^p$ times the sum of the pair kernels over all
pairs of rows. Sum first in one time of each pair. The number
of pairs is absorbed by increasing $C_J$. Thus (7) compares
the original fixed-array readings even with an invariant
spectator on every spatial slice.

Now suppose every **single** row with its scalar has zero
compression $P_0 A_t P_0$ when alone. This includes any
deterministic site or spatial linear combination of the
original adjoint gluino, also with temporal-array coefficients
held fixed. It includes a row transported along spatial paths to
a common open adjoint index at one slice. In each case averaging
the corresponding spatial site rotation kills the triplet. No
such hypothesis is imposed on the joint coincident insertions.

Let $\mathcal P_p$ denote partitions of the $p$ labelled rows
into pairs and triples. Write $|\pi|$ for the number of blocks.
For even $p\ge2$,
$$
 \boxed{\begin{aligned}
 \sup_g|I(g)|
  &\le C_J^p \left(\prod_{i\ {\rm rows}}R_i\right)
          \sum_{\pi\in\mathcal P_p\ {\rm partitions}}
                          (\beta/L)^{p-|\pi|},\\
 \sup_g|I_0(g)|
  &\le \frac{Z_1}{Z} C_J^p \left(\prod_{i\ {\rm rows}}R_i\right)
          \sum_{\pi\in\mathcal P_p\ {\rm partitions}}
                                  L^{|\pi|-p}.
 \end{aligned}}                                                       \tag{8}
$$
Odd total degree is zero by the original even action and scalar
spectators. The second line in thermal units holds for every
mass here **without** the condition in (1).

To prove the first line at a fixed tuple arrange the rows in
cyclic time order, keeping an arbitrary order within a tie.
Join successive rows at the same time by edges of length zero
within each tied group. Join the last to the first of successive
groups precisely on the gaps in $S$. At one group the wrap has
length $N$. This graph only records the projection constraints,
with no factorization at coincident rows. A group of size one
must meet a selected gap in any surviving term by the compression
hypothesis. Hence every component has at least two vertices.
Each path or cycle of size at least two can be cut into adjacent
pairs and triples by retaining one triple for odd size and
pairing the rest. Parallel edges for two vertices cause no
change. Dropping all unused edges increases the majorant.
The retained factors are bounded by the cyclic distance kernels
on those pairs and on a spanning path in each triple. Sum over
all such partitions and all three choices of middle row in a
triple. This dominates each summand, with at most $2^p$ summands.
Sum in leaf times first with (6) and the geometric bound of
§2. There are $p-|\pi|$ such sums. Each remaining root costs
$R_i$. For the second line all groups must have size at least
two. The same argument uses only equality of times and
$R_i/L$ per leaf. Hölder on $P_0$ supplies $Z_1/Z$ exactly.

## 3. All source degrees

Assign fixed left odd tags of radii $r_i\ge0$ to any finite
family satisfying (6) and the single-row hypothesis. Let
$\mathcal I$ be the polynomial of the readings in (8), in
the original exterior order, and $\mathcal I_\emptyset$ its
scalar. For the sum norm of absolute coefficients with product
radii and supremum in $g$, put $R=\sum_{i\ {\rm tags}}r_i R_i$.
Then
$$
 \boxed{\displaystyle
   \|\mathcal I-\mathcal I_\emptyset\|
       \le\exp\left(C_J\frac\beta L R^2+
                         C_J\frac{\beta^2}{L^2}R^3\right)-1 .}      \tag{9}
$$
Indeed the partition sum over distinct tags with $j$ pairs
and $k$ triples costs at most
$$
 \frac{(C_J R)^{2j+3k}(\beta/L)^{j+2k}}
                   {j!k!\,2^j6^k}
$$
by allowing repeated tags in the expanded power. Sum over
$j+k>0$. The projected polynomial satisfies (9) with
$\beta$ replaced by one and prefactor $Z_1/Z$ outside the
difference of the exponential and one. For general smeared
rows the sum of the errors (7) is at most
$(e^{-cN/(2\beta)}+\beta/L)(e^{C_JR}-1)$ for the positive
degrees.

With unit scalar spectators and $Z=Z_1$, (4) puts the real
scalar in $[1-e^{-cN/(2\beta)},1+e^{-cN/(2\beta)}]$
at every prescribed array. Reality here follows from the
character expansion. Thus (9) divided by $1-e^{-cN/(2\beta)}$
bounds the positive-degree conditional polynomial. The
right side vanishes if $\beta/L\to0$ and $R$ is fixed.
All bounds before division hold also after integration against
any temporal-link test of modulus at most one. The one-row
hypothesis excludes a gluino contracted with a transforming
clover to a singlet. Equation (7) allows that row when (6)
holds, but supplies no physical renormalization of the clover
or estimate of its projected value. Neither (7) nor (9)
settles the spin comparison at the critical mass.

[Exact checks](check_wilson_holonomy_sources_dec21.py) cover
the gap expansion, ties, zero compressions and the all-degree
count.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
