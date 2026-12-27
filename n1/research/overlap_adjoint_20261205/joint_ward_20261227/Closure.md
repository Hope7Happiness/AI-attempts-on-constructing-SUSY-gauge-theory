# Off-shell closure of the current multiplet and its linear jet complex

This supplement identifies the law in [Multiplet](Multiplet.md) (M3), (M8) with the rational table used in [Descent](Descent.md) (D6)–(D8). We use the same centered stress lift, selected four-axis antiperiodic state, physical normalization and exterior conventions as in [Stress](Stress.md) and Multiplet. The algebraic assertion is
$$
 [Y_u,Y_t]=X_{\xi(u,t)}+Y_{\eta(u,t)}
$$
on the multiplet sources, the last bracket in (D1). It holds on free jets, including all stress orders in the prescribed frame extension. Both parameters are frozen on the left. On the right, substitute the entire parameter before taking any spatial derivative. The proof below can be read independently of the scalar reduction (M7), the alternative proof of closure in Multiplet §5 and the vanishing result (D5).

We write [Uc](../overlap_current_contacts_dec26.md) for Current contacts, [A](../overlap_supercharge_algebra_dec25.md) for Algebra, [Cw](../overlap_coinciding_ward_dec25.md) for Coinciding Ward, [N](../overlap_ward_numbers_dec26.md) for Ward numbers and [Pair](../overlap_schedule_pair_contact_dec27.md) for the comparison of current pairs. Equations with an M or D prefix retain the numbering of the companion papers. All computations below are finite identities over $\mathbb Q(i)$ or $\mathbb Q$. The analytic inputs of the cited papers remain hypotheses.

## 1. Physical coordinates and signs

### Frame and normalization

Number the axes $1,\ldots,4$ in formulas and $0,\ldots,3$ in the checker. Spin indices are $0,1$. For the three Pauli matrices in their usual order put
$$
 \gamma_k=\begin{pmatrix}0&-i\sigma_k\\ i\sigma_k&0\end{pmatrix},
 \quad \gamma_4=\begin{pmatrix}0&I\\ I&0\end{pmatrix},
 \quad C=\gamma_4\gamma_2,\quad b=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
Chiralities $s=0,1$ denote the undotted and dotted blocks. Thus
$$
 (\epsilon_0,\epsilon_1)=(-b,b),\qquad
 t^\mu=(\gamma_\mu C^{-1})_{01}=(i\sigma_3,I,-i\sigma_1,b)^\mu,
 \qquad \mathsf S_{\mu\nu}=[\gamma_\mu,\gamma_\nu]/4,
$$
where $\epsilon_s$ is the $s$ block of $C^{-1}$. These conventions run from [the Clifford matrices](../check_overlap_composite_step_dec25.py) through [the separated current](../check_overlap_supercurrent_separated_dec25.py), [the charge action](../check_overlap_supercharge_action_dec25.py) and [the coinciding tensors](../check_overlap_coinciding_ward_dec25.py) to [the contact checker](../check_overlap_current_contacts_dec26.py). The latter uses $\varsigma=+1$ and $a=1$.

Write $V^\mu_i=t^\mu_{\alpha\dot\alpha}$ for $i=2\alpha+\dot\alpha$, $G=b\otimes b/2$, $B^\mu_i=\sum_k V^\mu_kG_{ki}=\overline{V^\mu_i}/2$. Then
$\sum_i B^\mu_iV^\nu_i=\delta^{\mu\nu}$ and $\sum_\mu B^\mu_iV^\mu_j=\delta_{ij}$.
Apply $V$ to every vector and derivative index and multiply a spin row on the right by $\epsilon_s$. A symmetric tensor carries two vector factors. For example the independent Cartesian entry $h^{\mu\nu}$ with $\mu<\nu$ contributes $V^\mu_iV^\nu_j+V^\nu_iV^\mu_j$. The inverse on outputs uses $B$ and $\epsilon_s^t$. The checker first keeps all sixteen ordered tensor outputs and verifies symmetry before reducing to ten.

The source names in [the rational table](../check_overlap_ward_numbers_dec26.py) are `T,J,K,R,f,g` for $h,\psi,\bar\psi,V_R,f,g$, coupling respectively to $\Theta,J,\bar J,R,\chi,\bar\chi$. Here $V_R$ is the bilinear vector test. By Uc §1 and A (17), Theorem 3,
$\chi=\bar r\varphi$, $\bar\chi=r\bar\varphi$ with $r,\bar r\ne0$.
These constants refer to the current traces. The singleton transport in Pair is a different map. Multiplet §2 proves independence of the sixteen interacting current components. Absence of separated nulls alone would not supply their independence.

By [Physical charges](../overlap_physical_charges_dec25.md), Theorem 1, $a>0$. Use [the common normalization](../overlap_physical_current_normalization_dec26.md) and express the physical tests in unit-table coordinates by multiplying both current tests and both supersymmetry parameters by $\sqrt a$. On changing back, the power of $\sqrt a$ is the number of such inputs minus the number of such outputs. The powers are $0,2,4$ by Uc §4 and the termwise check below. This real coordinate change commutes with reflection. The calculation neither fixes the value of $a$ nor changes a separated current.

### One label

Take arbitrary compact spin tests with odd coefficients in an exterior algebra. The lists `e,E` and `u,U` denote the two independent pairs of tests. They anticommute with the current sources and odd fields. Use fresh odd marks for each polarized slot and each transformation. A repeated mark would kill the mixed translation. The transformations themselves are even, so their commutator uses ordinary subtraction. Pulling $m$ odd marks to the left across their fields contributes $(-1)^{m(m-1)/2}$, counting the divergence. Apply this extraction only to formulas written without the marks.

Take the current shift $\partial_\mu u_s$ **minus** the field contacts of Uc (11), counting each incident subset once. An output field derivative is $-P$ on tests. Here $P$ differentiates the entire incident product and $p$ differentiates only the divergence parameter. The following rules specify all linear entries.

In A (17) the current trace is the algebraic antisymmetric projection on the two spin indices of the same kind. In the order of A its component with indices $0,1$ divided by $(\epsilon_s)_{10}$ gives $r\bar\Lambda$ or $\bar r\Lambda$. If $\tau_s$ exchanges these two indices, the flux on $R$ uses $(1-2s)(1+2\tau_s)/3$. The flux on the corresponding normalized scalar uses the opposite current trace. The two same-chirality fluxes on currents use both epsilon contractions in A (33), with coefficient $2a/3$ after scalar normalization.

For opposite chirality use Uc (2)–(3). Keep both $E^\pm$ terms, and interchange the vector indices of $c^\circ$ as displayed there. In particular, after moving the marks to the left, **both** stress contacts begin with $-a$. Subtraction fixes the printed $\mp$ of N (3) and gives the following source term.
$$
 \theta_u^{\nu\rho}
 = +a\,t^{(\rho}_{\alpha\dot\alpha}\bar\varepsilon^{\dot\alpha}\psi^{\nu)\alpha}
   +a\,t^{(\rho}_{\alpha\dot\alpha}\varepsilon^\alpha\bar\psi^{\nu)\dot\alpha}.
$$
Parentheses average the two orders. In field order the two divergences in Pair (14) have opposite overall signs. To see the coefficient check, let $t_s^\rho$ be $t^\rho$ or its transpose with the acting spin index first. For an opposite current in slot $\mu$, the coefficient in the vector output $\lambda$ at derivative $\kappa$ on the parameter alone, after expanding $P$, is
$-a\sum_\rho t_s^\rho\epsilon_{\mu\rho\kappa\lambda}/4$.
At derivative $\kappa$ on the current alone add
$a(1-2s)(t_s^\kappa\delta_{\mu\lambda}-t_s^\mu\delta_{\kappa\lambda})/2$.
Thus the $p$ term absorbs precisely one derivative position of the first improvement. The other position and the oriented improvement remain.

### Bracket parameters

For the ordered mixed pair $e,U$ write $w^\mu=e^\alpha U^{\dot\beta}t^\mu_{\alpha\dot\beta}$, with $e$ here a test. In the order first parameter, second parameter, current, Uc (4),(6) give
$$
 \begin{aligned}
 c^\mu&=-a w^\mu,\\
 \eta_0^\gamma&=\tfrac a2 w^\mu\psi_\mu^\gamma
       +\tfrac a4 e^\gamma U^{\dot\beta}t^\mu_{\alpha\dot\beta}\psi_\mu^\alpha,\\
 \bar\eta_0^{\dot\gamma}&=\tfrac a2 w^\mu\bar\psi_\mu^{\dot\gamma}
       +\tfrac a4 e^\alpha U^{\dot\gamma}t^\mu_{\alpha\dot\beta}\bar\psi_\mu^{\dot\beta}.
 \end{aligned}
$$
Uc writes the dotted transformation first. Reverse the commutator and reorder the odd factors to get these two positive quarters. For equal chirality the vector vanishes and the spinor is
$\tfrac a4[(e\,t_s^\mu\psi_{1-s,\mu})u-(u\,t_s^\mu\psi_{1-s,\mu})e]$
in the indicated order. The remaining mixed ordering follows by antisymmetry in the two evenized transformations, including the exchange of whole parameter lists.

The literal `ETA` stores $x=-c$ in the flat frame. The checker of N subtracts `MOVED` at this $x$ and uses the spin columns positively (lines 383–386). In (M8) the actual vector is $\xi=e\,c$, now with $e$ the frame. `MOVE` gives only the listed $h,V_R,f,g$ rows. In the full bracket the vector-spinors also have transport, density and rotation terms, supplied by Stress (3).


## 2. Reconstruction and reflection

### The nonlinear coefficients from contacts

The field list in Uc §4 permits exactly two currents into a current, a current and a bilinear into a bilinear, or three currents into a bilinear at higher matter degrees. All these terms are undifferentiated. The checker constructs them in Cartesian coordinates before looking up any coefficient in the rational table.

**Two labels.** Use Uc (12)–(13) with $s_{\rho\sigma}(J_\mu)=\Sigma_{\rho\sigma}J_\mu/2$ included in Cw (18). The three odd positions in (12) give a minus on extracting their marks. The subtraction of the contact cancels it. In (13) the two odd positions give the same sign. Sum over ordered components with factor $1/2$ for a repeated current species and factor one for distinct species. The equal pair tensor is checked to be antisymmetric before multiplying the two odd sources.

**A stress and a current.** For the cubic term only the vector output of the contact on a stress and an opposite current $A$ is needed. Use the first three terms of Uc (8), whose sum is $-C_\varepsilon(\Theta(K(v)),A)$ with $K(v)=\operatorname{sym}\partial v$. In this output the stress part of the inner contact followed by Uc (9) gives only stress. Eliminate the current momentum in favor of the total momentum $P$. In the notation before Uc (14) the unknown has the form $h(z+p x+k y)$, where $k$ is the stress momentum. The $x,y$ coefficients are vectors in $V_3$ without nulls. In $z$ the stress is independent modulo first bilinear derivatives by [Inverse](../overlap_dimension_four_inverse_dec27.md) §1 and Multiplet §2. The sixteen first derivatives of $R$ are independent by Uc Lemma 3. Move these derivatives back as $-P$ on tests. This separates the vector coefficient even though Uc (8) starts as an identity of fields. Solve at a point by setting $v=0$, $\partial_i v_j=h_{ij}$ and
$$
 \partial_i\partial_j v_k=\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij}.
$$
This is the jet inverse of Uc (14). Substitution of $h=K(v)$ back into the solution checks the full expression for arbitrary $v$, including its value and skew derivative. There are 1,968 nonzero coefficients per chirality.

**Three currents.** In Uc (5) take two divergences of the same chirality and two opposite currents. Omit the last two terms on the left as in Theorem 1(c). More explicitly let $A$ now carry the complete opposite current test, $C_i$ the two contacts and $\eta_0(A)$ the equal-chirality parameter. At divided power $A^2/2$ the remaining vector expression is
$$
 \left[
 C_2(C_1(A),A)+\tfrac12 C_2(C_1(A,A))-(1\leftrightarrow2)
       +C_{\eta_0(A)}(A)
 \right]_{R}.
$$
The exchange applies to the first two terms. The two singleton choices and the two choices in the parameter term cancel their divided-power factors. Differentiate all products before extracting the coefficient of the second parameter derivative $\partial_\nu u$. Replace that marked derivative by the same-chirality current test in slot $\nu$, preserving its Grassmann position. The minus of Theorem 1(c) cancels the subtraction of this contact in the source law. This recovers the cubic polynomial without a bracket assumption.

For the other side of the comparison we parse the three string literals `SOURCE`, `MOVE` and `ETA`. Order the bits of each chirality by input slot, derivative before field, and append the output bits. Each noncrossing perfect matching is specified by balanced parentheses, ordered lexicographically by the list of partners. Take separately the two matchings numbered by quotient and remainder on division by the number of right matchings. An edge with ordered bits $i,j$ contributes $b_{ij}$. An outgoing bit $i$ is replaced by $1-i$ with factor $b_{1-i,i}$. Multiplication sorts odd jets with sign and kills repeated identical odd jets. A derivative is a new jet, symmetric in its derivative indices. No wave vectors are sampled.

The comparison is equality of coefficient maps on all 32 output components, including zero coefficients outside each support. With the ten independent stress outputs the spin table has 944 nonzero entries. In Cartesian coordinates the counts are

| Matter degree | 0 | 1 | 2 | 3 | Total |
|---|---:|---:|---:|---:|---:|
| Shift and contacts | 16 | 528 | 1,376 | 1,440 | 3,360 |

The listed parameter rows have 52 spin and 104 Cartesian coefficients. Completing the reverse mixed order gives 160 Cartesian coefficients. The listed translation rows have 88 Cartesian coefficients. These support counts depend on basis and on whether one retains redundant off-diagonal outputs. Flipping either stress sign separately changes 32 Cartesian coefficients. Reversing only the orientation in the one-label comparison changes 192.

### Real structure and the four directions

Put $D=\operatorname{diag}(1,1,1,-1)$, $d_\mu=D_{\mu\mu}$, $H_s=(C\gamma_4)_{s,1-s}=-\epsilon_s$. Let $\tau$ conjugate coefficients, pull profiles back by $D$ and reverse Grassmann words, fixing real odd generators. Then
$$
 H_0(t^\mu)^tH_1^t=-d_\mu\overline{t^\mu},\qquad
 \overline{\mathsf S^{(s)}_{\mu\nu}}H_s
       =d_\mu d_\nu H_s\mathsf S^{(1-s)}_{\mu\nu}.
$$
In field order [Energy bounds](../overlap_energy_bounds_dec25.md) (21) gives $d_\mu H_s$ on the current. Reversal of $\psi J$ places the odd test on the right. Moving it back to the left costs a minus, also for the divergence, whose derivative cancels $d_\mu$. Together with [Stress generators](../overlap_stress_generators_dec26.md), Lemma 1(b), and [Older fields](../overlap_schedule_older_fields_dec26.md), Theorem 2(c), this gives the involution of Multiplet §2.
$$
 \begin{aligned}
 (\psi^\#)_{1-s}^\mu&=-d_\mu\tau(\psi_s^\mu)H_s,&
 (u^\#)_{1-s}&=-\tau(u_s)H_s,\\
 V_R^\#&=-D\tau(V_R),&(f^\#,g^\#)&=(\tau(g),\tau(f)),\\
 h^\#&=D\tau(h)D,&v^\#&=D\tau(v).
 \end{aligned}
$$
Here $\psi_0=\psi,\ \psi_1=\bar\psi$. The absolute odd sign comes from the field convention. Simultaneously negating all odd slots would be invisible to a parity-preserving table.

For an independent way to fix the bilinear signs, denote the separated flux from bilinear $B$ to current $J'$ by $q_{pB}^{J'}$ for a spin component $p$. It is minus the corresponding unit-table source coefficient with left parameter. Reflection of a shell around a homogeneous field $B$ gives
$\mathscr R(\mathsf q_{s,a}B)=(-1)^{|B|}(H_s)_{ab}\mathsf q_{1-s,b}(\mathscr R B)$
by moving the shell back past the reflected field. On the six bilinears this is a system of $4\cdot6\cdot16=384$ component equations. Substituting the axial sign and scalar exchange above satisfies every equation. The matrix $q_{(p,J'),B}$ has complex rank six, so the induced action on these centered bilinears is unique. The matrix $q_{(B,J'),p}$ has complex rank four. Both ranks follow by exact elimination on real and imaginary parts. No phase assignment to the two unnormalized scalars is needed.

Strip off a real odd mark on the left. Fixed spin rows are $(z,-\bar zH_0)$ for $z\in\mathbb C^2$, of real dimension four. The rows for $(1,0),(i,0),(0,1),(0,i)$ together with their $i$ multiples have real rank eight. For two fixed rows $(z,w),(z',w')$, the vector $b^\mu_{\mathrm{mix}}=a(zt^\mu(w')^t+z't^\mu w^t)$ satisfies $D\bar b_{\mathrm{mix}}=-b_{\mathrm{mix}}$ and $b^4_{\mathrm{mix}}=-2a\operatorname{Re}(z\overline{(z')}^t)$. Reversal of the two marks supplies the remaining minus in the translation. Compact profiles pair $x$ with $Dx$. The count concerns spin directions, with arbitrary test profiles. On the common domain of [Operators](../overlap_schedule_operators_dec26.md), Theorem 4 at zero energy, the corresponding charge is $zQ+\bar zQ^*$. For localized smearings Energy bounds (20) gives only an adjoint inclusion.

In the table check conjugate each coefficient once, reflect each derivative, transform the output and inputs by the displayed signed permutations and reverse the input word before sorting. This verifies reflection of the entire source, completed parameter and listed translation tables and of the separate one-stress contact of §3. Omitting reversal, using a polar vector for $R$ or negating the scalar exchange changes respectively 1,824, 1,856 or 176 source coefficients. [Reflection](../overlap_schedule_reflection_dec26.md) (13)–(14) distinguishes reversal internal to a field from reversal of the list. For blocks with $m_i$ odd entries the latter follows from
$\binom{\sum m_i}2=\sum_i\binom{m_i}2+\sum_{i<j}m_i m_j$,
including blocks with numerical output. This avoids counting the internal phase twice.

At arbitrary metric order the square root and the two Sylvester equations commute with conjugation by $D$, by uniqueness near the identity. Volume is absolute, $e^\#=D\tau(e)D$ and $\omega_i^\#=d_iD\tau(\omega_i)D$ by the Christoffel formula. The spin intertwiner above therefore gives the same signs on covariant derivatives. This proves equivariance of (M3), (M8) and Stress (3) to all orders.


## 3. Complete bracket on normal jets

### Why normal coordinates suffice

With $e=(I-2h)^{1/2}$, $\gamma=(I-2h)^{-1}$ and $d=\sqrt{\det\gamma}$, let $\widehat B$ be the physical polynomial of §§1–2 on the frame tests $u,j/d$, with every derivative covariantized. The prescription (M3) is
$$
 Y_u h=e\widehat B_h e^t,\qquad
 e\dot e+\dot e e=-2Y_u h,\qquad a_u=\operatorname{skew}(e^{-1}\dot e),
 \qquad Y_u j=d\widehat B_j-\rho(a_u)j .
$$
In particular this specifies the tangent in the density coordinate. Here $\rho$ acts on vector slots by the skew endomorphism and on spin rows by $-\Omega_{ab}u\mathsf S_{ab}/2$. The parameters in (M8) are $\xi=e\,c(u,t)$ and
$\eta=\eta_0(u,t,j/d)+\rho_{\mathrm{spin}}(a_u)t-\rho_{\mathrm{spin}}(a_t)u$.

Fix a near-identity pullback $\phi$ **before** differentiating. If $Q$ is the right orthogonal rotation restoring the symmetric frame, then
$e'=(D\phi)^{-1}(e\circ\phi)Q$ and the frame coordinates transform by the inverse representation of $Q$, with an additional determinant for densities. Use the same $Q$ and its near-identity spin lift for all slots. Covariance of the contractions and the connection gives
$$
 a'_{u'}=Q^{-1}(a_u\circ\phi)Q+c_u,\qquad c_u=Q^{-1}Y_u Q .
$$
This accounts for the inverse rotation differentiated on a density. In pushing forward the commutator, differentiation of the transformed second parameter contributes $-\rho_{\mathrm{spin}}(c_u)t'$. Subtracting the other order adds
$-Y_{\rho_{\mathrm{spin}}(c_u)t'-\rho_{\mathrm{spin}}(c_t)u'}$
to the frozen primed bracket. The same correction occurs in pushing forward $Y_\eta$ by the displayed transformation of $a_u$. The vector parameter and $\eta_0$ are tensorial. Consequently the defect $[Y_u,Y_t]-X_\xi-Y_\eta$ transforms naturally.

Only now choose the jet of $\phi$ at the point, with $D\phi=e$ and $D^2\phi=-\Gamma(e,e)$ in the original coordinates. This gives $h'=\partial h'=0$. It is a formal near-identity choice, realized locally by a Taylor polynomial. We verify the identity on the larger space of **all** second metric derivatives with only the two internal pair symmetries. No derivative of a coordinate choice depending on a varying source is taken.

### Terms in a single ordering

Write $H=Y_u h$, $T=Y_t h$ at this normal point. The Cartesian first variations in direction $Y_u$ are
$$
 \delta e=-H,\qquad \delta d=\operatorname{tr}H,\qquad
 (\delta\omega_r)_{ab}=\partial_b H_{ar}-\partial_a H_{br}.
$$
Indeed $\delta\gamma=2H$ and $\omega_r=e^{-1}(\partial_r e+\Gamma_r e)$. For a frame argument $b=j/d$ put $\delta b=Y_u j-(\operatorname{tr}H)j$. For a frozen parameter put $\delta b=0$. Then
$$
 \delta(\nabla_r b)=\partial_r(\delta b)
       -H_{rk}\partial_k b+\rho(\delta\omega_r)b .
$$
A derivative of $\delta b$ uses the full variation before evaluation at the point. For the current shift, the term linear in an arbitrary $h$ at zero matter is
$$
 (\operatorname{tr}h)\partial_n u-h_{nk}\partial_k u
       +\rho_{\mathrm{spin}}(\omega^{(1)}_n(h))u,\qquad
 (\omega^{(1)}_n(h))_{ab}=\partial_b h_{an}-\partial_a h_{bn}.
$$
Direct expansion of $-C_u(\Theta(h))$ by Uc (3) and Cw (18) gives the same 144 coefficients per chirality. Its derivative retains $\rho_{\mathrm{spin}}(\partial_r\omega^{(1)}_n(h))u$. This is the unique possible metric Hessian contribution. The outer polynomial differentiates only a parameter or a current. The inner current output has derivatives only in its shift. First derivatives of the other frame factors vanish here. The restoring matrices $a_u,a_t$ and their first spatial derivatives vanish here as well, since their leading terms contain $h$ times a tangent. Thus neither another Hessian contribution nor higher metric derivatives are missing.

Differentiate the second flat polynomial by the even product rule on these arguments. Add $-HT-TH$ on the stress. On the other components add
$$
 (\operatorname{tr}H)\widehat B_j(t)+\rho([H,T]/2)j .
$$
Although $a_t=0$ at the point, $Y_u a_t$ need not vanish. The variation of $\dot e_t$ is symmetric and $\dot e_t=-T$. The skew part from varying $e^{-1}$ is $-\operatorname{skew}(HT)$, giving the displayed plus after the minus of (M3). There is no separate $(\dot d/d)j$ in (M3).

The implementation groups the volume factors at matter degree $m$ as $d^{1-m}$ for densities and $d^{-m}$ for stress. It includes the shift in full as above and differentiates $1/d$ inside a differentiated current. The linear metric variation from a current into $R$ agrees with the negative of the contact solved from Uc (8), with 1,392 coefficients on each side for each chirality.

### Equality and cancellation tests

Subtract the reverse ordering. Independently compute the right side by adding $Y_{\eta_0}$ to the symmetric gradient of $\xi$ on $h$ and to
$\xi\cdot\partial j+(\operatorname{div}\xi)j-\rho(\operatorname{skew}\partial\xi)j$
on the densities, where $(\partial\xi)_{ik}=\partial_k\xi^i$. The shift of $\eta_0$ differentiates both parameter factors and the current. The jets are independent, with no equations of motion or momentum conservation. The largest matter degree is four.

| Parameter pair | `eu` | `eU` | `Eu` | `EU` |
|---|---:|---:|---:|---:|
| Metric Hessian terms in one ordering | 36 | 336 | 336 | 36 |
| Terms on either side after subtraction | 10,612 | 22,080 | 22,080 | 10,612 |
| Unequal coefficients across 32 components | 0 | 0 | 0 | 0 |

The Hessian sector and the sum of the two stress frame factors each cancel between orderings. A residual would miss their simultaneous omission. The checker therefore requires both sectors separately to be nonempty and equal under exchange and tests a one-sided deletion of each. It also checks the residual changes from deleting one frame factor, the outer density factor, the restoring skew term or the connection action, reversing the vector parameter, dropping the spin parameter or reversing the rotation action. All nine tests give nonzero differences. Together with naturality this proves the claimed source bracket at arbitrary stress degree for (M3).

### Conditional uniqueness check

There is a second reason the nonlinear entries are fixed. Compare two laws of the prescribed form with the same shifts, linear entries, parameter bracket and allowed output list, both satisfying (D1). The stress rows are already identical by the weight bound. Therefore their restoring matrices agree. A first flat discrepancy $\Delta_m$ of matter degree $m\ge2$ is undifferentiated and contains a current by Uc §4. Its covariantization preserves its matter degree. At degree $m-1$ in the difference of the brackets only the shifts differentiating $\Delta_m$ can survive. A frame variation costs one current, and the right side evaluated on $\eta$ also carries a current.

Set the second parameter value to zero at the point with its first derivatives arbitrary. This isolates replacement of each current in $\Delta_m$ by its independent marked shift. Map the shift back to that current by the even derivation killing the unmarked variables. The composition multiplies a monomial with $k$ currents by $k$, since the two reorderings at each position have the same sign. This gives a left inverse after division by $k$ in characteristic zero. The checker covers 23,424 candidate coefficients before symmetry restrictions. The asserted discrepancy is impossible. This argument presupposes the bracket for both laws. The direct reconstruction in §2 needs no such hypothesis and admits no separate curvature couplings beyond (M3).


## 4. From the bracket to the differential

### Odd polarization

Use a left odd evolutionary derivation $s$ commuting with total derivatives. Let $c$ now denote the **odd** vector ghost and $\lambda_\pm$ the **even** spin ghosts, with $+$ undotted. For an external constant odd mark $\alpha$ set
$\alpha s\mathcal J=X_{\alpha c}\mathcal J+Y_{\alpha\lambda}\mathcal J$.
For a second independent mark $\beta$, the commutator of $\alpha s$ and $\beta s$ on a source is $-2\alpha\beta s^2$. It equals the frozen bracket plus the variations with parameters $-2\alpha\beta\,sc$ and $-2\alpha\beta\,s\lambda$, from differentiating the ghosts themselves. Hence take **half** the $\alpha\beta$ coefficient of the frozen bracket evaluated on these twice-marked ghosts. Equivalently if one substitutes $\alpha(v,u)+\beta(w,t)$ into the quadratic ghost law, its $\alpha\beta$ coefficient is minus the bracket parameter of the original two evenized variations. For example $(\alpha u_-)(\beta t_+)=-\alpha\beta u_-t_+$. In the vector sector $[X_v,X_w]=-X_{[v,w]}$ gives the same polarization convention.

Write $P_+=\psi/d,\ P_-=\bar\psi/d$, $b^\mu_\lambda=\lambda_-t^\mu\lambda_+$, with the spin indices paired as in §1, and
$\Phi=\tfrac a4(\lambda_-t^\mu P_{+,\mu}-\lambda_+t^\mu P_{-,\mu})$.
Stress (4), (M4) and (M8) give
$$
 \begin{aligned}
 sc^i&=c^j\partial_jc^i-a\,e^i{}_\mu b^\mu_\lambda,\\
 s\lambda_\pm&=c^j\partial_j\lambda_\pm-
   \rho_{\mathrm{spin}}(S_c+a_\lambda)\lambda_\pm+
   \tfrac a2 b^\mu_\lambda P_{\pm,\mu}\ \pm\ \Phi\lambda_\pm .
 \end{aligned}
$$
Here $a_\lambda$ is obtained by stripping the left mark from $a_{\alpha\lambda}$. Moving $\beta$ past the odd current in the equal-chirality terms of Uc (6) is essential. For example the undotted pair gives $-a(\lambda_+t^\mu P_{-,\mu})\lambda_+/4$, which survives polarization. The checker specializes the ordered coefficients to this diagonal in the commuting ghosts, retaining the exterior current, and compares all spin and vector entries. The same mark crossing gives the minus in front of $a_\lambda$.

This proves $s^2\mathcal J=0$. Since $[s,s^2]=0$, the pair $s^2c,s^2\lambda$ acts trivially on every source. At lowest source degree the equations are the symmetric gradient of the vector and the gradient of the spinor, both zero. After polarization each derivative multiplies by a component of the sum of the independent momenta. There is at least one ghost slot. The diagonal gradient equations are injective coefficientwise over the ordinary polynomial ring, including after extracting exterior marks. Thus the parameter pair vanishes degree by degree. This argument is on free jets before integration. It supplies the ghost identity without assuming Jacobi for frozen structure functions. With odd $dx$ and $s(dx)=0$ the horizontal differential anticommutes with $s$.

### Projection to linear curvatures

The elimination in Descent (D4) quotients by the pairs $(y,sy)$, with $y$ the complementary potential coordinates. It keeps every auxiliary jet, both vector-spinor curls and the linear Riemann tensor with all derivatives and linear identities. The pair ideal is stable by nilpotence. At zero retained tensors its equations eliminate the symmetric first vector derivative, higher vector derivatives and all differentiated spin ghosts. Their substituted values beyond this constant part have positive tensor degree. In the action on one linear curl or curvature such substitutions into pure gradient shifts vanish identically, and in terms already containing a tensor they increase the tensor count. Undifferentiated translation, rotation and constant spin ghosts remain. Thus the linear supertranslation action uses the constant-parameter, one-source rows and the connection on the shift. The $\eta_0$ and restoring contributions to ghost transformations increase the tensor count. They are required for the nonlinear differential.

For the rational basis in Descent §5 write $p_i$ for a spin-coordinate derivative. The flat component maps $Q_i^0$ are obtained by keeping exactly one undifferentiated parameter and one matter jet in `SOURCE`. Their anticommutators on $f$ give
$$
 \tau_{02}=-p_3,\qquad \tau_{03}=p_2,\qquad
 \tau_{12}=p_1,\qquad \tau_{13}=-p_0 .
$$
This also follows by pairing the `ETA` vector with derivatives via $G$. In fact $x_{2l+r}=-2e_l U_r$ in these coordinates. The evenized commutator at constant odd parameters ordered on the left is **minus** the component anticommutator. Thus $x=-c(u,t)$ gives the positive component translation in (D6).

There is one missing linear term on each same-chirality curl, the curl of the spin connection in §3. At constant parameter it is a linear Riemann expression. For a curl $C$ on the first side it solves (D7) for both $j=2,3$,
$$
 Q_j^0(L_i C)=\tau_{ij}C-Q_j^0Q_i^0 C-Q_i^0 Q_j^0 C,\qquad i=0,1.
$$
Exchange the sides for the other current. In free jet coordinates take curls and double alternations of the symmetric potential, then all commuting derivatives. Exact row reduction checks that these rows annihilate gradient shifts and have the full kernel dimensions
$8\binom{n+3}3-2\binom{n+4}3$ for each current at order $n\ge1$ and
$10\binom{n+3}3-4\binom{n+4}3$ for stress at order $n\ge2$.
The stacked opposite-chirality maps have rank 20 on each 20-dimensional curvature space. Every right side lies in their image. The 48 solved rows are nonzero. Independently curl the one-stress shift of Uc (3), transform both vector slots and the spin slot, and compare in Cartesian parameter and Hessian variables. All 24 curls agree for both parameter components, with 1,056 nonzero coefficients.

Finally use (D8) on the free graded commutative algebra with the odd translation ghosts dual to $p_i$. Their ladder action is the negative transpose. The checker verifies $D^2=0$, both $\mathfrak{sl}_2$ triples, all four mixed ladder commutations, equivariance, weights, charges and parity on 1,044 generators through twice-weight nine including the ghosts, with 12,794 differential terms. Targets at higher derivative orders are retained for compositions. The square and the intertwining differences are derivations, so the generator tests suffice on the indicated subalgebra. Deleting the translation bracket or the connection, changing the dual sign or using an ungraded Leibniz rule each fails. This is the rational complex check. The dimension and rank argument for (D5) belongs to Descent §6.

### Projection of a scalar solution

**Representative coordinates.** Choose equivariant lifts once as in Multiplet §2 and Inverse §§1–2, including the same centered stress in Pair §§1–4 and [the one-stress comparison](../overlap_dimension_four_stress_dec27.md) (1)–(4). For a prescribed lift equivariant only modulo nulls, transport the contact changes as well. In the resulting representative coordinates the projection $\pi(h,j,j_{\mathrm{rest}})=(h,j)$ retains the stress. It intertwines $X_v$ because the invariant splitting respects the spin action and $S_v$ depends only on the retained metric. Hence $X_v(\pi^*L)=0$ on all representatives when $X_v L=0$ on the multiplet. This does not give a $Y$ law for omitted sources.

**Real primitive.** For reflection one needs covariance of the **given** anomaly. In the physical application (M7), the vacuum value $F_1(0)=1$ and reflection before subtraction give
$$
 \mathcal A_u=F_1^{-1}Y_uF_1,\qquad
 \mathcal A_{u^\#}(\mathcal J^\#)=\tau(\mathcal A_u(\mathcal J)).
$$
Only the vacuum series is inverted. If $L$ is a simultaneous complex solution of (D3), set $L^\star(\mathcal J)=\tau(L(\mathcal J^\#))$. By equivariance, $L_{\mathrm{r}}=(L+L^\star)/2$ solves both chiral equations and $X_v L_{\mathrm{r}}=0$. Absolute volume, locality, weight bounds, charge, spin and absence of singleton terms are preserved. Project the one solution before exponentiating. At flat order the analogous projection acts jointly on $(q_0,q_1)$ since the variation includes $q_1[\theta_u(j);j]$. Numerical changes on a block multiply the whole untouched complement. For (M11) fix the older zero-remainder choice of N Theorem 1(b) and one compatible $T^*$ of Pair Theorem 3. Keep the transported exterior $W_*=(rW_{\mathrm{old}})_{T^*}$ fixed, including contacts within each group. The homogeneous kernel equation uses the one-stress comparison (4).

The covariance hypothesis is substantive. For example $M=i\int fg/d$ is $X$ invariant and anti-real. Then $Y_u M$ obeys (D2) by (D1) but is anti-real and nonzero. At unit normalization set $h=g=V_R=\bar\psi=0$, take $\varepsilon^0=\alpha\phi$ with compact $\phi$ of integral one, and take $\psi^{2,0}=\beta$ and $f=x_4$ near its support, with compact cutoffs. All other components vanish. The coefficient of $(\partial_4\varepsilon^0)\psi^{2,0}$ in $Yg$ is $2/3$, giving $-2i\alpha\beta/3$ after integration. This example explains the use of (M7) for reflection. Moreover the common weight-zero tensor in A (23)–(23b) is fixed by real projection. Its removal still requires the zero-energy input of N Lemma 1.

### Replay

Run [check_closure.py](check_closure.py) with Python 3.10 or later, standard library only, assertions enabled.

```sh
python3 -I -B -W error check_closure.py
```

By default the twenty packet files are read in the parent directory. Use `--inputs DIR` for another packet directory. Alternatively `--repo DIR` reads each file via `git show` in the given repository at both `0d9f05203b3f9541830535dd9acb488aef6368af` and `fd51be19139e4eccc88401304d7f292a406dc87c` and requires identical bytes. Append `--check-inputs` to check just the pins. The checker contains all filenames, Git blob IDs and SHA-256 digests. The table blob is `82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a`. No upstream program is executed. The physical equations are transcribed as tensor contractions, with Pauli entries, orientation, normalization and rational literals checked against or extracted from the pinned programs. Hash checks identify the paper inputs and do not verify their analytic arguments.

The certificate concerns the specified source law on this multiplet. Existence of the interacting limit, the scalar reduction (M7) and the hypotheses of the comparison are separate issues. The result makes no assertion for an arbitrary microscopic prescription.
