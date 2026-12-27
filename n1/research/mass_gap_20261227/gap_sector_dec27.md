# A sector mass gap conditional on one nonzero chiral two-point function

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6.
Input main **387424cb8646ff0d0a29a94401ec3675a5fa11a5**.
The construction score is independent of this question by
[workflow §1](../../milestones/workflow.md). No grade action.

**Theorem at the scope of the cited construction.** Assume the common
four-axis antiperiodic massless adjoint-overlap construction, its graded
reflection, energy, local field, symmetry, short-distance and sector statements
specified in [Descent](gap_separated_descent_dec27.md), including their
cited November inputs. Take the zero energy density subsequences specified
there. Assume in addition that for one separated pair the chiral bilinear
$\varphi=\mathsf M_+$ has
$$
               \xi=\omega_\infty(\varphi(x)\varphi(y))\ne0 .
 \tag{1}
$$
Then in almost every sector of [Sectors, Theorem 3](../overlap_adjoint_20261205/overlap_schedule_sectors_dec26.md)
there exists $d>0$ such that for the Hamiltonian $H$, spatial momentum
$\mathbf P$, unit vacuum $\Omega$ and $P_d=1_{[0,d]}(H)$,
$$
 P_d\mathcal H=\mathbb C\Omega,\qquad
 \operatorname{supp}(H,\mathbf P)\setminus\{0\}
  \ \subseteq\ \{p:p^0\ge0,\ (p^0)^2-|\mathbf p|^2\ge d^2\} .
 \tag{2}
$$
Here support means the support of the joint spectral resolution.
No uniformity of $d$ over sectors is asserted.
Equation (1) is open. A proof of (2) with that assumption removed
would require a further argument.

The [uniform separation proof](gap_curl_locality_dec27.md) replaces the
use of local von Neumann algebras in Xu D.2–D.3.
The following checks the projection, normalization and final iteration of
[Kai Xu, arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), §§6–7
and Appendices D.1 and E, source lines 1058–1192, 1893–1942 and 2129–2245,
with the actual physical variations.

## 1. The two hook components

Use the spin frames and the constant $\mathfrak c$ of Descent §1.
In [Algebra (5), (17), (21)](../overlap_adjoint_20261205/overlap_supercharge_algebra_dec25.md)
the Euclidean axial current $R_\mu$ has improvements
$\mathcal C^1_{\mu\nu}=\partial_\nu R_\mu-\delta_{\mu\nu}\partial\cdot R$
and $\mathcal C^3=*dR$, with the Euclidean Hodge star and the same
orientation sign $\varsigma$ as there. The star on the two-form
component with equal dotted indices has eigenvalue $\varsigma$.
Indeed its coefficient in $\tfrac12\mathcal C^1+\tfrac{\varsigma}4
\mathcal C^3$ has to vanish by (21). The opposite component has
eigenvalue $-\varsigma$.

For the chosen dotted polarization, $p_\alpha=\partial_{\alpha+}$, set
$C=p_1 a_{2+}-p_2 a_{1+}$ as in Curl. The stress tensor is $\Theta$.
The mixed variation in (17) and the descendant normalization in Descent (2)
give, with $\alpha$ free,
$$
 \begin{aligned}
 \frac{2\bar r\epsilon_{-+}}{3}\mathsf Q_\alpha C
 &=p_1\big(\Theta-\tfrac12\mathcal C^1+\tfrac{\varsigma}4\mathcal C^3\big)_{2+,\alpha+}
   -p_2\big(\Theta-\tfrac12\mathcal C^1+\tfrac{\varsigma}4\mathcal C^3\big)_{1+,\alpha+}\\
 &=p_1\Theta_{2+,\alpha+}-p_2\Theta_{1+,\alpha+}
       -\tfrac34 p_\alpha(p_1R_{2+}-p_2R_{1+}) .
 \end{aligned} \tag{3}
$$
The metric term vanishes since both dotted slots are $+$.
The two contributions to the last coefficient are $-1/2$ and
$(\varsigma/4)(-\varsigma)$. For the opposite polarization the
coefficients are $1/2$ and $(\varsigma/4)\varsigma$.
The opposite curl has exactly the adjoint bounds. The highest-spin
part of $\bar J$ at dimension $7/2$ has multiplicity one and its
conjugate representation is the highest-spin part of $J$, also of
multiplicity one by Algebra, Theorem 2, Step 1 and
[Symmetry, Theorem 3](../overlap_adjoint_20261205/overlap_schedule_symmetry_dec26.md).
The adjoint intertwines conjugate Lorentz types by
[Operators §6](../overlap_adjoint_20261205/overlap_schedule_operators_dec26.md).
It is invertible on fields. The skew derivative contraction becomes
the corresponding opposite contraction. Only these extreme current
parts occur.

Let $\Pi$ antisymmetrize the first two covariant slots with factor
$1/2$, removing their three-form part and metric trace with the last
slot. The Euclidean tensor to continue is
$$
 D_{\lambda\mu\nu}
   =\Pi\left(\partial_\lambda\Theta_{\mu\nu}
              -\tfrac{3\varsigma}{8}\partial_\nu\mathcal C^3_{\lambda\mu}\right).
 \tag{4}
$$
Indeed the difference of the $1+,2+,\alpha+$ and $2+,1+,\alpha+$
components kills the three-form and traces, and multiplies the
second term by $2\varsigma$ relative to
$p_\alpha(p_1 R_{2+}-p_2R_{1+})$. The same difference in the
opposite chirality multiplies it by $-2\varsigma$.
These components and their polarizations exhaust $\Pi$.
The first two antisymmetric slots give a self-dual and an anti-self-dual
spin one. Tensoring each with a vector gives a spin $3/2$ and a spin
$1/2$ on the respective side. Removing the trace and three-form
removes the two vector copies. Thus the remaining
$(1/2,3/2)$ and $(3/2,1/2)$ each have eight components.

Continue covariant slots by the real-time prescription of
[Stress (2)](../overlap_adjoint_20261205/overlap_stress_generators_dec26.md).
A slot $4$ acquires $-\mathrm i$ to become a lower time slot, and
spatial slots are unchanged. This gives $\partial_t=-\mathrm i\partial_4$
and $T_{00}=-\Theta_{44},\, T_{0j}=-\mathrm i\Theta_{4j},\,T_{jk}=\Theta_{jk}$
with metric $g$ of signature $+---$. The trace projection is unchanged,
since the continued Euclidean metric is $-g$. With orientations
$\epsilon_{1234}=\epsilon_{0123}=1$ the continued $\mathcal C^3$
is $\mathrm i *_g dR$ for the continued one-form. For example its
$01$ component is $\mathrm i(\partial_2 R_3-\partial_3 R_2)$ and
its $12$ component is $\partial_3R_4-\mathrm i\partial_tR_3$ in the
original axial components. One may take the Hermitian part of this
entire continued tensor on real tests. The stress part is unchanged
and the improvement is still the dual of an exact two-form, with
its fixed coefficient inside. Use this Hermitian tensor below.
No choice of axial phase is needed.

For the maximum $B(E)$ of $\|P_E D_I(0)P_E\|$ over components $I$,
(3)–(4), the charge bound and Uniform separation (1), (9) prove
$$
 \lim_{E\downarrow0}\frac{B(E)}{E^5}=0,\qquad
 \max_I\|P_E (D_I)_{\le t}P_E\|\le c E^{7/2}t^{3/2},
                     \quad 0<t\le E\le E_* .
 \tag{5}
$$
The smooth low cutoff sums smaller dyadic shells. No atom is lost
since every component is a derivative of a polynomially bounded form.
Here $E_*>0$ is a sufficiently small sector energy.

## 2. The local translation test on the full domain

For a translation vector $a$ use Xu E.1's smooth step $\theta$, zero
below $-1$ and one above $1$. For this calculation $R$ is a length,
$B_{\alpha\beta},C_{\alpha\beta\gamma}$ are test tensors, and the
Greek slots are spacetime components. Let $x^2=g_{\mu\nu}x^\mu x^\nu$.
Put
$$
 \begin{aligned}
 V_\mu &= x^2 a_\mu\theta(t/R)/6,\qquad
 B_{\alpha\beta}=\partial_\alpha V_\beta-\partial_\beta V_\alpha,\qquad
 w_\beta=\partial^\alpha B_{\alpha\beta},\\
 C_{\alpha\beta\gamma}
 &=\tfrac12(3\partial_\gamma B_{\alpha\beta}
      -g_{\alpha\gamma}w_\beta+g_{\beta\gamma}w_\alpha).
 \end{aligned}
$$
Here $\partial^\mu=g^{\mu\nu}\partial_\nu$. Above the step,
$B_{\alpha\beta}=(x_\alpha a_\beta-x_\beta a_\alpha)/3$,
$w_\beta=a_\beta$ and $C=0$. Below the step all vanish. Since
$dB=0$ and $\partial^\alpha w_\alpha=0$,
$$
 \begin{aligned}
 g^{\alpha\gamma}C_{\alpha\beta\gamma}
      &=(3-4+1)w_\beta/2=0,\qquad C_{[\alpha\beta\gamma]}=0,\\
 \partial^\alpha C_{\alpha\beta\gamma}&=\partial_\gamma w_\beta,\qquad
 \partial^\gamma C_{\alpha\beta\gamma}
    =\partial_\alpha w_\beta-\partial_\beta w_\alpha .
 \end{aligned} \tag{6}
$$
For $\chi_R=\chi(\mathbf x/R)$ with $\chi=1$ on $|\mathbf x|\le2$
and zero on $|\mathbf x|\ge3$, use
$$
                     L_R(a)=-\int d^4x\,\chi_R C^{\alpha\beta\gamma}
                                             D_{\alpha\beta\gamma}.
$$
The test is a fixed compact smooth function of $x/R$. In a commutator
with a fixed compact local product $A$, the differentiated spatial
cutoffs are spacelike for large $R$. By (6) the axial contribution
reduces to integrals of $\chi_R\,dw\wedge dR_{\rm axial}$, where
$R_{\rm axial}$ denotes the axial one-form to distinguish it from
the length. These equal $-\int d\chi_R\wedge dw\wedge R_{\rm axial}$
after integration. They have zero commutator since $dw$ is supported
in $|t|\le R$. The stress term becomes
$\int \chi_R(\partial^\gamma w^\beta)T_{\beta\gamma}\,d^4x$.
Replace $w$ by $a\theta(t/R)$ since their difference is compact in time,
and integrate by parts using stress conservation. Again the spatial
boundary commutes. This leaves a stress charge with time integral one.

For the full polynomial algebra this charge acts by translation.
Indeed take the smeared supercurrent $J_{4\alpha}$ with that time
profile and cutoff. [Operators (8)–(9)](../overlap_adjoint_20261205/overlap_schedule_operators_dec26.md)
applies both to $A$ and to its opposite charge variation, which is
local with the same support. Graded Jacobi therefore identifies the
commutator of the mixed anticommutator with the commutator of the
global mixed bracket. [Stress (9)](../overlap_adjoint_20261205/overlap_stress_generators_dec26.md)
is a field identity by Algebra (17), Symmetry and Operators (8).
Both improvements at time index four are spatial divergences, so
their cutoffs commute with $A$. The invertible spin-vector bridge
and $\mathfrak c\ne0$ give all four components. This argument uses
the local charges on the full domain, independently of whether
a smaller current subalgebra is cyclic in the sector. In particular
$$
 [L_R(e_0),A]=[H,A],\qquad i[L_R(e_0),A]=\partial_t A ,
 \tag{7}
$$
where $e_0$ is the future unit time vector. Spatial translations
give the corresponding derivatives with the signs of
$U(x)=e^{\mathrm i(tH-\mathbf x\cdot\mathbf P)}$.

## 3. Shrinking bands

In this paragraph $e>0$ is Xu's initial energy cutoff, distinct from
the zero vacuum energy density. Write $G(E)$ for the maximum norm of
the four first derivatives of the components compressed to $P_E$.
For $0<t\le E$, sum (5) below $t$ and divide by a nonvanishing
derivative component on a finite cover above $t$. The geometric
sum of inverse radii costs $c/t$, so
$$
 B(E)\le cE^{7/2}t^{3/2}+cG(E)/t,\qquad
 B(E)/E^5\le c\big(G(E)/E^6\big)^{3/5}.
 \tag{8}
$$
For the second bound take $t/E=(G(E)/E^6)^{2/5}$ when the ratio
is in $(0,1]$, let $t$ decrease to zero for zero derivative, and
use boundedness in (5) for larger ratios.

For $n\ge0$ set as in Xu E.2
$$
 E_n=\tfrac e2(1+2^{-n}),\quad h_n=E_n-E_{n+1}=e2^{-n-2},
 \quad R_n=L\,2^{2n}/e,\quad b_n=B(E_n)/e^5,\qquad L\ge4 .
$$
Apply (7) and its spatial counterparts to $D_I$ between energies
at most $E_{n+1}$. First use a compact approximate identity of
unit $L^1$ norm in a fixed ball so the same $R_n$ works by choosing
$e$ small. Below $E_n$ the intermediate states cost at most
$cR_n^4 B(E_n)^2$. Between $E_n$ and $2e$, the test of $L_{R_n}$
can be cut to transfers of modulus at least $h_n/2$ in time,
unchanged for modulus at least $h_n$. Its inverse-transform $L^1$
norm is bounded by $c_N R_n^4(R_nh_n)^{-N}$ for every $N$, by
dilation and the Schwartz bounds on the Fourier transform and its
first six derivatives. On the interval $[2^\ell e,2^{\ell+1}e]$
with $\ell\ge1$ use $2^{\ell-1}e$ in place of $h_n$. By (5)
and polynomial energy bounds $B(2^{\ell+1}e)\le c e^5 2^{m(\ell+1)}$
for some $m\ge5$ uniformly for small $e$. The sum converges for
$N>2m$. The same bounds give the point limit, since the mollifier
converges uniformly as a multiplier on each fixed band by bounded
translation generators. With $R_nh_n=L2^{n-2}$ we get
$$
 \begin{aligned}
 G(E_{n+1})/e^6&\le c L^4 2^{8n} b_n^2+
                         c_N L^{4-N}2^{(8-N)n},\\
 b_{n+1}&\le cL^{12/5}2^{24n/5}b_n^{6/5}
                      + c_N L^{(12-3N)/5}2^{(24-3N)n/5}.
 \end{aligned} \tag{9}
$$
Choose $N>\max(55,2m)$. Under
$b_n\le c_0 L^{-12}2^{-25n}$ the ratios of the last two terms
to $c_0 L^{-12}2^{-25(n+1)}$ are bounded respectively by
$$
 c\,2^{25}c_0^{1/5} 2^{-n/5},\qquad
 c_N\,2^{25}c_0^{-1} L^{(72-3N)/5}2^{(149-3N)n/5}.
$$
Choose $c_0$ small, then $L$ large to bound each by $1/2$.
Choose $e$ last by the first limit in (5) so the $n=0$ bound holds.
It follows that $B(e/2)=0$ by monotonicity. In particular every term of $L_R(a)$ and its adjoint vanishes when compressed
on both sides to $P_{e/2}$.

Take $d=e/4$. Now $L_R(e_0)P_d$ has transfer at least $e/4$
in energy. The high-band sum just proved, with this fixed gap and
$R\to\infty$, gives $\|L_R(e_0)P_d\|+\|L_R(e_0)^*P_d\|\to0$.
For $\psi=P_d\psi$ and each compact local product $A$,
$$
 \langle H\psi,A\Omega\rangle
   =\langle L_R(e_0)^*\psi,A\Omega\rangle
      -\langle A^*\psi,L_R(e_0)\Omega\rangle\ \longrightarrow\ 0 .
$$
Use density, the spectrum condition and uniqueness of the invariant
vector. This gives the first statement of (2). The joint support is
Lorentz invariant. A timelike vector of invariant mass strictly below
$d$ boosts to a rest energy in $(0,d)$, and a nonzero null vector
boosts into that interval as well. Both are excluded. This proves (2).

The [Lean calculations](../mass_gap_formal_20261227/README.md) verify
parts of the conditional deduction. The analytic argument here is a
written proof and uses (1) as an additional hypothesis.
