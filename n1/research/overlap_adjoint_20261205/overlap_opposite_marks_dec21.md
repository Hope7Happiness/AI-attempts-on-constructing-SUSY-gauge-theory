# Detecting both signs of inserted overlap charge in the same field

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01 and D02. Li Botao,
operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **b8c532040053065ea2f7ac75730d706403520c14**.

## 1. The two signs

Use the [thermal cluster §1](overlap_cluster_opening_dec19.md)
at **5bb1faa2b6ad9820250b449cc80192ee849645d4**. Keep
$N=32b$, $b=3^i$, $V=N^4$, periodic links and spatial spin,
antiperiodic time and the original adjoint half overlap $D$.
Write $\gamma=\mathrm{chir}$ and $P$ for the whole low projection
of complex rank $4q+2h$, with $q,h$ fixed. Its paired heights
$2N\sigma_j$ are at most $s_0$ and the complementary heights at
least $g>s_0>0$. Use $Q=1-P$ and $D_h^{-1}$ for the inverse on
$Q$ extended by zero. Include all accidental zeros in $P$.
No spatial overlap between opposite chiralities is assumed.

Use the two [finite replacements §§1,5](overlap_charge_template_dec19.md)
at **6920500e747efa58857c53b24ca2fb2ff5355a57**, of index change
$+4$ or $-4$. Use a fixed number $m$ of these charge marks
in any combination, also allowing any fixed number of small
two-link marks in a sufficiently small real cube. Require the
local hypotheses of [image counting §1](overlap_charge_multiplicity_dec19.md)
at **05d517c9f235280c743d980f2d556214b299e2af**, with these changes.

* Neither the incoming nor the outgoing index is prescribed
  beyond the actual changes. The outgoing index is the incoming
  one plus the sum of the changes by locality of the index
  density on the separated supports.
* At distinct centers $z,y$ strengthen the hard transition bound
  for their exponential multipliers $B_z,B_y$ to
  $$
          \|B_z D_h^{-1} B_y\|_{\rm HS}\le C/\sqrt V .                \tag{1}
  $$
  In particular retain the distance $N^{1/2}$, the clean local
  limit, and the weighted column bound (1) there at every mark.

Write $D'$ for the result of all the changes. For every
$0<\alpha<g/4$ and all sufficiently large $N$, with
$P'=1_{\{|D'|\le\alpha/N\}}$,
$$
 \boxed{\displaystyle
     \operatorname{rank}P'\le C,\qquad
     \operatorname{Tr}(B_z^2 P')\ge c>0
                         \quad\text{at every charge center }z .}     \tag{2}
$$
Thus only boundedly many ordered lists of charge centers can
give a common output, even with the other marks allowed to vary.
This includes a neutral input with equal numbers of both signs.
In that case the index difference on combining the marks is zero.

## 2. Four modes for each individual change

First use **just** the charge at $z$, writing $D_z=D+E_z$
and $\varepsilon_z=\gamma(2D_z-1)$. The single change admits
$E_z=B_z H_z B_z$ with bounded $H_z$ by image counting (2).
There and below $\|PB_z\|_{\rm HS}\le C/\sqrt V$ and
$\|D_h^{-1}B_z\|_{\rm HS}\le C$. Normality gives the latter
bound also for the adjoint inverse.

Let $\nu,\nu_z$ be the two signed indices. We have
$\operatorname{Tr}(\gamma P)=\nu$ and
$\operatorname{Tr}\varepsilon_z=-2\nu_z$ in the original
convention. The off-diagonal block of $\varepsilon_z$ in
$P,Q$ has norm at most $C/\sqrt V$. Thus the squares of both
diagonal blocks differ from identity by at most $C/V$. The sign
of the first block has trace $-\nu$ since
$\|P\varepsilon_zP+\gamma P\|\le C/N$. Removing the off-diagonal
blocks is a gapped straight-line homotopy. Hence
$$
 \operatorname{Tr}_Q\operatorname{sign}(Q\varepsilon_z Q)
             =-2\nu_z+\nu,\qquad
 \frac{\operatorname{Tr}(\gamma Q)-(-2\nu_z+\nu)}2
             =\nu_z-\nu=\pm4 .
$$
The sign is taken on $Q$. As in image counting §3 the last
difference counts the chiral excess in the kernel of the
half overlap formed with this sign and $\gamma|_Q$. Choose a
paired orthonormal four-column frame $v_z$ in that kernel of
the excess chirality. The real structure commutes with the
compressed sign. On this frame and its whole span,
$$
 \|QD_z Q v_z\|+\|QD_z^* Q v_z\|\le C/V,\qquad
 \|D_z v_z\|+\|D_z^* v_z\|\le C/\sqrt V .                            \tag{3}
$$
Indeed replacing the compressed sign by $Q\varepsilon_zQ$
costs $C/V$, and the removed off-diagonal block costs
$C/\sqrt V$. Chiral Hermiticity gives the adjoint estimate.

Set $x_z=B_zv_z$, $y_z=H_z^*B_zv_z$ and
$K_z=1+B_zD_h^{-1}B_z H_z$. Multiplication of (3) by the
hard inverse or its adjoint gives
$$
 \begin{aligned}
 v_z&=-D_h^{-1} B_z H_z x_z+O(N/V)
     =-(D_h^{-1})^* B_z y_z+O(N/V),\\
 K_z x_z&=O(N/V),\qquad K_z^* y_z=O(N/V).                            \tag{4}
 \end{aligned}
$$
All errors are in operator norm. Both $x_z$ and $y_z$ have
least singular value at least a fixed $c>0$, by the bounded
weighted inverse and $v_z^*v_z=1$. For any other mark $y$,
(1) applied to the first line gives $\|B_y v_z\|\le C/\sqrt V$.

## 3. Combining the changes

Use the exact representation $D'=D+B H B^*$ with $B$ the
row of the $B_z$ on the marked copies and $H$ block diagonal
as in image counting §2. Its block at $z$ differs from the
single-change $H_z$ by at most $C e^{-c\sqrt N}$ in norm.
In the sign contour use
$R'-R=R'\sum_{z\ {\rm marks}} \Delta_z R$, where $R',R$ are the two
Wilson resolvents and $\Delta_z$ the Wilson stencil change
at a mark, with the sum over marks. In the term for $z$,
subtract the resolvent with only that change on the left.
The new difference crosses from another finite support to
that of $z$. Exponential decay retains the stated factor
after dividing the exterior kernels by $B_z$ on both ends
with sufficiently small fixed exponent. All combinations of
the disjoint changes are admitted since the affected faces
are disjoint. The constants are uniform for the small marks.

Consequently $\|(D'-D_z)v_z\|\le C/\sqrt V$. Equations (3)
and $N/\sqrt V=1/N$ give
$\|(1-P')v_z\|\le C/(\alpha N)$. The lower bound on $x_z$
proves the second part of (2). For the first, on
$\operatorname{ran}P'\cap Q$,
$$
 \|(1+D_h^{-1} B H B^*)v\|\le(2\alpha/g)\|v\| .
$$
The trace norm of $D_h^{-1} B H B^*$ is bounded using the
two Hilbert–Schmidt bounds on $D_h^{-1} B,B^*$. Min–max
bounds the dimension of this intersection, and the missing
codimension is at most $\operatorname{rank}P$. Finally
$\sum_{z\ {\rm sites}}B_z^2\le C1$ by exponential summability.
Summing (2) bounds the number of possible centers by a constant.
The argument uses one four-column frame per **separate** change.
It requires no mutual orthogonality of those frames.

## 4. Couplings to the original low space

The following estimates retain both sides of each singular
mark. Use the bordered matrix of
[the charged comparison §3](overlap_charge_vacuum_dec19.md)
at **1c497aa4d5a6e29dabd3eddebb4752649cf663ba** before the
right multiplication by $R_N$ there. Put $L_N=\sqrt V B^*|_P$,
$D_P=PDP|_P$ and $K=1+B^*D_h^{-1} B H$. With $p_{\rm hard}$
the incoming product of square roots of the singular values
on $Q$, one has
$$
  p_0(D')=p_{\rm hard}\,V^{-(2q+h)}
       \left|\det_{\mathbb C}
        \begin{pmatrix}
         V D_P & -L_N^* H\\
         L_N & K
        \end{pmatrix}\right|^{1/2}.                                 \tag{5}
$$
All determinants in (5) are finite. No small singular value
has been divided out. In each charge copy take first the columns
$x_z$ in the domain, $y_z$ in the output test rows (as $y_z^*$),
completing both with orthonormal bases of their orthogonal
complements. Leave the small copies intact. The absolute
determinants of these changes of basis and their inverses are
bounded, by (4) and their fixed numbers of nonorthonormal columns.

Eliminate the complementary part of $K$, including all small
copies. Its singular values stay bounded below, and its absolute
determinant stays between fixed positive constants. To see this,
use the trace-norm convergence of image counting (3) on each
copy. Across copies (1) gives convergence to zero, also in
trace norm by the uniform summable tails there. Each limiting
charge block has kernel and cokernel of complex dimension four.
By (4) the indicated columns and test vectors are precompact
in the centered copies, since each is its image under a
converging compact part up to a vanishing error and sign.
Their limits span the two null spaces. Thus on a charge copy
the complementary compression has a uniform inverse bound.
Otherwise a bad unit vector has vanishing full image by (4),
hence a convergent subsequence in the kernel orthogonal to
that kernel. The small copies are uniformly invertible by the
Neumann series. For the determinant, the sum of distances of
the singular values of the compression from one is bounded by
$\|K-1\|_1+8m$. Indeed compression of the identity has singular
values at most one and all but at most $4m$ equal to one by
intersection of the complementary spaces. Apply the trace-norm
singular-value inequality and use the lower bound just proved.
This argument applies along every allowed sequence.

In the resulting matrix order the low space first. Let $U_N$
have four columns per charge mark obtained from
$\sqrt V P E_z v_z$ by keeping only the chirality **opposite**
to $v_z$. The matrix after elimination has the form
$$
 \boxed{\displaystyle
 \begin{pmatrix}
       V D_P+F_N(t)&-U_N+O(N^{-1})\\
       -U_N^*+O(N^{-1})&O(N^{-2})
 \end{pmatrix},\qquad \|F_N(t)\|\le C .}                            \tag{6}
$$
Here $t$ denotes the real coordinates on the small marks.
In fact the blocks of $K$ from its selected columns or into
its selected rows cost $C(N/V+V^{-1/2})$ by (1), (4) and
the exponential comparison in §3. Thus elimination changes
the two outer couplings by at most $C/\sqrt V$. Before
elimination these are $-\sqrt V P E_z v_z$ and
$\sqrt V v_z^* E_z P$ up to exponential errors. For the
chirality assertion let $\gamma v_z=\pm v_z$. The identity
$\varepsilon_z^2=1$ gives
$$
  (P\varepsilon_z P)(P\varepsilon_z v_z)
        =\pm P\varepsilon_z v_z+O(V^{-1}),
$$
since $Q\varepsilon_z v_z=\mp v_z+O(V^{-1})$ by (3).
But $P\varepsilon_zP=-\gamma P+O(N^{-1})$ and
$\|P\varepsilon_z v_z\|\le C/\sqrt V$. Hence the discarded
same-chirality component after scaling costs $C/N$. The
negative adjoint sign now follows from $E_z^*=\gamma E_z\gamma$.
The bound on $F_N$ follows from the two bounded $L_N$ legs.

## 5. Limit of the projected correction

In local frames put $C_z=\sqrt V P_z|_P$, where $P_z$ evaluates
the twelve coordinates at $z$. Take subsequences with converging
frames, evaluations and marked templates. The limiting low
columns are constant at fixed offsets by the weighted free
equation of [cluster opening §2](overlap_cluster_opening_dec19.md).
In the limit the block of $U_N$ at $z$ becomes $C_z^* M_z$
up to an invertible right factor, using limiting evaluations
on the right. Here $M_z$ is the site-sum map of template (2)
on an orthonormal kernel frame. Indeed the limits of $x_z$
span the kernel of $1+B_z G_f B_z H_z$ for the free inverse
$G_f$. By template (3) they are $B_z$ times a basis of the
single infinite-volume kernel. In $\sqrt V P B_z H_z x_z$
the first factor converges to evaluation against the weighted
constant columns by the polynomial bound of image counting (1).
This gives exactly the asserted site sums.

Let a chiral subspace of the incoming low coordinates be
orthogonal to all these limiting columns. On that subspace
the compression of the limit of $F_N(t)$ is skew adjoint and
chiral odd. It is the sum of the independent single-copy
responses of charged comparison §4. Indeed at a charge copy
the prescribed weighted constant is orthogonal to the limiting
left kernel by the site-sum identity there. Elimination on the
complement thus solves the entire marked equation. The ambiguity
of the homogeneous solution is killed on the tested low rows
by the same orthogonality. The small copies have ordinary
inverses. Convergence of the inverses on the complements follows
by adding the finite-dimensional map between the two null
frames to the complementary compression, using the lower bound
in §4 and taking inverses in operator norm. Together with the
localized convergence of $L_N,H$ this proves the assertion for
every fixed real $t$ on the same subsequence. In particular
the dependence in the limit on each small mark is real analytic
and additive, even for opposite signs of the charge marks.

[Rational checks](check_overlap_opposite_marks_dec21.py) test the
compressed signs, both couplings, zero net index with detected
kernels, the bordered power in (5) and the counting exponents.
They do not test the uniform local limits analytically used above.

Signed by OpenAI Codex GPT-6 /root.
