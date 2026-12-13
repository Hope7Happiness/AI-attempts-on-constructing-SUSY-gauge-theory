# A common chiral projection and all terminal occupation readings on a large-normalization interval

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. Statement in the full space of quaternionic lines

Keep the [large-normalization interval (1)–(5)](overlap_spectral_interval_dec13.md)
**b1d5ba1e4c1e8facc0182f3bf16a91d7c6303d33**.
The original thermal adjoint half overlap has positive Majorana
exponent, smooth gauge collar, periodic links and space and
antiperiodic time spin. Use $N=32b$, $b=3^j\ge3$,
$\beta/\log N$ in a compact positive interval,
$R=6\cdot32^4$, $x_b=2/(b+1)$. The transported terminal
projection is $Q_b^TQ_b$. Let $H_U(s,t)$ be the mass
polynomial at arguments $x_b s,x_b t$ on and off this
projection, with integral $H_b(s,t)$ and vacuum
$Z_0=H_b(0,0)$. Recall

$$
      L_0=\log(H_b(1,0)/Z_0),\quad
      d=L_0/[16R(R/2+1)],\qquad \epsilon=e^{-d}.
$$

Take $L_0$ sufficiently large depending only on $R$.
Use the same $s_-,s_+$, even $k\ge2$, homogeneous
calibration $u$ and one event of probability at least
$1-C_r\epsilon$ in each law of §2 there. Here $r=2R$
and constants with subscript $r$ have no dependence
on the fine dimension. At every field of the event,
simultaneously on $s_-\le s\le s_+$, $0<t\le u^R$,
use the [tilted occupation projection $\Pi'$ of §3](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
It measures the occupied quaternionic lines, where
one line is a pair of complex directions related by
the charge antiunitary. Write $P_+$ for the reference
positive chirality projection and $T_+,T_-$ for the
two terminal chirality spaces. The counts $A,B$
are mismatches with the reference on $T=T_+\oplus T_-$
and on $T^\perp$.

There exists an orthogonal projection $Y$, depending
on the field but **independent of both masses**, which
equals $P_+$ on $T^\perp$ and preserves $T_+,T_-$.
It has the rank of $\Pi'$ and

$$
 \boxed{\begin{aligned}
 \frac12\|\Pi'-Y\|_{\rm HS}^2&\le (2R^2+2R+4)\epsilon,\\
 \dim_{\mathbb H} T_+-\operatorname{rank}_{\mathbb H}Y|_{T_+}
                  +\operatorname{rank}_{\mathbb H}Y|_{T_-}&=k .
 \end{aligned}}                                                       \tag{1}
$$

Here the Hilbert–Schmidt norm uses all complex
coordinates. In any orthonormal quaternionic frame
within each of the four groups (terminal or exterior,
positive or negative chirality), the **entire** occupation
laws of $\Pi'$ and $Y$ differ in variation mass by at
most $C_r\epsilon$. Variation mass is the sum of absolute
probability differences, without a factor $1/2$.
This includes arbitrary joint readings of modulus at
most one, and products of separate complex mismatch
weights of modulus at most one.

The assertion is necessary for a large $L_0$. It
concerns the reweighted projection at each field.
It does not say that the original untilted Wilson
projection is close to a chirality projection.

## 2. Controlling the dimension outside the terminal rows

The [occupation identity (1)](chiral_occupation_source_integral.md)
**dee919763e5ed617ab148b797c2ae71b0ec7711c**
assigns a set of occupied lines the positive square
root of the complex Gram determinant on that set for
sets of the required size. Under positive masses the
law is obtained by multiplying the original weights
by $(x_b s)^A(x_b t)^B$ and normalizing.
The joint distribution of $A,B$ is unchanged by
rotations within the four groups, since their scalar
weights commute with those rotations in the determinant.
Moreover the distribution conditional on
$(A,B)=(k,0)$ in any such frame is independent of $s,t$.
On the specified event its probability is at least
$1/(1+\epsilon)$ by the pointwise coefficient bound
in §3 of the interval proof. Write $\mathbb E_U$ for
conditional expectation at this field. Thus

$$
       \operatorname{Var}_U A
         \le\mathbb E_U(A-k)^2\le R^2\epsilon,\qquad
       \Pr_U(B>0)\le\epsilon .
$$

The number of complementary lines grows with $N$.
Instead of multiplying by their number, use
$\operatorname{Var}_U B\le2\mathbb E_U B$ from
mass-mark (5). For $b_U=\mathbb E_U B$,
Cauchy–Schwarz gives

$$
 b_U^2\le\Pr_U(B>0)\mathbb E_U B^2
          \le\epsilon(2b_U+b_U^2),\qquad b_U\le4\epsilon             \tag{2}
$$

when $\epsilon\le1/2$.

Let $X_\pm$ be the two diagonal compressions of
$\Pi'$ to $T_\pm$ and $Z$ its block from $T_-$
to $T_+$. Write $\operatorname{Tr}_{\mathbb H}$ on
Hermitian matrices for half the complex trace.
The projection equation and mass-mark (6) give

$$
 \begin{aligned}
 &\operatorname{Tr}_{\mathbb H}(X_+-X_+^2)
   +\operatorname{Tr}_{\mathbb H}(X_--X_-^2)
   +2\operatorname{Tr}_{\mathbb H} Z^\dagger Z\\
 &\hspace{28mm}=\operatorname{Var}_U A\le R^2\epsilon .             \tag{3}
 \end{aligned}
$$

In fact cross pairs from terminal to exterior occur
once in the first two traces, and opposite terminal
chiralities occur twice there and twice more in the last term.

## 3. One choice for every mass

At $s=s_-$, $t=u^R$ define $Y|_{T_\pm}$ as the
spectral projection of the respective compression
onto $[1/2,1]$. This is a measurable choice. In
the corresponding eigenframes the expected number
of terminal mismatches with this new projection is
at most $2R^2\epsilon$ since
$\min(p,1-p)\le2p(1-p)$ for each eigenvalue $p$.
Also the operator norm of each compression minus
its rounded projection is at most $2R^2\epsilon$.

For any two mass pairs in the rectangle and any
line within one terminal chirality, the occupation
probabilities differ by at most $2\epsilon$.
Indeed complete the line to a frame. At each pair
the probability is within $\epsilon$ of its common
conditional value given $(A,B)=(k,0)$. Occupation
on the line has probability equal to the compression
quadratic form by the determinant identity. Taking
all lines proves

$$
              \|X_\pm-Y|_{T_\pm}\|\le(2R^2+2)\epsilon               \tag{4}
$$

uniformly in the masses. In a fixed frame diagonalizing
$Y$ within these groups the expected mismatch count
with $Y$ is at most $(2R^2+2R)\epsilon$ on $T$ by
the same change of probabilities from the original
rounding, and at most $4\epsilon$ on $T^\perp$ by (2).
The full expected count is
$\operatorname{Tr}_{\mathbb H}(\Pi'+Y-\Pi'Y-Y\Pi')$,
which is half the complex squared Hilbert–Schmidt
distance. For large $L_0$ the mismatch probability
plus $\Pr_U((A,B)\ne(k,0))$ is below one. Thus the
occupation of all and only the lines in $Y$ has
positive probability and realizes $(k,0)$ in this
frame. The size of an occupied set is fixed by the
rank of $\Pi'$. This proves both rank claims and (1).

## 4. Variation in arbitrary allowed frames

For a set of terminal lines the probability all are
occupied is the determinant of the compressed projection
in quaternionic convention, by the occupation formula.
Write $\det_{\rm M}$ for this product of quaternionic
eigenvalues. For a positive contraction in blocks
according to chirality,

$$
 0\le\det_{\rm M} F\,\det_{\rm M} K-
        \det_{\rm M}\begin{pmatrix}F&Z'\\ Z'^\dagger &K\end{pmatrix}
             \le\operatorname{Tr}_{\mathbb H} Z'^\dagger Z'.         \tag{5}
$$

For positive definite $F,K$ the Schur complement
gives the product of their determinants times
$\prod_i(1-\nu_i^2)$ for the block determinant,
where the $\nu_i$ are the quaternionic singular values
of $F^{-1/2}Z' K^{-1/2}$, all at most one.
Use $1-\prod_i(1-\nu_i^2)\le\sum_{i\ {\rm singular\ values}}\nu_i^2$.
In eigenframes of $F,K$, multiplying this last sum by
both determinants leaves each squared quaternionic
entry of $Z'$ multiplied by the product of all but one
eigenvalue from each block. That product is at most
one. Approximate a singular block matrix by a convex
combination with the identity and pass to the limit.
Empty blocks give equality on the left.

In the chosen subset $Z'$ is a restriction of $Z$.
The right side of (5) is at most $R^2\epsilon/2$ by
(3). After dropping the off-diagonal blocks, change
the diagonal compressions to those of $Y$. Each sorted
eigenvalue changes by at most $(2R^2+2)\epsilon$
by (4) and min–max. Telescoping the product on
$[0,1]$ gives a further cost $R(2R^2+2)\epsilon$.
Thus **every** inclusion probability differs by at most
$[R^2/2+R(2R^2+2)]\epsilon$. By inclusion-exclusion
for exactly the occupied subset and then adding over
subsets, the terminal variation mass costs at most
$3^R$ times this bound. Indeed each line is required
occupied, included in the exclusion expansion or left out.
Finally replace the exterior by the deterministic reference
without changing the terminal outcome. In the joint law
this costs at most $2\Pr_U(B>0)\le2\epsilon$ in variation
mass. This proves the assertion for all four groups with
no fine-dimension loss.

[Exact checks](check_overlap_chiral_rigidity_dec13.py)
test the common projection, rank constraints, rotated
occupation laws, exterior moment estimate and determinant
loss. No exclusion of this concentration on the actual
gauge law or proof of the order-one terminal ratio is claimed.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
