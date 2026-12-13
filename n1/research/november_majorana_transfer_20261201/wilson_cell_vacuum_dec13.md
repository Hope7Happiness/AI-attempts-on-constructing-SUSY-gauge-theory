# Vacuum comparison with a separate bound on the energy of each small cell

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

## 1. Two complementary estimates

Use [box sign (1)–(4)](wilson_box_sign_dec13.md)
**2a9039c1a74803ad85dbca484d41594b2b2089b9**,
[repeated faces (3)–(5)](wilson_repeated_faces_dec13.md)
**cd42c1b8a64fbb5b720804e92a60cff7562f4f13**
and [unequal slabs (3)](wilson_unequal_slabs_dec13.md)
**bd79176535aa56c7b89941b46c721e318c590a28**.
Use the original four-antiperiodic Wilson–Majorana law with
negative exponent and division by $\operatorname{Pf}(C)$
on periodic $SU(2)$ links. Write $P_m^{(4)}$ for its
fixed-field oriented vacuum, $d\mu_\beta$ for the original
pure Wilson weight against product Haar, and $Z_4$ for
their full integral. Write $C_m^{(4)}(\beta^{-1})$ for the
full product of singular values once per skew pair floored
at $\beta^{-1}$. Put $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval. Take

$$
 \begin{aligned}
   d&=\lfloor c_0\beta^{1/4}\rfloor,\qquad
   L=d\lfloor\beta^{1/2+1/1760}/d\rfloor,\qquad
   N=nL,\quad 8\mid n,\quad V=N^4,\\
   d^{-2}&\le u=|m|\le1/2592 .
 \end{aligned}
$$

Here $c_0>0$ is a sufficiently small fixed constant and
$N$ is sufficiently large. This side condition will be
used only on a torus produced by the regular slabs.

Use a periodic grid of closed cells of side $L$ steps,
with shared boundary slices. Partition each into closed
cells of side $d$ steps. Write $E_f=|1-U_f|^2/2$ for
the fundamental deficit. A large cell is bad when at
least one of its small cells $B$ satisfies

$$
                  \sum_{f\ {\rm faces\ in}\ B}2E_f>\delta^2,
                 \qquad \delta=10^{-6}.                             \tag{1}
$$

Here all vertices of the face must lie in the closed cell.
Write $\chi$ for the indicator that **none** of the large
cells is bad, and $\psi$ for the indicator that **all**
are bad. For a set $A$ of distinct faces put
$H_A=\exp[(\beta/16)\sum_{f\in A\ {\rm faces}}E_f]$.
Uniformly in every such set,

$$
 \boxed{\begin{aligned}
   0\le \frac{\int\chi\,P_m^{(4)}H_A\,d\mu_\beta}{Z_4}
       &\le \exp(C|A|+n^4 e^{-c\beta}),\\
   \frac{\int \psi\, C_m^{(4)}(\beta^{-1})H_A\,d\mu_\beta}{Z_4}
       &\le \exp(C|A|-c\beta n^4).
 \end{aligned}}                                                       \tag{2}
$$

The signed denominator keeps the entire gauge domain.
The first numerator is positive on its support and its
rows can be bounded there with gap at least $u/2$.
Indeed every face based in a half-open $d$-box is a
face of the closed cell. Use box sign with all faces in
the sum (1) there and no ordinary faces. In particular
the hypothesis uses the combined squared chords. A
single chord need not be smaller than the mass.

## 2. Unrestricted exponential insertions

For a set $F$ of distinct faces and any subset of exponents
$0\le t_f\le1/2$ on it, write
$H=\exp[\beta\sum_{f\in F\ {\rm faces}}t_f E_f]$.
Let $\mathbb P_{\rm g}$ be the original pure probability.
By the unit-slice calculation in repeated faces §2,

$$
 \left|\int P_m^{(4)}H\,d\mu_\beta\right|/Z_4
                     \le e^{C |F|},\qquad
               \mathbb E_{\rm g} H\le e^{C |F|}.                     \tag{3}
$$

Indeed the individual modified weights are $k^{1-t_f}$
for $k=e^{-\beta E_f}$ on the face. On a cut slice they
split by the pointwise square root. On a transition the
bounded scalar remains in the corresponding kernel.
The empty terminal pattern has the original denominator
in both comparisons. The other patterns cost $e^{CV}$
against that denominator since all weights are bounded
by $k^{1/2}$ and the canonical lower bound and pure ratio
are those used in repeated faces §2. A nonempty terminal
pattern has at least $V/16$ appearances of the marked
faces. Their mean count is $|F|$. This proves (3) including
the signed vacuum, with no positivity inference for that
vacuum at individual fields.

## 3. All cells bad

Choose one witness small cell per large cell. There are
at most $(L/d)^{4n^4}$ choices. For each choice the union
$F$ of its faces satisfies

$$
           |F|\le 6 d^2(d+1)^2 n^4,\qquad
           \sum_{f\in F\ {\rm faces}} E_f
                                      \ge \delta^2 n^4/8 .
$$

The second inequality applies on the witnessed event.
A positive face can lie in two adjoining cells in each
of the two transverse directions only, giving multiplicity
at most four. Bound the indicator by
$\exp[-\beta\delta^2 n^4/128]H_F$.
The [original clipped moment (2)](wilson_many_line_dec12.md)
**0b9c9b70c2525f261b7132c1d999b318567fa96a**
in $Z_4$ units and Cauchy–Schwarz as in repeated faces §3
cost at most

$$
     \exp(C V\beta^{-221/220})
              (\mathbb E_{\rm g}[H_F^2 H_A^2])^{1/2}.
$$

Even on their intersection the face exponent is at most
$1/4$, so (3) bounds the log of the last factor by
$C_1(|A|+24d^4 n^4)$ for an absolute fixed $C_1$,
independent of $c_0$. Take $24 C_1 c_0^4\le\delta^2/512$.
Both $4\log(L/d)$ and $L^4\beta^{-221/220}$ are $o(\beta)$.
After summing over all witnesses this gives the second
line of (2), for example with $c=\delta^2/256$ eventually.
This argument includes fields with exact zero modes.

## 4. No bad cell

Let $B_i$ be the indicator of (1) somewhere in the large
cell $i$. Expand $\chi=\prod_{i\ {\rm cells}}(1-B_i)$
in the first line of (2). For each term with the set
$S$ of marked cells, apply the four slab inequalities
at length $L$ with these exact grid slices. No derivative
of an indicator is used. Each $B_i$ is a bounded function
of its own closed cell and is assigned wholly to that
cell. A boundary link shared with another cell remains
the same integration variable. Split just the spatial
face factors of the action with the inserted weights
$H_A$ into square roots as in §2. Integration of each
slab gives a bounded kernel even with the cell tests.
The cuts are through sites, so a mixed face and its
temporal links always belong to a whole transition.

In a terminal integral either there is no cell indicator,
or every cell has the reflected bad indicator. Reflections
preserve (1) with its closed-cell convention and the
small-cell grid since $d$ divides $L$. In the first case
use (3), in the second use $|P_m^{(4)}|\le
C_m^{(4)}(\beta^{-1})$ and §3. The terminal set of
exponential weights has mean size $|A|$ by the slice
multiplicity calculation, and a marked cell is selected
with probability $|S|/n^4$. Thus the log cost of this term
in $Z_4$ units is at most $C |A|-c\beta |S|$. Summing
the absolute bounds gives

$$
    e^{C |A|}(1+e^{-c\beta})^{n^4}
                       \le \exp(C|A|+n^4 e^{-c\beta}).
$$

This proves (2). A subtraction using the full four-dimensional
absolute Pfaffian instead of (3) on empty patterns would
retain a volume loss. Neither $n^4 e^{-c\beta}$ nor the
absolute vacuum divided by the signed vacuum has been
shown to be bounded on the required family.

[Exact checks](check_wilson_cell_vacuum_dec13.py)
test the closed-cell counts, weights at shared faces,
exponential costs, choices of scale and subset expansion.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
