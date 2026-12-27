# Separate review of the stress equations

AI review by a separate GPT-6.3 Astra session, operated by Shaoyang Guo (guoshaoyang-pku), 27 December 2026. The reviewed input is [the four stress notes at 3eb4a2f8](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/3eb4a2f83544eaca04b467df6e7266473eb409cc/n1/research/overlap_adjoint_20261205/joint_ward_20261227). This is a proof review under the stated analytic hypotheses. There was no external human review or new evaluation of the cutoff estimates.

**Scope.** The review supports [Theorem 1](Stress.md) and the freedom statement with the fixed filtered lift, equivariance and read margins stated there. It checked the 36 source entries at the frozen and integration revisions. It treats the underlying separated-field results, one-null identity and measured reflection theorem as inputs. The 24 independent gradients matter, as the last example shows. Continuous rotation averaging requires continuously covariant residuals. For an ordered exterior one must use the whole-list reflection formula as well as the within-label conversion. The auxiliary exterior has the finite-level restriction of Equations Lemma 2(b).

## Polynomial calculation

This checks the polynomial claims at `3eb4a2f83544eaca04b467df6e7266473eb409cc`. No rank computation or output of a supplied checker is used. Work in characteristic zero, with the Euclidean pairing in coordinates. Continuous compact averaging below concerns real or complex coefficients. Write a bar over a module for reduction by the components of $s=p_1+p_2+p_3$. All tensor products of separate momentum slots are external.

## 1. One leg and the surviving class

Use the notation $M_i,S_i,V_i,L_i,D_i$ of TripleConstruction, with the pair generator of internal degree one. For homogeneous vector $f$ of degree $h$ in its own variable, the two tensors $\partial_a f_b+\partial_b f_a$ and $\partial_a\partial_b(p\cdot f)$ contract to
$$
 (h-1)f_b+\partial_b(p\cdot f),\qquad h\partial_b(p\cdot f)
$$
respectively. This gives the displayed section for $h\ge2$. Degree one lifts precisely for a symmetric coefficient and degree zero must vanish. Consequently $D=E[0]\oplus\Lambda^2E[1]$, with multiplication $p^a e_b=e_a\wedge e_b$ and zero on degree one. In $M$ the linear coefficient has opposite characters on two transpositions satisfying the braid relation. Thus $M$ starts at ordinary degree two.

Eliminate $p_3$, solve leg 1, subtract its three divergences, then solve leg 2. Its lift commutes with $d_1$ in these coordinates. Every subtraction preserves all rigid moments, measured in the coordinate system appropriate to that moment. The surviving $G_3$ has two transverse pairs. In the independent variables the simultaneous kernel is $M_1M_2$ by splitting each factor over the field. This identifies the labeled obstruction with
$$
 \ker\big(\overline{M_1M_2D_3}\longrightarrow\overline{S_1S_2D_3}\big).
$$
Indeed quotienting by the remaining allowed $d_3$ uses right exactness, and testing the third slot in the ambient space is projection to $D_3$ after eliminating $p_1$ or $p_2$. Conversely a kernel element lifts to a residual of the form $(0,0,G_3)$ satisfying all tests. In this step $V_3$ and $S_3$ are free, so setting $s=0$ in a product with either simply eliminates $p_3$. No injectivity after specialization of an arbitrary submodule is needed.

## 2. A different proof of the permutation sign

Use the length-two complex $R_i=(M_i\hookrightarrow S_i\xrightarrow{d_i} V_i)$ in homological degrees $2,1,0$. It has only $H_0=D_i$. Put $C=R_1R_2D_3$ and $C'=R_1R_2R_3$, with the usual tensor differential, including the sign from preceding homological degrees. Both resolve $D_1D_2D_3$ as external complexes by vector-space splitting. The augmentation $C'\to C$ is the identity on the resolved module.

In either complex $B$, every summand of $B_0,\ldots,B_3$ has a free momentum slot. Its positive Koszul homology on $s$ vanishes by replacing that variable by $s$ while leaving the other modules as coefficients. Put $Z_{-1}=D_1D_2D_3$ and $Z_j=\ker(B_j\to Z_{j-1})$. The four exact sequences with middle terms $B_0,\ldots,B_3$ give the natural isomorphism
$$
 H_4(s;D_1D_2D_3)
 \simeq \ker(\overline{Z_3}\to\overline{B_3})
 =H_4(\overline B).
$$
The last equality uses $\overline{B_5}\to\overline{B_4}\to\overline{Z_3}\to0$. For $C$, the top term is $M_1M_2D_3$ and its two targets are $S_1M_2D_3,M_1S_2D_3$. Each target after reduction injects into $\overline{S_1S_2D_3}$ because the corresponding quotient has a free spectator $S$. This gives exactly the kernel above. Exchanging the two resolved legs acts on the top term by $(-1)^{2\cdot2}=+1$. The internal shifts of the polynomials contribute no signs.

For the full permutation claim take a degree-four cycle in $\overline{C'}$. Its components are $G_i$ of type $V_iM_jM_k$ and $Y_i$ of type $M_iS_jS_k$, always written in slot order. The differential gives, in the ambient reduced modules,
$$
 (d_1,d_2,d_3)Y_1=(0,-G_2,G_3),\quad
 (d_1,d_2,d_3)Y_2=(-G_1,0,G_3),\quad
 (d_1,d_2,d_3)Y_3=(-G_1,G_2,0).
$$
For instance the $M_1 S_2 V_3$ component of the differential is $G_3-d_3Y_1$. Thus the three single-residual triples with entry $G_i$ define the same class. Degree-five boundaries change $G_i$ only by the divergence of an $S_iM_jM_k$ term. Projection to $C$ sends the cycle to $G_3$ modulo $L_3$ and induces the isomorphism just proved. All homological degrees of the $G_i$ factors are even, so permuting them costs no sign. This proves ordinary $S_3$ equivariance without choosing an order for four individual connecting maps. The internal degree is $n+2$ because each residual keeps two pair generators.

## 3. Vanishing and sharpness

* The surviving residual has degree at least four. The fourth Koszul chain has degree at most $4+3=7$ and vanishes in dimension below four. This leaves only $n=4,5$.
* At $d=4,n=4$, taking leg invariants of the top chains gives $\Lambda^4E\otimes E\otimes\operatorname{Sym}^2(\Lambda^2E)$. In dual coordinates on the skew symbols the cycle condition is $Xf=0$. The specialization $X_{12}=X_{34}=1$, other upper entries zero, proves $\det X$ is a nonzero polynomial. Multiplication by the adjugate gives $f=0$ over the polynomial ring itself.
* At $d=4,n=5$ the differential out is zero and degree five in exterior powers is absent. The invariant obstruction is $\Lambda^4 E\otimes\operatorname{Sym}^3(\Lambda^2 E)$, of dimension $56$ before spatial covariance. For proper signed axes, two-axis flips require equal vertex parity. A surviving cubic has three distinct edges forming a triangle or star. A triangle transposition reverses the oriented product, a leaf swap preserves the star. Correcting the determinant by one flip preserves the first sign and negates the second. This works even with only the first two leg factors symmetrized by fixing the third edge setwise. Hence the physical obstruction vanishes. Averaging a primitive preserves the original data only over symmetries of those data.
* In the constructive descent of TripleConstruction 134–148, the free-slot homotopy divides a component of polynomial degree $q$ in $s$ and exterior degree $j$ by $q+j$. The only dangerous case $j=q=0$ is absent on a null class. At the top a null class has zero chain for $d\le4$ or $n>5$. On returning, subtracting the lifted boundary puts the filling in the kernel of the quotient without changing its differential. Lifting degree one by $(p^a e_b-p^b e_a)/2$ is normalized by the displayed $D$ action. The resulting primitive has ordinary degree $n-1$. At $n=0$ take zero.
* The shortcut dropping $T$ at TripleConstruction 31 uses spectator symmetry in an essential way. For $g(y)=F(y,-y)$ the two derivatives have symmetric vector/momentum indices, one by the prescribed $R$, one by applying it to swapped spectators. Thus $g$ is curl-free. By $C$, $y^c g_{b|cd|ef}=0$. Its Euler potential $\Phi=y^b g_b/(n+1)$ remains transverse. Differentiating $y^c\Phi_{cd|ef}=0$ gives $\Phi_{ad|ef}=0$ and hence $g=0$.

For the two exceptions use $t=-y-z$, $D(a,b)=\Omega(y,z,a,b)$, $P$ as in (8) of TripleConstruction. The exchange sign from the oriented momentum plane cancels the sign from the cyclic spectator list. Replacing any auxiliary slot by its momentum in a factor using that slot kills that factor. At a rigid face both determinants contributing to the distinguished residual vanish to at least first order. For $H=2\Omega(y,u,v,w)P$, the half-derivative conventions give $dH=(-A_1,0,A_3)$. Hence the symmetric witness is three times the single-leg class.

At $d=5,n=4$ a single-leg primitive would have to be simultaneously transverse in $y,z$ with total degree three. The residual is $+1$ at $(y,z,u,v,w)=(e_1,e_2,e_5,e_3,e_4)$. At $d=4,n=5$ such a primitive is forced to bidegree $(2,2)$. Its symmetric $u$-bilinear form evaluated at $(y,z)$ and $(z,y)$ would give opposite values $J(y,z)G$ and $-J(y,z)G$. At $(y,z,v,w)=(e_1,e_2,e_2+e_3,e_1+e_4)$, $D=1$ and $G=-1$, so the discrepancy is $-2$. Projection and restriction transfer both failures to all larger dimensions. These prove both sharp boundaries without inference from sample ranks.

## 4. Rigidity and pair count

The transverse degree floor comes from each independent leg. At total degree $2r-2$ the $N=2r-1$ columns all have degree two. The dependent contraction splits by multidegree. Here is a proof of the reverse shears without an inner product. If $F(x,y+t x)=F(x,y)$ and both column degrees are two, then for $s\ne0$
$$
 F(x+s y,y)=s^{-2}F(x+s y,x).
$$
The left side is polynomial in $s$ and the right side has no positive powers. Hence it is constant, proving the reverse shear. Connectedness and elementary commutators give all column shears. Dependent columns force zero, in the square case the only possibility is a multiple of $\det^2$, and the Gram determinant works for $d\ge N$. For three legs, $d=4$ excludes the degree-four kernel while $d=5$ admits it. This uniqueness threshold differs from the obstruction degrees for existence.

For a covariant numerical pair set $s=p^2$ and $H_{ab}=s\delta_{ab}-p_ap_b$. Here are explicit real kernel generators, before any overall normalization. Write $D_{ab|cd}=\delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc}$ and $C_{ab|cd}$ for the sum of the four cross terms $\delta_{ac}p_bp_d$.
$$
 L=s(D-2\delta_{ab}\delta_{cd})-C+2(\delta_{ab}p_cp_d+p_ap_b\delta_{cd}),\qquad
 sL,\quad H_{ab}H_{cd}.
$$
Indeed $sL=H_{ac}H_{bd}+H_{ad}H_{bc}-2H_{ab}H_{cd}$. At a real unit momentum the transverse pair restricts to a scalar and a traceless symmetric tensor in three dimensions. The two independent equivariant exchange-symmetric pairings are the trace product and the crossed product on that plane. Homogeneous polynomial extension to degree two requires cancellation of the quartic numerator over $s$, leaving exactly $L$. In degree zero a constant tensor transverse for all $p$ is zero. Degree four allows both displayed generators. They are reflection-even real tensors, giving dimensions $0,1,2$ and three real parameters. The primitive in Rigidity 49–58 contracts to the three displayed vector-pair terms since $p_a p_a=s$ cancels the spurious trace term. At degree one only the two metric couplings occur.

## 5. A failure when the field-gradient hypothesis is removed

This is an algebraic test module, outside the selected physical assumptions. Take a real vector of formal centered generators $O_c$ at top three, with $P_aO_c=0$. Use $p_1=p$, $p_2=-p$ and
$$
 A_{1,b|cd}=O_b H_{cd}(p),\qquad A_{2,ab|c}=H_{ab}(p)O_c .
$$
These have the full orthogonal covariance, exchange, both rigid moments, vanishing mixed divergences, and the saturated bound $3+2=5$. Suppose $K$ exists. Project onto the $O_3$ coefficient and restrict $p$ to the 12-plane. The $cd=13$ component in the first equation is zero there. Its $ab$ principal two-by-two block is a symmetric transverse polynomial of degree at most one, hence zero. At $p=e_1$ the second equation now gives $-K_{22|13}=0$ whereas $H_{22}=1$. This contradicts joint solvability. It shows why treating $P$ on the field outputs as an arbitrary commuting action would leave a gap.

For the actual module, after solving leg 1, write $Q_{ab|c}(p)$ for the remaining homogeneous quadratic with coefficients in top-three classes. Substitution $p=-q-P$ gives linear $q$-coefficient $\partial_i Q_{ab|c}(P)$, with a plus sign. Gradient independence makes its skew part vanish as a polynomial. The curl-free potential $B_{ab}=p_c Q_{ab|c}/3$ has $\partial_c B_{ab}=Q_{ab|c}$ and $p_aB_{ab}=0$. Its derivative gives $B_{cb}=0$. This argument needs no independence in degree two in $P$.

In fact for this step alone, if the only gradient relation were a multiple of $\sum_j P_j O_j$ for four independent vector components, the skew polynomial would have to be $\lambda_{ic}\sum_j p_j O_j$ for fixed $a,b$ in the spectator pair. The exterior derivative of a curl is zero. For distinct $i,c,k$ this gives $\lambda_{ic} O_k+\lambda_{ck}O_i+\lambda_{ki} O_c=0$, hence all $\lambda$ vanish. This weaker sufficient condition does not supply the separate independence of the ten stress classes required at the start.
