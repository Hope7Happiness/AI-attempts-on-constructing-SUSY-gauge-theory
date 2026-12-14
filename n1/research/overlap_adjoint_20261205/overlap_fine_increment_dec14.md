# A two-sided scalar test for the complete overlap fine-source increment

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 14 December 2026, Los Angeles.
Input main **931973c526b68b15ff9ca0e1f7536ecf4df09fd9**.

## 1. Keeping the original terminal scale

The [fine-source increment of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7690752824)
requires an absolute estimate even when the terminal
normalization is unknown. We first give a necessary
and sufficient test at every calibrated weight, including
the endpoint, with no dilation of the mass arguments.

Keep [joint contact §§1–3](overlap_joint_contact_dec13.md)
**a12142651cb00a9047d38adf5149cf9e5c763b5d**.
Use the full thermal adjoint half overlap $D$ at $N=32b$,
$b=3^i$, $V=N^4$, $\beta/\log N$ in a compact positive
interval, periodic links and spatial spin, antiperiodic
time spin, original smooth collar $d\mu_\beta$, positive
Majorana exponent and auxiliary divisor $\operatorname{Pf}(-C)$
for charge $C$. Take any nonempty set of tested terminal
sites with $2R$ coordinates. Thus $R\le6\cdot32^4$.
Write $Q$ for the original transported coisometry,
$P=Q^TQ$, $s_b=(1+b^{-1})/2$ and $x=x_b=2/(b+1)$.

At physical mass zero let $F(s,W_t)$ be the joint
undivided polynomial with independent tags of weight
$\sqrt s$ on each of $\lambda,\chi$ and nonnegative
finite terminal weights $W_t$ on $\chi_b$, constant
within each charge pair. Denote by $G_t$ its terminal
contact Gaussian with $H=s_b W_t^2$. The coefficient
Hilbert norm $\|\cdot\|_1$ uses every tag. At $s=0$
keep the same tag list. We assume $Vs^2\le C_0$ for a
fixed $C_0$, including the full calibrated range
$0\le s\le m_0$ of [calibrated sea (1),(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**.

For the **untagged** insertion $p(M)$ on $\lambda+\chi$
put $p_*=p(xP)$, $p_+=p(s1+xP)$ and
$p_*'=\partial_x p(xP)$ at this same $x$.
All three arguments refer to the given field. Put

$$
 \begin{aligned}
 A&=\sqrt{p_+^2-p_*^2},\\
 B&=\sqrt{sx\,(2R p_*^2-2x p_* p_*')},\\
 J&=\sqrt V\,s\,p_* .
 \end{aligned}
$$

There are constants $0<c_R<C_R$ depending only on
$R,C_0$ such that on **every** field,

$$
 \boxed{\displaystyle
 c_R(A+B+J)\le
 \sup_{W_t}
 \frac{\|F(s,W_t)-F(0,W_t)\|_1}{\|G_t\|_1}
 \le C_R(A+B+J) .}                                                  \tag{1}
$$

The lower bound holds already at $W_t=s_b^{-1/2}1$.
The three quantities respectively measure the change
of the doubled exterior, the mixed contact on the
remaining terminal coordinates, and the extensive
fine contact. In particular $B$ vanishes on a field
where the doubled terminal polynomial has only top
degree. No division by a fieldwise vacuum occurs.

## 2. Removing the terminal weights

Use independent left lists $\eta_\lambda,\eta_\chi,\xi$
for the fine, auxiliary and terminal coordinates. First
work at $H=1$, and take $\Phi_0$ of
[independent sources (2)](overlap_independent_fine_tags_dec13.md)
**bd52858354b8feea035e0cf37c3842c9bbb785a3**.
Put

$$
 \begin{aligned}
 a_s&=\sqrt s\,\eta_\lambda+\sqrt x\,Q^T\xi,\qquad
 L_s=\Phi_0(a_s),\\
 Y_s&=\exp(s\eta_\lambda^T C^{-1}\eta_\lambda/2)L_s,\\
 T&=\eta_\lambda^T C^{-1} Q^T\xi,\qquad
 F_s^{\rm mix}=\exp(\sqrt{sx}\,T)Y_s,\\
 G_{\rm aux}&=\exp(-s\eta_\chi^T C^{-1}\eta_\chi/2).
 \end{aligned}
$$

The contact with $H=1$ uses
$\xi^T C^{-1}\xi/2$ because $x+(1-x)=1$ after
including the exact blocking noise of
[the original kernel §3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
Thus $F(s,W_t)$ is obtained from $G_{\rm aux}F_s^{\rm mix}$
by replacing $\xi$ by $H^{1/2}\xi$ and multiplying
by $G_t$. These operations on terminal tags are the
same at $s$ and at zero.

After division by $\|G_t\|_1$, the last map at one
charge pair of weight $h$ in $H$ has even matrix and
odd scalar

$$
 \frac1{\sqrt{1+h^2}}
       \begin{pmatrix}1&0\\ \pm h&h\end{pmatrix},
 \qquad \frac{\sqrt h}{\sqrt{1+h^2}} .
$$

Indeed $\xi_1\xi_2$ receives the product of the two
tag weights. The operator norm is at most $\sqrt2$
by the even Hilbert–Schmidt bound. At $h=1$ the
inverse has norm at most $\sqrt6$ by direct inversion.
The maps are even, so their tensor product costs
at most $2^{R/2}$ and its inverse at the test costs
at most $6^{R/2}$. This proves that it suffices to
estimate $\|G_{\rm aux}F_s^{\rm mix}-L_0\|_1$. The zero-fine
coefficient of $F_s^{\rm mix}$ is exactly $L_0$, with
$\|L_0\|_1=p_*$ by
[exterior marks (1)–(3)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
Orthogonality gives

$$
 \|G_{\rm aux}F_s^{\rm mix}-L_0\|_1^2=
  (1+s^2)^{6V}\|F_s^{\rm mix}-L_0\|_1^2
       +[(1+s^2)^{6V}-1]p_*^2 .                                   \tag{2}
$$

The first factor is between one and $e^{6C_0}$,
and the bracket between $6Vs^2$ and $6e^{6C_0}Vs^2$.

## 3. The pure fine contact without a radius loss

The rectangular identity of exterior marks gives
$\|L_s\|_1=p_+$ by combining the two tag lists in
$a_s$ in the completed transported frame. Their
squared weights add to $s1+xP$ there. Consequently
$\|L_s-L_0\|_1=A$. We claim

$$
             p_+^2\le\|Y_s\|_1^2
                       \le (1+s^2)^{6V}p_+^2 .                      \tag{3}
$$

First take $D$ invertible. With
$D^{-1}-1$ anti-Hermitian, the quadratic of $L_s$
before the combined right charge factor is
$Y=\binom{\sqrt s\,1}{\sqrt x\,Q}(D^{-1}-1)
                       (\sqrt s\,1,\sqrt x\,Q^T)$.
The pure fine contact adds $U=\operatorname{diag}(s1,0)$.
By joint contact §3 the fourth power of the norm
ratio is $\det(1+D_0^\dagger D_0)$ with
$D_0=U^{1/2}(1+Y)^{-1}U^{1/2}$. Its rank is at
most $12V$ and its norm at most $s$ by anti-Hermiticity.
This proves (3). On a singular field use
$D_\theta=(1+e^{i\theta}(2D-1))/2$ through invertible
angles. The same comparison between $Y_s$ and $L_s$
holds by the circle and charge relations. Pass to
zero angle in both undivided polynomials before
identifying the latter norm with $p_+$.

Since $Y_s$ also has zero-fine coefficient $L_0$,
subtraction of $p_*^2$ in (3) gives

$$
                A\le\|Y_s-L_0\|_1\le C(A+J).                        \tag{4}
$$

## 4. Why the mixed contact cannot cancel in the first fine degree

For real $t$, $\|\exp(t\sqrt{sx}\,T)L_s\|_1^2$ is even
in $t$. Indeed on an invertible field the contact
before the right charge factor is now
$t\sqrt{sx}\begin{pmatrix}0&Q^T\\Q&0\end{pmatrix}$.
This is Hermitian. Changing its sign takes the sum
with $Y$ to minus its adjoint, leaving all singular
values unchanged. Apply the skew norm determinant in
joint contact (3) and then the same angular limit on
singular fields. Positivity of this off-diagonal contact
is unnecessary.

Each degree $j$ in $\eta_\lambda$ carries $s^{j/2}$
and has squared norm contributing only the power $s^j$.
Extract the coefficient of $s$ in the even identity.
The degree-one cross term is zero in the real part.
The pure fine contact starts in degree two. Thus with
$[\,\cdot\,]_1$ here extracting one fine tag,

$$
       \|[F_s^{\rm mix}]_1\|_1^2
          =\|[L_s]_1\|_1^2+sx\,\|T L_0\|_1^2 .
$$

Since $C^{-1}Q^T$ has orthonormal columns, the last
squared norm before $sx$ is the sum over terminal
slots $i$ of $\|\xi_i L_0\|_1^2$. Each degree $j$
in $\xi$ contributes $2R-j$ times its squared
coefficient norm. Differentiating
$\|L_0\|_1^2=p(xP)^2$ in $x$ therefore gives

$$
              \sqrt{sx}\,\|T L_0\|_1=B
                      \le\|F_s^{\rm mix}-L_0\|_1 .                            \tag{5}
$$

Wedge multiplication by $T$ has norm at most $2R$
by writing it as the sum of those $2R$ products of
unit linear forms. Hence both $\exp(\pm\sqrt{sx}\,T)$
have bounded operator norms, and their differences
from the identity applied to $L_0$ have norms at
most $C_R B$ by integration of their derivatives.
Using $F_s^{\rm mix}=\exp(\sqrt{sx}\,T)Y_s$ in both directions,

$$
 \begin{aligned}
 \|F_s^{\rm mix}-L_0\|_1&\le C_R(\|Y_s-L_0\|_1+B),\\
 \|Y_s-L_0\|_1&\le C_R(\|F_s^{\rm mix}-L_0\|_1+B).
 \end{aligned}
$$

Equations (2), (4) and (5) prove (1), including
every deficient rank. The same two-sided comparison
holds after integration in the massless vacuum units
because (1) holds before the integral. It leaves the
size of the three scalar integrals to be determined.

[Exact checks](check_overlap_fine_increment_dec14.py)
compare the ordered Pfaffian coefficients, mixed-term
sign, empty coordinates, contact bounds and forced sectors.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
