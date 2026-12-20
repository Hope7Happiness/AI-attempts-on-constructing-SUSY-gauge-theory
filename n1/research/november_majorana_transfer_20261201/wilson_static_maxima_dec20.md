# Electric fluctuations at locally maximal static Wilson traces

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. Sequences and thermal columns

Use the physical Wilson–Majorana transfer of
[static replacement §1](wilson_cube_replacement_dec20.md)
and [local charge (1)–(3)](wilson_cube_charge_dec20.md) at
**64b4b3e4e4e898e6e69eaa56d8b2b57214219b04**. Thus the period and
side are $N$, $m\in J\Subset(-1,\infty)$, $h=1/\beta=g^2/4$
and $\beta/\log N$ stays in a compact positive interval. Keep
the negative exponent, original charge divisor, periodic links
and spatial spin and antiperiodic time spin. Use the kinetic
transfer $T=K^{1/2}BK^{1/2}$ and its spatial counterpart with
$B=v F$. All singlet constraints include the site Fock action.

Let $l$ be an irreducible static list, of bounded doubled spin
at each site, with $\tau_l=(Z_l^{\rm stat})^{1/N}>0$. Center
coordinates at any chosen site. Take $p=1$ with no parity
restriction or $p=2$ fixing all site parities. We say that a
sequence of these lists is locally maximal to order $h$ if
there are balls of radii tending to infinity in which
$$
 \boxed{\displaystyle
    \tau_{l'}\le e^{\eta_N h}\tau_l,\qquad \eta_N\to0,\quad\eta_N\ge0} \tag{1}
$$
for every change in the ball, preserving the parities if
$p=2$. There is no upper spin cap on $l'$ in (1).
The estimates below will be used to exclude such sequences
with specified local charges. For $p=2$ every scalar polynomial
used in a column must be invariant under independent central
site rotations. This includes all adjoint products, the
magnetic action and all of its invariant derivatives.

Pass to a subsequence on which each local list stabilizes,
using the bounded cap. Use the kinetic eigenvectors $\psi_j$,
spatial vectors $\phi_j=B^{1/2}K^{1/2}\psi_j/\sqrt{\lambda_j}$
and weights $w_j=\lambda_j^N/Z_l^{\rm stat}$ in the input
singlet sector as in [transport §1](wilson_static_transport_dec19.md).
Keep **all** output eigenstates $i$ before singlet restriction
on the Hilbert space with its spectator indices. The entry ratio
is $r=\lambda_i/\lambda_j$. A column in the kinetic or spatial
bases has squared norm
$\sum_{i,j\ {\rm states}}w_j|A_{ij}|^2$ on the corresponding
cut. At fixed $N$ use smooth vectors as in transport §1.

Any fixed polynomial on finitely many links, any fixed number of
invariant derivatives and any matrix on finitely many static
slots, acting on singlets, have output in a fixed finite list
of site representations. Indeed the orbit of each operator
under conjugating by site rotations spans a space of bounded
dimension, using the finite matrix entries, the adjoint action
on derivatives and the fixed cap on static slots. The supports
are inside the balls eventually, and only even output labels
occur for $p=2$. If the output list is $a$, its isotypic
trace is $d_a Z_{l\otimes a}$ by
[replacement §2](wilson_cube_replacement_dec20.md).
Fusion gives a bounded sum of irreducible traces in (1).
Thus on this finite collection the ratio of output trace
to input trace is at most $C e^{N\eta_N h}$.
The assertion also applies to equivariant maps between static
tensors changed on a fixed set, by decomposing the output
singlets there, with the same parity proviso.

In particular use
$$
             t_N=\exp(2\eta_N h+h^2)=1+o(h).
$$
For a fixed column $A$ whose adjoint squared norms on these
output states are bounded after thermal averaging by a fixed
power of $\beta$, and any fixed $d\ge0$,
$$
 \sum_{\substack{i,j\ {\rm states}\\r>t_N}}
       w_j r^d |A_{ij}|^2
       \le C \beta^C t_N^{d-N}e^{N\eta_N h}
                        \le C'\beta^{C'} e^{-N h^2}.                \tag{2}
$$
This follows by $w_j r^N=\lambda_i^N/Z_l^{\rm stat}$, summing
the adjoint square over the input states and using the trace
comparison. Constants can depend on the column. For local
polynomials, also multiplied by fixed powers of $\beta$, the
adjoint estimate is immediate. With any fixed number of
kinetic derivatives use the exponential tail on each label
above $A\beta$ from [static multiplicity (2)](wilson_static_multiplicity_dec14.md)
and [transport §2](wilson_static_transport_dec19.md). The same
bound for a measured isotypic trace follows by adjoining its
dual and taking singlets: the measured Casimir projections
commute with every site rotation, so the same multiplicity
trace is used. The adjoint operators are bounded on each input
label block by a fixed polynomial in the labels and $\beta$,
with bounded band changes. This covers their $V,W$ transforms
by the adjacent ratios. For relative commutators with $B$
below we only use them on $r\le t_N$.

## 2. Moments on the electric scale

Write $l_e$ for twice the electric spin on a specified bond
at fixed displacement. We prove, for each fixed $q>0$,
$$
                \langle (1+\sqrt h\,l_e)^q\rangle_{l,k}\le C_q .    \tag{3}
$$
Here $\langle\ \rangle_{l,k}$ is the kinetic trace. Append
the normalized matrix of the bond in doubled spin
$s=2\lfloor\sqrt\beta/2\rfloor$, with one new slot at each end.
The output fusion has bounded multiplicity by the cap on
the **input** labels. Every resulting list is allowed by (1).
By [static pairs (1)–(2)](wilson_static_pairs_dec19.md), with
$n=l_e+1$ and modified Bessel functions $I_n$,
$$
 \left\langle
  \sum_{\substack{j=|l_e-s|,\,|l_e-s|+2,\ldots,l_e+s\\
                  \mathrm{spin\ product}}}
       \frac{j+1}{(s+1)n}\frac{I_{j+1}(\beta)}{I_n(\beta)}
 \right\rangle_{l,k}\le C^{1/N}e^{\eta_N h}.
$$
For $n\ge2s$ keep $j=l_e-b$, $s/2\le b\le s$ even.
There are at least $s/4$ choices, each weight at least
$1/[2(s+1)]$. By [kinetic §1](wilson_forest_kinetic_dec19.md)
the log ratio on each is bounded below by
$(s/2)\operatorname{arsinh}(n/(2\beta))$. For
$2s\le n\le A\beta$ this is at least $c_A n\sqrt h$.
Below $2s$ the scaled label is bounded, and above $A\beta$
the earlier exponential tail applies. This proves (3)
with every fixed exponent. In particular products of finitely
many scaled generators are bounded in kinetic squared norm
by their Casimirs, since the label projections commute and
each generator preserves the labels.

## 3. Expansion of the kinetic conjugations

Use $D_i$ for the left derivatives on the positive spatial
bonds, with one index $i$ labeling a bond and one of its
three orthonormal generator directions, from
[transport §2](wilson_static_transport_dec19.md).
The generator is $J_i=-\mathrm i D_i$.
For a multiplication $f$ of fixed polynomial degree on
a fixed finite set put
$$
  \mathcal C=\sum_{i\ {\rm bond\ directions}} J_i^2,\qquad
  W(f)=K^{1/2} f K^{-1/2},\qquad V(f)=K^{-1/2} f K^{1/2}.
$$
Only the bonds of $f$ are needed in the commutators.
In input kinetic column norm,
$$
 \boxed{\displaystyle
 \begin{aligned}
 W(f)&=f-h[\mathcal C,f]+\tfrac12 h^2[\mathcal C,[\mathcal C,f]]
                                                         +o(h),\\
 V(f)&=f+h[\mathcal C,f]+\tfrac12 h^2[\mathcal C,[\mathcal C,f]]
                                                         +o(h).
 \end{aligned}}                                                       \tag{4}
$$
The same estimates hold with any fixed word in
$\sqrt h D_i$ on the right of each side. Static matrix
coefficients are allowed. These are estimates on the
thermal columns, without an operator-norm expansion.

We give the second-order precision of the one-link multiplier.
For $z=n\sqrt h$ in a fixed compact interval and integer $n\ge0$,
$$
 \sqrt{2\pi\beta}\,e^{-\beta} I_n(\beta)
   =e^{-z^2/2}
       [1+h(z^4-6z^2+3)/24]+O(h^2).                               \tag{5}
$$
Use $I_n=\int_{-\pi}^{\pi}e^{\beta\cos t}\cos(nt)\,dt/(2\pi)$
and set $t=\sqrt h\,y$. The Gaussian bound from
$1-\cos t\ge 2t^2/\pi^2$ makes the part $|y|>h^{-1/12}$
smaller than every power of $h$. On the rest expand the
exponential about $e^{-y^2/2}$: the multiplier is
$1+h y^4/24$ with error bounded by
$C h^2(|y|^6+|y|^8)$. The fourth derivative of the Gaussian
Fourier integral gives (5).
For bounded label change $n'=n+d$ the difference of the
two log corrections in (5) is $O(h^{3/2})$. Thus
$$
 \tfrac12\log(I_{n'}/I_n)
              =-h(n'^2-n^2)/4+o(h)
$$
uniformly on this compact scaled range. The Casimir difference
is $(n'^2-n^2)/4$. This proves the coefficients in (4)
on each fixed label shift, since the exponent there is
$O(\sqrt h)$.

Here is domination for removing the compact range.
For $n\le A\beta$ the adjacent ratio bounds in kinetic §1
give an error at most $C_{A,d}(h+(hn)^3)$ in replacing the
half log ratio by $-h(n'^2-n^2)/4$. Indeed expand
$\operatorname{arsinh} t=t+O_A(t^3)$ on this bounded range
and sum the bounded number of adjacent steps. For finitely
many bonds take $n$ to be the maximum of their shifted-by-one
input labels. Both exponents have absolute value at most
$C_A h(n+1)$ there. The error in either truncated exponential
divided by $h$ is bounded by $C_A(1+n\sqrt h)^3$. Above
$A\beta$ use the earlier exponential tail and polynomial
bounds on the ratios. For each fixed shift tuple, distinct
input blocks have orthogonal outputs. Thus (3) with higher
powers proves (4) by first bounding the complementary
scaled tail and then using (5) on the compact part. Right
words preserve the blocks and cost at most fixed powers
of $1+n\sqrt h$. This also proves the last assertion.

The [exact checks](check_wilson_static_maxima_dec20.py)
include the growing-spin lower terms, high-ratio cutoff,
Gaussian derivative, and kinetic expansion on multiple
noncommuting matrix blocks.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
