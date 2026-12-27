# A local primitive for the stress and supercurrent Ward identities

The question is whether the scalar remainder of both supercurrent identities can be removed **without changing the stress identity**. We prove this for the background sources of [Multiplet](Multiplet.md). The proof takes place on independent jets. Its finite step is exactness of two invariant Chevalley–Eilenberg complexes in three weights. The final step imposes the condition on single insertions, which the cohomology calculation alone does not impose.

## 1. The source problem

Use the references in the parent directory at revision `0d9f05203b3f9541830535dd9acb488aef6368af`. Write [Uc](../overlap_current_contacts_dec26.md) for Current contacts and [N](../overlap_ward_numbers_dec26.md) for Ward numbers. Work on four-dimensional Euclidean space with smooth compactly supported profiles, complexify, and polarize odd slots with independent exterior generators. The [rational table](../check_overlap_ward_numbers_dec26.py) uses the following source letters.

| Source | Field inserted | Table letter | Parity | Weight | Charge |
|---|---|:---:|:---:|---:|---:|
| $h$ | symmetric stress $\Theta$ | T | even | $0$ | $0$ |
| $\psi$ | $J$ | J | odd | $1/2$ | $-1$ |
| $\bar\psi$ | $\bar J$ | K | odd | $1/2$ | $1$ |
| $V$ | $R$ | R | even | $1$ | $0$ |
| $f$ | $\chi$ | f | even | $1$ | $2$ |
| $g$ | $\bar\chi$ | g | even | $1$ | $-2$ |

Put $j=(\psi,\bar\psi,V,f,g)$ and $\mathcal J=(h,j)$. The bars distinguish chiralities. The scalar normalizations are those of Uc §1. Use full matrix contraction for $h$. A derivative has weight one. We use constant-coefficient differential polynomials, completed formally in undifferentiated $h$. Equivalently at bounded weight one works coefficientwise in the number of sources. A local number is an integral of such a density, modulo integrated divergences. All arguments at positive source degree concern finite polarized lists. No convergence as the number of stress slots grows is used.

**Transformations.** The vector parameter $v$ is even of weight $-1$ and charge zero. The two spin parameters $u=(\varepsilon,\bar\varepsilon)$ are odd of weight $-1/2$, with charges $-1,1$. Both transformations including their parameters are even. Write $A^i{}_k=\partial_k v^i$, $K(v)=\operatorname{sym} A$, $G=I-2h$, $e=G^{1/2}=e^t$, $\gamma=G^{-1}$ and $d_\gamma=\sqrt{\det\gamma}$, with the branches at the identity. From [Stress](Stress.md) (3) use
$$
 \begin{aligned}
 eS_v+S_v e&=Ae-eA^t,\\
 X_vh&=K(v)+v\cdot\partial h-Ah-hA^t,\\
 X_vj&=v\cdot\partial j+(\operatorname{div}v)j-\rho(S_v)j .
 \end{aligned}
$$
Here $\rho$ is the rotation action in the indicated frame representations. Use Multiplet (M3) for $Y_u$. In the flat rule take the gradient shift of each current test by its corresponding parameter and **subtract** the field contacts of Uc (3), (11)–(13), Theorem 1(c), once per incident subset with the odd tests on the left. A derivative on an output field acts by minus the derivative of the whole incident test product. Evaluate this rule on $u,j/d_\gamma$ in the orthonormal frame, using the torsion-free covariant derivative also on products. Call the outputs $\widehat B_h,\widehat B_j$. Then
$$
 \begin{aligned}
 Y_u h&=e\widehat B_h e^t,& e\dot e+\dot e e&=-2Y_u h,\\
 a_u&=\operatorname{skew}(e^{-1}\dot e),&
 Y_u j&=d_\gamma\widehat B_j-\rho(a_u)j .
 \end{aligned}
$$
The last line varies the density coordinate itself. There is no extra volume variation multiplying $j$. Write $\widetilde u_v=v\cdot\partial u-\rho_{\rm spin}(S_v)u$. The parameters of Multiplet (M8) are
$$
 \xi=e\,c_0(u,t),\qquad
 \eta=\eta_0(u,t,j/d_\gamma)+\rho_{\rm spin}(a_u)t-\rho_{\rm spin}(a_t)u .
$$
Here $c_0$ and $\eta_0$ are Uc (4), (6) in the given Grassmann order, including the mirror terms. In particular the mixed vector for dotted followed by undotted is $-a\,\bar\varepsilon^{\dot\alpha}\varepsilon^\alpha t^\mu_{\alpha\dot\alpha}$, with $t^\mu$ the spin tensor of [Closure](Closure.md) §1. Extend by antisymmetry of the evenized transformations. The mixed vector spans the translation directions as the two spin indices vary. The same-chirality vector is zero and $\eta$ vanishes at zero sources.

We use the following **off-shell identities of differential operators** on the multiplet, with $[v,w]=v\cdot\partial w-w\cdot\partial v$.
$$
 \begin{aligned}
 {[X_v,X_w]}&=-X_{[v,w]},\\
 {[X_v,Y_u]}&=-Y_{\widetilde u_v},\\
 {[Y_u,Y_t]}&=X_{\xi(u,t)}+Y_{\eta(u,t)} .
 \end{aligned} \tag{D1}
$$
Parameters on the left are frozen. On the right substitute a source-dependent parameter **before** taking any spatial derivatives of it. Stress (4), Multiplet (M4) and §5 give (D1). Sections 1–4 of Closure give the contact and jet comparison and a separate bracket calculation. We use the actual linear entries spelled out in §5 below.

**Consistency.** Suppose $\mathcal A_u[\mathcal J]$ is a local number linear in $u$ and its derivatives, invariant under simultaneous rigid spin rotations and charge modulo four. Its possible density weights including the parameter are $w=0,2,4$. Require $\mathcal A^{[0]}_u[0,j]=0$, where brackets in the superscript denote weight. Assume
$$
 \begin{aligned}
 X_v\mathcal A_u&=-\mathcal A_{\widetilde u_v},\\
 Y_u\mathcal A_t-Y_t\mathcal A_u&=\mathcal A_{\eta(u,t)} .
 \end{aligned} \tag{D2}
$$
Thus the vector component of the anomaly is zero. In the application these are properties of the one scalar remainder **before** numerical subtraction, by Multiplet §§4–5. In particular the flat weight-zero input uses N, Lemma 1 and the zero vacuum energy hypothesis. The weights also follow directly from the order bound in (M6). For a monomial with $k$ derivatives, denote the multiplicity of a letter by $n$ with that subscript. Use the lift of inversion that changes the undotted spin sign. Then $n_\varepsilon+n_{\bar\psi}+n_V+k$ is even. Twice the weight plus the charge equals twice this expression modulo four. Each $h$ is neutral and inversion even. Hence charge zero modulo four forces even weight. The parameter requires an odd number of current slots by charge parity, so the weight is nonnegative. The upper bound is four.

**Theorem 2.** Under these hypotheses there exists a common even local scalar $L[\mathcal J]$, invariant under translations, rigid spin and charge, with density weights at most four and neither a constant nor a linear term, satisfying
$$
                  X_vL=0,\qquad Y_uL=\mathcal A_u . \tag{D3}
$$
If the source laws intertwine reflected conjugation and $\mathcal A$ has the same reality, $L$ may be chosen real for that operation including reversed odd order. Consequently $e^{-L}F_W$ obeys both homogeneous identities for every fixed allowed exterior $W$ with $X_vF_W=0$ and $Y_uF_W=\mathcal A_u F_W$ for this same $\mathcal A$. For that application take precisely the exteriors of Stress §1 and Multiplet §1, retaining the separation from active supports and the observation read margins. Only active sources vary. The vector equation extends by the projection in Multiplet §6. The spin equation is asserted on the multiplet. The theorem makes no uniqueness claim.

**Normalization and grading.** We compute over $\mathbb C$ in the unit normalization. For the physical $a>0$, let $b=\sqrt a$ and let $F_b$ multiply both current tests and all their jets by $b$, leaving the other sources fixed. Multiply both spin parameters by $b$ as well. A term with $m$ current inputs and a current output indicator $\epsilon\in\{0,1\}$ has coefficient proportional to $a^{(1+m-\epsilon)/2}$ by Uc §4 and (3), including the mixed stress output. The shift has exponent zero. Multiplication by $b^\epsilon$ on the output therefore gives the same factor as $b^{1+m}$ on the inputs. Both $c_0$ and $\eta_0$ have the required powers by Uc (4), (6). The frame depends only on $h$, and its restoring term uses the same stress tangent. Thus
$$
 dF_b\,Y_u^{(a)}=Y_{bu}^{(1)}\circ F_b,\qquad
 dF_b\,X_v=X_v\circ F_b .
$$
Transport $\mathcal A^{(1)}_{bu}(F_b\mathcal J)=\mathcal A^{(a)}_u(\mathcal J)$ and take $L^{(a)}=L^{(1)}\circ F_b$ at the end. The calculation never chooses a new value for the separated current normalization.

Both source laws are homogeneous with the parameter weights included. For instance the entries with one matter source send a bilinear to a current test, or a current to stress or to a differentiated contribution in a bilinear test. The higher entries have two currents into a current, one current and a bilinear into a bilinear, or three currents into a bilinear, all without derivatives. Covariant derivatives add one, the frame factors add zero and $a_u$ has weight zero. The structure functions have the weights of the parameters they replace. Scaling every profile $\phi(x)$ to $r^{\mathrm{wt}(\phi)}\phi(rx)$, $r>0$, separates (D2) into the distinct integral powers $r^{w-4}$. We work at one such weight at a time.

The source, vector and bracket rows conserve the indicated integer charge, and the frame and restoring rotations are neutral. The prolonged variation of a source jet of order $m$ uses parameter jets of order at most $m+1$. A variation replaces one source factor, so only a shift can reduce source degree, and then by one. We use these facts for continuity of the formal differential and for the two filtrations below.

## 2. A complex of local forms

### The BRST differential

Use independent ordinary jets, symmetric in derivative indices, with total derivatives $D_\mu$. Give the vector ghost $c$ odd parity and the four spin ghosts $\lambda$ even parity. Each has ghost number one, and the weight and charge of its parameter. The source jets have ghost number zero. Put parameters and their derivatives on the left before replacing them by ghosts. This defines the odd evolutionary derivation $s$ on sources from $X+Y$, with $sD_\mu=D_\mu s$. Signs use parity, which differs from ghost number modulo two.

To define $s$ on ghosts even for a jet-dependent bracket, temporarily denote parameter lists by $a=(v,u)$ and $b=(w,t)$. Write $V_a=X_v+Y_u$ and $[V_a,V_b]=V_{B(a,b)}$. For independent external odd constants $\alpha,\beta$ set $\Lambda=(c,\lambda)=\alpha a+\beta b$. Define the quadratic expressions $s\Lambda$ by
$$
             [\alpha\beta]\,s\Lambda=-B(a,b).
$$
Prolong their entire right sides. The polarization is invertible on quadratic expressions with shifted parities. In components the coefficient of $\alpha\beta$ in $\Lambda^i\Lambda^j$ is $(-1)^{|a^i|}a^i b^j-(-1)^{|a^i|} b^i a^j$, with this displayed order of the original parameters. These graded alternating products span the bracket terms and fix their coefficients, using independent odd marks even for two tests in the same spin component. In particular the square of a commuting ghost is detected.

For a source variation written $\sum_i\Lambda^i F_i$ (the index includes derivatives), the term from varying the $F_i$ in its second variation has coefficient
$$
 [\alpha\beta]\sum_i(-1)^{|a^i|+1}\Lambda^i sF_i
       =\sum_i(b^i V_a F_i-a^i V_b F_i).
$$
This is the frozen commutator. The other term inserts $-B(a,b)$, giving $s^2=0$ on sources by (D1). For example $sc$ has transport $+c^\mu D_\mu c$, and $s\lambda$ has $+c^\mu D_\mu\lambda-\rho_{\rm spin}(S_c)\lambda$ in the mixed sector. For odd component operators $Q_i$ the commutator with odd left parameters is $-u_i t_j\{Q_i,Q_j\}$. Since $[\alpha\beta]\lambda_i\lambda_j=-u_i t_j-u_j t_i$, the contribution to $sc$ for a symmetric translation bracket $\tau_{ij}$ at the background is $-\tfrac12\sum_{i,j}\lambda_i\lambda_j\tau_{ij}$. Closure §4 writes the nonlinear polarization explicitly.

It remains to prove $s^2=0$ on ghosts. The square is an even derivation commuting with total derivatives and $[s,s^2]=0$. Applying $s^2$ to the variation of each source therefore inserts $(s^2c,s^2\lambda)$ as parameters of a zero variation. Suppose a nonzero pair of local parameters of positive ghost number gives zero in this way. Take the least source degree present in either component, with components $C,\Lambda'$ there. At that degree the only terms are the independent shifts
$$
                         K(C)=0,\qquad D_\mu\Lambda'=0.
$$
Polarize every slot and take coefficients of independent exterior marks. In the resulting ordinary polynomial symbols $D_\mu$ multiplies by $k_\mu$, the sum of the slot momenta in direction $\mu$. At least one slot is present. **Before integration** the four components of $k$ are independent variables. The diagonal equations $k_i C^i=0$ without summation, and the gradient equations, give $C=\Lambda'=0$. This contradiction proves nilpotence on the full jet algebra. It avoids assuming a separate Jacobi identity for frozen structure functions.

### Horizontal descent

Adjoin odd $dx^\mu$ of form degree one, weight $-1$ and ghost number zero. They anticommute with all odd generators. Set $d=dx^\mu D_\mu$ and $s(dx^\mu)=0$. Then $sd+ds=0$ and $\delta=s+d$ squares to zero. The total degree is ghost number plus form degree. Replace $u$ in the anomaly by $\lambda$ to form $A_4$ of form degree four and ghost number one, with zero vector component. The same polarization calculation gives $\int sA_4=0$. Indeed the mixed coefficient is $X_v\mathcal A_u+\mathcal A_{\widetilde u_v}$, the two-spin coefficient is $Y_u\mathcal A_t-Y_t\mathcal A_u-\mathcal A_\eta$, and the vector-vector coefficient vanishes identically. These are precisely (D2) with zero vector anomaly. By the parity count in §1, $A_4$ is odd after the replacement. Representatives may be averaged over rigid spin and charge since the functional is invariant.

Write $dx^I$ to the left of the jet coefficient. Contraction is the odd left derivation annihilating the other generators, with $z$ held fixed after the vector ghost substitution. Before adjoining explicit coordinates, total degree $j$ at weight $W$ allows at most $W+j$ units of positive jet weight, since every ghost or form generator has weight at least $-1$.

We construct $A=\sum_{p=0}^4 A_p$ with $A_p$ of ghost number $5-p$ and
$$
                 s A_p+d A_{p-1}=0\quad(1\le p\le4),
                 \qquad sA_0=0.
$$
The following argument also preserves a useful ideal. Let $\mathcal I_\lambda$ be generated by **all** spin ghost jets, including order zero. It is stable under $s$ since the vector-vector bracket has no spin component, and under $d$ by definition. Start with $A_4\in\mathcal I_\lambda$.

For each polarized list of $m$ slots write the symbol in the first $m-1$ momenta and the sum $k$ of all $m$ momenta. The top integral vanishes exactly when the coefficient at $k=0$ vanishes. Indeed, integrate all derivatives off the last profile. Arbitrary testing in that profile detects the pointwise expression in the others, whose finite jets can be prescribed by cutoff Taylor polynomials. Conversely a factor $k_\mu$ is a total derivative. This works also for a single slot. For lower forms $d(sA_p)=0$ follows from the preceding equation. On a term of $k$-degree $l$ and form degree $p$ use
$$
 d=k_\mu dx^\mu\wedge,\qquad
 H=\sum_\mu\partial_{k_\mu}\iota_\mu,\qquad
 dH+Hd=(l+4-p)I .
$$
Here $\iota_\mu$ contracts $dx^\mu$. The last equality follows by differentiating $k_\mu$ and using the exterior anticommutator. The exceptional component $l=0,p=4$ has just been excluded. Apply $-H/(l+4-p)$ to each component of $sA_p$ to obtain $A_{p-1}$. At $p=0$ closedness gives $sA_0=0$. Restore the graded polarization symmetry by averaging. This construction only moves derivatives within the same slot list. Every $A_p$ stays in $\mathcal I_\lambda$. Removing one momentum and one exterior generator leaves the total weight unchanged. We denote this weight by $W$, independently of the exterior label in $F_W$, and have
$$
                              W=w-4\in\{-4,-2,0\}.
$$
The procedure is local and coefficientwise. In varying a fixed source degree one must include the shift acting on the next higher degree.

## 3. Reduction to a pure ghost problem and removal of pairs

### The shifted vector ghost

Set $z=c+dx$ on **undifferentiated** vector ghosts. Keep positive derivatives unchanged. Denote by $s_z$ the pure jet differential $s$ with $c$ renamed $z$. On each source and ghost, the only undifferentiated $c$ occurs in $+c^\mu D_\mu$ transport. This follows for the ghosts from (D1) and the polarization, since $S_c$ uses the first derivative of $c$ and the spin-spin bracket uses no $c$. On prolonged generators the product rule leaves exactly one such term. Thus after the substitution $c=z-dx$ the differential $\delta$ is $s_z$ with $dx$ fixed on the constant-coefficient algebra. The substitution preserves weight and total degree. One cannot simply discard the remaining exterior algebra of explicit $dx$.

For this step alone adjoin polynomial coordinates $x^\mu$ of weight $-1$ with $\delta x^\mu=dx^\mu$. In shifted variables $\delta=s_z+dx^\mu\partial^{\rm explicit}_{x^\mu}$. Let $\pi_0$ set the explicit $x,dx$ to zero at fixed $z$. On positive $N=\#x+\#dx$ use $K_x=x^\mu\iota_\mu/N$ at fixed $z$, and take $K_x=0$ on $N=0$. The Euler identity gives $\delta K_x+K_x\delta=1-\pi_0$. In particular, for $\widetilde A=A(c=z-dx)$,
$$
       \widetilde A=A_0(z)+\delta K_x\widetilde A,\qquad s_z A_0(z)=0 .
$$
Here $A_0(z)$ is an ordinary cochain of ghost number five without $x,dx$. The correction $K_x\widetilde A$ contains at most one explicit coordinate and still belongs to $\mathcal I_\lambda$. It therefore has **no** ghost-free four-form component after $z=c+dx$ is restored. This is why the pure ghost calculation suffices for the desired local primitive. We will allow a primitive of $A_0(z)$ in the full jet algebra, with no spin-ideal restriction.

### Linear jet coordinates

Let $\mathcal C$ collect all the following linear rows on source jets and all their ordinary derivatives. Indices here can first be taken Cartesian.
$$
 \begin{aligned}
 &V,\ f,\ g,\\
 &\partial_a\Psi_b-\partial_b\Psi_a\qquad(\Psi=\psi,\bar\psi,\ \text{each spin component}),\\
 &\partial_b\partial_d h_{ac}-\partial_a\partial_d h_{bc}
       -\partial_b\partial_c h_{ad}+\partial_a\partial_c h_{bd}.
 \end{aligned}
$$
Call a linearly independent spanning choice of these rows $T$. The single letter T in the rational table will continue to mean the potential $h$. We use no equations of motion. In particular both chiral curls are full curls, and the scalar and Ricci parts of the linear curvature remain present.

The shift map $\mathcal G$ takes parameters to $K(v),\partial u,0$ in the metric, current and auxiliary slots, prolonged to every order. On source Taylor jets,
$$
                      \ker\mathcal C=\operatorname{im}\mathcal G .
$$
Indeed the rows kill shifts. Conversely a homogeneous vector-spinor with zero curl is a gradient componentwise. For a homogeneous symmetric $h$ define
$$
     \Gamma_{ijk}=\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij}.
$$
Zero curvature gives $\partial_l\Gamma_{ijk}=\partial_i\Gamma_{ljk}$. Integrate in the first index to obtain $\Gamma_{ijk}=\partial_i B_{jk}$, then use symmetry in $i,j$ to obtain $B_{jk}=\partial_j v_k$. A closed one-form of homogeneous polynomial degree $n$ has potential given by radial contraction divided by $n+1$. Thus these integrations respect Taylor degree. As $\Gamma_{ijk}(K(v))=\partial_i\partial_j v_k$, the difference $h-K(v)$ has zero $\Gamma$ and hence zero first derivative by symmetrizing the last two indices. A constant symmetric matrix is itself the shift of a linear vector. This covers orders zero and one as well.

Dually the chosen rows span all linear forms annihilating the shifts. At derivative order $n$ their dimensions are
$$
 \begin{aligned}
 h:\ &10\binom{n+3}{3}-4\binom{n+4}{3} &&(n\ge2),\\
 \psi,\bar\psi:\ &8\binom{n+3}{3}-2\binom{n+4}{3} &&(n\ge1,\ \text{each}).
 \end{aligned}
$$
They vanish below those ranges. The auxiliary rows give $6\binom{n+3}{3}$ at every order. For the subtractions, the displayed connection identity recovers all vector derivatives of order at least two from differentiated symmetric gradients. The first vector derivative leaves only its skew part undetected. Spinor gradients detect every positive derivative. Using row spans inside free jets imposes all linear identities, including differential Bianchi identities. Extending to a basis of free jet coordinates proves that the chosen rows freely generate a graded commutative algebra with no further polynomial relations.

### Complete filtration by pairs

Choose homogeneous, charge and rotation equivariant complementary linear coordinates $y$ in the potentials at each derivative order, using invariant inner products. These include the undifferentiated $h,\psi,\bar\psi$. Set $\Omega^i{}_j=\operatorname{skew}(\partial_j z^i)$ in Cartesian coordinates. The new coordinates are
$$
                (y,s_z y),\qquad T,\qquad z,\lambda,\Omega . \tag{D4}
$$
At zero sources $s_z y$ gives invertible linear coordinates on the symmetric first and all higher vector ghost derivatives and all positive spin ghost derivatives, as proved above. The full equations are linear in ghost jets with remaining coefficients of positive source degree. Solve recursively by source degree with this constant inverse, keeping the displayed unpaired ghosts fixed.

For precision about locality, at ghost number $q$ the absolute sum of negative jet weights is bounded by
$$
                  B_q=\frac{q+\min(q,4)}2 .
$$
Only undifferentiated $z,\lambda$ have negative weights and at most four $z$ occur. Every positive-weight factor at total weight $W$ is bounded by $W+B_q$. The same argument with the weight of the jet being inverted applies to each coordinate inversion, which is linear in ghosts. Thus no arbitrarily high derivative can enter at fixed weight and degree. Undifferentiated $h$ is the only weight-zero generator with unbounded multiplicity. The auxiliary coordinates $x,dx$ are absent throughout this calculation.

Write $b_y=s_z y$ and $I=(y,b_y)$. Nilpotence gives $s_z b_y=0$, so each $I^r$ is stable. Let $\bar s$ denote the differential on the quotient. In $I^r/I^{r+1}$ the differential is $\bar s+\sum_y b_y\partial_y$, with $\bar s$ acting only on unpaired variables. Its anticommutator with $\sum_y y\partial_{b_y}$ equals $r$ by the signed Leibniz rule, for either parity of $y$. Hence if the projected cocycle has a primitive, lift that primitive arbitrarily, subtract its **full** differential and solve each successive positive pair count by this contraction divided by $r$.

This iteration converges coefficientwise. At ghost number $q$ at most $q$ pair factors can be $b_y$. In the original coordinates an element in $I^r$ therefore has source degree at least $\max(0,r-q)$. For source degree $N$ of the degree-five equation, the degree-four primitive is needed through source degree $N+1$, and counts $r>N+5$ affect neither. This proves the required injectivity of projection on cohomology. It uses no assumption that $s_z$ preserves source degree.

## 4. The finite filtration and the two cohomology groups

### Linearization after eliminating the pairs

In the quotient of (D4) count the number $n$ of retained linear tensors, with any derivative of one such tensor still counting as one. Every tensor has weight at least one, so $n\le\lfloor W+B_q\rfloor$ at ghost number $q$. This filtration is finite. It differs from the complete pair filtration above.

At $T=0$ the eliminated ghost derivatives vanish. The parameters left at a point represent a translation, a rotation about that point and constant supersymmetries. Compact parameters can realize all these jets on a neighborhood. In the quotient each eliminated ghost jet equals its background value plus $O(T)$. The action on a retained row must be computed by **prolonging before projection**. The pair ideal need not be preserved by $D_\mu$. For example a current potential is eliminated while its curl survives.

Let $R$ be a rigid variation with $R(0)=0$ on the background jets and $V_a$ any local variation. Evaluating (D1) at zero sources gives
$$
                  R'_0\mathcal G(a)=[V_a,R](0)\in\operatorname{im}\mathcal G .
$$
This holds on prolonged jets as well. Thus $\mathcal C R'_0$ kills the pure shift directions, so the linear action on the rows is independent of the complement. Inserting the $O(T)$ corrections to the eliminated parameters into a field-independent shift gives zero under $\mathcal C$ identically, even when its derivatives hit those corrections. In a field-linear or higher term the same insertion costs at least two tensors in the output. The auxiliary variations have no shift. For the brackets of two rigid actions, linearizing the source dependence of their bracket parameters contributes only another pure shift at this order.

Consequently $\bar s=s_0+s_+$ where $s_0$ preserves $n$ and $s_+$ increases it by at least one. For a retained coordinate $s_0$ gives its linear rigid action. For ghosts $s_0$ uses the zero-tensor part of the ghost law. In Cartesian components with $\tau$ expressed in the same basis this reads
$$
 s_0\Omega=-\Omega^2,\qquad
 s_0 z^a=-\Omega^a{}_b z^b-\tfrac12\tau^a_{ij}\lambda_i\lambda_j,\qquad
 s_0\lambda=-\rho_{\rm spin}(\Omega)\lambda .
$$
Indeed $(\partial_j z^k)(\partial_k z^i)=-\Omega^i{}_k\Omega^k{}_j$ at this order. The derivative of the mixed translation has zero skew part here, since the frame is constant and spin parameters have no derivatives. The structure function $\eta$ starts in positive tensor count after substitution. On derivative indices the prolongation of transport gives $(\partial_i z^j)D_j$. In a nonorthonormal basis $z$ must act dually to the derivative labels.

This identifies $s_0$ as the Chevalley–Eilenberg differential of
$\mathfrak k_{\mathbb C}\ltimes\mathfrak t^{4|4}$, with $\mathfrak k=\mathfrak{so}(4)$ and $\mathfrak t$ the supertranslations. Its coefficient algebra is $\operatorname{Pol}(T)$, including constants, with exterior powers on odd coordinates. The only nonzero supertranslation brackets are the mixed anticommutators into translations. Sections 5 and 6 identify the module and compute the required cohomology.

### Rotation cohomology

At fixed $n,W$ and charge zero modulo four, use rotation degree $r$ and supertranslation degree $q$. The two differentials have bidegrees $(1,0)$ and $(0,1)$. In particular no pair of supertranslations gives a rotation. At fixed $q$ the coefficient module
$M=C^q(\mathfrak t,\operatorname{Pol}_n(T))$ in the given sector is finite dimensional. It includes the rotation action on the supertranslation **ghosts**.

For completeness choose invariant inner products and an orthonormal basis of the compact rotation algebra. Let $R_a$ denote its skew-adjoint action on $M$, $f^c{}_{ab}$ its structure constants, and $\theta^a,\iota_a$ exterior multiplication and contraction on rotation cochains. Put
$$
 d_{\mathfrak k}=\theta^a R_a-\tfrac12 f^c{}_{ab}\theta^a\theta^b\iota_c,
 \qquad h_{\mathfrak k}=\sum_a\iota_a R_a .
$$
Using $\{\iota_a,\theta^b\}=\delta_a^b$ gives
$\{d_{\mathfrak k},h_{\mathfrak k}\}=\sum_a R_a^2$. Indeed the cross term $\theta^a\iota_b[R_a,R_b]$ cancels $-f^c{}_{ba}\theta^a\iota_c R_b$ by total antisymmetry in an orthonormal basis. The negative of this sum has quadratic form $\sum_a\|R_a m\|^2$ on $m\in M$. The sum is invertible on the orthogonal complement of the invariants and commutes with the differential. This contracts that complement. On trivial coefficients use $\mathfrak{so}(4)\simeq\mathfrak{su}(2)\oplus\mathfrak{su}(2)$. Each three-dimensional simple summand has an isomorphism from one-forms to two-forms by duality with its bracket. Only the constant and the volume class survive. For the two summands together the rotation degrees are $0,3,3,6$, counting multiplicity.

Filter by the subspaces of supertranslation degree at least $q$, so the first differential is $d_{\mathfrak k}$. The coefficient spaces carry actual finite-dimensional $\operatorname{Spin}(4)$ representations. Compactness gives invariant inner products, and connectedness identifies the infinitesimal and group invariants. The next differential is the supertranslation differential on $M^{\operatorname{Spin}(4)}$, up to the sign from exterior rotation degree. On the total-degree-five line the only possibilities are $(r,q)=(0,5),(3,2)$. Thus it suffices to prove, for $\mathcal P=\operatorname{Pol}(T)$,
$$
 \begin{aligned}
 H^5\big(C^\bullet(\mathfrak t,\mathcal P)^{\operatorname{Spin}(4)}\big)&=0,\\
 H^2\big(C^\bullet(\mathfrak t,\mathcal P)^{\operatorname{Spin}(4)}\big)&=0
 \end{aligned}
 \qquad (W=-4,-2,0,\ \text{charge }0\bmod 4). \tag{D5}
$$
The statements split by tensor count. The bicomplex is first quadrant with rotation degree at most six. Vanishing at every position of this line on the second page gives zero total cohomology there, since later terms are subquotients and the filtration in a fixed total degree is finite.

## 5. The linear module in source coordinates

### From the contact table to linear rows

Use unit normalization and the basis of Closure §1. In Cartesian order $1,2,3,4$ take
$$
 b_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 (t^1,t^2,t^3,t^4)=(i\sigma_3,I,-i\sigma_1,b_0),
 \qquad G_{\rm sp}=\tfrac12 b_0\otimes b_0 ,
$$
with the usual Pauli matrices. Label the four vector components by $a=2l+r$, $l,r=0,1$. On every vector or derivative use the matrix $M^\mu_a=t^\mu_{lr}$, i.e. $p_a=\sum_\mu M^\mu_a\partial_\mu$. The inverse coefficients are $\overline{M^\mu_a}/2=\sum_k M^\mu_k(G_{\rm sp})_{ka}$, by direct multiplication. A scalar product of two converted vectors therefore uses $G_{\rm sp}$. Apply the conversion to both symmetric indices of $h$, summing both orders of each independent off-diagonal entry. Multiply spin rows on the right by $-b_0$ on the undotted side and $b_0$ on the dotted side, including the parameters. These are the two blocks of the inverse charge-conjugation matrix in [the coinciding Ward conventions](../check_overlap_coinciding_ward_dec25.py). This basis conversion is distinct from the common matching tensor $b_0$ used below.

The coefficients of $Q_i^0$, the flat part of the four component derivations with parameter on the left, are specified by the following excerpt of `SOURCE` in [the rational table](../check_overlap_ward_numbers_dec26.py), blob `82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a`. Each row varies its **left** letter. These are exactly the rows with an undifferentiated parameter and one matter jet on the right. The letters e,E here designate undotted and dotted parameters. A prefix d differentiates the next test.

```text
J<e R|0:2/3 1:1
J<E g|0:-1
K<e f|0:1
K<E R|0:-2/3 1:-1
R<e dK|0:3/4 2:1/4 3:-1/4
R<E dJ|0:-3/4 1:-1/4 3:1/4
f<E dK|0:-2/3 1:-1/3
g<e dJ|0:2/3 1:1/3
T<e K|1:-1 2:-1 3:-2
T<E J|1:-1 2:-1 3:-2
```

Here is a component prescription equivalent to the matching and lowering rules of `Word` and `Rule` in that file.

1. Order the left and right bits separately. First take the parameter bit, then any derivative vector, then the input vector and its possible extra spin bit. Append the output bits in the same vector-then-spin convention. A symmetric tensor has two vector labels. For $i=0,1$ take e with bit $i$, and for $i=2,3$ take E with bit $i-2$.
2. For an output bit $a$ append $1-a$ with prefactor $(b_0)_{1-a,a}$. On each hand list noncrossing matchings recursively by pairing position zero with $1,3,\ldots$ in that order, then enumerating the inside and then the outside, the outside varying fastest. The empty list has one matching. For contraction index $k$ use the quotient and remainder on division by the number of right matchings as the zero-based left and right indices. Each edge contributes $(b_0)_{ij}$ in position order. Sum the products with the displayed rational coefficients.
3. Extend by commuting derivatives, with no derivative acting on a constant parameter. Thus $p_a$ labels a source jet, with no sum-of-momenta quotient. In the original local rule a differentiated parameter or a product of two or more sources also occurs. Section 4 explains why these terms do not enter these linear entries.

For the comparison to Uc, the shifts in the full table are $+\partial u$ and the other terms are minus the contacts in left-parameter order. In particular both T rows represent
$$
 \theta_u^{\nu\rho}(j)=
 a\,t^{(\rho}_{\alpha\dot\alpha}
 \big(\bar\varepsilon^{\dot\alpha}\psi^{\nu)\alpha}
       +\varepsilon^\alpha\bar\psi^{\nu)\dot\alpha}\big)
$$
in physical coordinates, where parentheses average the two orders. Indeed both mixed contacts start with $-a$ in Uc (3). This fixes the sign in N (3). The R rows retain the derivatives of both improvements from Uc (2)–(3). Sections 1–2 of Closure give the coefficient comparison to the [contact tensors](../check_overlap_current_contacts_dec26.py), including the conversion of the current traces in the scalar rows. The table contains no variation of a current by a metric perturbation. That contribution will be restored below.

On $f$ the mixed anticommutators use only the flat rows. The dotted variation involves a differentiated dotted current, and its undotted variation has no connection shift. The same-chirality anticommutators vanish by (D1) on the projected rows. Writing $\tau_{ij}=\tau^a_{ij}p_a$, they give
$$
 \tau_{02}=-p_3,\qquad \tau_{03}=p_2,\qquad
 \tau_{12}=p_1,\qquad \tau_{13}=-p_0 . \tag{D6}
$$
The brackets are symmetric, with zero same-chirality entries. For a direct sign check, the vector letter in `ETA` is $x=-c_0$ in the unit frame, since the table comparison subtracts the vector variation. The ordered mixed term has $x_{2l+r}=-2\,{\rm e}_l{\rm U}_r$ for the two parameters. Pairing with $p$ by $G_{\rm sp}$ gives $-(-1)^{l+r}p_{3-2l-r}$ per ordered pair. The minus between the evenized commutator and the component anticommutator gives exactly (D6) from this $x$. By (D1) and projection in §4 this is the translation on every retained jet.

### The curvature term is forced

At constant parameter the only additional linear term is the spin connection in the shift of the vector-spinor of the acting chirality. Indeed a frame or connection correction to a term already containing a matter source has at least two sources, the restoring action on $j$ has a factor $j$ besides the tangent, and a frame correction multiplying $\partial u$ vanishes here. In Cartesian coordinates $e=I-h+O(h^2)$ and $\gamma=I+2h+O(h^2)$. For the connection $\omega_n=e^{-1}(\partial_n e+\Gamma_n(\gamma)e)$ this gives
$$
 (\omega_n^{(1)})_{cd}=\partial_d h_{cn}-\partial_c h_{dn}.
$$
The missing curl with indices $m,n$ is the coefficient of the parameter in $\rho_{\rm spin}(\partial_m\omega_n^{(1)}-\partial_n\omega_m^{(1)})u$, with $\rho_{\rm spin}(\Omega)u=-\tfrac12\Omega_{cd}u\mathsf S_{cd}$ as in (M3). This is a linear combination of the degree-two curvature rows, of dimension $10\cdot10-4\cdot20=20$. In particular there is no unknown auxiliary derivative in this correction.

For a $\psi$ curl $C$ write this missing part as $L_i C$ for $i=0,1$. Then
$$
 Q_j^0(L_i C)=\tau_{ij}C-Q_j^0 Q_i^0 C-Q_i^0 Q_j^0 C,
                      \qquad j=2,3 . \tag{D7}
$$
Indeed $Q_j$ has no connection correction on $C$, both flat variations of $C$ are auxiliary jets, and only the known stress row is needed on $L_i C$. Apply the projected mixed bracket. For a $\bar\psi$ curl exchange the hands. This proves existence from the source law.

There is also a direct injectivity proof. Fix an order-two derivative multi-index and let $B$ be a symmetric coefficient on that jet of $h$. Applying the two opposite components to the linear form $B:h$ gives, by the stress row, all contractions of $B$ with $\operatorname{sym}(v\otimes w)$, where $v$ is a vector slot of an arbitrary current jet and $w^\rho=t^\rho_{\alpha\dot\alpha}$ for a parameter and a current spin index. As those two spin indices vary, the four $w$ span the vector space by invertibility of $M$. Independent current jets and symmetry of $B$ now force $B=0$ if both maps vanish. Different derivative multi-indices remain independent for constant parameters. Thus the stacked maps are injective even on the full symmetric Hessian row space, and have rank 20 on its curvature subspace. The argument uses both opposite components and keeps the auxiliary rows fixed.

Equations (D7) can therefore be solved in rational coordinates by stacking the two images of each of 20 independent curvature rows and expressing the two right sides in those columns. This determines all $2\cdot 2\cdot 12$ corrections. Closure §4 also describes the comparison with the curl of the metric shift. Apply ordinary commuting derivatives to these rows for every prolonged curl. The resulting $Q_i$ act on the actual linear row space since they were derived by restriction of the rigid transformations. In particular all linear curl and curvature identities are respected, even for rows with several presentations.

In [the word generator](ce/spin.py), `connection` applies the spin connection **before** curling. For vector slot $a$, output spin bit $b$ and input spin bit $q$ the extra row is
$$
 \frac14\sum_{s=0}^1 (-1)^{\lfloor l/2\rfloor+(l\bmod 2)}
                (p_k h_{aj}-p_j h_{ak}),\qquad k=3-l ,
$$
where $(j,l)=(2b+s,2q+s)$ on the undotted side and $(j,l)=(2s+b,2s+q)$ on the dotted side. Indeed the two converted vector legs of $\omega^{(1)}_a$ give $p_k h_{aj}-p_j h_{ak}$. To act on a vector, contract the $k$ leg with $(G_{\rm sp})_{kl}$. The vector representation is the tensor product of the two spin representations, so the skew action there is $U\otimes I+I\otimes U'$ with both spin actions traceless. Half the partial trace over the spectator bit gives the appropriate spin action. This accounts for both factors of $1/2$. Equivalently, the curl of this row is a curvature row, and checking the mixed brackets on the lowest curls as in `geometry_tests` identifies it uniquely by (D7). No extra choice of a curvature coupling enters the matrices.

### Supertranslation differential

Use exterior $z^a$ dual to $p_a$ and commuting $\lambda_i$ in the parameter basis. For any linear tensor row $t$ the differential is
$$
 \begin{aligned}
 Dt&=\sum_i\lambda_i Q_i t+\sum_a z^a p_a t,\\
 D\lambda_i&=0,\qquad
 Dz^a=-\sum_{i<2,\ j\ge2}\tau^a_{ij}\lambda_i\lambda_j .
 \end{aligned} \tag{D8}
$$
Here $D$ without an index is the supertranslation differential. It uses the odd Leibniz rule. The contribution $\tfrac12\lambda_i\lambda_j\{Q_i,Q_j\}t$ cancels $(Dz^a)p_a t$, the mixed terms vanish by $[Q_i,p_a]=0$, and the two translations cancel by antisymmetry. The square is an even derivation, so $D^2=0$ on products. Rotations intertwine $D$ by §4, or by invariance of the matching tensors and the connection expression.

Each bit $0,1$ has Cartan weight $1,-1$ in its own $\mathfrak{sl}_2$. Raising replaces each occurrence of $1$ in turn by $0$. This acts also on derivative bits and on $\lambda_0,\lambda_1$ on the left and $\lambda_2,\lambda_3$ on the right. The $Q_i$ are dual to these parameter components. On $z$ use the **negative transpose** of the derivative action, with opposite Cartan weights. Equivalently set
$$
 t_{lr}=(-1)^{l+r}z^{3-2l-r},\qquad
 Dt_{lr}=\lambda_l\lambda_{2+r},\qquad
 \sum_a z^a p_a=\sum_{l,r}(-1)^{l+r}t_{lr}p_{3-2l-r}.
$$
The $t_{lr}$ here are translation ghosts with ordinary bit raising. They are distinct from the Cartesian spin tensors $t^\mu$. Thus letters $0,\ldots,3$ of the word calculation are $\lambda_0,\ldots,\lambda_3$, and letter $4+2l+r$ is $t_{lr}$.

## 6. Finite exactness and the nonlinear lift

### What the matrices compute

The [word construction](ce/WORDS.md) specifies the finite data for (D5). The [direct exactness certificate](ce/README.md) explains the identities used on these data. The following construction also permits a direct calculation in any independent basis of rows of definite Cartan weight.

Fix $W$, supertranslation degree $q$, tensor count $n$ and an **integer** charge $Z$ divisible by four. The differential (D8) preserves the integer charge even though only the congruence is required of the anomaly. Keep both signs, including nonzero multiples of four. If $k$ of the ghosts are translations, select a $k$-element subset of the four translation letters and a multiset of $q-k$ spin ghosts. The tensor part must have doubled weight
$$
                  2W+q+k,\qquad 0\le k\le\min(q,4).
$$
Enumerate graded monomials of that exact budget from the rows of §3. A tensor of derivative order $m$ costs $2m$ for $h$, $2m+1$ for either current and $2m+2$ for an auxiliary. Use the minimum derivative orders $2,1,0$ respectively. Each odd generator occurs at most once. At middle degree five the tensor weight bound is $9/2$, and at preceding degree four it is four. The degree-six image may reach weight five and must keep those rows. At degree two the same formula gives a bound of two in the middle and three in the target. Thus the word lists are finite even though the spin ghosts commute. For checking two successive operations on an individual generator of doubled weight at most nine, [the generator checks](ce/audit.py) allow twice the increase by two, taking the row basis through thirteen and the action through eleven. This larger bound concerns intermediate generator terms before cancellations.

At each of the preceding and middle degrees form the words of Cartan weight $(0,0)$. For each word apply both raises, tagging the two sets of output rows separately. The common kernel of these maps gives the entire invariant space. Indeed every finite-dimensional spin representation splits into products of two highest-weight strings. A vector of weight zero killed by both raises lies in the trivial strings on both sides. In particular if $m_{ij}$ denotes the number of words at Cartan pair $(i,j)$ then the invariant dimension is
$$
                           m_{00}-m_{20}-m_{02}+m_{22}.
$$
This follows by subtracting strings containing weight two from strings containing weight zero on each side. One may use homogeneous independent rows in the free jets, or take highest vectors in the row spaces and extend them by lowering. In free jet coordinates the highest vectors at each pair of nonnegative weights are the common solutions of the two raising equations and the requirement that the row annihilate $\mathcal G$ (the latter is empty for auxiliaries). For a highest vector $v$ of weights $(a,b)$ take
$$
 v_{ij}=\frac{(a-i)!(b-j)!}{a!b!}F_L^iF_R^j v
         \quad(0\le i\le a,\ 0\le j\le b),
$$
where $F_L,F_R$ are the lowerings. The relation $E_L F_L^i v=i(a-i+1)F_L^{i-1}v$ and its right analogue give raising coefficients $i,j$ at position $(i,j)$. These are changes of basis on the linear tensors, inducing invertible maps on their graded powers.

Form each differential column by replacing one occurrence at a time by (D8). Multiply by $(-1)^m$ for $m$ preceding odd letters, then include the sign for sorting the resulting odd letters. Repetitions of an even letter contribute separately. Repeated identical odd letters give zero. Keep all middle coordinates for the incoming map. For the outgoing map use the full Cartan-zero output, or discard only rows identically zero on its **unrestricted** Cartan-zero domain. No basis of target invariants is required since closure is tested by equality to zero in the ambient space.

The following table uses ordinary weights. The ranks are for the invariant domains. Each row sums over $n$ and $Z$.

| Density weight $w$ | $W$ | Middle $q$ | Preceding dimension | Middle dimension | Incoming rank | Outgoing rank |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | $-4$ | 2 | 0 | 0 | 0 | 0 |
| 0 | $-4$ | 5 | 1 | 1 | 1 | 0 |
| 2 | $-2$ | 2 | 0 | 0 | 0 | 0 |
| 2 | $-2$ | 5 | 16 | 40 | 13 | 27 |
| 4 | $0$ | 2 | 1 | 7 | 1 | 6 |
| 4 | $0$ | 5 | 428 | 1483 | 350 | 1133 |

For example the last middle dimension is $31128-23940-23940+18235=1483$. Its tensor counts $1,2,3,4$ contribute $61,780,585,57$ respectively. At $W=-4,q=2$ the budget is negative. At $W=-2,q=2$ only the two Cartan-zero words $t_{00}t_{11},t_{01}t_{10}$ occur. Their two raising equations have matrix $\left(\begin{smallmatrix}1&-1\\1&1\end{smallmatrix}\right)$ up to row order and signs, with zero kernel. At $W=-4,q=5$ the invariant primitive in degree four comes from the product of all four translation ghosts. Its differential is nonzero by (D6). This constant-coefficient cochain must be kept during the calculation.

For clarity about coverage, in the sector convention $(2W,q,n,Z)$ there are 24 blocks with nonzero middle invariant space. The preceding and middle domains of these blocks contain 37,343 Cartan-zero words before imposing the raises. A further 13 nonempty Cartan-zero domains, with 55 words in all, have zero invariant space. In the 24 blocks the outgoing Cartan-zero target has 146,036 candidate words. Of these 140,204 occur in columns before restriction to invariants. The remaining 5,832 rows are identically zero there by the support construction in [the word matrices](ce/ambient.py). Retaining all reached rows includes 28,600 that become zero upon restriction. The distinction is relevant even for the first nonempty block, where six rows are reached and all six vanish on invariants.

### Why the finite identities give (D5)

Here $X,Y$ denote integer matrices only. In the word bases take $E,F$ to be the stacked raises at the preceding and middle degrees and take $X,Y$ to be the respective differentials multiplied by $25200$. Section 2 of [the word calculation](ce/WORDS.md) describes how the integer entries are obtained from (D8). Exactness on these lists can be verified as follows.

* For the middle kernel use columns $V$ with $FV=0$, $VJ+TF=cI$ and $JV=cI$ for a nonzero integer $c$. Here $J,T$ are witness matrices. Hence $Fx=0$ implies $x=Vz$ with unique $z=Jx/c$. Use the corresponding independent identities for columns $U$ and $E$ in the preceding degree. A zero-column witness proves triviality of a raising kernel even when its word list is nonempty.
* Check $XU=VA$ and form $G'=YV$ on the specified output rows. The remaining identities are $G'A=0$ and $AH+SG'=dI$, $d\ne0$, with the indicated matrix dimensions and support bounds. These are the integer row tests of [the split](ce/Split.lean), [the kernel bases](ce/SingletCore.lean) and [the matrix transport](ce/RawCore.lean).
* If $Fx=Yx=0$, then $G'z=0$ and $AHz=dz$. Thus
  $$
             y=\frac{25200}{d}UHz,\qquad Ey=0,\qquad (X/25200)y=x .
  $$
  Conversely $YXU=YVA=G'A=0$, so every invariant image is closed. These implications over characteristic zero are the normalized statement of [RawFields](ce/RawFields.lean). The numerator $25200$ undoes the clearing of denominators in the differential. The one-dimensional incoming example in [Example](ce/Example.lean) already requires it.

These are identities over the integers followed by division by nonzero scalars. They give a primitive for each invariant cycle, independently of reconstructing ranks from congruences. The ranks can also be read off from the split. The endomorphism $AH/d$ has image in $\operatorname{im} A$ and fixes this image because $G'A=0$. Its trace is the incoming rank by injectivity of $V$. The complementary trace is the outgoing rank since $\ker G'=\operatorname{im} A$. Alternatively one may reproduce the table by rational elimination on each of $XU,YV$ using any rational bases of the two raising kernels. By (D8) the sum of the two ranks cannot exceed the middle dimension. Equality in each row of the table leaves no cohomology in any sector, since the deficits are nonnegative separately. This proves (D5). The generated statement `ceWordExact` described in [the reproduction instructions](ce/WORDS.md) concerns the indexed matrices. Its nonempty cases are the 24 normalized exactness assertions, with the 13 zero-domain assertions separate. The identification with source jets uses §§3–5 and the enumeration above.

### Lifting in the two filtrations

Project $A_0(z)$ to the quotient of (D4). At its least remaining tensor count $n$ the component is $s_0$-closed, since $s_+$ raises that count. By §4 and (D5) choose a degree-four primitive at the same weight, charge modulo four and count. Subtract its full $\bar s$-variation. The residual cocycle starts at strictly higher count, including the effects of the nonlinear ghost laws. At degree five the upper counts at $W=-4,-2,0$ are respectively $0,2,4$. Thus this procedure stops. Lift the resulting quotient primitive and apply the complete pair contraction of §3 to the residual. This produces a constant-coefficient pure jet cochain $P$ of ghost number four with
$$
                              s_z P=A_0(z).
$$
Choose the even part, since the right side is odd. All steps take place in the prescribed weight and charge. This argument uses nilpotence of the *nonlinear* differential on the source and ghost jets. The linear square-zero test alone would not justify the subtractions.

## 7. Return to admissible scalar functionals

### Extracting a constant-coefficient density

Return to the original jet coordinates, including expansion of every $s_z y$ in (D4), **before** extracting any coefficient of $z$. This matters because a partner may itself contain undifferentiated transport. By §3,
$$
 B=\left[P+K_x\widetilde A\right]_{z=c+dx},\qquad
 A=(s+d)B,\qquad A_4=sB_4^0+dB_3^1 ,
$$
where the subscript and superscript on $B$ are form degree and ghost number. The second summand of $B$ contains a spin ghost jet, so $B_4^0$ is precisely the part obtained by replacing four undifferentiated $z$ in $P$ by the corresponding $dx$, in fixed orientation. It has constant coefficients, and its density has weight $W+4=w$. In particular this argument has retained the effects of all explicit forms in the shifted cocycle. It requires no assertion that arbitrary $x$-independent closed exterior forms are exact.

The form $B_3^1$ has a ghost and hence is compactly supported on compact parameter tests even with its possible explicit $x$. Its derivative integrates to zero. Drop the source-independent density from $B_4^0$ now, to avoid integrating a constant over all space. This has zero $s$-variation. Integrate the rest to obtain $L$. Reading off the independent $c$ and $\lambda$ equations gives (D3) in the original evenized convention. At a polarized block $I$ of sources the total number $k$ of test derivatives satisfies
$$
             k=w-\sum_{i\in I}\mathrm{wt}(\mathcal J_i)
                \le 4-\tfrac12\,\#(\psi,\bar\psi)-\#(V,f,g).
$$
This is exactly the scalar bound in Stress (2), with arbitrarily many stress slots. The polarization gives graded symmetry. The spin and finite charge averages of $L$ remain solutions by equivariance of the two laws and invariance of the given right side. These averages can be taken on each finite coefficient space.

### Single insertions and the volume term

At weights two and four every term linear in a source has a derivative and integrates to zero by compact support. Remove these terms. At weight zero the only possible density is a formal function $F(h)$ with $F(0)=0$. We can solve its vector equation completely.

Use the symmetric full-contraction gradient $B_h=\partial F/\partial h$ and the matrix pairing $U:V=\sum_{ij}U_{ij}V_{ij}$. From $X_vh=v\cdot\partial h+\operatorname{sym}(AG)$, $G=I-2h$, integration by parts gives
$$
            0=X_v\int F(h)\,d^4x
              =\int (B_hG-FI):A\,d^4x .
$$
Thus $\partial_j(B_hG-FI)_{ij}=0$ for arbitrary jets. The matrix depends only on undifferentiated $h$. For each $j$ the first derivatives $\partial_j h_{kl}$, $k\le l$, are independent, so the matrix is constant. By rotation invariance its value at zero is $\kappa I$. Hence
$$
 B_h=(F+\kappa)G^{-1},\qquad
 d_h\log d_\gamma=G^{-1}:d_h h,\qquad
 F(h)=\kappa(d_\gamma-1).
$$
For the last equality differentiate $(F+\kappa)/d_\gamma$ and evaluate at zero. No division by $\kappa$ is needed. The possible linear term is $\kappa\operatorname{tr}h$.

Its effect in the flat weight-zero equation is
$$
 \left.Y_u L^{[0]}\right|_{h=0}
       =\kappa\int\operatorname{tr}\theta_u(j)\,d^4x.
$$
This pairing is nonzero as a functional. In the stress row of §5 choose a parameter component and an opposite current component with nonzero matching $t^\mu_{\alpha\dot\alpha}$. Give them independent odd marks times the same nonzero real compact profile $\phi$ and set the other tests to zero. The coefficient of the ordered pair of marks in the trace integral is a nonzero multiple of $a\int\phi^2\,d^4x$. Thus $\mathcal A_u^{[0]}[0,j]=0$ forces $\kappa=0$, excluding the whole volume term and every tadpole.

This last hypothesis is sharp. Without it, $L_*=\int(d_\gamma-1)\,d^4x$ is vector invariant and $\mathcal A_u=Y_uL_*$ satisfies (D2) by (D1). Its flat pairing above cannot be produced by any admissible primitive without a linear term. In the finite calculation the degree-four cochain with no tensors at $W=-4$ is allowed. Excluding it there would change the complex. To see the link explicitly, use Cartesian indices $1,\ldots,4$ and put $Z_4=z^1z^2z^3z^4$, $\beta^i=\delta z^i-z^j\partial_j c^i$. The transport of $d_\gamma$ vanishes when multiplied by $Z_4$, and the divergence in its density law cancels the vector-derivative terms in $\delta Z_4$. Therefore
$$
 \delta(Z_4 d_\gamma)=Z_4 Y_\lambda d_\gamma
 +d_\gamma\sum_{i=1}^4(-1)^{i-1}z^1\cdots\widehat{z^i}\cdots z^4\,\beta^i .
$$
The second term has at most three explicit forms after $z=c+dx$, since $\beta$ is quadratic in spin ghosts. The four-form component is exactly the anomaly of $L_*$. Thus the background term of a pure jet primitive can matter before the four-form extraction even though an additive constant can be removed afterwards.

### Reflected order and the joint prescription

Return to physical coordinates. To state the real projection explicitly, write $D_{\rm r}=\operatorname{diag}(1,1,1,-1)$, $d_\mu=(D_{\rm r})_{\mu\mu}$ and $(H_0,H_1)=(b_0,-b_0)$. Let $\tau$ conjugate coefficients, pull profiles back by $D_{\rm r}$ and reverse Grassmann order while fixing real odd generators. With row tests $\psi_s=(\psi,\bar\psi)_s$, $u_s=(\varepsilon,\bar\varepsilon)_s$, use the involution of Multiplet §2,
$$
 \begin{aligned}
 (\psi^\#)_{1-s}^\mu&=-d_\mu\tau(\psi_s^\mu)H_s,&
 (u^\#)_{1-s}&=-\tau(u_s)H_s,\\
 V^\#&=-D_{\rm r}\tau(V),&(f^\#,g^\#)&=(\tau(g),\tau(f)),\\
 h^\#&=D_{\rm r}\tau(h)D_{\rm r},&v^\#&=D_{\rm r}\tau(v).
 \end{aligned}
$$
The odd test is put back on the left after reversal. In the integral change the reflected variable back with absolute volume. Multiplet §4 and Closure §2 supply equivariance of the source laws. In the application, taking the vacuum in (M7) gives $\mathcal A_u=F_1^{-1}Y_uF_1$ since $F_1(0)=1$. The reflection of $F_1$ and the source law therefore give
$$
                    \mathcal A_{u^\#}(\mathcal J^\#)
                          =\tau\big(\mathcal A_u(\mathcal J)\big).
$$
This is the additional reality hypothesis in Theorem 2. Consistency alone is complex linear and does not imply it.

For a simultaneous complex solution set $L^\star(\mathcal J)=\tau(L(\mathcal J^\#))$. By the chain rule $X_vL^\star=0$ and
$Y_uL^\star=\tau(\mathcal A_{u^\#}(\mathcal J^\#))=\mathcal A_u$. Hence $(L+L^\star)/2$ is a solution with the required reality. Reflection normalizes rotations and charge and preserves locality, the derivative budget and absence of singletons. This projects a single solution for both chiralities. After removing a real odd mark, the fixed spin rows are $(z,-\bar zH_0)$ for $z\in\mathbb C^2$, giving the four real directions with reflected profiles as in Multiplet §2.

In the real case use this projection before exponentiating. The chain rule gives $X_v(e^{-L}F_W)=Y_u(e^{-L}F_W)=0$ on the multiplet. On all the representative sources use $e^{-L\circ\pi}F_W$ with the projection $\pi$ of Multiplet §6. It intertwines $X$ since the frame compensator depends only on $h$. Each numerical block multiplies the entire untouched complement. The exponential sums all disjoint selections of such blocks, including disconnected contributions, and $e^L$ gives the inverse. Locality separates blocks across a strict gap and the absence of a constant and singletons preserves the normalization and individual fields. This proves Theorem 2.

The result is an implication for the specified background source law and the common local number. It does not establish the analytic limit, vacuum energy, reduction of field terms to that number, or positivity of an initial state. Nor does it identify every coincident numerical product with a previously fixed prescription or assert supersymmetry on arbitrary microscopic sources.
