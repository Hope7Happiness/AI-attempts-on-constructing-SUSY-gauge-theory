# One gluino bilinear at the cutoff beside the measured gluino rows

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Task
overlap-adjoint-20261205. Adjoint overlap E10.2, with E07.2, E12.2 and D06.2. Li Botao, operator. Claude Opus 5.6
(Anthropic), 27 December 2026 UTC. Input main **6de947949c5d315ea0881985a37ab59bda31f45f**, Map 1.31.

**What is shown.** The joint functional installs a polynomial field beside a measured row at the retained level
$t(N)$. [Block](overlap_microscopic_marks_block_dec26.md) and [Joint](overlap_coincident_marks_joint_dec26.md) allow
the birth at the cutoff level $N$ itself for the clover currents. The six gluino bilinears were open. Here one
bilinear is born at $N$, beside all gluino coordinates at finitely many fixed widths, all measured links and all
auxiliary fields. The result has one new term. It is the contact of the bilinear with **two equation rows**. It is an
explicit covariant function of the measured links. The other contacts vanish in the limit. On large selected periods,
and after one more selection of cutoffs, the constant in the contact of an axial field has a finite limit that is not
zero. For the mass operators it goes to zero like $1/\log\frac1a$. For two or three bilinears with disjoint supports
the same is shown beside equation rows alone.

So the two births give different limits in general, and the difference is known. The results are conditional on the
packets below and on their November inputs, for the family of trajectories used there. Spin is antiperiodic on all
four axes. No grade is changed here.

The following packets are used.

* [Joint](overlap_coincident_marks_joint_dec26.md) (1)–(8) **a3348140cdf037f67baf19cd973978ded77665be**.
* [Source](overlap_coincident_marks_source_dec26.md) §§2–4 **4a7b02bd999b354ad9bae84ba4b2abece8858b4b**.
* [Variation](overlap_coincident_marks_variation_dec26.md) §§1, 2 **160edd862a88a456cf51389ea0c8aa5386b84e91**.
* [Amplitudes](overlap_coincident_marks_amplitudes_dec26.md) (2), (3), (10)
  **b5259b2528e7d2dc58d7c881d8e7f6a835636a36**.
* [Probes](overlap_coincident_marks_probes_dec26.md) (2), (3), §6 **2d4b951246160c7775e13452f5ff34a7405d85ea**.
* [Short](overlap_coincident_marks_short_dec26.md) (1) **0b96b8700d3fddc70fd4a95ace221cf8b8d4e113**.
* [Cover](overlap_coincident_marks_cover_dec26.md) (1) **87856cdc0193ef70861945142f15425da0555f2b**.
* [Passage](overlap_coincident_marks_passage_dec26.md) (1), (2) **07ba6c3577f121e5e19d18a2696a878d1976f1ef**.
* [Paired](overlap_microscopic_marks_paired_dec26.md) (1) **ab01574607e252b655977924dda45d43c00c6ace**.
* [Paths](overlap_microscopic_marks_paths_dec26.md) §§1–3 **81a2c532adc7f1fc7f9876c390b4c3911c732cd9**.
* [Graph](overlap_microscopic_marks_graph_dec26.md) (1)–(4) **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Block](overlap_microscopic_marks_block_dec26.md) (1)–(3) **c59bd402aae03b0d063e9504350be1bb5e587fdd**.
* [Auxiliary](overlap_microscopic_marks_auxiliary_dec26.md) (1) **b2eb6e8d4745de6cc28f2c7686f3659e166df2ad**.
* [Retained](overlap_joint_schedule_variation_dec26.md) (7), (8) **12bdbf486f0432f8c14c37b4f4e2107536bf0b27**.
* [Contacts](overlap_joint_schedule_contacts_dec26.md) (1) **24bc7c181e95df09246f538a18e4f703027665f6**.
* [Fixed limit](overlap_joint_schedule_limits_dec26.md) §§1–3 **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Volume](overlap_joint_schedule_volume_dec26.md) §§1–3 **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Matching](overlap_current_comparison_matching_dec26.md) (1), (2), (6), (7)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Running](overlap_running_witness_dec25.md) Lemma 1, Theorem 1, (1)–(3), (15), (17)
  **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.
* [Family](overlap_mixed_family_dec25.md) (1), item 3 **5f0685ba0bccbb970885783c60819db6a08d3579**.
* [Words](overlap_occupied_words_dec24.md) (1)–(5) **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Blocking](uv20_exact_blocking.md) §3 **f1c9be16f985bef85869c7c86f04981537aa3ca4**.

## 1. Statement

**The setting** is that of Joint §1: the fitted massless $SU(2)$ adjoint Majorana overlap with periodic links and
trivial center background, a fixed period $d$, a fixed observing level $s$, $a=a_N$, $M=a_0/a$ and
$y=x_N=x+\frac{11}{3\pi^2}\log M$. $W$ are the measured links of Graph, $A$ is the auxiliary history from $s$ to zero
with all its output slots, raw or centered. The elementary rows are all coordinates of Family (1) at finitely many
widths $u=3^j/32\le d/32$, on nested ternary cells: the equation rows with sources $\xi$ and the combined subtraction
of Contacts (1), and the ordinary rows with sources $\eta$, with or without noise. $H$ is product Haar measure on the
fine links, and $\widehat Z(W;\xi,\eta)$ is the elementary polynomial of Joint §1. All measures are divided by the
vacuum $\mathcal Z$.

**The bilinear.** Let $B_\alpha$ be the six matrices $CP_\pm$, $C\gamma_\mu\gamma_5$ of Running (1). Let
$\psi=\lambda+\chi$ be the centered gluino of Words, as a Grassmann variable. By Matching (1) the normalized field
with the reference vector $v\in\mathbb C^6$ is
$$
   \mathsf O_N(v;f)=a\sum_xf(ax)\,\tfrac12\psi_x^TB_N(v)\psi_x,\qquad B_N(v)=\sum_\alpha(\mathsf Z_Nv)_\alpha B_\alpha.       \tag{1}
$$
It is used in **field order**, in $\nu$ and in all marginals. By Words (3) two letters $\psi$ are minus the word of
the two operators $X$ there. The sources $\xi,\eta$ and those of the auxiliary slots stay in source order, to the
right of the field. The sign matters, since (2) below is compared with the field itself.

$\mathsf Z_N=\mathsf Z_{d,N}$ is a matrix of size six. By Amplitudes (10) it is at most
$C_\delta\exp(C_\delta y^\delta)$ for every $\delta>0$. By Matching §1 the vacuum reading of (1) is zero at each site,
so no number is subtracted. Let $\nu^v_{s,N}$ and $\nu_{s,N}$ be the measures on $A$ with and without the field (1),
and with no elementary row. As in Joint §1 all auxiliary slots in these two marginals are centered, with the sum of
the two species as source.

**The contact.** For two cells $Q,Q'$ in the list, one contains the other or they are disjoint, up to faces. In the
first case let $W_{QQ'}$ be the product of links from the corner of $Q$ to that of $Q'$ along the tree of the larger
cell. It is a function of $W$. Put
$$
 \mathsf R_N(v,f)=\frac12\sum_{Q,Q'}\Big(a^4\sum_{x\in Q\cap Q'}f(ax)\Big)\,
        \xi_Q^T\big[\Gamma_N(v)\otimes\operatorname{Ad}(W_{QQ'})\big]\xi_{Q'},\qquad
        \Gamma_N(v)=(C^{-1})^TB_N(v)C^{-1},                                                                  \tag{2}
$$
with the spin sign of the two lifts. The spin matrix is linear in
$$
    \Gamma(C\gamma_\mu\gamma_5)=-\gamma_\mu\gamma_5C^{-1},\qquad \Gamma(CP_\pm)=-P_\pm C^{-1}.                     \tag{3}
$$

**Theorem 1.** *Let $\nu$ be the joint measure on $(W,A)$ with one field (1) born at $N$. In each coefficient of the
sources*
$$
 \boxed{\displaystyle
  \Big\|\nu-\widehat Z(W;\xi,\eta)\Big[(W_*H)\otimes\nu^v_{s,N}+\mathsf R_N(v,f)\,(W_*H)\otimes\nu_{s,N}\Big]\Big\|_{\rm TV}
        \le C\exp(-c\,y^{1/5}\log y).}                                                                       \tag{4}
$$
*If $B_N(v)$ is a combination of $CP_\pm$, the error is at most $Ca^{1/5}$.*

**Theorem 2.** *Take $k=2$ or $3$ fields (1) with vectors $v_i$ and profiles $f_i$ with disjoint supports, all born at
$N$, beside equation rows only. Keep $W$ and the gauge history in $A$, and no auxiliary gluino. Put
$\mathsf R_i=\mathsf R_N(v_i,f_i)$, and let $\nu^J_N$ be the measure on the gauge history with the fields of the set
$J$. Then the joint measure is*
$$
   (W_*H)\otimes\nu^{\{1,\dots,k\}}_N+\sum_{\varnothing\ne J\subset\{1,\dots,k\}}\ \prod_{i\in J}\mathsf R_i\
           (W_*H)\otimes\nu^{J^c}_N\ +\ O(a).                                                           \tag{5}
$$

The norms are those of Joint: total variation with the Hilbert norm on the auxiliary output. The constants depend on
$d$, $s$, the list and the profile norms.

## 2. The exact shift

Fix the links. Let $F$ be the matrix of the equation rows before $D$, $r=\sqrt a\,V^T\eta$ the stacked ordinary rows,
and $z=z_{\rm r}+z_{\rm c}$ the raw and centered auxiliary slots. Let $\Phi(\theta)$ be the source polynomial of the
centered letters, in source order, so
$\Phi(\theta)=e^{-\theta^TC^{-1}\theta/2}\int d\lambda\,e^{\lambda^TCD\lambda/2+\theta^T\lambda}$. By (3) of Joint the
word is obtained from
$$
    \widehat Z\ \exp\{\theta^T\kappa+\mathcal E\}\ \Phi(\theta+r+z),\qquad
    \kappa=C^{-1}(F^T\xi+r+z_{\rm r}),                                                                      \tag{6}
$$
where $\mathcal E$ is the exponent there without its first term. The field is $\frac12\psi^Tw\psi$ with the matrix $w$
of (1). In field order it is $\frac12\partial^Tw\,\partial$ with left derivatives by $\theta$. So at $\theta=0$ two
left derivatives at $\theta=0$ give
$$
 \boxed{\displaystyle
   \widehat Z\,e^{\mathcal E}\Big[\tfrac12\kappa^Tw\kappa\ \Phi+\kappa^Tw\,\partial\Phi+\tfrac12\partial^Tw\,\partial\Phi\Big]_{\theta=r+z}.}
                                                                                                            \tag{7}
$$
This is an identity of polynomials for each matrix $D$, also if $D$ is singular. The vector $\kappa$ is odd and does
not contain the letters.

**The term with two equations.** Put $e=C^{-1}F^T\xi$. By Joint §3 the entry of an equation row on a cell $Q$ at the
site $x\in Q$ is $a^{3/2}$ times the transport along the tree from the corner of $Q$ to $x$. So
$$
    \tfrac12e^Twe=\tfrac12\sum_xa\,f(ax)\,a^3\sum_{Q,Q'\ni x}
        \xi_Q^T\big[\Gamma_N(v)\otimes\operatorname{Ad}(W_{Q,x})\operatorname{Ad}(W_{Q',x})^T\big]\xi_{Q'} .
$$
On nested cells the path from the corner of the larger cell to $x$ is the path to the corner of the smaller cell,
followed by the path of the smaller cell (Blocking §3). The last part cancels at **every** site, and
$\operatorname{Ad}(W_{Q,x})\operatorname{Ad}(W_{Q',x})^T=\operatorname{Ad}(W_{QQ'})$. This proves
$$
                     \tfrac12e^Twe=\mathsf R_N(v,f).                                                        \tag{8}
$$
It is a function of $W$ and not only a limit. No path is averaged in it.

## 3. Powers of the spacing

Take out $\widehat Z$ and $\exp(\frac12r^TC^{-1}r)$ as in Joint §3. The second is $1+O(a)$ and depends on $W$. Expand
the rest. Each remaining elementary row is a path with its end at a letter. Let $m$ be their number. Losses
$a^{-\varepsilon}$ with arbitrarily small $\varepsilon$ are allowed in all lines. By (4) and (5) of Joint:

* if each path has the weight $a^{5/2}$, their sum over sites has the power $\frac m2+\mathbf 1_{m\ \rm odd}$, or any
  power if a path is available for the Haar average;
* an equation in $\kappa$ has the weight $a^{3/2}$, so it loses one power. An ordinary row in $\kappa$ or $\Phi$ loses
  nothing. A path that ends at an auxiliary letter gains at least $\frac32$. Each further auxiliary contact gains one
  power.

Let $p,o,q$ be the numbers of equations, ordinary rows and raw auxiliary slots that fill the slots $\kappa$ in a term
of (7). There remain $2-p-o-q$ letters of the bilinear in $\Phi$.

| Case | Power without the paths | Reason |
|---|---|---|
| $p+o\ge1$ | $1-p$ | The site is the end of a path. The weight of the bilinear there is $a$. A letter that remains is a fixed coordinate and costs nothing, by Paired (1). |
| $p=o=0$, $q\ge1$ | $1+\frac52q-4$ | One sum over sites, and Retained (7) for the slots |
| $p=o=q=0$, combination of $CP_\pm$ | $0$ | Variation (1) for equal chirality, with mean zero |
| $p=o=q=0$, axial | $-1$ | Variation (1), with mean zero |

Imposing equal ends of two paths does not lower the power of the paths. Now add $\frac m2+\mathbf 1_{m\ \rm odd}$,
with $m\ge\max(1,p+o)$.

* For $p=2$ and $m=2$ the sum is $0$. This is (8).
* For the axial fields it is $0$ also for $p=o=q=0$, $m=2$, with both rows ordinary and in $\Phi$.
* In all other cases it is at least $\frac12$. The value $\frac12$ occurs for one path and an untouched axial field,
  and for $q=1$, $m=2$.

**Terms with $p=2$.** By (7) and (8) they are together exactly $\mathsf R_N(v,f)$ times the polynomial of the same
rows without the bilinear. By Block (1) with no current, its measure is
$\widehat Z\,(W_*H)\otimes\nu_{s,N}+O(a^{1/4})$ in total variation. The bound of $\mathsf Z_N$ gives
$|\mathsf R_N|\le C_\delta\exp(C_\delta y^\delta)$, so the error stays below $Ca^{1/5}$.

**Terms with $p\le1$, $m=0$.** Here only the bilinear and the auxiliary slots are left. Auxiliary (1) replaces the raw
slots by centered ones, with error $Ca^{1/3}$, and Graph (1) separates $W$, with an arbitrary power. This gives
$(W_*H)\otimes\nu^v_{s,N}$. Multiplication by $\widehat Z$ and by $1+O(a)$ is harmless.

**Terms with $p\le1$, $m\ge1$.** They are at most $C_\varepsilon a^{1/2-\varepsilon}$, except the second item of the
list. This proves Theorem 1 for combinations of $CP_\pm$. For the axial fields one term is left. It is treated next.

## 4. Two ordinary rows and an untouched axial field

This is the first case of Joint §5, with the axial field in the place of the pair of two currents. The proof there is
a reduction to the matrix $D_{\alpha\beta}$ of Source (4) and the bound of that matrix in Short, Cover and Passage. I
go through the places where these notes use the physical insertion $U$.

| Place | What is used of the pair | For the field (1) |
|---|---|---|
| Source §§2–4, Joint §5 | The norm $M^{1+\varepsilon}$ after subtraction of the mean. A stencil with numerical weights for the averages. A color singlet. | Variation (1), second input, with mean zero. Graph §2 for any word of polynomial fields. The sum over colors at one site. |
| Short §§2, 3 | Bounds per root of the marked arrays, in the units of a pair. At most two forcings with the extra variable. The scalar of the pair is kept outside. | Variation (3) at $q=2$. There is one physical label, so at most one forcing. The scalar down to $s$ is a number. By Variation §2 it differs from the vacuum reading, which is zero, by at most $C_\delta M^\delta$. So its restoration costs no power. |
| Cover §2 | The hits of the physical inputs, at most $CM^{-1+1/10}$ for the pair, are below each power of $y^{-1}$. | The same bound at $q=2$, and the scalar as for Short |
| Passage §2, item 3 | The derivative by a link hits a clover of the pair or not at all | No clover. The weights in (1) do not depend on the links. This case is empty. |
| Passage §2, contacts | A contact or an equation at a letter of the bilinear fixes the site of both letters, with weight $M^{-1}\exp(C_\delta y^\delta)$ | The bound of $\mathsf Z_N$ in §1. The other letter is a coordinate. |
| Passage §2, estimates | Probes (2) and (3) with $j_U=2$ for the undivided insertion | Probes §6 proves them for a centered bilinear with weights of this size. The mean is zero. |
| Passage §2, signs | Each part of the insertion is even | It is even |

Everything else in these proofs concerns the two extra letters, their paths, the gauge law and the output. So the
matrix $D_{\alpha\beta}$ with the axial field satisfies Passage (1), and the term left in §3 is at most
$$
        C\exp(-c\,y^{1/5}\log y)+C_\varepsilon a^{1-\varepsilon}.
$$
This proves Theorem 1. $\square$

For the mass operators the power $a^{1/5}$ needs none of these three notes.

## 5. Several bilinears beside equations

Now there is no ordinary row, so $\widehat Z=1$, and $r=z=0$. On disjoint supports the product at $N$ has no term of
its own (Block §1), and (7) holds for each factor. Let $p_i\in\{0,1,2\}$ be the number of equations at the field $i$.
A field with $p_i=2$ is replaced by $\mathsf R_i$, exactly. If no $p_i$ is one, this gives the terms of (5), by Graph
(1) for the remaining fields.

Let $j$ be the number of fields with $p_i=1$. Each leaves one letter. The number of letters in $\Phi$ has to be even,
so $j$ is even. Let $j=2$. The two equations are two paths. Their ends are in two disjoint supports, so their distance
is bounded below in physical units. If one path is available, the term is smaller than each power of $a$. If not, the
count of Paths §2 has no cycle here, because a cycle needs ends within $20D_*$, with $D_*=\lceil y^6\rceil$ of Source
§2. So both are deletions, each with the power $\frac32$ for a weight $a^{5/2}$. The weight here is $a^{3/2}$ for the
equation and $a$ for the field at its site, and this is the same. So the paths give $a^{3-\varepsilon}$. At most
$k-2\le1$ field is untouched. With the two fixed coordinates it costs $C_\varepsilon M^{1+\varepsilon}$, by Variation
(1), which allows fixed coordinates. The term is at most $C_\varepsilon a^{2-\varepsilon}$. $\square$

With four fields two could be untouched beside such a pair, and no bound of the variation for two untouched axial
fields is known to me. The same gap is met with two axial fields beside two ordinary rows.

## 6. The constant

By Matching (1), (2) the coefficients in (1) are, in the notation there,
$$
        \mathsf Z_{d,N}=a^3\,C^2=a^3\,C^1\,U_{d,N}^{-1},\qquad
        C^1=h^{-2}(M_{N_1-1})^{-1}\cdots(M_0)^{-1} .                                                          \tag{9}
$$
Here $h$ and the matrices $M_j$ belong to the first integration, with the fixed ratio $L$, on the same microscopic
lattice. Let $a_0^{(1)}$ be its spacing at the level zero. $C^1,C^2$ are not the charge matrix.

**Proposition 3.** *Select the cutoffs once more, as in Matching §3, so that the matrices $U_{d,N}$ converge. Let $d$
be a sufficiently large selected period. As $N\to\infty$*
$$
 \mathsf Z_{d,N}\to\mathsf z_d\cdot1\ \text{ on the span of the }\mathsf A_\mu,\qquad
 \beta_{N}\,\mathsf Z_{d,N}\to\mathsf Y_d\ \text{ on the span of }\mathsf M_\pm,                                 \tag{10}
$$
*with a real number $\mathsf z_d\ne0$ and an invertible matrix $\mathsf Y_d$ of size two. Here $\beta_N$ is the
coupling of the first integration at the cutoff, and $\beta_N/\log\frac1a\to3/\pi^2$. As $d\to\infty$ on the selected
periods the limits converge, to $\mathsf z\ne0$ and to an invertible $\mathsf Y$. All these numbers can depend on the
selection.*

*Proof.* By Lemma 1 of Running $M_j$ is $L^{-3}\lambda^{\rm a}_j$ on the axial span. So $a^3C^1$ is
$(a_0^{(1)})^3h^{-2}/K^{\rm a}_{N_1}$ there, with $K^{\rm a}_q=\prod_{j<q}\lambda_j^{\rm a}$. For fixed $q$ the number
$K_q^{\rm a}$ converges on the sequence. By Theorem 1 of Running
$|\log K^{\rm a}_{N_1}-\log K_q^{\rm a}|\le\varepsilon_q$, uniformly in the cutoff and in $d$, and
$\varepsilon_q\to0$. So $K_{N_1}^{\rm a}$ converges to a positive number, and the limits in $d$ converge in the same
way. On the span of $\mathsf M_\pm$ (2), (3) and (15) of Running give in the same way the convergence of
$\beta_NL^{-3N_1}$ times the inverse product, to an invertible matrix. By Matching §3 $U_{d,N}$ and its inverse are
bounded for large $d$, and they converge in the same order on the selection. They commute with the signed permutations
and with the charge modulo four. So $U_{d,N}$ preserves both spans, and it is a real number on the first one, as in
Lemma 1. The statement on $\beta_N$ is Running (17). $\square$

**The limit of the contact.** For the vector $v_\mu$ of $\mathsf A_\mu$ and $v_\pm$ of $\mathsf M_\pm$
$$
 \mathsf R_N(v_\mu,f)\to-\frac{\mathsf z_d}2\sum_{Q,Q'}\int_{Q\cap Q'}\!\!f\ \
      \xi_Q^T\big[\gamma_\mu\gamma_5C^{-1}\otimes\operatorname{Ad}(W_{QQ'})\big]\xi_{Q'},\qquad
 \mathsf R_N(v_\pm,f)=O\Big(\frac1{\log\frac1a}\Big),                                                      \tag{11}
$$
uniformly in $W$.

## 7. The two births

**Corollary 4.** *Let $d$ and the cutoffs be as in Proposition 3. For one bilinear, the rows of §1 and any fixed
measured graph, the joint measures with the birth at $N$ converge in variation. Their limit is the one of the retained
birth, plus $\widehat Z$ times (11) times the limit without the bilinear. For $\mathsf M_\pm$ both limits are equal.
For $\mathsf A_\mu$ they are not equal in general.*

*Proof.* The first term in (4) has the limit of the retained birth, by Block §4 and Graph §4. The second converges by
(11). For the last statement take two equation rows on one cell $Q$ with $\int_Qf\ne0$, and no other data.
$\widehat Z$ has no monomial with two sources $\xi$. So the first term of (4) does not contribute, and the coefficient
of $\xi_{Q\alpha i}\xi_{Q\beta j}$ tends to
$$
                -\mathsf z_d\,(\gamma_\mu\gamma_5C^{-1})_{\alpha\beta}\,\delta_{ij}\int_Qf\ \ne\ 0             \tag{12}
$$
for some $\alpha,\beta$. With the retained birth it tends to zero. This is (1) of Fixed limit with its §3, where no
square of an equation occurs, and §3 of Contacts removes the contacts of the rows at $t(N)$. $\square$

*Meaning.* Formally the product of $\mathsf A_\mu$ with two equations of motion has one contact in which both
equations act on the two letters of the field. (12) is this contact, with the full normalization of the field. An
equation and an ordinary row give no contact in the limit: their fine contact is $O(a)$, and a letter that remains is
averaged to zero with its link transport. With the birth at $t(N)$ the averages remove also the contact with two
equations. So the retained prescription gives the field and the rows as independent data, and the birth at the cutoff
adds the contact of the equations.

**Covariance.** The matrix in (11) turns as a vector in $\mu$ if both spinors are turned, and the color factor is a
transport between the frames of the two rows. So the new term has the covariance of the joint functional, for the
transformations that map the list of cells to an allowed list.

**Four-space.** (11) contains only cells of the list, and $\mathsf z_d\to\mathsf z$. With Volume the limits of (4)
have limits in four-space for local data, in the usual order: the cutoff first, then the period.

## 8. What is not shown

* Two or more axial fields beside ordinary rows, and four or more beside equations. Fields with overlapping supports
  have terms of their own, and they are not treated.
* One bilinear together with clover currents, both at $N$, beside elementary rows.
* Fields of higher dimension at $N$ beside elementary rows.
* The other tests of Family: shrinking and smooth rows, the extra paths, rays and local columns.
* A rate for the convergence of the measures $\nu^v_{s,N}$. The error in (4) is only against the marginal at the same
  cutoff.

For the reading of E10.2, which asks for "Every contact beside arbitrary physical composites", this is one more case:
all contacts of one field of dimension three with the rows of §1. The full clause is not met by it.

## 9. Finite check

    python3 -I -B -W error check_overlap_bilinear_measured_contact_dec27.py

[The script](check_overlap_bilinear_measured_contact_dec27.py) uses exact rational numbers and takes less than a
second. It makes $428$ comparisons:

* (7) without auxiliary slots and the matrix in (8), by integration in a Grassmann algebra with random matrices, also
  with singular $D$;
* the common connector on nested ternary cells and the weighted volumes in (2), with random links, and a control with
  a displaced tree, where no common connector exists. More than half of these comparisons only follow the paths to
  their ends;
* (3), the antisymmetry of these matrices and their covariance under rational spin rotations;
* the sums in §3 and §5. The entries of the table in §3 are an input here, and the script does not test them.

It tests no estimate and no limit.

## 10. Review

An independent Claude agent read the first version against the cited packets, with the task to refute it. It is an AI
review by the author's model family. It found no false theorem and no missing power. It recomputed (7), (8), (12),
each case of §3 and the count of §5. It asked for the statement on field order in §1, without which the sign of (2) is
open, for the bound of the scalar in the rows for Short and Cover, for the selection in Proposition 3, for the reason
in Corollary 4, and for several citations. All this is repaired. A review by another model family is open. It should
start with the table in §4.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
