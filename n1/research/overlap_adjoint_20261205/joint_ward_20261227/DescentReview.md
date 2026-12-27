# Independent review of the local primitive for the joint Ward identities

GPT-6.3 Astra AI review, operated by Guo Shaoyang

## Conclusion and inputs

I find the implication in Theorem 2 of *A local primitive for the stress and supercurrent Ward identities* valid for the specified source law. Given off-shell closure (D1), a common scalar anomaly satisfying (D2) and the stated symmetry, weight and flat normalization conditions, the two finite exactness statements (D5) suffice for a local scalar $L$ satisfying both equations in (D3). The result holds coefficientwise at arbitrary stress degree. Reality uses a further covariance property of the anomaly.

I reviewed the passage from the source law and the linear calculation to this conclusion. I take the finite matrix identities as input. I did not repeat the large matrix computations, establish the analytic hypotheses of the physical application or independently prove the reduction to a common number. This is an AI mathematical review. The nonlinear argument is outside the scope of the finite formal certificate.

| Text reviewed | SHA-256 |
|---|---|
| *A local primitive for the stress and supercurrent Ward identities* (Descent) | `7165f29e7187c9fa6dde638c13c34a0c6340d6f6dc66723e73aef74bd503e363` |
| *Joint Ward identities for the stress tensor and both supercurrents* (Multiplet) | `7a3a72d245fe47db206a9181a4f8161ff324d227dd089b292e85880e63ce8fe2` |
| *Off-shell closure of the current multiplet and its linear jet complex* (Closure) | `57a1fac85f90cb378c5c15c21d3670e0b6c27d9ae615f02634d1b640b8eddd75` |

The source references are at revision `0d9f05203b3f9541830535dd9acb488aef6368af`, with Ward table blob `82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a`. The finite input is *Exact invariant supertranslation calculation on words* and its accompanying certificate, Git tree `9a61856cfa92c00cce70fed265524a2f73c1a8d7` at revision `138b47ec013396b380f856ae98eb672b2c489f7f`.

## 1. From the physical bracket to a cocycle

The differential uses the full laws in (M3), (M4) and (M8). I checked the weights and integer charges of the 26 source rows, seven vector rows and five bracket rows in the fixed table. All are homogeneous. The frame and its inverse have weight and charge zero. A covariant derivative adds one unit of weight. Both the restoring rotation and the density conversion respect the assignments. The powers of $\sqrt a$ are accounted for by counting the current and spin parameter inputs and subtracting the current outputs. The positive real rescaling commutes with reflection.

At each source degree the variation is a derivation replacing one factor. Only a shift can lower that degree, and then by one. This gives continuity in the formal expansion, including when a structure function is inserted before all parameter derivatives. Charge parity forces an odd number of currents in a scalar with one spin parameter. Inversion and the charge congruence give even weight. Together with the order bound these facts select $w=0,2,4$. The scaling argument separates the three weights on integrated functionals.

With odd marks $\alpha,\beta$ on the left, the product of two shifted spin parameters contributes $-u_i t_j-t_i u_j$ to the coefficient of $\alpha\beta$. In particular the diagonal term has a factor of two. The part of $s^2$ varying the source coefficients produces the frozen commutator. The ghost variation inserts its negative, including the derivatives of the structure functions. The mixed vector–spin equation on the anomaly therefore has sign $X_v\mathcal A_u+\mathcal A_{\widetilde u_v}$. The spin–spin equation has sign $Y_u\mathcal A_t-Y_t\mathcal A_u-\mathcal A_\eta$. Both vanish after integration.

The remaining nilpotence test is essential. Since $s^2$ vanishes on source jets and commutes with $s$, its ghost components act by a zero source variation. At their first nonzero source degree the symmetric gradient and spinor gradient must vanish separately. Extract coefficients of independent marks and polarize even repetitions. Each coefficient has at least one ghost slot, so multiplication by any one component of the total momentum is injective in the polynomial ring **before integration**. The diagonal gradient equations suffice. This rules out a local reducibility parameter even though the unprolonged background has rigid stabilizers.

## 2. Horizontal forms and explicit coordinates

Write exterior generators on the left and contract them by odd left derivations. For a polarized coefficient choose the sum $k$ of all slot momenta as the last independent vector. At form degree four, integration by parts off the last profile tests exactly the restriction to $k=0$. This also covers a single slot, where the restriction is just the constant term. The last test is arbitrary and the other jets can be prescribed at a point. At lower degrees use horizontal closedness. On $k$-degree $\ell$ and form degree $p$,

$$
\left\{k_\mu dx^\mu\wedge,\ \partial_{k_\nu}\iota_\nu\right\}
 = \ell+4-p .
$$

The only vanishing denominator was excluded by the integrated identity. Averaging the polarized answer with the Koszul signs for permuting odd slots restores the required symmetry. Removing a momentum and a form generator preserves $W=w-4$. At total degree five the positive jet weight is bounded by $W+5$, since each ghost or form generator has weight at least $-1$. The homotopy preserves the number and species of slots. In particular a differentiated spin ghost can turn into an undifferentiated one, but the last spin ghost cannot disappear.

This observation also resolves the explicit-coordinate issue. The ideal of **all** spin ghost jets is stable under $s$ because a vector–vector bracket has no spin component. Every descended form belongs to that ideal. On replacing $c$ by $z-dx$, transport on each prolonged generator combines with the horizontal differential to give transport by $z$. The skew vector derivative is unchanged. The remaining explicit $dx$ factors still have to be treated.

For a term with $r>0$ explicit form generators at fixed $z$, the correction is $x^\mu\iota_\mu/r$ on that term. Its anticommutator with $s_z$ vanishes by the graded rule. The explicit coordinate differential gives back the term on the closed sum. This operation is used once, so the correction is at most linear in $x$. It retains a spin ghost. Even after expanding $z=c+dx$ it has no ghost-free four-form. Its three-form of ghost number one is compactly supported on the parameter tests, and its horizontal derivative integrates to zero. Thus a primitive for the pure ghost cocycle suffices. There is no need for an unrestricted Poincaré lemma on constant forms or a completion in coordinate powers.

## 3. Two filtrations with different roles

At a fixed Taylor order a curl-free vector-spinor is a gradient. For the symmetric source, vanishing linear curvature makes $\Gamma_{ijk}=\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij}$ closed in the first index. One radial integration followed by symmetry in the first two indices permits a second integration. This recovers a vector Hessian. A constant symmetric remainder comes from a linear vector. Thus the linear rows, taken inside free jets, span precisely the annihilator of the shift image. This construction includes the low orders and automatically accounts for the linear Bianchi relations.

In (D4) write $b_y=s_z y$. At zero sources the coordinates $b_y$ detect all positive spin ghost derivatives and all vector ghost derivatives except the skew first derivative. The square linear system on these eliminated derivatives has an invertible constant part. The remaining coefficients have positive source degree. Recursive substitution is local. At ghost number $q$ the entire negative weight is bounded in magnitude by

$$
B_q=\tfrac12(q+\min(q,4)).
$$

Only the four odd $z$ can cost a whole unit each. Every positive-weight factor thus has weight at most $W+B_q$. For the inverse of one ghost coordinate use its own weight and $q=1$. This limits the required derivative orders even in the recursion. Undifferentiated $h$ supplies the only unrestricted multiplicity at weight zero.

The ideal $I=(y,b_y)$ is stable under $s_z$ since $s_z b_y=0$. On $I^r/I^{r+1}$ the operator $\sum y\partial_{b_y}$ anticommutes with the unpaired differential, and its anticommutator with $\sum b_y\partial_y$ counts **both** members. This holds for odd $y$ with even partner as well. Dividing by $r>0$ solves the leading residual. At each step one subtracts the full differential of the lift. At pair count $r$ a degree-four correction has original source degree at least $r-4$, and its differential has degree at least $r-5$. Hence for source degree $N$ counts above $N+5$ cannot contribute. This proves the required convergence of both sums.

Only in the quotient by $I$ does one filter by the number $n$ of linear tensors. Prolongation has to precede projection since a derivative of an eliminated potential can survive. At tensor count zero the unpaired parameter jets are rigid. For a rigid variation $R$, the bracket at zero sources puts $R'_0\operatorname{im}\mathcal G$ in $\operatorname{im}\mathcal G$. Thus its induced linear action is independent of the chosen complement. Corrections to eliminated ghost jets start at positive tensor count. In a pure shift they are annihilated by the curvature or curl identity on arbitrary parameter jets. In a source-linear term they contribute at least two tensors.

For the skew first derivative $\Omega$, differentiating transport at tensor count zero gives $(\partial_j z^k)(\partial_k z^i)=-(\Omega^2)^i{}_j$. The derivative of the mixed translation vanishes at that count because the frame and spin parameters are constant there. The spin structure function $\eta$ also vanishes there. Thus the count-preserving ghost law is the semidirect product law, with no rotation in the supertranslation bracket. The rest of $\bar s$ strictly raises $n$ on every generator. The quotient bounds at degree five are $n\le 0,2,4$ for $W=-4,-2,0$, respectively.

## 4. A direct test of the rotation contribution

Here is a way to check the rotation step without a spectral sequence. Work at fixed $n,W$ and charge congruence. The rotation module $M_q$ includes the supertranslation ghosts as well as the tensor coefficients. Each $M_q$ is a finite-dimensional representation of the connected compact group $\operatorname{Spin}(4)$. Invariant Hermitian products are available by averaging. Write $R_a$ for the infinitesimal actions in an orthonormal compact basis and put

$$
C=\sum_a R_a^2,\qquad h=\sum_a \iota_a R_a .
$$

On rotation cochains the bracket term cancels the commutator of the $R_a$ in $\{d_{\mathfrak k},h\}=C$. Also $\{d_{\mathfrak t},h\}=0$. Indeed the supertranslation differential intertwines the $R_a$, and moving it past a rotation contraction contributes a minus. Thus $hC^{-1}$ contracts the **total** linear differential on the complement of the invariant coefficient modules. This complement is preserved since $C$ commutes with both differentials and its kernel consists exactly of the invariants.

What remains is the tensor product of the trivial-coefficient rotation complex and the invariant supertranslation complex, with the usual odd sign. In either three-dimensional simple summand the bracket is an isomorphism from two-vectors to vectors. Dually the degree-one and degree-two terms cancel, leaving degrees zero and three. For the two summands together write $\nu_L,\nu_R$ for the three-classes. The only contributions at total degree five are

$$
H^5_{\rm inv}(\mathfrak t)
\ \oplus\ (\mathbb C\nu_L\oplus\mathbb C\nu_R)\otimes H^2_{\rm inv}(\mathfrak t),
$$

with the fixed tensor coefficients understood. Both vanish by (D5). As a check on necessity, replacing the supertranslation ideal by a trivial two-dimensional even abelian ideal with trivial coefficients would leave both volume classes times its top form, despite vanishing fifth cohomology of that ideal. The degree-two test is substantive.

## 5. Linear input and nonlinear lift

At constant parameters the mixed brackets on $f$ use the flat rows alone. The translation signs in (D6) follow from pairing the listed vector $x=-c_0$ with derivatives by $b_0\otimes b_0/2$ and accounting for the two odd parameters. A qualification about ordered compositions is useful. In the dotted–dotted case the coefficient of $p_0^2 h_{33}$ in the connection part of $Q_3 Q_2 f$ is $-1/12$, and in $Q_2 Q_3 f$ it is $+1/12$, in the zero-based spin coordinates. The two contributions cancel. The assertion about flat rows is clearest when made specifically for the mixed brackets.

On a current curl the additional term is the curl of the linearized connection. In a mixed bracket only one hand contributes this term on that curl. Its opposite variation is the known stress row, giving (D7). At each Hessian multi-index the opposite parameter and current spin indices generate four independent vector directions through $t^\mu$. Pairing an unknown symmetric coefficient with their symmetrized products with arbitrary current vectors detects every entry. This gives uniqueness on the curvature subspace. Existence uses the stated source closure. In (D8) $z$ acts dually to the derivative labels and $Dz$ cancels the mixed spin square. Odd translation letters and odd current curls both count in the Leibniz sign.

For $k$ translation ghosts the doubled tensor budget is $2W+q+k$. Thus one must keep the degree-six image through doubled weight ten, and both signs of every allowed charge. On the stated finite word spaces the raising kernels implement the invariants. In the notation of Descent §6, $Fx=Yx=0$ gives $x=Vz$ with $z=Jx/c$, so $G'z=0$ and $AHz=dz$. It follows that $25200\,UHz/d$ maps to $x$ under the original differential. The factor restores the normalization. This argument uses the supplied full identities and the identification of their domains with the word spaces.

At the lowest remaining tensor count solve for a degree-four primitive of the linear differential in the same weight and charge sector. Subtract its full $\bar s$ variation. Nilpotence preserves closedness, and the new residual begins at higher count. This terminates by the quotient bound. Lift once to the paired algebra and use the complete contraction of §3 above on the residual. The two operations require different estimates. In particular tensor count need not control the unbounded powers of $h$ in the lift.

## 6. Recovery, normalization and reflection

Expand every partner $s_z y$ back into the original jets before replacing $z=c+dx$. A partner can itself contain transport. Taking the ghost-free four-form then yields a constant-coefficient density of weight $w=W+4$. Drop its constant before integration. The two independent ghost coefficients give $X_vL=0$ and $Y_uL=\mathcal A_u$. The derivative order on a block is $w-\sum_i\mathrm{wt}(\mathcal J_i)$, as required. At weights two and four any singleton contains a derivative and integrates to zero.

There are two checks at weight zero.

* For a scalar density $F(h)$ with $F(0)=0$, integration by parts in the vector law shows that $F_h(I-2h)-FI$ is divergence-free. Independence of the first jets makes it constant. Rotation averaging makes the constant $\kappa I$. Differentiating $(F+\kappa)/d_\gamma$ then gives zero, so $F=\kappa(d_\gamma-1)$. The flat spin variation pairs an arbitrary parameter with an opposite current through $\operatorname{tr}\theta_u$. Independent odd marks and the same real bump on a nonzero matrix component detect $\kappa$. Without the flat condition this volume functional gives a consistent anomaly whose primitive must have a singleton.
* Independently, a weight-zero spin anomaly has one current, one spin parameter, any number of $h$ and no derivatives. Suppose its flat part vanishes and $r>0$ is its first stress degree. At degree $r-1$ in the first equation of (D2), only substitution of $K(v)$ in that coefficient survives. The spin parameter is an arbitrary undifferentiated test, so the coefficient vanishes pointwise on every such substitution. At a point $K(v)$ is an arbitrary symmetric matrix. Polarization kills the degree-$r$ coefficient, a contradiction. Thus the entire weight-zero anomaly vanishes in the normalized problem.

For reality, $H_s H_{1-s}=I$ and the reversed odd order gives the test signs in Multiplet §2. Reflection intertwines the evenized variations. The equality $\mathcal A_{u^\#}(\mathcal J^\#)=\tau\mathcal A_u(\mathcal J)$ follows in the application from the reflected vacuum series in (M7), whose constant term is one. Only then is the average of $L$ with $\tau L(\mathcal J^\#)$ a simultaneous real primitive. The fixed spin rows $(z,-\bar z H_0)$ describe four real directions with reflected profiles.

For a test of this hypothesis take $M=i\int fg/d_\gamma\,d^4x$. It is vector invariant and anti-real. Its spin variation satisfies (D2) by (D1). To see that the variation is nonzero, use unit normalization and the converted indices of Descent §5. Take a compact real bump $\phi$ with $p_2\phi\ne0$, the only current component $J_{3,0}=\beta\phi$ in source notation, $f=\overline{p_2\phi}$, and an undotted parameter with bit zero equal to $\alpha$ on these supports. Use independent odd marks $\alpha,\beta$ and compact cutoffs. All other sources vanish. The row `g<e dJ` gives $-2/3$ on $p_2J_{3,0}$ and zero on the other derivative bits. Thus

$$
Y_u M=-\frac{2i}{3}\alpha\beta\int |p_2\phi|^2\,d^4x\ne0 .
$$

This anomaly has vanishing weight-zero part but cannot be the variation of a real primitive. Consistency alone would miss the failure.

Finally, the even scalar exponential multiplies the untouched complement for every allowed exterior. Its inverse changes the sign of the exponent. Projection to the multiplet retains the stress and intertwines $X$ because the frame compensator depends only on $h$. This gives the vector identity on the representative sources and the spin identities on the multiplet. The conclusion uses the same local anomaly for all exteriors, the stated support gaps, and the flat zero-energy input. It supplies no independent proof of the existence of the limiting state or of zero vacuum energy.
