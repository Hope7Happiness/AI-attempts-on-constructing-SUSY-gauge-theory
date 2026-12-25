# Inverting the two further dimensions with derivatives of the profiles

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input [one mark (1)–(5)](overlap_composite_five_dec25.md) through
**ea59ab899ef4f743c5cbc335a161a36dd88c960b**.
Use [step (5)–(12)](overlap_composite_step_dec25.md),
[tests (1)–(6)](overlap_division_tests_dec24.md),
blob **91e6fc7d795a6984db065e1c4855a78dffcd575b**,
[inverse (1)–(4)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**, and
[the contracted pair (1)–(2)](overlap_composite_pair_dec25.md).
All maps use the same integration and scalar extraction as those texts.

## 1. The test derivatives at one root

Let the top retained dimension $w$ be $3,4,5$ for an even set $I$
of labels, or $7/2,9/2$ for an odd one. Parity is the parity of
the number of odd labels. Write $w_0=3$ or $7/2$ respectively for
the lowest dimension in its parity. Use $\nu=9/10$, $\rho_s=L^{-\nu s}$.
For a function $\Phi$ of all the positions of $I$ take step (5)
with each position differentiated at most **six** times. Thus at
a given total derivative order the norm sums the absolute values
over all ordered sequences allowed at that order, with the factor
$\rho_s$ for each derivative. Use the stated box hull on the short lift,
including the root, and the full test otherwise. Use the cubic
one-mark norm at input exponent two and any fixed required output
exponents. The test supremum is inside the entry sum. At a single
position the smaller derivative order $1+w-w_0$ suffices in §§1–2
for top dimension $w$.

For a root at physical position $z$, put
$\ell_{i\mu}=(y_i-z)_\mu/\rho_s$ on its lift. Use a multi-index
$\alpha$ of nonnegative occupation numbers of the pairs $(i,\mu)$,
with $|\alpha|$ their sum and $\alpha!$ the product of their factorials.
For short regular terms read
$$
 (\mathcal P G)_{d,\alpha} =
       P_d G(\ell^\alpha/\alpha!),\qquad
      d=w_0,w_0+1,\ldots,w,\qquad |\alpha|\le w-d .                  \tag{1}
$$
Here $P_d$ acts on the numerical array at this root, after
the profile test. On a cover of size $n$, $|\ell_{i\mu}|\le C(1+n)$
by tests (1). Since $|\alpha|\le2$, (1) has bounded norm to the
maximum over $d,\alpha$, uniformly in $|I|$. Use the spare cover
exponent for the polynomial in $1+n$. At a different lift all
test signs are transported with the corresponding slots.

**Lemma 1.** If $\mathcal P G=0$ at one fine root then
$$
       \|T_sG\|_{A,s}+|u_s(G)|_s
            \le C_A L^{-w_0-\nu(1+w-w_0)}\|G\|_{2,s+1}.             \tag{2}
$$
The constant precedes $L,h$ and is independent of $I$.

**Proof.** Expand the coarser test at the fine root through degree
$w-w_0$, in the fine variables $\ell$. Write $j$ for the Taylor
degree. The sum of the absolute coefficients on the divided monomials
at degree $j$ is at most $L^{-\nu j}$ by the norm. The remainder in
the finer test norm is bounded by
$$
                 C(1+n)^{1+w-w_0}L^{-\nu(1+w-w_0)}.
$$
Indeed, for derivatives of total order up to $w-w_0$ use Taylor's
formula along the segment from the diagonal root and sum the
ordered directional derivatives, bounding each displacement by
$C(1+n)\rho_{s+1}$. Through order three every sequence is allowed.
For all higher derivatives the polynomial is gone and the scale
ratio alone suffices. Use the spare input exponent for the power
of $1+n$.

The degree-$j$ part has zero readings through $w-j$ by (1),
and hence costs at most
$C_A L^{-w+j-1-\nu j}$ by one mark (4).
For the remainder apply the unsubtracted estimate of weight $w_0$.
All exponents are at least $w_0+\nu(1+w-w_0)$ in the denominator.
Here the Taylor combination on a short input is common across the
terms at that root. Even if selected separately for each output
entry, its coefficients have the stated sum bound. For each zero
moment apply the same subtracted kernel of one mark §§2–3 to the
combined input. Taking the test supremum against that positive
majorant before summing the outputs costs no count of multi-indices.
Long and exceptional terms use their original bounds $C_A L^{-6}$
and $C_A L^{-10}$ without a Taylor expansion. $\square$
## 2. Single-profile columns

Use the raw stencils of one mark §1 and insertions §2 as
$D_N^{(w),o}(f)=U_N^{(w),o} f(a_N o)$.
Require on every level that
$$
 P_w D_s^{(w)}(1)=1,\qquad
 P_d D_s^{(w)}(\ell^\alpha/\alpha!)=0
              \quad(d<w,\ |\alpha|\le w-d).                          \tag{3}
$$
The $\alpha$ here has just the four axes of the single position.
Starting with $w_0$, successively construct the columns by
$$
\begin{aligned}
 B_s^o(f)&=L^{-4}\sum_{\substack{u\ {\rm at}\ o\\\mathrm{children}}}
                            T_s D_{s+1}^{(w),u}(f),\\
 B_s^o(f)&=D_s^{(w),o}(f)M_s^{(w)}
   +\sum_{\substack{d<w,\ |\alpha|\le w-d\\
                \mathrm{lower\ readings\ and\ test\ derivatives}}}
       D_s^{(d),o}(\rho_s^{|\alpha|}\partial^\alpha f)
                               \beta^{(w)}_{s,d,\alpha}.             \tag{4}
\end{aligned}
$$
Here $D_s^{(w)}$ is a column over $V_w$ and each matrix acts on
the right. The lifts and the chosen placements are fixed as in
inverse §1 so the matrices are common to all roots. The odd signs
are included in the local spin frames. At $w=4$ this is step (7),
with the same $D^{(3)}$, $\beta$ and $\beta'$.

**Theorem 1.** These columns exist uniquely at every depth, with
$$
 \begin{aligned}
 \|D_s^{(w)}\|_{A,s}&\le K_A,\\
 \|L^w M_s^{(w)}-H_w\|+
       \max_{d,\alpha} L^w\|\beta^{(w)}_{s,d,\alpha}\|
             &\le C_A L^{-4/5},\qquad
             \|(M_s^{(w)})^{-1}\|\le 2L^w.                           \tag{5}
 \end{aligned}
$$
The maximum over the empty set is zero. The conditions and
equations use the old matrices exactly through dimension four.

**Proof.** Work first at a single position and on the lower
coordinates in (1). A column from a lower dimension $e$
with profile derivative $\gamma$ has on the test $(d,\alpha)$
the reading
$$
     P_dD_s^{(e)}\big(\ell^{\alpha-\gamma}/(\alpha-\gamma)!\big)
                     \quad\text{if }\gamma\le\alpha,                \tag{6}
$$
and zero otherwise. A contribution therefore requires
$\gamma\le\alpha$.
If $|\gamma|=|\alpha|$, then $\gamma=\alpha$, and (3)
on the constant test kills $d<e$ and gives the identity for
$d=e$. With $|\gamma|<|\alpha|$ allow **either** inequality
between $d$ and $e$. Thus ordering first by increasing derivative
order and within that order by increasing dimension gives a unit
lower triangular matrix. Its inverse is bounded by the finite
triangular sum. This only uses (3) for the lower columns.

Suppose the higher column at level $s+1$ costs at most $K$. On
the constant test subtract the compact stencil of dimension $w$
before applying one mark (4). Its remainder has zero readings
through $w$. Therefore
$$
 \begin{aligned}
  \|B_s(1)\|_{A}&\le C_A L^{-w}(1+K/L),\\
  \|P_w B_s(1)-L^{-w}H_w\|+
               \max_{d<w}\|P_d B_s(1)\|&\le C_A K L^{-w-1}.
 \end{aligned}
$$
At a child the coarser divided monomial in (1) of degree $j$
is a sum of fine monomials of degrees $i\le j$ with coefficients
bounded by $C L^{-\nu i}$. Indeed the constant displacement is
bounded by $C a_s/\rho_s$. For $i>0$ the column on that monomial
has zero readings through $w-i$. One mark (4) gives a contribution
at most $C_A K L^{-w-1+(1-\nu)i}$, with $i\le2$.
Hence every lower coordinate of $B_s$ costs at most
$C_A K L^{-w-4/5}$. Invert (6) on the lower coordinates to obtain
the $\beta$'s of (4). Subtract these lower columns and read $P_w$
on the constant test to obtain $M_s^{(w)}$. These operations give
the second line of (5) with a fixed factor depending on $K$.
They determine the required $D_s^{(w)}$ by right inversion.

On a general test expand as in Lemma 1 at the child. The constant
uses the first bound above. Each positive Taylor degree has the
bound just calculated. The last remainder gives
$C_A K L^{-w_0-\nu(1+w-w_0)}\le C_A K L^{-w-7/10}$.
Together with the lower columns this gives
$$
    \|D_s^{(w)}\|_{A,s}\le C_A'(1+K L^{-7/10})
$$
when the normalized matrix inverse has norm at most two.
For the lower profile derivatives the earlier column of dimension
$d$ needs only $1+d-w_0$ derivatives, leaving the required
$w-d$ available. Choose $K$ above $4C_A'$ and the raw cost,
then $L$ large and $x$ delayed so the matrix error is below $1/4$
and $3/4\le H_w\le5/4$. This closes both inductions. The proof
at a raw input uses its compact stencil directly. $\square$
## 3. Local subtractions for a set of labels

For $\Phi^\Delta(y)=\Phi(y,\ldots,y)$ and a vector $v$ in the
coordinates (1), let
$$
    (\mathcal D_s[v])(\Phi)=
        \sum_{\substack{d,\alpha\\\mathrm{coordinates\ of\ (1)}}}
        D_s^{(d)}\big(\rho_s^{|\alpha|}(\partial^\alpha\Phi)^\Delta\big)
                                                     v_{d,\alpha}.    \tag{7}
$$
At the bare level this reads every field at the **same** point
as all its differentiated and undifferentiated profiles.
Use the maximum norm on $v$. For a fixed component of $V_d$
combine the test functions in (7) before applying $D_s^{(d)}$.
With up to $1+d-w_0$ diagonal derivatives, each term is a sum
over ordered choices of the differentiated positions. For each
fixed $|\alpha|$ append these choices to one sorted list representing
$\alpha$. They are a subset of the sequences in the norm of §1
and have length at most three. Hence
$\|\mathcal D_s[v]\|_{A,s}\le C_A |v|$, independently of $|I|$.
On the coordinates (1) the matrix $\mathcal P\mathcal D_s$ has
entries (6) with the residual monomial restricted to the diagonal.
For each $\alpha$ there are at most four choices of $\gamma\le\alpha$.
The ordering of §2 has at most three derivative orders and three
dimensions. In particular both this matrix and its inverse have
bounded maximum row sums independent of $I$.

To record the transport in these coordinates write
$(\pi\alpha)_\mu=\sum_{i\in I}\alpha_{i\mu}$, the count on axis $\mu$.
The sum here counts the labels. From (4) one gets
$$
 \begin{aligned}
 L^{-4}\sum_{\substack{u\ {\rm at}\ o\\\mathrm{children}}}
       T_s\mathcal D_{s+1}^u[v]&=\mathcal D_s^o[\mathcal M_s v],\\
 (\mathcal M_s v)_{e,\alpha}
    &=L^{-\nu|\alpha|}M_s^{(e)}v_{e,\alpha}\\
    &\quad+
    \sum_{\substack{d>e,\ \gamma\le\alpha,\ |\gamma|\le w-d\\
                 |\alpha-\gamma|\le d-e\\\mathrm{coordinates\ of\ (1)}}}
     L^{-\nu|\gamma|}
       \frac{(\pi(\alpha-\gamma))!}{(\alpha-\gamma)!}
       \beta^{(d)}_{s,e,\pi(\alpha-\gamma)}v_{d,\gamma}.
 \end{aligned}                                                       \tag{8}
$$
Indeed a derivative of the diagonal restriction differentiates
one of the original positions. For two derivatives on the same
axis and different positions there are two orders. For two
different axes there is one assignment for each specified pair
of position-axis counts. This explains the factorial quotient.

For $i\le j$ the lifts of step (12) now satisfy
$$
  \boxed{\quad
   \|\mathcal L_{j,i}\|
    =\|L^{-4(j-i)}\mathcal M_{j-1}^{-1}\cdots\mathcal M_i^{-1}\|
         \le L^{(w-4+1/100)(j-i)} .\quad}                            \tag{9}
$$
To see it, scale the input column $(d,\gamma)$ of (8) by
$L^{d+\nu|\gamma|}$. Its diagonal block is $L^d M_s^{(d)}$
and the off-diagonal row sum is at most $C_A L^{-4/5}$
by (5). The normalized inverse has norm at most four for
large $L$. Undo the scaling on the left of the inverse.
Since $d+\nu|\gamma|\le w$ and $4\le L^{1/100}$, multiply the
one-step bounds. The choice of $L$ is independent of the degree.
When $w=4$ use also the sharper bound of step (12) from the
contracted pair proof whenever arbitrary degree requires it.

**Differences of two starts.** Use the original starting level $N$
and a second start $t<N$ on the very same unmarked history, with
$\omega_j=L^{-(t-1-j)/20}$ for $j<t$, as in
[matching (1)–(3)](overlap_division_matching_dec25.md),
blob **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**.
For $\Delta$ denoting their difference,
$$
 \begin{aligned}
 \|\Delta D_j^{(d)}\|_{A,j}&\le C_A\omega_j,\\
 \|\Delta\mathcal L_{j,i}\|&\le C_A L^{(w-4+1/100)(j-i)}\omega_j
                                            \qquad(i\le j<t).
 \end{aligned}                                                       \tag{10}
$$
At $t-1$ use the individual bounds. At a common step the
difference of the incoming columns has zero (1) on a single
profile by (3). Lemma 1 gives
$L^d\|\Delta B_j\|\le C_A L^{-7/10}\|\Delta D_{j+1}^{(d)}\|$.
In the lower triangular solution every change of a lower column
is multiplied by a lower subtraction of size
$C_A L^{-d-4/5}$ before inversion. More explicitly subtract the
two equations (4), moving each $\Delta D_j^{(e)}\widetilde\beta^{(d)}$
with $e<d$ to the left. Read the lower coordinates, then the top
constant, and invert as in §2. This bounds $\|\Delta D_j^{(d)}\|$,
$L^d\|\Delta M_j^{(d)}\|$ and all $L^d\|\Delta\beta^{(d)}\|$ by
$$
     C_A L^{-7/10}\|\Delta D_{j+1}^{(d)}\|
             +C_A L^{-4/5}\max_{e<d}\|\Delta D_j^{(e)}\|.
$$
Induct first in $d$, then downwards in $j$, using
$\omega_{j+1}/\omega_j=L^{1/20}$. For (8) the column-scaled
matrix difference is thus bounded by $C_A\omega_{j+1}$.
Use the inverse identity between the two bounded scaled inverses.
Telescope the products with (9) on each side and sum the geometric
weights $\omega_{l+1}$ for $i\le l<j$. This proves (10).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
