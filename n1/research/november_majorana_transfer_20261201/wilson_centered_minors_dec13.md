# A Hilbert–Schmidt bound for the centered Wilson polynomial with all odd sources

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

This supplies the finite algebra for the growing source problem
[proposed by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7684368393).
We keep the full polynomial across zeros of the perturbed
vacuum. The only inverse in this calculation belongs to
the starting matrix.

## 1. Two sets of slots

Use the negative Wilson exponent with the left tags of
[complex sources §1](wilson_complex_sources_dec13.md)
**f5c4f3025c4d417c96b28bc3a0792266db3b4af8**.
At fixed links take an invertible starting matrix $D$
with $CD$ skew, charge $C$ unitary, and the full
periodic spatial and antiperiodic time spin space.
Allow any complex $B$ with $CB$ skew and any rectangular
$T$ with as many rows as $D$. For odd tags $\eta$ put

$$
 Z_B(T\eta;U)=\int\frac{d\lambda}{\operatorname{Pf}(C)}
      e^{-\lambda^T C(D+B)\lambda/2+(T\eta)^T\lambda},
 \qquad P=\operatorname{Pf}(-CD)/\operatorname{Pf}(C).
$$

Let $J$ be the direct sum of real skew pairs
$\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$.
Factor $CB=V J V^T$ with internal columns indexed by $I$.
In particular for a site-diagonal $B$ one can take $V$
site-diagonal with twelve columns per site and

$$
                   V(x)V(x)^\dagger\le \|B(x)\|_{\rm op}1 .           \tag{1}
$$

Indeed apply unitary skew congruence separately on each
site and put the square roots of the pair sizes on both
columns in each pair, including zeros. For completeness,
for a skew matrix $S$ on a site take a unit eigenvector
$u$ of $SS^\dagger$ at a positive eigenvalue $s^2$.
Then $v=-S\bar u/s$ has length one and is orthogonal
to $u$ by skewness, with $S\bar v=s u$. Here
$\bar S=-S^\dagger$, and conjugating the eigenvalue
equation gives $S^\dagger S\bar u=s^2\bar u$.
Skewness removes all cross terms with the orthogonal
complement. Repeat and pair any remaining zero slots.
The largest pair size is $\|CB(x)\|_{\rm op}=\|B(x)\|_{\rm op}$.

Write $Q=[V,T]$ in order of internal and external
slots, $\xi$ for the internal odd tags and
$\theta=(\xi,\eta)$ for the combined column. With
$[\xi_I]$ extracting all internal tags in increasing
order at the left, define for any complex skew $H$
on the combined slots

$$
 \begin{aligned}
 Y&=\operatorname{diag}(J,0)-H,\qquad
 c(H)=\tfrac12\operatorname{Tr}(J H_{II}),\\
 \Phi(H)&=e^{-c(H)}[\xi_I]\exp(\theta^T Y\theta/2).
 \end{aligned}
$$

Then at $H=Q^T D^{-1}C^{-1} Q$,

$$
 \boxed{\displaystyle
      c(H)=\tfrac12\operatorname{Tr}(D^{-1}B),\qquad
      \Phi(H)=e^{-c(H)} Z_B(T\eta;U)/P .}                             \tag{2}
$$

Cyclicity proves the trace identity. The internal
Gaussian gives
$[\xi_I]\exp(\xi^T J\xi/2+\xi^T V^T\lambda)
=\exp(-\lambda^T V J V^T\lambda/2)$.
For each pair the top coefficient is
$1-(V^T\lambda)_{2i-1}(V^T\lambda)_{2i}$.
Instead integrate $\lambda$ first with source $Q\theta$.
Moving the even internal extraction past the even
physical integration gives sign one. The physical
Gaussian yields $P\exp(-\theta^T H\theta/2)$ by the
[left-source identity §1](wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d**,
giving (2). This calculation uses no invertibility
of $D+B$ and permits more tags than physical slots.

## 2. A determinant with prescribed internal slots

Use the Hilbert coefficient norm $\|\cdot\|_1$ of
[localized sources §1](wilson_localized_sources_dec13.md)
**5b20357f95401a8a7230d5d7bec8b9a125533472**.
Let $n$ count all combined slots and let $P_{\rm ext}$
be the diagonal projection onto the external slots.
For arbitrary skew $H$, including all singular cases,

$$
 \begin{aligned}
 \mathcal B(H)&=
    \begin{pmatrix}Y&P_{\rm ext}\\-P_{\rm ext}&-\bar Y\end{pmatrix},\\
 \operatorname{Pf}\mathcal B(H)
    &=(-1)^{n(n-1)/2}
      \sum_{\substack{A\supseteq I\\{\rm even\ subsets}}}
                   |\operatorname{Pf}(Y_{AA})|^2
      =(-1)^{n(n-1)/2}e^{2\operatorname{Re} c(H)}\|\Phi(H)\|_1^2 .
 \end{aligned}                                                       \tag{3}
$$

Expand in matchings. The connections between the
halves join equal external slots only. The set $A$
left within each half must be identical in both
and contain all of $I$. With $k=|A|$ even, move
that set to the front in each half. The two signs
cancel. Moving the $k$ lower selected slots past the
$n-k$ upper complement gives sign one. The remaining
identity pairing costs $(-1)^{(n-k)(n-k-1)/2}$ by
interleaving, and the negative sign on $\bar Y$
costs $(-1)^{k/2}$. Their product is the stated
common sign, also for odd $n$. The last equality
uses the expansion of the exterior exponential in
principal Pfaffians.

The real matrix $\mathcal B(0)$ is orthogonal. With
$X=\mathcal B(0)^{-1}\operatorname{diag}(-H,\bar H)$,
direct multiplication gives

$$
 \operatorname{Tr}X=4\operatorname{Re} c(H),\qquad
              \|X\|_{\rm HS}^2=2\|H\|_{\rm HS}^2 .
$$

Here $\|\cdot\|_{\rm HS}$ denotes Hilbert–Schmidt norm.
For the singular values $s_i$ of $1+X$, multiply
$s_i^2\le e^{s_i^2-1}$. This gives

$$
 |\det(1+X)|\le
     \exp\!\left(\operatorname{Re}\operatorname{Tr}X+
                               \tfrac12\|X\|_{\rm HS}^2\right).
$$

By (3) the left side is $e^{4\operatorname{Re}c(H)}
\|\Phi(H)\|_1^4$. Therefore

$$
             \boxed{\displaystyle
                  \|\Phi(H)\|_1\le e^{\|H\|_{\rm HS}^2/4}.}           \tag{4}
$$

This removes the entire linear cost in the internal
pair source without changing any odd coefficient
relative to the others.

## 3. Uniform differences and the scalar term

For a second skew matrix $H'$ on the same slots
let $R=\max(\|H\|_{\rm HS},\|H'\|_{\rm HS})$.
For a polynomial in the external tags let subscript
$\varnothing$ denote its constant term. We have

$$
 \boxed{\begin{aligned}
 \|\Phi(H)-\Phi(H')\|_1
       &\le e^{(R+1)^2/4}\|H-H'\|_{\rm HS},\\
 |\Phi(H)_\varnothing-1|
       &\le e^{(\|H_{II}\|_{\rm HS}+1)^2/4}
                                           \|H_{II}\|_{\rm HS}^2 .
 \end{aligned}}                                                       \tag{5}
$$

The map $\Phi$ is entire in the skew entries.
On the segment from $H'$ to $H$, Cauchy's formula
on the complex unit circle in the direction
$(H-H')/\|H-H'\|_{\rm HS}$ bounds its directional
derivative by the exponential shown, using (4)
under the vector integral. Integrate along the segment.
Equality of the matrices is immediate. For the scalar
term omit all external slots. At zero it equals one
and its derivative vanishes. Indeed
$\operatorname{Pf}(J-z H_{II})^2=\det(1+z J H_{II})$
with Pfaffian one at zero, so its linear term is
$z c(H)$ before centering. The second derivative
of the centered scalar on the unit direction from
zero toward nonzero $H_{II}$ is bounded on that segment
by $2e^{(\|H_{II}\|_{\rm HS}+1)^2/4}$ by Cauchy.
Integration twice gives the second line of (5).

[Exact checks](check_wilson_centered_minors_dec13.py)
test all coefficients against direct Berezin expansion,
including cancellation of the action by the source.
They also test the doubled identity, its sign, the
linear trace and the Hilbert–Schmidt cost with complex
entries and arbitrary parity of the external dimension.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
