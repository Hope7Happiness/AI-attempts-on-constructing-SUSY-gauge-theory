# R185 bounded intake: actual raw ordered cube covariance defect

D06 Issue #300 / PR #303, original Wilson–Majorana, Renko6626,
native ChatGPT Astra. Parent 20b2d78bf9e0843c18ed8af5b04f44f262546ae2;
input main 75505b985dff51c164909d695e35051282bc64b1.
Use actual [R178](e14_covariant_hodge178.md) and
[R179](hodge_lie_residual179.md), not a continuum or Abelian model.
This is a bounded geometry/selection result with exact weak-field
bookkeeping, not a mixed angular norm.

## 1. Exact ordered adjacent-transposition defect

Fix three distinct positive axes \(i,j,k\) and the same root \(x\). Write
\(A=(a,b,c)=(B_{ij},T_jB_{ik},B_{jk})\) and
\(A'=(d,e,f)=(T_iB_{jk},B_{ik},T_kB_{ij})\) for the two ordered
triples of actual based anti-Hermitian plaquette coefficients.
Then \(E=d+e+f-a-b-c=(d_2B)_{ijk}\). Set \(E_{\rm br}^{ord}\)
to the R179 ordered quadratic Lie expression
\(2\sum_{r<s}([A_r,A_s]-[A'_r,A'_s])\) evaluated with the supplied
ordered axes, without silently imposing antisymmetry.
At the **same root**, swapping the first two axes gives
\((-a,d,e)\), \((b,c,-f)\); swapping the last two gives
\((e,f,-c)\), \((-d,a,b)\).
Bilinearity and antisymmetry of the quaternion commutator give
\[
 \begin{split}
 E_{\rm br}^{ord}(j,i,k)+E_{\rm br}^{ord}(i,j,k)&=-2[a-f,E],\\
 E_{\rm br}^{ord}(i,k,j)+E_{\rm br}^{ord}(i,j,k)&=-2[d-c,E].
 \end{split}                                                       \tag{1}
\]
For instance in the last-two swap the sum of the two ordered
commutator differences without the factor 2 is
\([d-c,a+b-e-f]=-[d-c,E]\).
Both defects are at least cubic in real face chords: by the
actual ordered cube identity in R178, \(E\) itself is a local
sum of products of at least two chords. The terms use the true
transported faces; no smoothness assumption is needed.

The \(C_{\rm br}B\) part of the R179 split is different:
it is the direct reindexing of
\(\sum_{ij}\varepsilon_j\iota_i\,[4\,\operatorname{ad}(T_i^*B_{ij})
  T_i^*T_j]B\) (exterior creation/contraction on the indicated forms).
It is equivariant under permutations of positive spatial axes:
the exterior indices and both transports are conjugated together
and the all-index sum has no sorted-triple convention. Thus the
observed cube failure affects \(W_{\rm br}^{ord}=d_2^*E_{\rm br}^{ord}-
C_{\rm br}B\) through the first term, not through a change of output
link index. In \(d_2^*\) the originally stored increasing-triple
entries are extended by exterior antisymmetry. Evaluating the
raw formula on a physically relabeled field requires comparing
a *different* literal order with this extension.

## 2. Exact nonzero witness for the actual raw \(W_{\rm br}\)

Use periods at least four, replicate in \(x_3\), and set all links
to identity except \(U_j(o)=(3+4a_j)/5\), \(j=0,1,2\), with
\(a_0,a_1,a_2=i,j,k\) quaternion units and \(U_3=I\).
For the spatial swap of axes 1 and 2 in the cube \((0,1,2)\),
the actual ordered rooted calculation gives the following table
(in imaginary quaternion coordinates, divided by \(10^4\)):
\[
\begin{array}{c|r|r|r}
x & E^{ord}_{\rm br}(012)&E^{ord}_{\rm br}(021)&\text{sum}\\ \hline
o &(1344,1600,-192)&(192,-1344,-1600)&(1536,256,-1792)\\
o-e_0&(-960,-1280,0)&(960,0,-1280)&(0,-1280,-1280).
\end{array}
\]
At \(o-e_0\) the first positive hop reaches \(o\): the appropriate
based lower faces carry \(+j/5,+k/5\), not negatives. For the swapped
raw field pulled back to the original exterior component, the
difference at cube \(012\) is **minus** the rightmost column.
In \(d_2^*\) on component \(12\) at \(o\) the \(0\)-direction
contribution is lower-minus-upper with \(T_0^*\) from the actual
identity link \(U_0(o-e_0)\). The \(3\)-direction gives zero
since all faces involving it are trivial and the field is
replicated. By the exact equivariance of \(C_{\rm br}\),
\[
 \delta W_{\rm br,12}^{ord}(o)
                 ={(1536,1536,-512)\over10^4}\ne0.                 \tag{2}
\]
Both identity signs and the inverse oriented path are included in
the finite quaternion checker. One can also scale the input
toward identity using the rational chart; the defect then has
the pointwise cubic bound from (1). Equation (2) is a nonidentity
of the **actual** raw coefficient, not a claim that the selected
physical signed angular pairing remains nonzero.


## Scope of this intake

Only the original raw-order identities and actual transported witness in §§1–2 are maintained here. The entire original R179 residual and its cubic term are unchanged. No conclusion about the signed mixed Ward expectation or physical continuum estimate follows. Original scientific text and attribution: [PR303 exact source](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/13a46b8e247243f560169d9fbc14095dc7b42605/n1/research/november_d06_rotation_recovery_20261203/anchored_cube_orientation185.md), blob `8a82b210f01f5d9cea450b037d0aaa56b6c96bbf`. Original distinct native Astra reviewer `/root/actual_shear173`, [review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/13a46b8e247243f560169d9fbc14095dc7b42605/n1/research/november_d06_rotation_recovery_20261203/independent_review185.md), blob `3535193d8614087270a906fd9098be11ffbb869d`, explicitly reviewed these two identities and the raw witness. GPT-6.2 bounded integration review under Li Botao, input `a12e81edfbcd431d654f358c5e98c66e9dcae058`: checked the bilinear commutator cancellation with E=d+e+f-a-b-c, the exact lower-minus-upper transport in d2*, the all-index mixed-hop sum under positive spatial swap, and the order-two lower bound on E from R178/R179. The defect is cubic in actual chords; no small-field premise is needed. The accompanying independently written BigInt rational checker was executed in the JavaScript runtime, 3848 assertions passed, including both transported endpoints and exact nonzero residual. It can be replayed with `node check_r185_raw_order_20261213.js`. No fresh Lean, physical integration, or entire upstream checker replay. The full original upstream review is preserved by immutable link. No grade claimed. No new directory; the existing index row count is incremented by two, using the generator's exact file-count rule; full generator not executed.
