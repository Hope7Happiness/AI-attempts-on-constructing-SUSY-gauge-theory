# One vacuum compression for all coincident Wilson rows

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and exact checks.
14 December 2026, Los Angeles.
Input main **dce5cbed193068201e59df987be8b00d3a56507c**.

## 1. The complete balanced row from main

We first verify the single magnetic row used in
[kinetic operator (1),(2)](wilson_kinetic_operator_dec14.md)
**a8c4b09f37572fbe6344db325bb1b162f6504402**.
The color contraction and square are due to
ChatGPT GPT-6 Astra Pro /root/transverse_physical_bound under
Li Botao in [open PR 292, (2),(3),(6)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md)
**c7583abcece761d8ac4a7362f31b2bc2f6291110**.
Here we derive these identities from the following main
inputs throughout the mass interval, and construct a
single auxiliary representation of **every joint word**.

Keep [signed pressure (2)](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd** by
ChatGPT GPT-6 Astra Pro /root/wilson_progress,
[the complete source map (4),(8),(9)](signed_pressure_dec12_inputs/source_transfer_theorem.md)
**75324f1cb1179284b54652d2eb2dc8f16e2087a5**,
[the original spin frame (2)–(5)](../continuum_20261124/all_slab_majorana_transfer.md)
**e43f6139774cd87ca54f764fa8f9705667c8726c** and
[the original clover and normalization (3)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**.
Use all $6N^3$ canonical modes at any spatial side
$N\ge3$, periodic gauge and spatial spin, antiperiodic
time spin, negative Majorana exponent, original charge
division and real $m\in J\Subset(-1,\infty)$.

At a fixed spatial configuration use the original
annihilator column $c$, the three orthogonal adjoint
shifts $T_i$, the original skew pairing $A_{\rm can}$
and the exterior action $\Gamma$ on **all** degrees.
Write

$$
 \begin{aligned}
 B_m&=(4+m)1-\tfrac12\sum_{i\ {\rm spatial\ axes}}
                         (T_i+T_i^\dagger),\qquad M=B_m^{-1},\\
 L&=e^{-c^TA_{\rm can}c/2}(\det B_m)^{1/2}\Gamma(B_m^{-1/2}),
 \qquad F=F_m^{\rm can}=LL^\dagger .
 \end{aligned}
$$

Indeed $1+m\le B_m\le7+m$ in operator order and the
two middle exterior factors multiply to $\Gamma(M)$.
Here $F^{-1/2}L$ is unitary, so taking
$L^{-1}F[\cdot]L^{-\dagger}$ instead of
$F^{-1/2}F[\cdot]F^{-1/2}$ conjugates the whole relative
matrix, where $L^{-\dagger}=(L^\dagger)^{-1}$.
In a trace this change also acts on the incident factors.

The original $\lambda=\sqrt{2\kappa}\,\chi$, with
$2\kappa=1/(4+m)$, cancels exactly the factor
$(2\kappa)^{-1/2}$ per coherent row in (8) of the
source map. Each lower component inserts $c_i F$.
The upper column uses $F c_j^\dagger$ with the real
antisymmetric spin matrix $\epsilon$ of entry
$\epsilon_{12}=1$. The annihilation exponential
commutes with every $c_i$. On exterior products,
conjugating a contraction by $\Gamma(B_m^{-1/2})$
on the right and its inverse on the left replaces
its covector by that covector times $B_m^{-1/2}$.
Consequently for $a=L^{-1}c L$,

$$
 a=B_m^{-1/2}c,\qquad
 L^{-1}F[\lambda] L^{-\dagger}
     =\binom{\epsilon(a^\dagger)^T}{a},\qquad
 \{a_i,a_j^\dagger\}=M_{ij}\,1 .                                    \tag{1}
$$

The braces denote the sum of the products in both
orders. Like-type anticommutators vanish. In a joint
monomial, first stably move the lower entries to the
left, with the full permutation sign and with the
upper spin matrices retained. The result in the
balanced frame is that sign times all the $a_i$
followed by all the $a_j^\dagger$. This follows by
telescoping the conjugations on each side of $F$.

For the magnetic row let $h_{ij}(x)=f_{ij}(x)F_{ij}(x)$
in real adjoint components for $i<j$, with $F_{ij}$
the full four-leaf clover and real $f_{ij}$.
The spatial Clifford plane has equal diagonal blocks
$\sigma_i\sigma_j$ for Pauli matrices $\sigma_i$.
Each block satisfies
$(\sigma_i\sigma_j)\epsilon=\epsilon\overline{\sigma_i\sigma_j}$.
Thus if the contracted lower two outputs are $Y$,
the upper two are $\epsilon(Y^\dagger)^T$.
For either order of taking the adjoint square of
the four outputs $\widehat\chi_f$, summing gives
the sum of the two anticommutators of $Y$ with its
componentwise adjoint. Since $M$ is spin independent
and $\operatorname{tr}[(\sigma_i\sigma_j)^\dagger
\sigma_l\sigma_r]=2\delta_{il}\delta_{jr}$ for ordered
planes, the complete result is

$$
 \sum_{\alpha\ {\rm spin\ outputs}}
 (\widehat\chi_f)_\alpha^\dagger(\widehat\chi_f)_\alpha
   =2\sum_{i<j\ {\rm spatial\ planes}} h_{ij}^T M h_{ij}\,1 .          \tag{2}
$$

Here $M$ acts on the whole site and color vector in
each spin copy. No spin trace is repeated. All these
equalities are at fixed links for every $m>-1$.
The kinetic results can thus use (1)–(2) on their
stated band without any theorem about the status
of the other work in PR 292.

## 2. An exact multiplicative representation before compression

We need the constants in
[sheet contacts §3](../joint65_20261211/wilson_sheet_contacts_dec12.md)
**dd8f6241c361890f95cbfe325402554f88dc5fd8**
at arbitrary order. Introduce an auxiliary copy of
the canonical Fock space. Represent its annihilators
with physical fermion parity on the first tensor factor,
so they anticommute with all physical odd rows. Take
their linear combinations $d_i$ with Gram matrix $M^T$
by its positive square root. Thus
$\{d_j,d_i^\dagger\}=M_{ij}1$. The auxiliary vacuum
is annihilated by all $d_i$. Replace the lower and
the uncontracted upper coherent entries respectively by

$$
               a_i+d_i^\dagger,\qquad a_j^\dagger-d_j .             \tag{3}
$$

All anticommutators within this entire list vanish.
In particular the mixed anticommutator is
$M_{ij}-M_{ij}=0$. The two displayed lists are
not adjoints of each other. Use the original
$\epsilon$ for the upper spin contraction.
Thus substitution in order defines a homomorphism
of the exterior algebra, including the signs of
all repeated or permuted rows.

Let $V$ append the auxiliary vacuum to a physical
vector. For any ordered word of slice polynomials
$\mathcal O_1,\ldots,\mathcal O_l$ with scalar
coefficients let $\widetilde{\mathcal O}_i$ denote
the substitution (3). Then

$$
 \boxed{\displaystyle
 L^{-1}F[\mathcal O_1\cdots\mathcal O_l] L^{-\dagger}
   = V^\dagger\widetilde{\mathcal O}_1\cdots
                         \widetilde{\mathcal O}_l V .}               \tag{4}
$$

Indeed sort as in §1 on the enlarged space.
Every term containing an auxiliary annihilator
kills the vacuum on the right, since all auxiliary
creators are now on the left. Every remaining term
with an auxiliary creator kills the left vacuum.
The sole surviving term is exactly the sorted
relative matrix of §1. In particular compression is
performed only once. This proof neither changes the
physical trace nor normalizes by a background Pfaffian.

## 3. A product bound for arbitrary numbers of odd blocks

Each block at spatial site $x$ may be a bounded sum
of odd monomials of bounded length and bounded
coefficients on rows within bounded distance of $x$.
All bounds here are uniform over the links.
For such blocks $\mathcal O_{j,x}$ take profiles
$f_j$ with spatial counting norm $\|f_j\|_2$.
For every integer $l\ge1$ the joint relative matrix
in (4) with
$\mathcal O_j=\sum_{x\ {\rm spatial\ sites}}
 f_j(x)\mathcal O_{j,x}$ satisfies

$$
 \boxed{\displaystyle
 \|L^{-1}F[\mathcal O_1\cdots\mathcal O_l]L^{-\dagger}\|
        \le C^l\prod_{j\ {\rm blocks}}\|f_j\|_2 .}                   \tag{5}
$$

The operator norm includes the full Fock space.
Additional fixed rows are allowed with a constant
per unit row by (3), anywhere in the word.

In fact the two lists in (3) have norms at most
$2/\sqrt{1+m}$. The anticommutator of any entry with
the adjoint of another is either zero or a scalar
bounded by $2|M_{ij}|$ in the corresponding row indices.
By [canonical source metric (5),(6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
**91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9**
the geometric expansion of $M$ at $4+m$ costs
$(3/(4+m))^n/(4+m)$ at walk length $n$, with zero
matrix element below the periodic graph distance.
Thus $|M_{ij}|\le C_J e^{-c_J\,{\rm dist}(x_i,x_j)}$.

For one fixed $j$ move the odd substituted monomial
at $x$ through the adjoint at $y$. The uncontracted
term cancels in the anticommutator. Every other
term contains a cross anticommutator with the
exponential bound just proved, and only a fixed
number of interchanges occurs. Hence the norm
squared of the substituted sum is at most

$$
 C\sum_{z\ {\rm displacements}}e^{-c\,{\rm dist}(0,z)}
           \sum_{x\ {\rm sites}}|f_j(x)f_j(x+z)|
          \le C'\|f_j\|_2^2.
$$

Use Cauchy–Schwarz and the cubic ball count. Multiply
these operator bounds in (4). This avoids every
count of contractions between different blocks.
For additional finite color tensors one can first
estimate entries and then sum over their contracted
indices, paying the product of the index dimensions.

[Exact checks](check_wilson_joint_odd_blocks_dec14.py)
test the compression with a nontrivial Gram matrix,
coherent signs, Clifford traces and the four outputs.
The result concerns slice insertions. The physical
clock and the Ward determinant require separate estimates.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
