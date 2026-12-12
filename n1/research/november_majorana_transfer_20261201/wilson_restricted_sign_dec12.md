# The Wilson sign on the compact comparison and its spin seams

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **8861e770d53d9e487c427b0f4b0f36a67a853e77**.
[Auxiliary weight](wilson_gaussian_restriction_dec12.md)
**f9f317a2984e5fe7554d65dba6d6e336d8d3ba37**.
[Untwisted index result](../overlap_adjoint_20261205/nonabelian_center_index.md)
**154e3f550b563977d207c7684456a7356dab35a7**.

## 1. A negative interval on each admitted field

Use the complete Wilson matrix and the two spin structures
of the auxiliary weight. In this note take even $N\ge8$,
$V=N^4$, and use the fundamental quaternion chord
$|1-U|$ for gauge links. Take $m=-b$ with $0<b<1$ and
$0<R\le b/2048$. On the set $|1-U_f|\le R$ at every
face, let $P_m^{(1)}$ and $P_m^{(4)}$ be the original
negative-exponent vacuum Pfaffians divided by
$\operatorname{Pf}(C)$ for the thermal and all-antiperiodic
seams. For either choice, denoted by $i$,

$$
 \boxed{
 \sigma_{\min}(D_W^{(i)}(-b))\ge b-60R\ge b/2,\qquad
                     P_{-b}^{(i)}>0.}                              \tag{1}
$$

With absolute constants $c,C_0>0$, if $N b\ge 1$ then

$$
 \boxed{\left|\log\frac{P_{-b}^{(1)}}{P_{-b}^{(4)}}\right|
             \le \frac{C_0 V}{N b}\exp(-c N b).}                     \tag{2}
$$

In particular (2) holds for the ratio of the two
integrals with the same nonnegative gauge weight
supported there and with nonzero total mass. This
includes $k_R$ from the preceding comparison with
$\beta R^2\ge128$. The conclusion concerns the actual
Wilson orientation. The adjoint index is used only to
compute a finite matrix sign.

## 2. The gap and the index

In the pinned November source use
[WilsonFrame, H0 and H, lines 21–48](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48)
and [cross_bound and gap, lines 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216).
Here each $T_\mu$ is the unitary forward shift including
the adjoint link and the given scalar spin seam. The
Hermitian matrix in that source is
$H=\mathrm{chir}\,D_W(-1)$, since the four increments
each contribute the identity onsite and the constant
is minus one. The Clifford matrices are self-adjoint,
anticommute in different directions and commute with
each shift. Chirality anticommutes with the four
Clifford matrices and commutes with the shifts.
As in [the full-operator audit, §§2–3](adjoint_full_operator_audit.md)
one may make a unitary spin basis change in the
normalized charge Pfaffian, applying the same congruence
to its denominator. A simultaneous opposite choice of
chirality reverses the index and preserves its divisibility.

In each mixed shift order the two paths differ by one
represented face, with flat scalar seam. Thus all four
commutations of $T_\mu,T_\mu^*$ with $T_\nu,T_\nu^*$
for distinct directions cost at most
$e=2R$ in operator norm. Indeed
$\|UXU^{-1}-X\|_{\rm HS}\le2|1-U|\|X\|_{\rm HS}$
on the traceless color matrices. This supplies the
source Switch hypothesis. The six mixed terms in
the squared Hermitian matrix each cost at most $5e$
below zero by the cited argument. In particular

$$
   H^2\ge (1-60R)1,\qquad
   \sigma_{\min}(\mathrm{chir}\,D_W(-b))
        \ge \sqrt{1-60R}-(1-b)\ge b-60R .
$$

The same calculation works along the entire mass
segment from $-1$ to $-b$. It also works if one
replaces a spatial seam by a scalar phase $e^{i\theta}$
on the forward crossing with its inverse on the
backward crossing, $0\le\theta\le\pi$. This is used
only in a Hermitian spectral comparison. Charge
skew symmetry at intermediate phases is not needed.

At the thermal seam the index
$\nu=-\operatorname{Tr}\operatorname{sign}(H)/2$
is divisible by four by the [original index theorem,
claim and §§1–5](../overlap_adjoint_20261205/nonabelian_center_index.md).
Its hypotheses hold. The fundamental links lift the
adjoint ones with zero center background. Every
plaquette is strictly inside the [positive collar](../overlap_adjoint_20261205/quantitative_normalization.md)
since $R<1/960$. This invocation is a deterministic
statement about the link field and the Hermitian
matrix. It inserts no collar factor into the Wilson
integral. By the preceding phase interpolation the
negative spectral rank of $H$ is unchanged at the
all-antiperiodic seam. The mass interpolation now
gives for either choice

$$
       n_-(\mathrm{chir}\,D_W(-b))=6V+\nu,\qquad
                              \nu\in4\mathbb Z ,                      \tag{3}
$$

where $n_-$ counts every complex negative eigenvalue.

## 3. Sign in the given charge congruence

At either real spin structure put $J=C\,\mathrm{chir}$
and $A=\mathrm{chir}\,D_W(-b)$. The charge identities
$C^T=-C$, $\gamma_\mu^T C=-C\gamma_\mu$ imply
$\mathrm{chir}^T C=C\,\mathrm{chir}$ by reversing
four Clifford factors. Thus $J$ is unitary skew.
The adjoint transports and spin seams are real, so
$J A=C D_W(-b)$ is skew and $A^T J=J A$.
For any Hermitian matrix $A$ with this property,
columns in distinct eigenspaces pair to zero under
$J$ by the eigenvalue equation. In a unitary eigenbasis,
the congruence of $J$ is therefore a direct sum of
invertible skew blocks on individual eigenspaces.
In particular each eigenvalue has even multiplicity
and, writing $d_\lambda$ for that multiplicity,

$$
   \frac{\operatorname{Pf}(J A)}{\operatorname{Pf}(J)}
          =\prod_{\lambda\ \mathrm{distinct\ eigenvalues}}
                         \lambda^{d_\lambda/2}.
$$

The common congruence determinant cancels. At
$A=\mathrm{chir}$ the same ratio is $(-1)^{3V}$
since $J\,\mathrm{chir}=C$. Dividing the two
ratios gives sign $(-1)^{(n_-(A)-6V)/2}=1$
by (3). The negative quadratic exponent contributes
$(-1)^{6V}=1$. This proves (1) without continuity
across a zero between negative and positive mass.

## 4. The seam cost

For either seam the real logarithm is
$\tfrac14\operatorname{Tr}\log A^2$ by (1).
The entire spectrum of $A^2$ lies in
$[d^2,L^2]$ with $d=b/2$, $L=8$ by the unitary
directional shifts. Write

$$
 x=\frac{L^2+d^2}2-\frac{L^2-d^2}2\cos\theta,\qquad
 \rho=\frac{L-d}{L+d}.
$$

Factoring $x=(L+d)^2|1-\rho e^{i\theta}|^2/4$
and expanding both logarithms yields

$$
 \log x=2\log((L+d)/2)
       -2\sum_{\substack{j\ge1\\\mathrm{log\ series}}}
                                  \rho^j\cos(j\theta)/j .
$$

The first $K=\lfloor(N-1)/2\rfloor$ terms give a
polynomial of degree $K$ in $x$ by the cosine
recurrence, with uniform remainder bounded by
$2\rho^{K+1}/((K+1)(1-\rho))$. The traces of that
polynomial on the two matrices coincide exactly.
Each term has at most $2K<N$ shift steps and every
closed term has zero winding, so the total seam
sign is one. Multiply the two remainders by $12V/4$
and use $1-\rho\ge c b$ to obtain (2).
The integrated statement follows by the pointwise
positive comparison. It gives no control of the
absolute contribution of configurations outside
the compact restriction.

[Finite checks](check_wilson_restricted_sign_dec12.py)
test the inertia ratio, both seams, winding and
the logarithm polynomial.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
