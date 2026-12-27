# Scalar triple stress contacts by a four-step Koszul reduction

Companion to [the four-dimensional lemma](Triple.md), with the same application and attribution.
All results in §§1–6 are analytic. The small polynomial checks in §7 are dispensable.
For a self-contained version limited to the original $d=4,n\le5$ step, see [Triple.md](Triple.md).

## 1. Answer and conventions

Work over a field of characteristic zero, with $E$ of dimension $d\ge1$.
Use ordinary derivative symbols $p_1+p_2+p_3=0$ and **numerical** coefficients.
The symmetric pair in each stress is unrestricted, including its trace.
Let $A_i$ have a vector at slot $i$ and symmetric pairs elsewhere, homogeneous of momentum degree $n\ge0$. The data transform into one another under simultaneous permutations of slots and momenta. Write $d_i$ for contraction of one index in pair $i$ with $p_i$. Impose
$$
 C:\ d_jA_i=d_iA_j,\qquad
 T:\ A_i|_{p_i=0}=0,\qquad
 R:\ \partial_{p_i^a}(A_i)_b-\partial_{p_i^b}(A_i)_a=0
       \quad\text{at }p_i=0.                                         \tag{1}
$$
Hold one other momentum fixed, eliminating the third. Once $T$ holds the choice is immaterial. In the one-residual notation take $A_1=F(y,z)$ with $y=p_2,z=p_3$ and use $z=-y-p_1$ at fixed $y$. Spectator symmetry and relabeling supply the other equations.

**Theorem.** In dimension four with covariance under the proper signed coordinate permutations, (1) implies the existence of a single exchange-symmetric $K$ of degree $n-1$ with $d_iK=A_i$ for all three legs, for **every** $n$. At $n=0$ the data vanish. The same holds with full $SO(4)$ covariance. In particular this replaces the triple rank argument for $n=1,3,5$. No decomposition into reflection characters is required.

**Sharp extension with no spatial symmetry.** Retain joint leg permutations and the rigid tests in (1). The implication holds except precisely when
$$
 \boxed{\quad n=5,\ d\ge4\qquad\text{or}\qquad n=4,\ d\ge5.\quad}      \tag{2}
$$
Thus the smallest dimension of failure is four, first at order five. The smallest order of failure is four, first in dimension five. If one retains only odd degrees, the first family is the only exception. Both counterexamples even vanish to second order at the rigid face. Their obstruction survives allowing a primitive without exchange symmetry.

**Other dimensions with spatial covariance.** The independent extension in [TripleAxes.md](TripleAxes.md) proves exactness for every $d,n$ under continuous $SO(d)$ or the full signed group. Under proper signed permutations alone the unique exception is $d=6,n=5$, with a one-dimensional invariant obstruction. The elementary four-dimensional argument below does not require that extension.

For the fixed-$y$ rotation test one can omit $T$ given $C,R$ and the spectator symmetry. Indeed, set $g_b(y)=F_b(y,-y)$, suppressing the other indices. Compatibility gives $y^c g_{b|cd|ef}=0$. The second-argument derivative of $F$ at $(y,-y)$ is curl-free in its derivative and vector indices by $R$. So is the first-argument derivative by swapping the spectators at $(-y,y)$. Thus $\partial_a g_b=\partial_b g_a$. Euler gives $\partial_a\Phi=g_a$ for $\Phi=y^b g_b/(n+1)$. Differentiating $y^c\Phi_{cd|ef}=0$ now gives $\Phi_{ad|ef}=0$ and hence $g=0$. This shortcut uses the specified derivative convention.

## 2. One slot and two free momenta

Write $B_i=k[p_i^1,\ldots,p_i^d]$. Use external tensor products over $k$ for modules from distinct slots, denoted by juxtaposition. Let
$$
 S_i=B_i\otimes\operatorname{Sym}^2 E,\qquad
 V_i=B_i\otimes E,\qquad
 M_i=\ker(d_i:S_i\to V_i),\quad L_i=\operatorname{im}d_i,\quad D_i=V_i/L_i .
$$
Give generators of $S_i$ degree one and of $V_i$ degree zero so $d_i$ preserves internal degree. The symbols $p_i^a$ and the free vector basis have matching axis action. The momentum is evaluated on the tensor index by contraction. Equivalently use Euclidean coordinates throughout.

The image $L_i$ consists of the polynomials with zero constant and symmetric linear coefficient. For the linear term this is immediate. For a vector polynomial $f$ of homogeneous $p_i$-degree $h\ge2$, suppress $i$ and take
$$
 B_{ab}=\frac{\partial_a f_b+\partial_b f_a}{h-1}
       -\frac{\partial_a\partial_b(p\cdot f)}{h(h-1)} .
$$
Euler gives $p^aB_{ab}=f_b$. Thus, as a graded vector space with the indicated module action,
$$
 D_i=E[0]\oplus(\Lambda^2 E)[1],\qquad
 p_i^a e_b=e_a\wedge e_b,\qquad p_i^a\Lambda^2 E=0.                 \tag{3}
$$
The brackets record the graded pieces. Also $M_i$ has ordinary momentum degree at least two. Constants transverse to $p_i$ vanish, and a linear coefficient would be symmetric in the tensor pair and antisymmetric between the first and third indices. Conjugating these transpositions gives incompatible signs unless it is zero.

First allow **labeled** triples, without imposing leg permutations. Use independent $p_1,p_2$ to solve first $d_1K'=A_1$ by the displayed section degree by degree, subtracting all three divergences. By $C$ the remaining second residual is transverse in slot 1. The section in $p_2$ preserves this condition. Subtract all divergences again. Rigid tests persist since $d_i$ of every symmetric pair has zero constant and symmetric linear coefficient at $p_i=0$. The surviving triple has the form $(0,0,G)$ with $G$ transverse in both independent variables. In particular $n<4$ suffices for vanishing. Over $k$ the joint kernel in two independent slots is the external product $M_1 M_2$, by taking vector-space complements in the two slots.

## 3. The entire obstruction, including its degree

Let $H_j(N)$ be Koszul homology for the $d$ components of $s=p_1+p_2+p_3$ with coefficients in the external product $N$. In degree $j$ the complex is $\Lambda^j E\otimes N$, with differential $\partial=\sum_a\iota_a\otimes s^a$, where $\iota_a$ deletes $e_a$ with the exterior sign. Each exterior generator costs one in internal degree. In particular $H_0(N)=N/sN$ imposes momentum conservation.

We detail two elementary facts used below. For a free factor over any one $B_i$, expand that factor in $s$ instead of $p_i$, keeping the other factors. The change by the action of the other momenta is a polynomial shear with inverse, even for modules with relations. The complex is then the polynomial Koszul complex with vector-space coefficients. Its positive homology vanishes since $\sum_a e_a\wedge\partial_{s^a}$ anticommutes with $\partial$ to give polynomial degree plus exterior degree. Also a short exact sequence of coefficients stays exact in each exterior degree. Its connecting map lifts a cycle, takes its differential and reads the result in the submodule. Changing the lift adds a boundary. Exactness follows by lifting a bounding chain or subtracting a lift of the boundary. These facts suffice for all the homology shifts below.

Denote the space of labeled solutions of (1) modulo triples $(d_iK)_i$ by $\mathcal O_n$. We claim a natural isomorphism
$$
             \mathcal O_n\simeq H_4(D_1D_2D_3)_{n+2}.                \tag{4}
$$
First use the preceding reduction. All last residuals before imposing their own rigid tests lie in $H_0(M_1M_2V_3)$. Their allowed changes preserving the first two zero slots come from $H_0(M_1M_2S_3)$. Right exactness of $H_0$ identifies the quotient with $H_0(M_1M_2D_3)$. In the ambient space with unrestricted first two pairs, the rigid tests mean exactly zero in $H_0(S_1S_2D_3)$ by (3), eliminating e.g. $p_2$. Hence
$$
 \mathcal O_n=
 \ker\big[H_0(M_1M_2D_3)\longrightarrow H_0(S_1S_2D_3)\big]_{n+2}.   \tag{5}
$$
This also proves surjectivity onto the stated kernel. Lift any kernel element with $V_3$ in place of $D_3$ and take the other two residuals zero. Compatibility follows from the two transverse factors. The degree shift counts the two remaining pair generators. In particular no flatness of $M_i$ or $D_i$ has been assumed.

Apply connecting maps from the two sequences
$$
 0\to L_i\to V_i\to D_i\to0,\qquad
 0\to M_i\to S_i\to L_i\to0 .
$$
In succession they give
$$
 H_4(D_1D_2D_3)\ \xrightarrow{\sim}\ H_3(L_1D_2D_3)
 \ \xrightarrow{\sim}\ H_2(M_1D_2D_3)
 \ \xrightarrow{\sim}\ H_1(M_1L_2D_3)
 \ \hookrightarrow\ H_0(M_1M_2D_3).                               \tag{6}
$$
Each middle module of the short exact sequences has a free slot, proving the three isomorphisms and the injection. The image is exactly the kernel of the map to $H_0(M_1S_2D_3)$. The latter embeds into $H_0(S_1S_2D_3)$ since $H_1(L_1S_2D_3)=0$. This proves (4). In particular $d<4$ gives zero, and $n+2>4+3$ gives zero by (3). Only $n=4,5$ remain.

### Leg permutations have no sign twist

For clarity we verify the action on (4). The tensor factors of $D_1D_2D_3$ are permuted **ordinarily**. The Koszul exterior generators represent the sum $s$ and are fixed by leg permutations.

Two connecting maps on different slots anticommute. For a cycle in the two quotients lift to the two middle modules. Its differential is $a+b$ with $a$ in the first submodule times the second middle module and $b$ in the first middle module times the second submodule. Such a decomposition follows by vector-space splitting. The two orders give $\partial a=-\partial b$ in the common intersection, the product of the submodules. Hence exchanging the two *pairs* of connecting maps in (6) gives sign $(-1)^4=+1$.

It remains to check that changing the last residual slot produces the same class of labeled triples. After the first two arrows, take a cycle of $H_2(M_1D_2D_3)$ and lift to a chain $h$ with coefficients in $M_1V_2V_3$. Write
$$
 \partial h=a_2+a_3,\qquad
 a_2\in\Lambda^1 E\otimes M_1L_2V_3,\quad
 a_3\in\Lambda^1 E\otimes M_1V_2L_3 .
$$
Then $c=\partial a_2=-\partial a_3\in M_1L_2L_3$. Lift each $a_i$ to $b_i$ by replacing $L_i$ by $S_i$, and choose $U\in M_1S_2S_3$ with $d_2d_3U=c$. This is possible before quotienting, by the definition of $L_i$ and tensoring over $k$. The two orders, finishing at slot 3 or 2 respectively, have representatives
$$
 G_3=\partial b_2-d_3U\in M_1M_2V_3,\qquad
 G_2=\partial b_3+d_2U\in M_1V_2M_3 .
$$
Indeed contraction in the displayed second transverse factor gives zero, and the corrections vanish on passing to $D_3$ or $D_2$, respectively. This gives precisely the two consecutive connecting maps applied to the cycle. After setting $s=0$, the $\partial b_i$ vanish in the ambient modules. Thus $(0,G_2,0)-(0,0,G_3)=(d_iU)_i$ there. Together with the exchange of pairs this proves independence of the order, so naturality of the constructions gives ordinary $S_3$ equivariance of (4).

Taking invariants is exact here by finite averaging. In particular any invariant class of labeled data has an invariant representative, and for invariant data any common primitive can be averaged. Spatial axis transformations commute with all the maps, including (4). Continuous compact rotations over the reals or complexes may also be averaged at fixed degree.

## 4. Four dimensions

In degree $n=4$, the invariant part under **leg** permutations of the potential chains in (4) is
$$
 \Lambda^4 E\otimes E\otimes\operatorname{Sym}^2(\Lambda^2 E).
$$
Indeed one factor of $D$ has degree zero and the other two degree one. Write $\omega=e_1\wedge\cdots\wedge e_4$, and represent the symmetric algebra on $\Lambda^2 E$ by variables $X_{ab}=-X_{ba}$ for the basis $e_a\wedge e_b$, with $X_{aa}=0$. A chain is represented by $\omega\otimes\sum_b e_b f_b(X)$ with quadratic $f_b$. By (3) its differential is
$$
       \sum_a\iota_a\omega\otimes\sum_b X_{ab} f_b(X).
$$
Here symmetric products are identified by averaging tensors, so only the unique degree-zero slot contributes. The four $\iota_a\omega$ are independent. The generic skew matrix $X$ is invertible over the fraction field since, for example, setting $X_{12}=X_{34}=1$ and other upper entries zero gives determinant one. Thus $f=0$ already over the polynomial ring. This proves exactness for $d=4,n=4$ without spatial symmetry. The fraction field is used solely to test a polynomial identity in auxiliary symbols.

In degree $n=5$ all three $D$ factors have degree one. The differential out is zero, and $\Lambda^5 E=0$. Consequently the full obstruction for exchange-symmetric data in dimension four is
$$
                   \Lambda^4 E\otimes\operatorname{Sym}^3(\Lambda^2 E).
                                                                        \tag{7}
$$
In particular its dimension without spatial symmetry is $\binom83=56$.

The proper signed coordinate permutations act trivially on $\Lambda^4 E$. Regard a cubic monomial in $X_{ab}$ as a multigraph of three edges on four vertices. Flipping two coordinate signs shows that all vertex degrees must have the same parity for a surviving monomial. All even forces a triangle since the maximum degree is three, and all odd forces a three-edge star. For a triangle interchange two triangle vertices. This reverses the oriented triangle product. Correct the determinant by one axis sign flip, which has no effect on the even degrees. For a star swap two leaves, preserving the product written with the center first, then correct the determinant by one sign flip, which negates it. In both cases a proper signed permutation fixes the monomial up to a minus sign. Since the action permutes monomials with signs, its coefficient must vanish. This kills (7) and proves the four-dimensional assertion.

**Shorter route for the original bound.** For $n\le5$ with proper signed covariance, $-I$ excludes even $n$, and §2 deals with $n<4$. For $n=5$ one needs only the exchange of the first two pairs of connecting maps in §3. This puts the obstruction in $\Lambda^4 E\otimes\operatorname{Sym}^2(\Lambda^2 E)\otimes\Lambda^2 E$, with one edge distinguished. In a triangle interchange the endpoints of the distinguished edge. In a star interchange the leaves of the other two edges. The same sign argument works. Thus this application does not depend on the change-of-last-slot argument or the generic skew matrix test.

### Constructing the primitive without solving a linear system

Here is a way to implement the proof in every positive case of §§1–4. It also clarifies why the temporary use of a fraction field never creates nonpolynomial contact terms. Write $C_j(N)=\Lambda^j E\otimes N$. After the two independent solutions, represent $G$ in $M_1M_2V_3$ without $p_3$ powers, and project to $c_0\in C_0(M_1M_2D_3)$. Its class is zero by (4)–(7) in the cases at issue. The following recursion constructs a chain $b$ with $\partial b=c_0$.

Use the four rows of short exact sequences $0\to N_j\to F_j\to N_{j+1}\to0$ in order.
$$
\begin{array}{c|ccc}
 j &N_j&F_j&N_{j+1}\\ \hline
 0&M_1M_2D_3&M_1S_2D_3&M_1L_2D_3\\
 1&M_1L_2D_3&M_1V_2D_3&M_1D_2D_3\\
 2&M_1D_2D_3&S_1D_2D_3&L_1D_2D_3\\
 3&L_1D_2D_3&V_1D_2D_3&D_1D_2D_3
\end{array}
$$
Given a null-homologous $c_j$ in $C_j(N_j)$, view it in $C_j(F_j)$. There take a filling $a$ by the free-slot homotopy of §3, dividing each component by its $s$-degree plus $j$. At $j=0$ the constant component is zero because the class vanishes in $H_0(F_0)$. Project $a$ to $c_{j+1}$ in $C_{j+1}(N_{j+1})$. It is a cycle with zero class since its connecting image is $[c_j]=0$ and the connecting map is injective. At the top $c_4$ itself is zero since $d\le4$ leaves no incoming boundary, or since $n>5$ leaves no chain. The $n<4$ case ended already in §2.

Return up the rows. Given a filling of $c_{j+1}$, lift it to $\widetilde b$ over $F_j$. Then $a-\partial\widetilde b$ is a filling of $c_j$ over $N_j$. Start with zero as filling of the top zero chain. The only quotient lifts required are $L_i\to S_i$ by §2 and $D_i\to V_i$ by lifting $e_a\wedge e_b$ to $(p_i^a e_b-p_i^b e_a)/2$ and constants identically. Finally lift the resulting filling $b$ of $c_0$ to $\widehat b$ with $V_3$ in place of $D_3$. Now $G-\partial\widehat b$ lies in $M_1M_2 L_3$. Lift $L_3$ to $S_3$ and set $s=0$. This solves the last residual and preserves the first two solutions. Add the earlier primitives and average. All lifts can be linear, all operations preserve internal degree, and the only divisions in the construction are by nonzero integers.

## 5. Two explicit counterexamples

Here is a direct verification of sharpness, independent of (4). Use auxiliary vectors $x_1=u,x_2=v,x_3=w$ to encode symmetric pairs by quadratic polynomials. On a pair the contraction $d_i$ is $\tfrac12 p_i\cdot\partial_{x_i}$. On a residual the distinguished variable has degree one. Write
$$
 (p_1,p_2,p_3)=(t,y,z),\quad t=-y-z,\qquad
 D(a,b)=\Omega(y,z,a,b),
$$
where $\Omega$ is the alternating determinant on the first four coordinates. Let $J$ be the determinant on the first two coordinates and $\Psi$ the determinant on the first five when available. Use one of the following common factors
$$
 \begin{array}{ll}
  d=4,\ n=5:& P=J(t,u)J(y,v)J(z,w),\\
  d=5,\ n=4:& P=\Psi(y,z,u,v,w).
 \end{array}
$$
In either case take
$$
       (A_1,A_2,A_3)=\big(D(v,w),D(w,u),D(u,v)\big)P.               \tag{8}
$$
The factor $P$ is symmetric under joint relabeling. In the second case the orientation change of the momentum plane cancels the change of the last three entries. The cyclic list of $D$'s is equivariant for the same reason. Each factor is transverse at the auxiliary slots it uses, since $t,y,z$ lie in the same two-vector span. In particular both sides of every equation $C$ vanish separately. On writing $z=-y-t$, both $D(v,w)$ and $P$ vanish at $t=0$, so $T,R$ vanish. The other legs follow by permutation.

To see why exchange symmetrization preserves the obstruction, write $B_i$ for the triple with only entry $A_i$ at slot $i$. The polynomial
$$
                     H=2\Omega(y,u,v,w)P
$$
is quadratic in each auxiliary vector. Differentiating it gives
$$
                (d_1H,d_2H,d_3H)=(-A_1,0,A_3).
$$
The derivatives of $P$ along the corresponding momenta vanish. In the first determinant, inserting $t$ at $u$ gives $-D(v,w)$, while inserting $z$ at $w$ gives $D(u,v)$. Relabeling now shows $[B_1]=[B_2]=[B_3]$ modulo simultaneous divergences of labeled primitives. Hence (8) represents $3[B_1]$. It suffices to exclude a primitive for $B_1$.

Such a primitive must be transverse in the two independent momenta $y,z$. At $d=5,n=4$ its required degree is three, below the minimum four. Yet $A_1$ evaluates to one at $y=e_1,z=e_2,v=e_3,w=e_4,u=e_5$.

At $d=4,n=5$ the primitive must have bidegree $(2,2)$ in $y,z$. At fixed $v,w$ write it as $Q(u,u)$ with $Q$ symmetric bilinear in its two displayed arguments. Put $G=D(v,w)J(y,v)J(z,w)$. The desired equation is
$$
               Q(-y-z,u)=J(-y-z,u)G .
$$
Comparing bidegrees $(3,2)$ and $(2,3)$ gives both $Q(y,u)=J(y,u)G$ and $Q(z,u)=J(z,u)G$. Evaluating them at $u=z$ and $u=y$ contradicts symmetry unless $2J(y,z)G=0$. This product is nonzero, for instance at $y=e_1,z=e_2,v=e_2+e_3,w=e_1+e_4$.

Both examples extend to all larger dimensions by projecting each vector to the indicated coordinates. Restriction of a hypothetical primitive to these coordinates commutes with contraction and would solve the smaller example. This completes the proof of (2).

## 6. Negative controls and limits

* The rotation **moment** and spatial covariance are different conditions. Retaining the moment without covariance still allows (8). Conversely $C,T$ alone need not suffice. For example, with $J$ as above take $A_1=J(t,u)J(y,v)^2J(z,w)^2$ and relabel. Both spectator contractions vanish and $T=0$. At $t=0$ the skew derivative in axes 1 and 2 equals $2J(y,v)^2J(-y,w)^2$, a nonzero polynomial. Every primitive would have zero skew derivative. This control has no imposed spatial symmetry.
* For a control within proper signed covariance, take
  $$
  G_{ij}(p,x)=2\big(p_i p_j\,x\cdot x-p_i(p\cdot x)x_j-p_j(p\cdot x)x_i
                         +(p\cdot p)x_i x_j\big).
  $$
  It obeys $p\cdot\partial_x G_{ij}=0$ by differentiation. Put $Y=G(y,v), Z=G(z,w)$ and, for each fixed $a,b$ with no sum in this definition, let
  $$
      H_{ab}=(Y_{aa}Z_{ab}+Y_{ab}Z_{aa})-(Y_{bb}Z_{ba}+Y_{ba}Z_{bb}).
  $$
  This skew matrix transforms tensorially under signed permutations and is symmetric under spectator exchange. Set $A_1=\sum_{a,b}t_a u_b H_{ab}$ and relabel. Again $C,T$ vanish. At $y=e_4$, $z=-e_4$, $v=e_1$, $w=e_1+e_2$, one gets $H_{12}=4$ and skew derivative $8$. This uses auxiliary polarizations, so off-diagonal components occur twice.
* Compatibility is tested with the **difference** of mixed divergences. For $K=u_1^2v_1^2w_1^2$ the two mixed contractions at slots 1 and 2 both equal $t_1 y_1 u_1v_1 w_1^2$. Reversing the relative sign gives a nonzero result. This detects a sign mistake that the separately transverse examples in §5 cannot detect.

This is a conditional algebraic statement about a homogeneous residual after lower identities have been fixed. It gives the required degree, and a linear section on each finite-dimensional image can be chosen and averaged. No analytic estimate uniform in degree, Ward consistency for a given regulator, contact normalization of bare products, or statement for other arities or field-valued coefficients is inferred. For an inhomogeneous scalar triple split by ordinary degree. For a covariant solution average simultaneous transformations of indices and momenta, also using real-linear averaging for a compatible conjugation.

## 7. Application and reproduction

The [four-dimensional lemma](Triple.md) specifies the original adjoint overlap input, the bound and the point at which three compatible residuals are required. The extra dimensions in §§4–6 test the sharpness of the algebraic assertion. They do not change the physical spacetime.

From this directory run

    python3 -I -B -W error check_triple.py

The run with Python 3.10.12 succeeded. It reconstructs a 1,584-term four-dimensional primitive, differentiates in all three slots, verifies both rigid moments and all six leg permutations on the two witnesses, and recovers the nonzero obstruction coefficient $-1/4$ in the chosen normalization. It also checks the [six-dimensional example](TripleAxes.md). The sign and rotation controls reject a wrong compatibility sign and a missing rotation moment. The proofs of spanning and exactness are analytic.

Run hashes in SHA-256

    9f640b46cec1fe799dd49049c8b6d3fd05a1b7f195bc9085b154234e2d08afb2  check_triple.py
    f9e919252db7f8b1ef1c437c15096965541c2f7c1cbfeef4a89ef64019aaa143  stdout

    d4 proper signed stabilizers {'mixed': 48, 'star': 4, 'triangle': 4} PASS
    controls: C,T with nonzero R and changed sign in C detected PASS
    signed C,T control skew derivative = 8 PASS
    d4 n5 nonzero mixed-contraction defect, terms = 150
    d 4 n 5 F1 terms 352 C,T,R, all 6 relabelings, signed primitive PASS
    d 5 n 4 F1 terms 2202 C,T,R, all 6 relabelings, signed primitive PASS
    Koszul c0 through c4 term counts [432, 3600, 1728, 0, 0]
    signed d4 n5 primitive recovered, all three legs and S3 PASS, terms 1584
    Koszul c0 through c4 term counts [352, 2288, 1024, 256, 8]
    counterexample top cycle = -1/4 * omega J12^3 PASS
    d6 n5 signed generators and defect PASS, infinitesimal rotation nonzero
    ALL PASS (polynomial checks only, no rank or exactness inference)
