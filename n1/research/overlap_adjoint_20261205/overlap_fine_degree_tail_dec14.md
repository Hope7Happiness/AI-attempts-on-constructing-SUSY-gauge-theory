# Absolute tails in the number of independent fine overlap tags

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 14 December 2026, Los Angeles.
Input main **931973c526b68b15ff9ca0e1f7536ecf4df09fd9**.

## 1. The full increment and every higher tail

Li Botao and ChatGPT GPT-6.2 proposed the
[full increment](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7690752824)
and a [fixed total degree improvement](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7692057633).
Here we retain the original tag radius, remove the logarithmic
loss and control every fine degree threshold simultaneously
through the calibrated endpoint.

Keep the [fine increment §§1–2](overlap_fine_increment_dec14.md)
**ba30cc1a942e39e8998ca94dd7765e696ee681a3**.
Use the full thermal adjoint half overlap, periodic links and
spatial spin, antiperiodic spin time, smooth collar $d\mu_\beta$,
positive Majorana exponent and original auxiliary divisor.
Take $N=32b$, $b=3^i$, $V=N^4$ and $\beta/\log N$ in a
compact positive interval. Set $x=x_b=2/(b+1)$,
$\eta=\beta^{-1/220}$. Take $k$ tested terminal sites with
$1\le k\le32^4$, $2R=12k$ coordinates and original transported
coisometry $Q$. Write $P=Q^TQ$. For the positive untagged
mass polynomial $p(M)$ put $Z_m=\int p(m1)\,d\mu_\beta$.

Use [calibrated sea (1),(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**.
At its homogeneous mean mass degree one the mass is
$m_0=xu$, $0<u\le C/N$, $Z_{m_0}\le 2Z_0$, $Vm_0^2\le C$.
At **physical mass zero** use the undivided polynomial
$F(s,W_t)$ with independent tags of weight $\sqrt s$
on every fine gluino and auxiliary coordinate. Use arbitrary
finite real terminal weights $W_t$ constant on each charge
pair, and the terminal contact Gaussian $G_t$ at these
weights. Signs are isometries on the terminal tags.
Let $[\,\cdot\,]_{\rm fine\ge j}$ retain all coefficients
containing at least $j$ tags from the two fine lists.
The Hilbert norm $\|\cdot\|_1$ uses every coefficient slot.

Uniformly for $0\le s\le m_0$, $r=s/m_0$, all integers
$j\ge1$ and all sufficiently large $N$,

$$
 \boxed{\displaystyle
 \frac1{Z_0}\int\sup_{W_t}
 \frac{\|[F(s,W_t)]_{\rm fine\ge j}\|_1}{\|G_t\|_1}\,d\mu_\beta
 \le C_R\eta u^{-R} r^{j/2}
 \begin{cases}
 1 & j\text{ even},\\
 \sqrt u+\sqrt r & j\text{ odd}.
 \end{cases}}                                                        \tag{1}
$$

Thus for $0<\rho\le1$, the right side is at most
$2C_R\eta\rho^{j/2}$ at the following weights,

$$
 s=
 \begin{cases}
 m_0\rho u^{(2R-1)/j} & j\text{ odd},\quad j\le2R-1,\\
 m_0\rho u^{2R/j} & \text{otherwise}.
 \end{cases}                                                         \tag{2}
$$

In the first case $r\le u$. At $j=1$ the projection is the
exact difference $F(s,W_t)-F(0,W_t)$ on the same tag list
and $s=x\rho u^{2R}$. If the terminal weights are bounded,
$\|G_t\|_1$ is bounded independently of $N$.

There is also a simultaneous estimate with a total degree
cap. For any integer $a\ge1$ and $1\le j\le 2a$ put
$d=\min(2R,2a-j)$. Then

$$
 \boxed{\displaystyle
 \frac1{Z_0}\int\sup_{W_t}
 \frac{\|[F(s,W_t)]_{\rm fine\ge j,\ total\le 2a}\|_1}
      {\|G_t\|_1}\,d\mu_\beta
 \le C_R r^{j/2} u^{-d/2}
 \begin{cases}
  1 & d=0,\\
  \sqrt\eta & 1\le d\le R,\\
  \eta & R<d\le2R .
 \end{cases}}                                                        \tag{3}
$$

For $d>0$ take $s=m_0\rho u^{d/j}$ to cancel $u^{-d/2}$.
In particular for $1\le a\le R$ the whole increment through
total degree $2a$ costs at most $C_R\sqrt{\rho\eta}$ at
$s=x\rho u^{2a}$. When $2a-1>R$ the cost is at most
$C_R\sqrt\rho\,\eta$. Both (1) and (3) hold without a
bound on the massless terminal normalization.

## 2. A homogeneous estimate before separating any degrees

In the completed transported frame of
[mass marks §1](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**, keep the
tested sites first. Write

$$
 H_U(v,t)=p(x[vP+t(1-P)])
   =\sum_{A,B\ {\rm mass\ degrees}}h_{AB}(U)v^A t^B,
 \qquad H_{AB}=h_{AB}u^{A+B}.
$$

The coefficients are nonnegative, $A\le R$, $A+B$ even.
Here $A$ counts marked charge pairs on the tested rows
and $B$ counts all other pairs. At each gauge field put
$H=H_U(u,u)$ and $H_+=H-H_U(0,u)$. We need

$$
 \frac1{Z_0}\int H\,d\mu_\beta\le2,\qquad
 \frac1{Z_0}\int H_+\,d\mu_\beta\le C\eta .                          \tag{4}
$$

Indeed the first integral is $Z_{m_0}/Z_0$. For the second,
the event $A>0$ is contained in the corresponding event on
the whole grid. At total mass degree $2i>0$, the conditional
expected fraction of marks on that grid is the mean of
$\operatorname{Tr}(A_i\overline P_b)$ by
[susceptibility §1](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**,
using signed translations in calibrated sea §2.
Here $A_i$ is positive of trace one and $\overline P_b$
is the grid projection averaged over fine origins.
Through the free mean count $j_{\rm f}(1/2)$ use
[volume rank (1)](overlap_volume_rank_dec13.md)
**55884609990dfe3dfe62478a9a47fd568ad95941**
at rank one and width $b$ under precisely these coefficient
laws. It gives
$\mathbb E\|\overline P_b\|\le 12\cdot32^4 C\eta$.
Above that count the fraction is bounded by
$6\cdot32^4/(2i)\le C/V$ since $j_{\rm f}(1/2)\ge cV$.
At zero count there is no mark. Multiplication by the count
and averaging now costs just its calibrated mean one.
This proves (4) by $\Pr(A>0)\le\mathbb E A$.

## 3. Terminal coefficients before the contacts

Use $L_{m_0}=\Phi_0(\sqrt{m_0}\eta_\lambda+\sqrt x\,Q^T\xi)$
from fine increment §2, with fine gluino tags $\eta_\lambda$
and terminal tags $\xi$. In this expression alone replace
$\xi$ by $\sqrt z\,\xi$ for $z\ge0$. The rectangular identity
of [exterior marks (3)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905** gives

$$
 \begin{aligned}
 \sum_{\substack{0\le h\le2R\\{\rm terminal\ degrees}}}
   z^h\|[L_{m_0}]_{\rm terminal=h}\|_1^2
 &= H_U(u+z,u)^2\\
 &=\left[\sum_{A,B\ {\rm mass\ degrees}}
                H_{AB}(1+z/u)^A\right]^2 .
 \end{aligned}                                                       \tag{5}
$$

Indeed the two lists have combined squared weight
$m_0 1+xzP$. No inverse at zero mass is used.

At $h=0$ the norm is $H$. For $1\le h\le R$ at least
one of the two factors has $A>0$. For $R<h\le2R$
both do. Since $\binom{A+A'}h\le 2^{2R}$, the squared
norm at $h>0$ is at most

$$
 2^{2R}u^{-h}
 \begin{cases}
 2 H H_+ & h\le R,\\
 H_+^2   & h>R .
 \end{cases}
$$

Apply (4) and integral Cauchy–Schwarz to the **summed**
functions $H,H_+$. The integrated norm in $Z_0$ units
is bounded by

$$
 C_R u^{-h/2}
 \begin{cases}
 1 & h=0,\\
 \sqrt\eta & 1\le h\le R,\\
 \eta & R<h\le2R .
 \end{cases}                                                         \tag{6}
$$

There is no factor counting the possible values of $B$.

## 4. Parity and the complete contact map

By [fine contact by degree (1)](overlap_fine_contact_by_degree_dec14.md)
**85bfbd301c96ba4174d3cd6c305c8ab2b0146cfc** at $h\le2R$
the pure fine contact taking $L_{m_0}$ to $Y_{m_0}$
costs at most
$\exp[3Vm_0^2+m_0(h+\sqrt{12Vh})]\le C_R$
on the whole terminal degree $h$. The fine degree parity
there equals that of $h$ because total degree is even.
For large $N$ we have $u\le\eta\le1$, so the bounds
in (6) are nondecreasing in $h$. Sum up to $2R$
for even parity and $2R-1$ for odd parity.
Both indices exceed $R$. The resulting costs are
$C_R\eta u^{-R}$ and $C_R\eta u^{-R+1/2}$ respectively.

Use the mixed contact $\exp(\sqrt{m_0 x}\,T)$ of fine
increment §2. The multiplier $T$ has norm at most $2R$
and adds one tag of each kind. The even part has bounded
operator norm and the odd part costs at most
$C_R\sqrt{m_0 x}=C_R x\sqrt u\le C_R\sqrt u$.
Thus both parity estimates survive. The auxiliary
factor contains only even fine degrees and multiplies
norms by $(1+m_0^2)^{3V}\le e^{3Vm_0^2}$.
Finally the terminal map divided by $\|G_t\|_1$
has norm at most $2^{R/2}$, preserves fine degree and
never lowers terminal degree, uniformly even at zero
weights. These bounds hold before taking the supremum.

Changing $m_0$ to $s$ in the **tag weights** multiplies
each fine degree $f$ by $r^{f/2}$. By orthogonality
the tail starting at $j$ costs at most $r^{j/2}$ on
the parity of $j$ and $r^{(j+1)/2}$ on the other one.
This proves (1). For (3) the retained outputs have at
most $d$ terminal tags. All contact operations preserve
or raise terminal degree, so use only the inputs through
$d$ in (6), now without splitting parity. Their summed
cost is bounded by $2R+1$ times the last bound. Apply
the same contacts and the common factor $r^{j/2}$.

As one consequence with a growing threshold, fix
$0<\gamma<1$ and $s=\gamma m_0$. At
$j\ge 2R\log(1/u)/\log(1/\gamma)$ the entire tail is
bounded by $2C_R\eta$. The lower bound on $u$ in
calibrated sea §2 places this threshold below
$C_{R,\gamma}V\beta^{-221/220}$ for large $N$.
Control of the shorter degrees at this weight, the
unweighted physical sources and the original absolute
terminal normalization remains open.

[Exact checks](check_overlap_fine_degree_tail_dec14.py)
test the coefficient bounds, parity, terminal filtration,
orthogonal rescaling and all weight choices in (2)–(3).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
