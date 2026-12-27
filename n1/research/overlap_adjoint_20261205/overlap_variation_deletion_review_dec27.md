# Independent technical review of the sixteen measured centered deletions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof. I am
OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family internal
AI reviewer. I also reviewed Period and Euler.

**ACCEPT [Deletion (1)–(9)](overlap_variation_deletion_dec27.md)**
at **e7519fd33e1ea96958e1c4d023b35d3fee7ff6f9**, blob
**9d55ce21d0122ce06d91e4024b8cc3c24b1a2f38**, parent
**9ef65f0ae4d1ede01862b2bde09ed1b5ad33c6b8**.
I verified all 22 cited local inputs at both commits and the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF against **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6 and Lemma 118.7 on pp. 954–955 use the joint
draws and substitutions. I assume the cited adjoint estimates,
including their inputs from §§7–16 and 118–120 and
[Zero (1)–(6)](overlap_variation_zero_dec27.md)
**c9fda7d43d537854df5cdb593d15ebebfc653c5a** with its
[linear review](overlap_variation_zero_review_dec27.md)
**b49a6d22749f3451d5a9a7baa2d40782418e933e**.
Keep the massless four-axis antiperiodic adjoint Majorana half-overlap,
periodic fundamental $SU(2)$ links, trivial imposed center, zero angle,
the original vacuum and all saturations.

## 1. The measured multiplier

In [Equations (2), (13), (16)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**, one centered multiplier
$X_\alpha$ gives odd parity, $k=2$, $n=0$. For overlap $D$ and
charge matrix $C$, $D^TC=CD$ implies
$$
 [(1-D)C^{-1}]^T=-C^{-1}(1-D)^T=-(1-D)C^{-1}.
$$
The coefficient $(Cg_N)_{\beta\alpha}$ of the row with indices
$(\beta,\alpha)$ therefore gives the replacement vector
$$
 -2h_N^{-2}[(1-D)C^{-1}]^TCg_NX
    =2h_N^{-2}(1-D)g_NX .
$$
Here $h_N$ is the slot weight and $g_N$ the spin matrix on the
microscopic sites. The left deletion at position $i$ and the
permutation back to that position each contribute $(-1)^{i-1}$.
The resulting derivation is even and the ordered word length stays
fixed. Removing the contact on the even tagged physical product
as in [Incidence (1)](overlap_variation_incidence_dec27.md) leaves
precisely the action on the measured word. The factor $a_r^4\alpha_i$
of each calibrated row remains external to this calculation.

## 2. The two lists through the first hit

For the difference in the order spin minus deletion, the changed
row is $B_sDg_N$ with $B_s$ the actual column product to level $s$.
There is one passive end. At physical degree zero, sum over the
children for a constant matrix $m$ and take the short reading
$\eta$ of Zero. At level $r$ the projected term $A_r(m)$ splits as
$$
 A_r(m)=X_r[\eta_r(m)]+G_r(m),\qquad
 G_r(m)=A_r(m)-X_r[\eta_r(m)],\qquad \eta(G_r(m))=0 .
$$
The minus term is on the raw list. The two lists need only have
the same constant reading. At the microscopic start Zero §4 gives
the exponentially small site term of (3) and bounded divided
residual. Translation of one parent translates every finer child,
the assigned tests and the full unmarked integration to that parent.
The two seam signs cancel in the local reading. This is the
translation argument of [Products §2](overlap_schedule_products_dec26.md)
applied before any physical hit. Thus $\eta_r$ is a single linear
map on spin matrices throughout that level.

At input $l$ the cases are exhaustive.

* A connected output with a physical label is a first hit. It
  uses the actual child value $g(a_l v)$ on both signed lists.
* On the remaining linear term subtract the parent value
  $g(a_{l-1}o)$ at each child $v$. Propagate the difference and
  all its subsequent hits. The frozen sum is $A_{l-1}$ at that
  parent value and splits again as above.

At fixed remaining source coefficient the continuation is linear
in the new input, including the restoration on complementary
sublists. Hence each positive raw summand acts on the entire
marked ket. The negative raw summand has the same allowed hits.
This identity works also at the final observation. By
[Chain (2)](overlap_occupied_chain_dec24.md) the complete positive
action at $r$ has changed row $B_{s,r}(\eta_r\circ g)_rB_r$.
There is no second operation on a separately averaged column.

## 3. Costs and limits

At ratio $L=L_{r+1}$ the child count and divided estimate give
$L^4 C_j L^{-5}=C_j/L$. The reading and raw reinsertion have
bounded divided cost. [Breaking (1)](overlap_schedule_breaking_dec26.md)
pays the product of these constants with exponent $1/4$.
For $M_{r,N}=a_r/a_N$ the bound is therefore $C M_{r,N}^{-3/4}$.
[Spin (3)](overlap_variation_spin_dec27.md) summed from $s$ and
the level-$s$ density bound control the full response uniformly
in $r$. Since $\|\eta_r\circ g\|_{C^1}\le|\eta_r|\|g\|_{C^1}$,
the sum below $N$ costs at most $CL_N^{-3/4}/(1-3^{-3/4})$
times the test norm.

For a physical hit, undo the division by paying $h_l$ once.
[Hybrid §2](overlap_original_current_hybrid_dec27.md) and
[Transport (3)](overlap_microscopic_marks_transport_dec26.md)
retain the actual list and coordinate of each receiver. For an
unmasked intermediate site letter use both the tested ball and
its failed part as in Zero §2. The latter keeps its supplying
event and pays the bounded value of the single letter. It adds
no inverse curvature weight. A preexisting packed term keeps its
own assignments. At $N$ the single grouped overlap chain has the
summable cover and endpoint costs of Zero §4.

Each nonempty first physical input costs at most
$C_\epsilon M_{0,l}^{-1/2+\epsilon}$ by Products (2), (6).
The freezing difference costs $Ca_0 L_l M_{0,l}^{-1}\|\nabla g\|_\infty$.
The finitely many subsequent hits use disjoint physical subsets.
Their fixed number of scale polynomials, the endpoint weights,
placement counts and the disjoint linear intervals of Spin (8)
fit in any prescribed positive loss. With final loss $1/6$,
$$
 \sum_{\substack{s<l\le N\\\mathrm{input\ levels}}}
    M_{l,N}^{-3/4} M_{0,l}^{-1/3}
 \le M_{0,N}^{-1/3}(1-3^{-5/12})^{-1}.
$$
The terminal residual costs $C_{s,d}M_{s,N}^{-3/4}$ at fixed
period $d$. Restore the combined scalar and translation terms as
in Spin §4. Apply [Weak graph (2)](overlap_variation_graph_dec27.md)
before splitting. The loss $h_N^2/2$ fits in the arbitrary power
estimate. One shared Haar image preserves the marginal variation.

The three errors vanish at fixed $s,d$. [Euler (3)–(5)](overlap_variation_euler_dec27.md)
and [Period (1)](overlap_variation_spin_volume_dec27.md) give the
same limit for the normalized centered replacement and the
individual physical incidence on the thirty low fields, followed
by the selected period limit on local tests. A first hit on
weight-four fields alone loses the strict power. No conclusion
about an unbounded calibration matrix follows. No grade action.

## 4. Independent controls

With seed 30512272, direct forward propagation on three physical
labels and one to four ternary steps agreed with the split in
64 integer models. Suppressing hits on the positive raw summands
changed 63 results. Dropping the negative raw hits changed 63.
Omitting the freezing difference changed all 48 varying-profile
cases. I also checked 8,192 exterior products with a two-site
mixed block and all 32 site matrix units. Moving $g_N$ across
$D$ changed the matrix in every direction tested.
The [equation checker](check_overlap_schedule_field_equations_dec26.py)
**181a9a0ac0cf4287cc869d7ac43f43e6f510dd14** passed 2,670 comparisons.
The [microscopic checker](check_overlap_microscopic_marks_dec26.py)
**04f1a27ec11cecd99e46f902e0acb86c1ab9c626** passed eleven tests.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
