# Joint transverse kernels at the critical degree

This note completes the numerical uniqueness question for [three stress legs](Triple.md) and gives the two-leg primitive. We use real or complex polynomial coefficients, symmetric stress pairs including their traces, ordinary derivative symbols and total momentum zero. All statements concern the first change after the lower products have been fixed. See the [application and scope](Triple.md#application-and-limits) for the source and attribution.

## 1. A dimension threshold without spatial symmetry

**Proposition.** Let $r\ge2$ and put $N=2r-1$. Let $K$ have a symmetric pair at each of the $r$ slots in dimension $d$, polynomial in $p_1,\ldots,p_{r-1}$, where $p_r=-\sum_{i<r}p_i$. Assume contraction against the incident momentum vanishes at every slot. No leg exchange or spatial symmetry is required.

* Below total momentum degree $2r-2$ the kernel is zero.
* At degree $2r-2$ the kernel is zero for $d<N$. At $d=N$ it is exactly a line.
* For $d\ge N$ there is a nonzero example with full orthogonal covariance and leg exchange symmetry.

**Proof.** Evaluate the $i$-th pair on the same auxiliary vector $u_i$ twice. Polarization recovers $K$. The transversality operators are $p_i\cdot\partial_{u_i}$, a harmless factor two times contraction. In each independent $p_i$ the constant and linear parts vanish. Indeed a transverse linear tensor has coefficient symmetric in its two tensor positions and antisymmetric on interchanging the contracted tensor position and the momentum position. The two transpositions satisfy the braid relation and these signs are incompatible.

At the threshold the polynomial is therefore of degree two in **each** of the $N$ columns
$$
 X=(p_1,\ldots,p_{r-1},u_1,\ldots,u_r).
$$
In the last transversality equation the terms $p_i\cdot\partial_{u_r}$ have distinct momentum multidegrees, so each vanishes separately. With $E_{ij}=X_i\cdot\partial_{X_j}$ we now have $E_{ij}K=0$ on the directed edges
$$
   p_i\longrightarrow u_i,\qquad p_i\longrightarrow u_r
   \qquad (1\le i<r).
$$

The reverse directions vanish too. Give monomials the orthogonal inner product with squared norm the product of factorials of all exponents, so $E_{ij}^*=E_{ji}$. The commutator $[E_{ij},E_{ji}]=E_{ii}-E_{jj}$ kills $K$ by equality of the two degrees. The squared norms of the two actions on $K$ are therefore equal. Since the undirected graph is connected, the relation $[E_{ij},E_{jk}]=E_{ik}$ for distinct vertices gives every off-diagonal direction. The finite Taylor formula now gives invariance under every shear adding a multiple of one column to another.

For any linearly dependent list of columns, one column is a combination of the others. Shear that column to zero. Its positive degree makes the value zero. This proves the assertion for $d<N$. At $d=N$, elementary column elimination on invertible matrices, using shears and independent scalings, gives
$$
                  K(X)=K(I)\det(X)^2 .
$$
A signed interchange of two columns is a product of three shears. The formula extends to singular matrices by the preceding argument.

In every $d\ge N$ take $\det(X^{\mathsf t}X)$ with the Euclidean bilinear form. It is the sum of the squared maximal minors and evaluates to one on a coordinate frame. Each incident momentum belongs to the span of the first $r-1$ columns. Transversality follows by shear invariance. Replacing one independent momentum by the omitted one has determinant $-1$ on the momentum columns in that ordering. This and column permutations show full leg symmetry. The bilinear form gives orthogonal covariance. $\square$

For $r=3$ the bound on a numerical change of the physical product is four. Thus in four dimensions the primitive in [Triple](Triple.md) is unique. In dimension five the same bound admits the squared five-column determinant. This concerns the kernel of simultaneous divergence. The [failure of existence for some data](TripleConstruction.md#5-two-explicit-counterexamples) is a different question.

## 2. Two numerical legs with proper rotation covariance in four dimensions

Write $p_1=p$, $p_2=-p$, $s=p\cdot p$, and let $k=2j+1\in\{1,3,5\}$ be the degree of the first divergence. The second is obtained by exchanging legs and momenta. At $k=1$ the first moment gives a primitive for the first leg. Under the proper rotation covariance and relabeling assumed here, the two metric products below make this primitive exchange-symmetric and hence solve the second leg as well.

For all three degrees a covariant vector at slot one and a pair at slot two have the form
$$
 A_{b|cd}=u s^j p_b\delta_{cd}
      +v s^j(p_c\delta_{bd}+p_d\delta_{bc})
      +w s^{j-1}p_b p_c p_d .
$$
Omit the last term at $j=0$. To see completeness, restrict to the unit vector along the fourth axis. Its stabilizer is $SO(3)$. The vector restricts to a scalar and a vector, the pair to two scalars, a vector and a traceless symmetric tensor. The three displayed tensors at unit length span the three invariant pairings. Homogeneity determines all other real nonzero momenta and hence the polynomial. At $j=0$ the third term cannot be a polynomial unless $w=0$, as seen by taking $b=c=d=1$. Complex coefficients follow by linearity. In particular there is no extra alternating-tensor covariant.

A single exchange-symmetric primitive is
$$
\begin{aligned}
 K_{ab|cd}={}&u s^j\delta_{ab}\delta_{cd}
 +v s^j(\delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc})\\
 &+w s^{j-1}(\delta_{ab}p_c p_d+p_a p_b\delta_{cd}
                      -s\delta_{ab}\delta_{cd}) .
\end{aligned}
$$
Again omit the $w$ term if $j=0$. Contract the first pair with $p$ to get $A$, and use exchange for the second. Thus the compatibility conditions hold on the whole displayed space.

**Freedom.** On the unit sphere, exchange-symmetric pair-pair tensors have five independent invariant couplings by the same stabilizer decomposition. There are three symmetric couplings of the two scalars, one vector coupling and one traceless-tensor coupling. They are spanned by the two metric products above, the sum $\delta_{ab}p_c p_d+p_a p_b\delta_{cd}$, the sum of the four cross terms of type $\delta_{ac}p_b p_d$, and $p_ap_bp_cp_d$. To see independence, take the momentum along the fourth axis and evaluate successively on index patterns $1122,1212,1144,1414,4444$.

Extend by homogeneity. In degree two the quartic term would require division by $s$ and has a nonpolynomial component $p_1^4/s$. In degree zero the value must be axis independent, leaving only the two metric products. For example, the component $1122$ first eliminates the same-pair quadratic term by varying the axis, and $1212$ then eliminates the cross term. The component $4444$ eliminates the quartic. Thus the dimensions in degrees $0,2,4$ are $2,4,5$. The divergence ranks are $2,3,3$ and the numerical transverse dimensions are $0,1,2$. The basis is real, so for the reflected real prescription these give three real parameters in total.

## 3. Reproduction and limits

Run from this directory

    python3 -I -B -W error check_rigidity.py

The Python 3.10.12 run passed. At $r=2,3,4$ it checked closure of the shear graph with $6,20,42$ directed edges, the threshold example and a control missing the last transversality condition. At pair degrees $0,2,4$ the nonzero integer minors were $-1,8,-4800$. The script checks contractions and boundary examples. The general-dimension result follows from the polynomial argument.

This supplies an algebraic ingredient for the adjoint-overlap joint Ward construction under [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). No limit, anomaly coefficient or individual gate is assessed here.
