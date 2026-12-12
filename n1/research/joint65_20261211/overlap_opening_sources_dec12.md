# Terminal source moments and massless currents through an isolated neutral pole

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap, C14 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **7cd04130c4fd087b984ac7ce257df1064d7c31ed**.
[Joint pole estimate](overlap_joint_density_dec12.md)
**94f3290154bde3e3619629f5fb4b4d5aaca987a5**.
[Integrated cofactor](overlap_joint_opening_dec12.md)
**8fd794c10f6d744f8e3f2ab701c40142143b191a**.

## 1. The full terminal algebra

Keep [the original law and conditions (1)](overlap_joint_opening_dec12.md).
Thus $P$ is the lowest neutral quartet, $G$ the hard inverse,
$u,w$ two unit vectors in the opposite chiral lines,
$p_h$ the undivided hard product and $p_0=p_h\sigma^2$.
With $V=N^4$, $L=\lfloor V^{1/8}\rfloor$ write
$s_*=\sqrt L/(\beta V)$. At $b=N/32$ use the actual transported
physical coisometry $Q_b$ of terminal complex rank $r=12\cdot32^4$.
Let $d_+,d_-$ be the norms of $Q_b u,Q_b w$, respectively.
In the [terminal top coefficient](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
keep the positive exponent and its contact,

$$
 T_b=c_b^{r/2}\operatorname{Pf}\big(C[D+(bc_b)^{-1}Q_b^*Q_b]\big),
                    \qquad c_b=(1-b^{-1})/2.
$$

Let $\mathcal T$ be the class (1) of the cofactor proof,
allowing any $\sigma$ for a specified reducing lowest quartet
and adding just

$$
     \|Q_bGQ_b^*\|\le C_0 N,\qquad
     d_+d_-\le C_0 N\max(\sigma,s_*)                                 \tag{1}
$$

with $C_0$ fixed. At degeneracy use the union over qualifying
quartets. At $\sigma\le V^{-3/4}$ the low plane is unique
for large $N$ by the hard Hilbert–Schmidt bound.
For $R\ge1$ and $1\le p<3$,

$$
 \boxed{\begin{aligned}
  \mathbb P_0(\mathcal T,\ T_b>R p_0)&\le C R^{-3},\\
  Z_0^{-1}\int_{\mathcal T\cap\{T_b>R p_0\}} T_b\,d\mu_\beta
                                           &\le C R^{-2},\\
  \mathbb E_0[\mathbf1_{\mathcal T}(T_b/p_0)^p]
                                           &\le 1+ C p/(3-p).
 \end{aligned}}                                                       \tag{2}
$$

In particular the physical visibility allowed at a pole
has increased by $\sqrt L$ over the
[previous criterion (1)](../overlap_adjoint_20261205/neutral_quartet_terminal_visibility.md).
All bounds are in the original vacuum units. There is no
renormalization by the probability of the selected class.

Indeed for $\sigma>0$ the contact identity and the rank-four
calculation of (4) in that criterion give

$$
   T_b/p_0\le C[1+(2/(b+1))^2 d_+^2d_-^2(\sigma^{-2}-1)]
                \le C'[1+(s_*/\sigma)^2].
$$

The only hard contribution to the skew matrix after subtracting
the contact is $2 Q_b[G-(1-P)]Q_b^*/(b+1)$, bounded by (1).
The low contribution has at most four nonzero singular values,
each equal to $2d_+d_-\sqrt{\sigma^{-2}-1}/(b+1)$ by the
quaternionic chiral block. The determinant to power one
half thus costs at most the stated quadratic factor, including
if one image vanishes. At $\sigma=0$ the first line of
[the joint tail (1)](overlap_joint_density_dec12.md) gives
zero integrated $p_h$ by $s\downarrow0$ at fixed sufficiently
large $N$. On this set $p_h>0$, hence its gauge measure is
zero, including for the undivided terminal integral.

For large $R$ the indicated event in the vacuum requires
$\sigma\le C s_*/\sqrt R\le s_*< V^{-3/4}$. The second line
of the joint tail proves the first estimate of (2).
Increase the constant for bounded $R\ge1$. Integrating the
tail above $R$, including the boundary term $R$ times its
probability, proves the second. Integrating against
$pR^{p-1}$ proves the last. By the terminal word inequality
$|I_J|\le 2^r3^{r/2}T_b$, this controls **every** original
terminal coefficient on $\mathcal T$ against arbitrary
bounded gauge spectators, with the noise and all contact
subsets retained.

## 2. Two massless currents without any terminal visibility hypothesis

Return to the original full thermal massless vacuum.
Use [the current pair (1), (3), (4)](overlap_current_transport_dec12.md)
and write $A=\mathrm{chir}\,D$, $\Pi_h=\mathbf1_{\{|D|\le h\}}$
with $h=\beta^{-1/2}$. Each tested row $F_x$ represents the
full $S_\mu(x)/g$ in the specified direction with a unit
spin test. For another such row $F_y$ let

$$
  B_{xy}=-F_x\Pi_h A^{-1}\Pi_h\,\mathrm{chir}\, C^{-1}F_y^T .
$$

Here $C^{-1}$ is the inverse charge matrix and $B_{xy}$
is used only on invertible fields. The undivided pair
vanishes on all singular fields by nullity divisible by four.

Define the translation invariant set $\mathcal G_2$ as
the union of the following two classes in the invertible
locus, with $A_0$ fixed.

* $\|D^{-1}\|_{\rm HS}\le A_0\sqrt V$.
* A lowest quartet has $\|G\|_{\rm HS}\le A_0\sqrt V$.
  Only when $\sigma\le V^{-3/4}$ require also the full
  conditions (1) of the cofactor proof. For larger
  $\sigma$ no energy or chiral profile condition is needed.

With $\epsilon=1/100000$ and $\mathcal C_{\mu\nu}$ from (1)
of the current pair proof,

$$
 \boxed{\begin{aligned}
 \mathbb E_0[\mathbf1_{\mathcal G_2}|B_{xy}|]
    &\le C(\beta^{-\epsilon/2}+\beta^2/\sqrt L+\beta V^{-1/4}),\\
 \left\|\left\langle S_\mu(x)S_\nu(y)^T/g^2\right\rangle_0
       -\mathcal C_{\mu\nu}(x,y;0)
       -\mathbb E_0[\mathbf1_{\mathcal G_2^c}B_{xy}]\right\|
    &\longrightarrow0 .
 \end{aligned}}                                                       \tag{3}
$$

The last expression is read componentwise or between the
same spin tests. The estimates are uniform in the two sites,
including coincident arguments. No bound on the total
quadratic mass coefficient divided by $VZ_0$ is assumed.

To verify the first line, put
$Y_x=1+\sum_{f\ \mathrm{clover\ leaves\ at}\ x}X_f$ for
$X_f=\beta(1-\operatorname{tr}_{\mathbf2}U_f/2)$.
The original row satisfies $\|F_x\|^2\le C Y_x\le C'\beta$.
Use $\operatorname{tr}_x$ for the full twelve-slot site trace.
The [moment bound (5)](overlap_massless_marks_dec12.md) gives

$$
 \mathbb E_0(Y_xY_y\operatorname{tr}_y\Pi_h)
                                  \le C\beta^{-\epsilon}.
$$

Use the full inverse on the first class and $G$ on the
remaining second class. In the latter class the lowest
quartet is unique if the lowest singular value has
multiplicity four. For a higher multiplicity one can
instead use the full inverse throughout that part:
$\sigma^{-2}\le\|G\|_{\rm HS}^2$ and hence
$\|D^{-1}\|_{\rm HS}^2\le5 A_0^2 V$. No choice of a
noncovariant frame is needed. Translation including site
signs moving the seam shows that the vacuum mean of the
squared Hilbert–Schmidt norm at the $x$ end of these
inverse rows, restricted to their respective sets, is
bounded by $5A_0^2$. Indeed the mean equals the spatial
and temporal average and projecting to the soft modes
only decreases the total. As all the inverses here
commute with $|D|$, the block through the other endpoint
costs at most this local row norm times
$\sqrt{\operatorname{tr}_y\Pi_h}$. Cauchy–Schwarz gives
the $\beta^{-\epsilon/2}$ term.

For the remaining lowest quartet let $l_x=\operatorname{tr}_x P$.
Its contribution is at most $C\beta\sqrt{l_x l_y}/\sigma$.
Average over translations of the pair at fixed displacement.
At each field the spatial and temporal mean of
$\sqrt{l_x l_y}$ is at most $4/V$ since
$\sum_{x\ \mathrm{sites}} l_x=4$. For $\sigma>V^{-3/4}$
this costs at most $C\beta V^{-1/4}$. Otherwise apply
[the first inverse moment (3)](overlap_joint_opening_dec12.md)
at cost $C\beta^2/\sqrt L$. Translation is applied to
the nonnegative bound, so the antiperiodic signs cause
no change. This proves the first line of (3).
The hard and transported errors vanish by the cited
current pair comparison, since
$h+(1+\log\beta)^2/(\beta h)\to0$.

## 3. Four currents and the remaining positive mark

Use the original ordered $\mathcal W_0$ and the thermal
free comparison $\mathcal W_{0,\mathrm f}$ in
[the four-current proof (1)](overlap_four_currents_dec12.md).
Here change $h$ to $\beta^{-\epsilon/3}$ throughout
$\Pi_h$ and the marks. Define $\mathcal G_4$ by either
of the following tests.

* The field is invertible with
  $\max_x\|D^{-1}P_x\|_{\rm HS}^2\le\beta^{\epsilon/2}$,
  where $P_x$ projects to the twelve site slots.
* There is a unique neutral lowest quartet separated
  from the rest, $\max_x\|G P_x\|_{\rm HS}^2\le\beta^{\epsilon/2}$,
  and, for a fixed $0\le\gamma<1$,

$$
             V\sum_{x\ \mathrm{sites}} l_x^2\le C_1 L^\gamma .
$$

In this second test require (1) of the cofactor proof
only if $\sigma\le V^{-3/4}$. No terminal-row test
is used. In particular the only singular fields passing
are included in (1) there.

Let $M$ be the original positive mass cofactor matrix
of [the four-current proof (3)](overlap_four_currents_dec12.md),
equal to $p_0(|D|^{-2}-1)$ on invertible fields,
$p_2\mathbf1_{\ker D}$ at nullity four and zero at
larger nullity, $p_2=[m^2]\operatorname{Pf}(CD_m)$.
Set

$$
 b_{\rm rem}^2=\frac1{Z_0}\int_{\mathcal G_4^c}
       Y_x^2(\operatorname{tr}_x\Pi_h)
                     \operatorname{tr}_x(\Pi_h M)\,d\mu_\beta .
$$

It is independent of $x$. Then uniformly in all four
sites and spin components, including shared faces
and identical sites,

$$
 \boxed{
 |\mathcal W_0-\mathcal W_{0,\mathrm f}|
        \le o(1)+C(b_{\rm rem}+b_{\rm rem}^2).}                      \tag{4}
$$

For the proof, the squared soft line on the invertible
part of $\mathcal G_4$, keeping only the specified bounded
inverse columns in each test, costs at most

$$
 C\beta^{\epsilon/2}\mathbb E_0[Y_xY_y\operatorname{tr}_y\Pi_h]
                                  \le C\beta^{-\epsilon/2}
$$

by (6) of the four-current proof. Normality gives the
same bounds for the inverse rows. The square of the
remaining low quartet line is at most
$C\beta^2 l_x l_y/\sigma^2$. Its translation average on
the second class is at most
$C\beta^2 L^\gamma/(V\sigma)^2$ by Cauchy–Schwarz
and the displayed test. Above $V^{-3/4}$ this costs
$C\beta^2 L^\gamma V^{-1/2}$ in expectation. Below and
at that threshold it costs at most

$$
         C\beta^2 L^\gamma
                 \frac{1}{V^2 Z_0}\int_{\mathcal A}p_h\,d\mu_\beta
            \le C\beta^4 L^{\gamma-1}\longrightarrow0
$$

by the integrated cofactor estimate. Exact kernels in
$\mathcal G_4$ have zero gauge measure by §1.
On the remaining invertible fields the original
Cauchy–Schwarz calculation of §3 of the four-current
proof restricted by $\mathbf1_{\mathcal G_4^c}$ gives
squared soft line bound $C b_{\rm rem}^2$. Its hard
comparison (7) remains unrestricted. Thus the error on
one transported line has $L^2$ norm $o(1)+C b_{\rm rem}$.
Products of two such lines with the three original
pairing signs cost $o(1)+C(b_{\rm rem}+b_{\rm rem}^2)$
by the bounded transported second moments. On the
remaining singular set §4 there gives $C b_{\rm rem}^2$
directly by the complementary Pfaffian and Hölder.
The original common Gaussian comparison of §5 there
proves (4).

Equivalently, use the positive-mass reading (4) in the
four-current proof with the indicator $\mathbf1_{\mathcal G_4^c}$
in the one-mark numerator only. This gives precisely
$b_{\rm rem}^2$ since the field tests are translation
invariant. The zero-mark denominator is unchanged,
including the contribution of all invertible fields.

Equations (2)–(4) control the specified portions of the
original integrals. They do not show the remaining
neutral or charged terminal bound, vanishing of the
remaining current marks or convergence in physical
smearing norms.

[Finite checks](check_overlap_opening_sources_dec12.py)
cover the two threshold regimes, translated line estimates,
chiral compression, coincident sites and the remaining
one-mark formula.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
