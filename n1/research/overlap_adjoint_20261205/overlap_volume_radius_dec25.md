# Polynomial growth of the full renormalized coefficients on fixed compact supports

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [reading (1)–(3)](overlap_volume_reading_dec25.md)
at **4ff20e4bf69416011f55a0cdcdaaa0b5f4b1874a**,
and the same smooth profiles, physical compact box
$\mathcal B$, selected equal periods and parameters.
Write $H$ as in reading (2). Define the norm at
radius $\eta$ by the sum of absolute coefficients
with radii $\eta q_i$, for any finite label list
with $\sum_{i\ {\rm labels}}q_i\le1$, and the
supremum over all such lists. Use the physical
contact scheme of [matching (12)](overlap_division_matching_dec25.md)
on the whole list. Then on the delayed diagonal
there are constants $A_{\mathcal B},c_{\mathcal B}>0$,
independent of both cutoffs and the label count,
such that
$$
 \boxed{\begin{aligned}
  \max(|[F_N]_I|,|[F_t]_I|)
        &\le (A_{\mathcal B} k^{13} H^8)^k,
                               &&k=|I|\ge1,\\
  \max(\|F_N\|_\eta,\|F_t\|_\eta)&\le A_{\mathcal B},
                               &&\eta=c_{\mathcal B}H^{-44}.
 \end{aligned}}                                                     \tag{1}
$$
Here $t=t(N)$ as in reading §2. In particular
$H\le C d^3$ gives an unconditional bound
$C_{\mathcal B,k}d^{24 k}$ for each fixed degree,
and a ball of radius at least $c_{\mathcal B}'d^{-132}$
for the whole analytic norm. The exponents are
upper bounds, not asymptotics.

## 1. Localization through the contact terms

For $1\le k\le H^3$ choose
$$
             j=\lceil\log_L H\rceil,\qquad
             m=L^{l-j}=\min\{L^u:u\ge0\text{ integral},
                                               \ L^u>(2B+6)k\}.
$$
Then $n_j\ge n_0d H$,
$m\le L(2B+6)k$ and $a_l^{-1}\le C H k$.
All possible $l$ here are bounded by a fixed
constant plus $12\log_L d$ since $H\le C d^3$.
One may impose $t>l$ simultaneously without
knowing the switch costs at the chosen cutoff.
Take $b=1$ in [offsets (3)](overlap_volume_offsets_dec25.md).

In each physical direction take a smooth partition
of unity subordinate to intervals of length $2a_l$
centered at level-$l$ sites. For example translate
a fixed nonnegative smooth bump supported in
$(-1,1)$ and positive on $[-1/2,1/2]$, divide
by the sum of its integer translates and rescale.
Take the fourfold product and periodize. At each
scale all derivatives of order $u\le4$ cost at
most $C a_l^{-u}$ and at most $C_{\mathcal B}a_l^{-4}$
members can meet the profile support. Multiplication
of an odd profile by a member keeps its spin
transition. For every profile this expresses it
as a sum of pieces, each of which divided by
$C a_l^{-4}$ is an admitted profile, including
the fourth derivative bound.

The tested coefficient is multilinear in these
individual profiles. In fact the two-label term
uses one value of each, and scalar (3) of
[the physical subtraction](overlap_division_scalar_dec24.md)
uses one Taylor polynomial per label in every
summand. Exponential products have disjoint
label sets. Thus this partition applies directly
to the full coefficient including all derivatives
of coincident tests. No estimate is made on a
sharp restriction of a profile. The costs of
both the count and the normalization are at most
$C_{\mathcal B} a_l^{-8}$ per label.

Choose the offset separately for each tuple of
$k$ pieces as in offsets §2. In reading (1) the
bulk exponent is at most $k(C+w_0)$, and the
three switch terms are each at most $k$ by
$n_j\ge n_0d H$. Since $k_v\le k$, the entire
coefficient of this tuple is bounded in modulus
by $(C m^4 k)^k$ after profile normalization.
With the count and normalization restored we obtain
$$
            |[F_t]_I|
               \le (C_{\mathcal B}a_l^{-8}m^4 k)^k
               \le (C'_{\mathcal B} H^8 k^{13})^k .                \tag{2}
$$
The offset need not be common to different
summands. Every bound uses the same unaltered
integral and the same comparison vacua.

## 2. Uniform summation at a smaller radius

For $k>H^3$ use reading (3) on the original
profiles. It gives $|[F_t]_I|\le(C_{\mathcal B}k)^k$
in this range, since $e^{C_{\mathcal B}H^3}\le
e^{C_{\mathcal B}k}$. For $k\le H^3$ use (2)
and $k^{12}\le H^{36}$. Consequently at every
positive degree we have **both** (2) and
$$
                  |[F_t]_I|\le(C_{\mathcal B}k H^{44})^k .          \tag{3}
$$
For any fixed period below the box threshold
use the estimate of reading §2 at its fixed
radius and take the maximum over these finitely
many periods. The difference in matching (12)
is bounded at a fixed radius, uniformly after
the stated onset. Giving $1/k$ of this radius
to each of $k$ specified labels bounds the
corresponding error by $(C_{\mathcal B} k)^k$.
Hence (2),(3) hold with larger constants also
at the unmasked microscopic birth.

Use the distinct-label inequality of reading §2
in (3). The order-$k$ part at radius $\eta$
has sum at most $(e C_{\mathcal B} H^{44}\eta)^k$.
Take $c_{\mathcal B}\le(2e C_{\mathcal B})^{-1}$
within all previous radius conditions. This proves
(1), with a tail bounded by $2^{1-k}$ starting
at order $k\ge1$. Commuting repetitions use the
same power series by the distinct-copy prescription.

## 3. Continuation

The same volume-independent constant bound at
this **volume-dependent** current and pair radius
holds in [continuation (4)](overlap_division_continuation_dec25.md)
with the fixed permitted elementary budgets.
Indeed the large leading factor there is just
the norm of the restriction $F_N$ multiplied by
a bounded coefficient operator. For the errors
one can use the fixed radii before reducing the
marked ones. More explicitly, in [graphs (1)](overlap_division_graphs_dec25.md)
restrict the absolute coefficient sums after
the joint comparison. Its error bound decreases
and its leading elementary measure acts on
each retained marked coefficient at the new
weights. The same restriction is contractive
through the continuation rule. At any fixed
degree $k$ in these marks the coefficient bound
(2) can likewise be used on that leading factor
and the error extracted at its original radii.
This preserves the full shared noise, the
original measured hierarchy and the graph
variation used there. It does not assert a
variation estimate on an arbitrary microscopic
gauge multiplier of a renormalized product.

In particular the order-$k$ distribution bounds
on the compact box grow only polynomially in
the side. Uniformity at a **fixed positive**
physical radius, or even a period-independent
bound on every fixed degree, requires another
estimate. The choice of intermediate resolution
here leaves both the external physical powers
and the original external profiles unchanged.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
