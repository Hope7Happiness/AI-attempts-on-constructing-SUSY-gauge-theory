# Exact excitation weights for a single adjoint Majorana source

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and D07. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **95042789166aa0569d0f83a9987957a171a7d850**.

Use the [November Wilson height and gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L56)
and [half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64).
Retain the [positive quadratic exponent and charge](measure_and_chiral.md),
periodic spatial spin, antiperiodic time, $V=N^4$, $N=32b$,
$b=3^i\ge3$, and [the complete gauge measure](gauge_weight.md)
$d\mu_\beta$. We use $\Gamma=\mathrm{chir}$, $H$ the Hermitian
Wilson matrix, $\epsilon=\mathrm{sign}(H)$, $D=(1+\Gamma\epsilon)/2$.
A line consists of two complex orthonormal partners under
the physical antiunitary $v\mapsto\mathrm{spinJ}\,\bar v$.

## 1. Changing input and output lines separately

Fix any orthonormal list of $q$ lines of definite chirality.
Let $J$ denote the list, $P_j$ its individual line projections
and $P_J$ their sum. The undivided centered coefficient $A_J$
in [the ordered pair prescription](overlap_centered_minors_dec15.md)
inserts
$$
                   \prod_{j\in J\ {\rm lines}}
                  (\lambda^T C P_j\lambda/2-1).
$$
It includes the case $q=0$, namely $p_0=\operatorname{Pf}(CD)$.
For even layer count $L$ let $A_{J,L}$ be the same polynomial
for [the rational sign](finite_auxiliary_sign_integrals.md).
In an orthonormal Wilson eigenbasis in pairs let $h_i$ be
the eigenvalue of line $i$. For a subset $K$ of these lines
write $P_K^{H}$ for its projection. Introduce
$$
 \begin{aligned}
 \Gamma_J&=(1-2P_J)\Gamma,\qquad
 \epsilon_K=\epsilon(1-2P_K^H),\\
 A_{J,K}&=\left|\det_{\mathbb C}
              \left[(1+\Gamma_J\epsilon_K)/2\right]\right|^{1/2},\\
 \omega_i&=\log\frac{8+|h_i|}{8-|h_i|},\qquad
 \omega_K=\sum_{i\in K\ {\rm Wilson\ lines}}\omega_i,\qquad
 \kappa=\log\frac{8+1/\sqrt2}{8-1/\sqrt2}.
 \end{aligned}
$$
The second subscript of $A_{J,K}$ is a subset. That of
$A_{J,L}$ is an integer. All the eigenvalues here obey
$1/\sqrt2\le|h_i|\le7$. For the original vacuum units and
all finite layers we have
$$
 \boxed{\begin{aligned}
 A_{J,\varnothing}&=A_J,\\
 \prod_{i\ {\rm Wilson\ lines}}(1+e^{-L\omega_i})\,A_{J,L}
      &=\sum_{K\ {\rm subsets}}e^{-L\omega_K} A_{J,K},\\
 0\le A_{J,K}
      &\le p_0^{[\,\min(2q+2|K|,12V)\,]} .
 \end{aligned}}                                                       \tag{1}
$$
As in [endpoint (1)](overlap_frequency_endpoint_dec20.md),
the superscript deletes the indicated number of **complex**
singular slots in increasing order. The line frames may
be chosen after seeing the full field.

To check the first two identities, use the
[occupation formula (1) and its finite-layer extension](chiral_occupation_source_integral.md).
An observation matches positive chirality outside $J$ and
has the opposite assignment on $J$. Its occupied projection
is therefore $(1+\Gamma_J)/2$. The positive Wilson input
after changing the occupations in $K$ has projection
$(1+\epsilon_K)/2$. For two projections $P,Q$, the matrix
$PQ+(1-P)(1-Q)$ is $(1+(2P-1)(2Q-1))/2$ in that order.
Its determinant to absolute power $1/2$ gives exactly the
observation probability. Each Wilson occupation differs
from the sharp sign assignment with odds $e^{-L\omega_i}$,
independently at fixed field. This gives (1), including
unequal occupation sizes and arbitrary degeneracies.
Equivalently the output change alone replaces $D$ by
$(1-P_J)D+P_J(1-D)$ in the determinant. The minus one in
each centered pair is needed for this replacement.

Both changed signs are Hermitian involutions, so their
half overlap is a contraction. Its difference from $D$ is
$$
             -P_J\Gamma\epsilon-\Gamma_J\epsilon P_K^H .
$$
This has complex rank at most $2q+2|K|$. In decreasing
singular order bound the first such number of slots by
one and apply rank interlacing to the rest, giving the
third line of (1). No inverse has been inserted on a
vacuum-null field.

## 2. Identifying the scalar in the temporal transfer

Let $I_{J,L}$ be the [ordered auxiliary numerator](overlap_site_sources_dec19.md)
with the pair normalization of its (3). For arbitrary rows
use the unsorted Gaussian coefficient in the same formula,
with its Wick contacts. In both cases
$I_{J,L}=2^{6V}p(W_0)A_{J,L}$. Define the gauge scalar
$$
 {\cal S}(U)=\tfrac12\operatorname{Tr}_{\mathbb C}\log(8+|H|).
$$
In the measure of [the auxiliary quotient (1)–(3)](overlap_site_quotient_dec19.md)
the exact relation is
$$
 \boxed{\displaystyle e^{-L{\cal S}(U)} I_{J,L}(U)
         =\sum_{K\ {\rm subsets}}e^{-L\omega_K} A_{J,K}(U).}          \tag{2}
$$
Indeed the pole positions $t_k=8\tan((k+1/2)\pi/L)$
give the monic polynomial identity
$$
 \prod_{\substack{0\le k<L/2\\{\rm positive\ poles}}}
                        (h^2+t_k^2)
             =\tfrac12[(8+h)^L+(8-h)^L].
$$
Both sides have the same $L$ distinct roots and leading
coefficient one. On pairing conjugate poles the positive
Pfaffian $p(W_0)$ contains one copy of the left side per
Wilson line, since the corresponding two complex
eigenvalues coincide. Hence
$$
 p(W_0)=2^{-6V}e^{L{\cal S}}
               \prod_{i\ {\rm Wilson\ lines}}(1+e^{-L\omega_i}).
$$
This fixes both the factor of two per line and the
sign of the exponential. In particular (2) is positive
term by term after removal of the scalar.

## 3. Absolute error in the original vacuum

Use $Z_0=\int p_0\,d\mu_\beta$, $1\le\beta\le N$ and
$a=N^3\beta^{-1/15}(1+\log\beta)$ as in endpoint (1).
For every nonnegative integer $q\le6V$ put
$$
       B(q)=a+\sqrt{Vq(1+\log(2+V/\max(1,q)))} .
$$
There is an absolute $C_0$ such that for every even
$L\ge C_0 B(q)$ at sufficiently large $N$,
$$
 \boxed{\begin{aligned}
   \frac1{Z_0}\int\sup_{|J|\le q}
       [e^{-L{\cal S}} I_{J,L}-A_J]\,d\mu_\beta
                    &\le e^{-\kappa L/2},\\
   \frac1{Z_0}\int\sup_{|J|\le q}|A_{J,L}-A_J|\,d\mu_\beta
                    &\le 2 e^{-\kappa L/2}.
 \end{aligned}}                                                       \tag{3}
$$
The suprema are over all orthonormal chiral line lists.
The finite frame spaces are compact and the coefficients
continuous on the support, so these are measurable. No
continuity of an eigenbasis choice is needed.

Indeed for $k=|K|\ge1$ the integral of the bound in (1)
divided by $Z_0$ is at most
$\exp(C B(q)+C k a)$. To see it, use endpoint (1)
with $r=\min(2q+2k,12V)$. Split the square root at
$2q+2k$ if below the cap, using $r\ge q,k$ for the
logarithms also at the cap. The $k$ term is at most
$C k\sqrt{V(1+\log(2+V))}\le C k a$ since
$a\ge N^{3-1/15}$. The same calculation with $k=0$
bounds the integral of the largest $A_J$ by
$e^{C B(q)}Z_0$, including the empty list.
By (2) the positive error costs at most
$$
 e^{C B(q)}
     \sum_{\substack{1\le k\le6V\\{\rm excitation\ counts}}}
           (6V)^k \exp[(Ca-\kappa L)k]
                          \le e^{-\kappa L/2}
$$
by increasing $C_0$. In undoing the product in (1) its
inverse differs from one by at most $6V e^{-\kappa L}$.
This pays the remaining error by the $k=0$ estimate.
The proof works with an arbitrary spectator of modulus
at most one after the supremum.

For fixed $q$, the sufficient thickness in (3) divided by
$N^3$ tends to zero whenever $\beta\to\infty$ in the stated
range. For the complete terminal density, put
$r=12\cdot32^4$, $x_b=2/(b+1)$ and sum over the subsets
of the $r/2$ transported lines with coefficients
$[(1+b^{-1})/2]^{r/2}x_b^{|J|}$ by
[the centered source polynomial](terminal_quadratic_response.md).
Their total is $[(1+3/b)/2]^{r/2}\le1$.
Thus the same absolute estimate (3) applies to the full
top, including lifted kernels. This retains the
gauge-dependent factor $e^{-L{\cal S}}$ on the numerator.
An unweighted bound for its integral in $Z_0$ units
still requires the [terminal criterion](terminal_normalization_equivalence.md).

The [exact checks](check_overlap_layer_spectrum_dec20.py)
test the two separate changes of occupation, the rank
bound, the pole polynomial and the contact factors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
