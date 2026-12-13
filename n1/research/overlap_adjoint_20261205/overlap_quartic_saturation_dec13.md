# A two-sided quartic test for the massless overlap

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4d413d93ca41d08c62a32c84c171d4df2f80897e**.

We prove the [massless quartic proposal of Li Botao and
ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7682346045)
and a converse on the original gauge law. The proposed
[diagnostics](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7682357267)
include an eight-coordinate complementary minor test.

## 1. Two separate first-mark costs

Use the full massless doubled polynomial $\Phi$ and
comparison $p_0\exp B'$ of
[massless exterior §§1–2](overlap_massless_exterior_dec13.md)
**7ea31675f758fb8adeeb19253ff631513f9a35c9** at unit tag weight before applying the
weights below. Thus $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ lies in a fixed compact positive interval,
$h=\beta^{-1/2}$ and $q=(\log\beta)/\sqrt\beta$.
Keep the original half overlap $D$, periodic gauge and
spatial spin, antiperiodic time spin, smooth collar
$d\mu_\beta$, positive exponent, auxiliary division
by $\operatorname{Pf}(-C)$ and independent left tags on
$\lambda,\chi$. For $A=\mathrm{chir}\,D$ the comparison
uses $K=F A_{\rm f}^{-1}F^\dagger$ with the massless
free thermal inverse and the real color resolution.
The auxiliary block in both polynomials is $-C^{-1}$.

For a deterministic real diagonal $W$ on the $24V$
tags with entries $w_i$ set $L_4=(\sum_{i\ {\rm tags}}w_i^4)^{1/2}$.
Write $[G(W)]_j$ for the homogeneous part of degree $j$
after the substitution by $W$ in both tag lists.
Use the square root of the sum of squared coefficient
moduli, written $\|\cdot\|_1$. With $P_0=Z_0$ the
actual vacuum partition, define

$$
      {\cal E}_j(W)=\frac1{P_0}\int
       \|[(\Phi-p_0\exp B')(W)]_j\|_1\,d\mu_\beta .
$$

Let $p_2$ here denote the coefficient of $m^2$ in
$\operatorname{Pf}(C[D+m(1-D)])$, $P_2=\int p_2\,d\mu_\beta$.
For the unique marked quartet of squared singular value
$v_i$ in $\pi_1$ of [narrow mark (1)–(2)](overlap_narrow_mark_dec13.md)
**da31433a12b5ad56f579bb48db40773a2e69ab41**, put

$$
  S_+=\frac{P_2}{VP_0}\mathbb E_{\pi_1}
            \frac{\mathbf1_{0<v_i\le h^2}}{1-v_i},\qquad
  S_0=\frac{P_2}{VP_0}\Pr_{\pi_1}(v_i=0).
$$

The fraction is zero off the indicated interval. The
two costs are respectively the integrated low inverse
square and the exactly saturated contribution. We obtain

$$
 \boxed{\begin{aligned}
       {\cal E}_2(W)&\le C L_4(q+\sqrt{S_+}),\\
       {\cal E}_4(W)&\le C L_4^2(q+\sqrt{S_+}+S_++S_0),\\
       {\cal E}_4(V^{-1/4}1)&\ge S_0+S_+-C q^2 .
 \end{aligned}}                                                       \tag{1}
$$

The first two estimates allow arbitrary measurable
rectangular substitutions $T$ dominated by the same
envelope in the sense $TT^\dagger\le W^2$.
Indeed a zero weight forces a zero row. Dividing the
other rows by their weights gives $T=W U$ with
$\|U\|\le1$. Use contraction on each exterior power.

## 2. Positive vacuum

Write $\mathbb E_0$ for the original probability
$p_0\,d\mu_\beta/P_0$. On $p_0>0$ let $B$ be the
unweighted two-form of the Gaussian with blocks
$D^{-1}C^{-1},-C^{-1}$. Use $B_W,B'_W$ for the
weighted forms. By narrow mark (2) at power two,
threshold $h$, with $u_0=\sqrt{\log\beta/\beta}$,

$$
 \left(\frac{\mathbb E_0\|A^{-1}-K\|_{\rm HS}^2}{4V}\right)^{1/2}
             \le \sqrt{S_+}+C(q+u_0^2/h)=\sqrt{S_+}+C' q .
$$

For the doubled difference $Y$ the physical block is
$(A^{-1}-K)\,\mathrm{chir}\,C^{-1}$ and the other
blocks are zero. By [weighted exterior (2)](overlap_weighted_exterior_dec13.md)
**ff9787938832dd1b5bed0802442d55030bd38ad9**,

$$
 \|WYW\|_{\rm HS}^2\le
     \tfrac12\operatorname{Tr}W^4(YY^\dagger+Y^\dagger Y).
$$

In expectation each diagonal is bounded by its full
site trace, equal in mean to the total trace divided
by $V$, by signed translation covariance.
The covariance of $K$ and the uniform squared row
and column bounds follow from
[spread exterior §2](overlap_spread_exterior_dec13.md)
**91a0515ce69ca5dcd91d6e96d913c84edc490992**, also at
zero by the same free grid argument. Thus

$$
     \|B'_W\|_1\le C L_4,\qquad
     \mathbb E_0\|B_W-B'_W\|_1^2
             \le C L_4^2 (S_++q^2).
$$

The degree-four difference after factoring out $p_0$ is
$(B_W-B'_W) B'_W+(B_W-B'_W)^2/2$ since two-forms commute.
A product of two two-forms has norm at most $\sqrt6$
times the product of norms by Cauchy–Schwarz on the
six splits. This proves the first two bounds on the
positive vacuum by Cauchy–Schwarz in the measure.

## 3. Saturation without dividing by a vanishing scalar

By the [full quartet and exterior identities §§1–2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**, a singular
field has nullity divisible by four. Every zero direction
must be supplied by a source in the original integral.
Degree two vanishes there, and degree four also vanishes
for nullity at least eight. For nullity four take any
orthonormal column frame $U$ of the kernel of $CD$.
In the unitary skew congruence use these columns for the
zero directions. The four sources give the exterior
product of the four columns, times an orientation
phase and the Pfaffian of the complementary skew blocks.
The latter has modulus

$$
        \prod_{\substack{i\ {\rm quartets}\\v_i>0}}v_i=p_2 ,
$$

since each nonzero quartet supplies two skew pairs
of size $\sqrt{v_i}$. The auxiliary integral contributes
its normalized empty coefficient. Thus the exact
weighted norm by Cauchy–Binet is
$p_2\sqrt{\det(U^\dagger W_\lambda^2 U)}$, where
$W_\lambda$ is the physical submatrix of $W$.
Conjugating the frame for dual coordinates gives the
same determinant for real weights. For the four
nonnegative Gram eigenvalues,

$$
 \sqrt{\det(U^\dagger W_\lambda^2 U)}
   \le \left(\frac{\operatorname{Tr}(U^\dagger W_\lambda^2 U)}4\right)^2
   \le \frac14\sum_{i\ {\rm physical\ tags}} w_i^4 (UU^\dagger)_{ii} .
$$

The last subscript denotes a single diagonal entry,
with $\operatorname{Tr}(UU^\dagger)=4$. In $\pi_1$ the
weight of a zero mark at fixed links before normalization
is precisely $p_2$ on this stratum and zero elsewhere.
The kernel projection transforms by signed translation,
and the zero event is invariant. The integrated trace
on each site under $\pi_1$ restricted to this event is
$4\Pr_{\pi_1}(v_i=0)/V$. Bound the weights by their
site maxima and sum. The saturated contribution is
at most $L_4^2 S_0$, and for $W=V^{-1/4}1$ it is
exactly $S_0$. The comparison is zero here.

## 4. Necessity in the complete quartic coefficient

At $W=V^{-1/4}1$ on $p_0>0$ project all four tag
slots onto the low physical subspace of $|D|$ through
$h$. This is only a lower bound on the original norm.
As in (4) of massless exterior, charge transpose
allows the full low covariance in those slots. In
its unitary pair basis, for every low quartet put
$l_i=1/v_i$. The squared norm of the projected true
degree-four coefficient, divided by $p_0^2/V^2$, is

$$
       \sum_{i\ {\rm low\ quartets}} l_i^2+
      4\sum_{i<j\ {\rm low\ quartets}} l_i l_j
                    \ge\left(\sum_{i\ {\rm low\ quartets}} l_i\right)^2.
$$

Indeed each quartet gives two independent pairs of
squared amplitude $l_i$. Their cross terms enter the
coefficient norm as separate coordinates. After
taking square roots and integrating, the lower bound
is exactly $S_+$. Erasing the unique positive low
mark replaces its factor $1-v_i$ by $v_i$, as in
[first mark §2](overlap_first_mark_inverse_dec13.md)
**e9a2cf1ef15e971efda334607664b083d1acb117**.

For the comparison the projected two-form has
squared norm at most $C V^{-1}\|\Pi_h K\|_{\rm HS}^2$,
where $\Pi_h$ is this spectral projection on the
physical space. Use contraction on the right and
keep both orders of the quadratic form. By
[all ranks (1),(5)](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901** at zero and
$h\le u_0$, its vacuum mean is at most $C u_0^2$.
This bounds the projected comparison at degree four
by the two-form product inequality. The reverse
triangle inequality and §3 now give (1).

Finally narrow mark (1) yields

$$
 \left|\frac{P_2}{VP_0}-\alpha_N-S_0-
         \frac{P_2}{VP_0}\Pr_{\pi_1}(0<v_i\le h^2)\right|\le Cq^2 ,
$$

where $\alpha_N$ is the free sum of odds per volume.
The last positive contribution lies between
$(1-h^2)S_+$ and $S_+$. Hence uniform boundedness
of the complete quartic coefficient for $L_4\le1$
is equivalent to bounded $P_2/(VP_0)$.
Convergence of the quartic difference to zero uniformly
there is equivalent to
$P_2/(VP_0)-\alpha_N\to0$. For both converses
rescale the equal weights in (1) by $24^{-1/4}$.
The comparison itself is uniformly bounded there.
No bound on the required susceptibility or terminal
ratio is assumed or proved.

[Exact checks](check_overlap_quartic_saturation_dec13.py)
test charged minors, translation, repeated pairs and
the two separate costs in the actual unsquared norm.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
