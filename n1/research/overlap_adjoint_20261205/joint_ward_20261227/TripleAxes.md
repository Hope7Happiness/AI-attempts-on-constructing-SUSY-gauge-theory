# Which spatial symmetries suffice in general dimension?

Supplement to [TripleConstruction.md](TripleConstruction.md). This argument only uses its reduction (4), including ordinary permutation symmetry. Nothing in the four-dimensional proof there depends on this supplement.

**Theorem.** Keep $C,T,R$, numerical coefficients and joint leg exchange. Over the reals or complexes the simultaneous primitive exists in all dimensions and degrees for $SO(d)$-covariant data. For the proper signed permutation group $B_d^+$ it exists except at $(d,n)=(6,5)$, where the invariant obstruction is **one-dimensional**. The full signed group suffices in every case. These are statements about the invariant part of the obstruction, with no chiral assumption on the data.

## 1. A useful positive operator on the reduced complex

Pass to ordinary slot invariants. Write $U=\Lambda^2 E$. The chain terms take the form
$$
   \Lambda^a E\otimes\operatorname{Sym}^b E\otimes\operatorname{Sym}^q U,
   \qquad b+q=3 .
$$
Here $a$ is chain degree and $a+q$ is internal degree. At $a=4$ this leaves $(b,q)=(1,2)$ for $n=4$ and $(0,3)$ for $n=5$. By the main report no other $n$ or $d<4$ need consideration.

Use exterior multiplication $\epsilon_i$ and contraction $\iota_i$ on the first factor. In the symmetric algebra use variables $x_j$ and $X_{ij}=-X_{ji}$, one independent variable per $i<j$ with diagonal zero. Put $\partial_{ij}=-\partial_{ji}$ with $\partial_{ij}X_{kl}=\delta_{ik}\delta_{jl}-\delta_{il}\delta_{jk}$. Give exterior basis elements unit norm and symmetric monomials squared norm equal to the product of factorials of their exponents, with distinct monomials orthogonal. These are invariant inner products, agreeing up to degree constants with the ordinary tensor inner products. By (3) in the main report the differential and its adjoint are
$$
    \delta=\sum_{i,j}\iota_i X_{ij}\partial_{x_j},\qquad
    \delta^*=\sum_{i,j}\epsilon_i x_j\partial_{ij}.
$$
In each degree homology identifies equivariantly with $\ker(\delta\delta^*+\delta^*\delta)$ by taking the orthogonal complement of the boundaries in the cycles. Indeed the quadratic form is the sum of the two squared norms.

Embed the three factors into ordinary tensor powers, alternating or symmetrizing within each factor as prescribed. Denote their positions by $A,B,Y$, of sizes $a,b,2q$ respectively. Write $\Omega_{IJ}$ for the sum of transpositions swapping a position from block $I$ with one from $J$. As operators on the indicated tensor subspaces,
$$
 \mathcal L=\delta\delta^*+\delta^*\delta
   =(2q+ab)I+\Omega_{BY}-\Omega_{A,B\cup Y}.                          \tag{9}
$$
For explicit verification, the anticommutator $\iota_i\epsilon_k+\epsilon_k\iota_i=\delta_{ik}$ and the two polynomial product rules leave, besides the two degree scalars, the terms
$$
 \sum_{i,j,l} x_l\partial_{x_j} X_{ij}\partial_{il}
 -\sum_{i,j}\epsilon_j\iota_i x_i\partial_{x_j}
 -\sum_{i,k,j}\epsilon_k\iota_i X_{ij}\partial_{kj}.
$$
The three infinitesimal substitutions for replacing $s$ by $r$ are $\epsilon_r\iota_s$, $x_r\partial_{x_s}$, $\sum_j X_{rj}\partial_{sj}$. Multiplying opposite substitutions in two blocks and summing over $r,s$ gives the sum of swaps of those positions, proving (9).

For each position $j$ outside $A$ one has on tensors alternating in $A$
$$
  I-\sum_{i\in A}(ij)=(a+1)\operatorname{Alt}_{A\cup\{j\}}\succeq0. \tag{10}
$$
Here $\operatorname{Alt}$ is the normalized alternating projection. The identity follows by grouping the alternating sum according to which index is exchanged with $j$. In particular $\Omega_{A,B\cup Y}\preceq (b+2q)I$.

## 2. Fourth order

Here $a=4,b=1,q=2$ and $\mathcal L=8I+T_0-\Omega_{A,B\cup Y}$ where $T_0=\sum_{r\in Y}(*r)$ with $*$ the unique $B$ position. The last swap sum commutes with all permutations of the five positions outside $A$. We show that a harmonic tensor must alternate in **all five** of these positions.

Split $Y$, consisting of two interchangeable alternating pairs, into its totally alternating part and the orthogonal remainder. On the former, (10) gives $T_0=I-5\operatorname{Alt}_{B\cup Y}$, so the eigenvalues are $-4$ on totally alternating five-tensors and $1$ on the complement there.

On the remainder, $T_0^2=4I$. To see this, the alternating projection on any three of the four $Y$ positions acts on a pair-symmetric tensor as the alternating projection on all four. In fact the eight permutations preserving the unordered pairing already act by their sign, and the permutations of any chosen three realize all three pairings, equally often. For $r$ in one pair, let $s,t$ be the other pair. Alternating on $r,s,t$ therefore gives zero on the remainder, so $(rs)+(rt)$ acts as identity there by (10) for the pair $s,t$. The transposition of $r$ with its own partner acts by $-1$. Thus $\sum_{s\in Y,\ s\ne r}(rs)$ annihilates the remainder for each $r$. Now expand
$$
  T_0^2=4I+\sum_{r\in Y}(*r)\sum_{s\in Y,\ s\ne r}(rs)
$$
using $(*s)(*r)=(*r)(rs)$ for $s\ne r$. The claimed identity follows.

The splittings are preserved by the swap sums in (9). Since $\Omega_{A,B\cup Y}\preceq 5I$, the Laplacian is strictly positive on the complement of the alternating five-tensors. This proves the claim.

On $\Lambda^4 E\otimes\Lambda^5 E$ each axis occurs at most twice. Invariance under flipping any two axes forces all multiplicities to have the same parity. There are nine indices in total, hence all multiplicities must be one and $d=9$. Under any odd axis permutation the determinant correction by a sign flip contributes $-1$, so invariance forces the tensor there to be totally alternating on nine positions. On this space $T_0=-4I$ and $\Omega_{A,B\cup Y}=-20I$, giving $\mathcal L=24I$. There is no invariant harmonic vector.

## 3. Fifth order

Now $a=4,b=0,q=3$. By (9)–(10) the Laplacian is a sum of positive multiples of alternating projections. Any harmonic tensor $W\in\Lambda^4 E\otimes\operatorname{Sym}^3 U$ must satisfy
$$
               W=\sum_{i\in A}(ij)W\qquad(j\in Y).                    \tag{11}
$$
For a $B_d^+$ invariant tensor the multiplicities of the $d$ axes among the ten indices of a nonzero component are either all even or all odd. In the even case the component is unchanged by any permutation of axis labels, and in the odd case it acquires the sign of that permutation. This follows by making the same determinant correction as in §2.

**Even case.** Fix the four distinct labels in $A$. Draw the three alternating pairs in $Y$ as unoriented edges with a sign for their orientation. Each of the four labels in $A$ must have odd edge degree, all other vertices even. The possibilities are a star on the four labels, or a two-edge path through a fifth label joining two of them and an edge joining the remaining two. Swapping two leaves in the star, or the two ends of the path, reverses the sign of the $A$ factor and leaves the edge product unchanged. The component is zero. This also proves vanishing for the full signed permutation group.

**Odd case.** This requires $d$ even, $4\le d\le10$. At $d=4$ the triangle argument of the main report applies. Call an axis occurring once a singleton. Suppose $r$ singletons occur in $A$ and some other singleton occurs at $j\in Y$. In (11) a swap with one of these $r$ positions gives the negative of the original component by the axis sign rule. All other swaps increase the number of singletons in $A$ by one. Hence $(1+r)$ times the component is a sum of components with $r+1$ singletons in $A$. In particular more than four singletons force zero, by descending induction from $r=4$.

For $d=8,10$ there are at least seven singletons. For $d=6$ the only remaining possibility is multiplicities $(3,3,1,1,1,1)$. Applying the same recursion reduces everything to components having all four singletons in $A$. The other three pairs must then be identical up to orientation. Thus the invariant space has dimension at most one, with all components determined by
$$
       a_0=W_{3456\,|\,12,12,12}.
$$

**Continuous rotations.** Let $b_0=W_{2456\,|\,13,12,12}$. Apply (11) at $a_0$ to the 2 of the first pair. The four terms are equal by relabeling the singleton axes and the alternating sign in $A$. Thus $a_0=4b_0$. At the component $W_{3456\,|\,13,12,12}$ differentiate the simultaneous rotation $e_2\mapsto e_3,\ e_3\mapsto -e_2$ in its arguments at the identity, where the arrows denote the infinitesimal generator. For an invariant tensor the result must vanish. The terms give
$$
  0=-b_0-a_0+2W_{3456\,|\,13,13,12}=-a_0-3b_0.
$$
The last equality uses the odd axis sign under exchange of 2 and 3, and pair symmetry. Consequently $a_0=b_0=0$. This proves vanishing for every $SO(d)$.

## 4. The six-dimensional signed exception is realized

Use the coordinates and auxiliary variables of [Construction §5](TripleConstruction.md). For $i<j$ let $J_{ij}$ be the two-coordinate determinant and $\Omega_{ij}$ the determinant in the complementary four coordinates, signed so $J_{ij}\wedge\Omega_{ij}$ gives the standard orientation. Take the **sum over all fifteen pairs** of (8) there, each time with $J=J_{ij}$ and $\Omega=\Omega_{ij}$ in its fifth-order formula. The resulting triple is covariant under $B_6^+$. Indeed a signed permutation permutes the summands with its determinant character, because each $J$ occurs three times and the complementary determinant once. The proof of $C,T,R$ and the difference primitive there applies term by term.

If a common primitive existed, the same bidegree argument would require
$$
 \sum_{i<j}\Omega_{ij}(y,z,v,w) J_{ij}(y,z)J_{ij}(y,v)J_{ij}(z,w)=0.
$$
Take $y=e_1+e_3,\ z=e_2+e_4,\ v=e_2+e_5,\ w=e_1+e_6$. Only the pair $12$ survives, giving $-1$. Thus the invariant obstruction is exactly one-dimensional. This witness uses mutually complementary coordinate sets.

The auxiliary check in [check_triple.py](check_triple.py) expands this polynomial, tests the adjacent quarter-turn generators, the rigid face and transverse contractions, the mixed defect and a nonzero infinitesimal rotation. The analytic upper bound and vanishing results above use none of these checks. The source pin, receipt and physical scope are those of [Construction §7](TripleConstruction.md).
