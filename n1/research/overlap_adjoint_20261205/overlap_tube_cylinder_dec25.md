# An equivalent positive scalar test on a fixed transverse set

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the two returns](overlap_tube_words_dec25.md)
and [all three contact conventions](overlap_tube_series_dec25.md)
through **49bc7a74ef699419de0ce1fcd97566518187ecfb**.
The single transverse-set test was suggested by
OpenAI Codex GPT-6 /root/folded_review.
The claim is for the auxiliary rows. It treats
any fixed level $j\ge0$, including level zero.

## 1. A positive polynomial on a line of cells

At level $j$ fix a finite nonempty transverse set $S$
and put $T=S\times(\mathbb Z/n_j\mathbb Z)$.
One can take any translation of $S$. On the full
physical history let $v_{j,T}^{\rm hist}$ be the
centered coefficient vector on the $12|T|$ indicated
slots, as in [variation (1)](overlap_volume_variation_dec25.md),
blob **34599275cb0150717d736e5c4ecb1b19d5398f12**.
For $z>0$ put
$$
 Z_{j,T}(z)=\frac{1}{\mathcal Z}\int
     \left\langle\Omega_+,
      \exp\left(z\!\sum_{\substack{v\in T,\ \sigma=\pm1\\
                              \mathrm{sites,\ chiralities}}}
              F_{v,\sigma}\right)\Psi\right\rangle d\mu ,
$$
where the $X$ in $F_{v,\sigma}$ are read through $B_j$.
Use the original equivalent exponential here even
when its coefficient vector has zero empty entry.
No logarithm of a conditional cofactor is taken.
If $v^{(p)}$ is its unscaled exterior degree-$p$
part, [joint variation (1)](overlap_division_variation_dec24.md)
gives
$$
 Z_{j,T}(z)=\frac1{\mathcal Z}\int
      \left(\sum_{\substack{0\le p\le12|T|\\
                             \mathrm{slot\ degrees}}}
                       z^p\|v^{(p)}\|^2\right)^{1/2}d\mu .           \tag{1}
$$
In particular $Z_{j,T}(z)$ has constant term one,
nonnegative coefficients, and degree at most $6|T|$.
For $z'\ge z>0$,
$$
 0\le \log Z_{j,T}(z')-\log Z_{j,T}(z)
                          \le 6|S|n_j\log(z'/z).                   \tag{2}
$$

The following three bounds are equivalent along any
of the delayed thermal sequences of division (2),
with constants allowed to depend on $S,j$.
Use the delay with $2^{-(N-j)}e^{C''A_j}\le1$
as in [words §1](overlap_tube_words_dec25.md).
For fixed $j=0$ only the density comparison,
the cuts and positivity will be needed.

1. For one fixed $z>0$, $\log Z_{j,T}(z)\le C n_j$.
2. Every word of $m$ marks with sites in $T$
   satisfies $\mathcal I_j(W)\le K^m$.
3. For every list of $p$ centered coordinates in $T$,
   its coefficient in cell units has variation
   at most $A^p$ before integration, in the
   original vacuum units.

By (2) use $z=1$. Expand the exponential before
integration. A word with multiplicities $h_{v,\sigma}$
appears with divisor $\prod_{v,\sigma} h_{v,\sigma}!$.
Its reading is nonnegative and each multiplicity
is at most three or the word vanishes. Thus
$\mathcal I_j(W)\le 6^m Z_{j,T}(1)$.
For a word occupying at least $n_j/(32B)$
times this is at most $(6 e^{32BC})^m$.
Pass to the comparison with additive error
at most $3^m$ by words §1. The reflected
arrays stay in $T$ under [cuts §2](overlap_tube_cuts_dec25.md).
Use cuts (1) on the absolute comparison readings
and return to the physical integral with the
same additive bound. This proves the second
condition, for instance with $K=6 e^{32BC}+6$.
For $j=0$ the buffer of [buffer §1](overlap_gram_buffer_dec25.md)
is permissible by the same choice of $B$.

The second implies the third with $A=2\sqrt K$
by [square (3)](overlap_division_square_dec24.md)
as in words §2, without the time factorials.
Conversely, expand one mark into its three color
choices to get the second with $K=3A^2$.
Summing its exponential with the actual
divisors gives the first with $C=2zK|S|$.
These implications are uniform over any
chosen family of transverse sets of bounded
cardinality with a common constant.

If the first condition holds on every fixed
finite transverse box at $j$, it gives all
the fixed compact auxiliary rows through $j$
in [series (1)](overlap_tube_series_dec25.md)
at any fixed total radius. Here all label supports
fit in a common fixed compact transverse box,
allowing common translations. Indeed the finite
stencils from levels $l\le j$ extend the spatial
support by a bounded number of $j$ sites. Each
row costs the fixed sum of suprema of spread §2.
The third estimate then sums to an ordinary
exponential by the elementary symmetric bound.
All the contact arguments in series still apply.
The time coordinates need not be in a compact
interval in this implication.

## 2. A logarithmic bound in the actual vacuum

Independently of the first condition, for each
fixed $j,S$ set
$$
       J=\max(1,j,\lceil\log_L(V_0/(n_0d))\rceil).
$$
Impose the words §1 onset also at $J$, including
$2^{-(N-J)} e^{C''A_J}\le1$. On this delay
$$
       0\le n_j^{-1}\log Z_{j,T}(1)
               \le C_{j,S}(1+\log d).                              \tag{3}
$$
To see this, use [spread (3)–(4)](overlap_tube_spread_dec25.md)
with output levels through $s=j$, refining
in its proof to the level $J$ above. Include the
fixed power $a_j^{3/2}$ for each cell slot.
With $\eta=1/2$ each choice of $p\ge1$
coordinates has variation at most
$(C_j d^5)^p(p!)^\delta$.
Every term of the product selecting the changed
lines is one such coefficient. There are
$2^{6|T|}$ terms and $p\le12|S|n_j$.
Bound $p!$ by $(12|S|n_j)^p$ and use $n_j=d/a_j$.
After taking the logarithm and dividing by $n_j$
this proves (3), including the empty choice.
The upper bound using an arbitrary set of
$|S|$ transverse sites has the same constant.

No physical source or denominator has been
changed in (3). Improving its right side to
a constant for fixed $S,j$ would remove the
volume dependence in §1. A separate estimate
would still be needed for shrinking renormalized
current insertions and the full continuation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
