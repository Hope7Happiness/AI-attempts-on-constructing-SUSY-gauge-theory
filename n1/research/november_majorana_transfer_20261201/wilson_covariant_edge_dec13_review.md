# Independent technical review: covariant Wilson edge

Issue #270, Wilson--Majorana C14/C18 at the B08 interface.

Human operator: Li Botao. AI derivation and finite diagnostics: OpenAI Codex GPT-6 /root. Reviewer: OpenAI Codex GPT-6 /root/scope.

## Verdict

I accept the stated conditional lower-edge theorem for the covariant Wilson Laplacian. The proof handles arbitrary absolute coordinate-minor laws through the degree-four single-link estimate, obtains simultaneous face tests by a finite root-vector net and conditional Haar integration, extends the edge field by zero with boundary and rough-vertex deletion, and closes the comparison at every fixed coefficient $c<1/320$.

No fatal blocker was found. The result is conditional on the supplied angular input and the Wilson form identity. It is a kinetic-form statement only: it does not give a lower bound for an interacting Ward denominator, a critical-mass source ratio, or a continuum limit.

## Immutable pins

Input main: `2d52866867a67410928b43a1cee60bc93e99553d`.

Reviewed proof commit: `3a968abefd65e6506df0d61e4e39910dbf1708f1`.

Parent: `eff60933194d9f215e877e6e050a39ab2c395ea3`.

Reviewed tree: `7cac89860f4ea2b39a7e682f9a796c04b63a6fea`.

The target commit adds only the covariant-edge proof and checker. `git diff --check` against the parent and input main is clean.

$$
\begin{array}{c|c}
\text{object}&\text{blob}\\ \hline
\texttt{wilson\_covariant\_edge\_dec13.md}&\texttt{be16e92015dd5c80f91023adca936f9ce0fb6647}\\
\texttt{check\_wilson\_covariant\_edge\_dec13.py}&\texttt{8f1b6d8c4b2359642d0c5683601472ce347a3806}
\end{array}
$$

## Angular-input pin

The supplied prior angular input is commit `eff60933194d9f215e877e6e050a39ab2c395ea3`, with proof blob `8c61d191f92e930d7d02bc487107a062a5aeb294` and checker blob `0c260787ad9770ccc68ef4b3d8a24bf48fe14dfa`. Its checker returned:

    Wilson angular moment: 15820 exact assertions passed

The current edge proof uses the same angular proof blob.

## Checker replay

The current checker was extracted from the reviewed commit and run with isolated Python. It returned:

    Wilson covariant edge: 84039 exact assertions passed

The checks cover plane classes, edge disjointness, tree exclusions, noncommuting signed shifts, the truncated-array curl identity, rough-vertex deletion, and the numerical constants. They do not certify the analytic angular estimate or the full interacting Ward functional.

## Arbitrary-exterior rough-face law

For a single link, any quaternion polynomial of degree at most four gives

$$
\int_{\{|1-U|\le g\}}|J(U)|\,dU
\ge c_*g^{11}\int|J(U)|\,dU.
$$

The exponent is exact for the stated chart argument: the stereographic denominator gives a polynomial of degree at most eight, the worst Taylor coefficient costs $g^8$, and the three-dimensional Haar volume costs $g^3.

After fixing an arbitrary exterior, every internal link remains a degree-four polynomial test. The remaining Wilson action is nonnegative. Restricting all internal links to the small chord balls costs at most

$$
\exp\!\left[-Cn(1+|\log g|)-\frac{Cn}{Rg^2}\right]
$$

relative to the unweighted absolute integral. More than $\epsilon n$ rough internal faces costs at least $2\epsilon n g^{1/2}$ in the action, hence its logarithmic probability is bounded by

$$
-2\epsilon n g^{-3/2}+Cn(1+|\log g|)+\frac{Cn}{Rg^2}.
$$

Since $R\ge a/(2g)$ eventually, the negative $g^{-3/2}$ term dominates the logarithmic and boundary terms. This comparison is conditional on every nonzero exterior normalization and therefore applies to all supplied absolute minor laws, including arbitrary exterior link values.

## Net and conditional face tests

Within cells of side between $L$ and $2L$, the tree paths have length at most $8L$. Twelve plane/parity classes give edge-disjoint face families. A selected edge outside the cell tree occurs in no other test or tree path in the same class. Conditional on all other links, the face holonomy has the form of a fixed rotation, an adjoint one-link variable or its inverse, and another fixed rotation. The angular input therefore gives

$$
\mathbb E(Y_f\mid\text{other links})\ge\frac1{60}-\frac\epsilon4.
$$

The conditional exponential estimate can be multiplied through a class because each remaining test is measurable in the unselected links after conditioning on the chosen edges. Exponential Markov gives an $\exp(-bn)$ failure bound for one fixed root-vector assignment.

The unit-sphere net has at most $Cg^{-4}$ points per cell. With $O(n/L^4)$ cells, its entropy is

$$
C\frac{n\log(1/g)}{L^4}=o(n),
\qquad L=\lceil\log(1/g)\rceil.
$$

The truncation $\min(t^2,1/30)$ is Lipschitz in $t\ge0$, and a chord-$g^2$ net changes $t=|(1-H_f)w_y|/g$ by at most $2g$. Hence the same event holds simultaneously for every root-vector choice:

$$
\sum_{f\in\mathcal F}Y_f\ge\left(\frac1{60}-\epsilon\right)|\mathcal F|.
$$

The finite checker verifies the edge orientations and the conditioning geometry. The prior angular checker verifies the one-link analytic input.

## Curl on truncated edges

For a real field $v$ with box norm squared $n$ and internal energy at most $cg^2n$, the internal edge array $A_i=\nabla_i v$ obeys

$$
\sum_i\|A_i\|^2\le2cg^2n.
$$

Extend $A$ by zero outside the box and at vertices on the box boundary or incident to a rough internal face. The full-torus shift identity is

$$
\begin{aligned}
\sum_{i<j}\|\nabla_iA_j-\nabla_jA_i\|^2
={}&\sum_{i,j}\|\nabla_iA_j\|^2-\left\|\sum_i\nabla_i^\dagger A_i\right\|^2\\
&+\sum_{i,j}\langle A_j,[\nabla_j,\nabla_i^\dagger]A_i\rangle.
\end{aligned}
$$

The zero extension is important: a commutator term touching a truncated or rough face has a zero factor. Whenever a term survives, its associated face is internal and nonrough, so the adjoint holonomy differs from the identity by at most $2g^{1/4}$. The diagonal commutators vanish. Thus

$$
\sum_{i<j}\|\nabla_iA_j-\nabla_jA_i\|^2\le(16+8g^{1/4})\sum_i\|A_i\|^2\le(32+16g^{1/4})cg^2n.
$$

The finite checker tests the identity with noncommuting signed color transports and with auxiliary vertices removed. This addresses the boundary/truncation point in the analytic argument.

## Box summation and the $1/320$ threshold

On each cell tree, let $h_o=|v(o)|$ and transport the root direction to $w_y$. Telescoping along paths gives

$$
\sum_{y\in B}|v(y)-h_ow_y|^2\le CL^5g^2n.
$$

The scalar norm comparison gives

$$
\sum_{x\in B}(|v(x)|-1)^2\le Ca^2n,\qquad \|h_o-1\|_2\le C(a+L^{5/2}g)\sqrt n.
$$

On retained faces, the small holonomy chord is used only on the error vector. Summing the resulting pointwise bound and using the curl estimate gives

$$
\sqrt{6\left(\frac1{60}-\epsilon\right)}-o(1)\le\left(\frac1n\sum_{f\in\mathcal F}Y_f\right)^{1/2}\le\sqrt{32c}+Ca+C\sqrt\epsilon+o(1).
$$

At the endpoint coefficient,

$$
32\left(\frac1{320}\right)=\frac1{10}=6\left(\frac1{60}\right).
$$

Therefore every fixed $c<1/320$ has a strict margin after choosing $\epsilon$ and $a$ sufficiently small. The discarded rough/boundary faces are $O((\epsilon+R^{-1})n)$, and $R^{-1}\to0$. A box with side lengths at least $a/(2g)$ has

$$
n\ge\left(\frac{a}{2g}\right)^4.
$$

There are at most $N^4$ boxes, so the union bound gives

$$
N^4\exp(-b_c/g^4).
$$

For $g^2=K_0/\log N$, its logarithm is $4\log N-b_c(\log N)^2/K_0^2$, which is smaller than every fixed negative power of $N$ for sufficiently large $N$.

## Separate physical status

The theorem proves a lower edge for the covariant kinetic form under each absolute coordinate-minor law, uniformly over the fixed bare mass and all sixteen spin seams. It does not prove a lower edge for the full interacting Ward denominator, does not identify the critical mass, and does not control the signed phase or source numerator. The last sentence of the proof correctly keeps this limitation.

The accepted result is therefore conditional kinetic coercivity with every fixed coefficient $c<1/320$, not a completed C14/C18 physical estimate or continuum theorem. No score is assigned.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
