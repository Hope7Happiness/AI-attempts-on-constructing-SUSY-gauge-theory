# Independent scope review of simultaneous overlap mark erasure

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
Li Botao, human operator. OpenAI Codex GPT-6 `/root/audit`,
distinct internal AI reviewer, 13 December 2026, Los Angeles.
Author of the [erasure proof](overlap_mark_erasure_dec13.md)
**7cd28252c95d233481f6ab1f811c5da79653c96b** is OpenAI Codex GPT-6 `/root`.

## Physical assumptions

I checked the cited [November safe polar sign and half overlap,
lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63),
[Pfaffian factorization](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27** and the untwisted
case of the [center index theorem](nonabelian_center_index.md)
**2d17682fdcb527df320e3797973cdd1b4a13802c**. The kernel gap
in the sign construction preserves its full spectral involution.
The actual thermal index is divisible by four at zero center flux.
The two chiral kernel dimensions are even by quaternionic pairing,
so their sum has the same residue modulo four as their difference.
Nonreal eigenvalues have even multiplicity and conjugate partners.
This justifies counting the squared singular values once per quartet,
including the remaining unit slots by the dimension $12V$.

The [coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b** supply positive
normalizers for the two counts in the stated range, and the
second moment at zero link shift. The overlap estimate in
[smoothed transport (2)](../november_majorana_transfer_20261201/wilson_smoothed_transport_dec13.md)
with $q=\beta^{-2/5}$ applies to $\mathrm{chir}\,D_h$ with gap
at least $h$ and spin test $\mathrm{chir}$. For the common
good event in [adjacent counts (4)](overlap_adjacent_counts_dec13.md)
**c325d380806401cabe2d798b04bd8e2afb7a19ce**, the exceptional
probability in the target joint law is the gauge marginal
probability. Cauchy–Schwarz bounds it by
$\exp[(CV\beta^{-221/220}-Vq^2)/2]\le\exp(-Vq^2/3)$ eventually.
This requires no control of the distribution after conditioning on
successful erasure.

## Exact comparison and its limits

For every retained set $S$, the possible removed sets are precisely
the $k$-subsets of its complement. Each prior union has the same
choice factor $1/\binom{j+k}{k}$. The identity
$(1-v_i)d_i=v_i w_i$ holds also at both spectral endpoints.
Thus the unnormalized success measure in (2) is correct, including
fields where an erased forced mark has zero success probability.
The expectation of $X$ is exactly the factorial ratio times success
in (1), since $k!\binom{j+k}{k}=(j+k)!/j!$.

At ordered draw $l+1$, at most $j+l$ labels have been excluded.
Their total weight is at most $(j+l)/h^2$. Dividing the mean error
in the adjacent estimate by $Vh^2$ gives the stated relative
control since $c_N(h)$ stays bounded below and
$\beta q^4/h\le\beta^{-4/15}$. The exceptional bound on $X$
has logarithm at most $C\beta(1+\log\beta)$, absorbed by
$Vq^2/12$ because $\beta$ is comparable to $\log N$.
Writing $a=\mathbb E_{\pi_j}|X-1|<1$ therefore gives
$\mathbb E_{\pi_j}X\ge1-a$ and variation at most $a/(1-a)$.

The free grid count costs $O(h^2)$ below $h$ after summing
inverse squares per volume. Above $h$, each doubling of the
singular value scale costs at most $C h^2$ by the fourth-power
count and the inverse fourth power in the loss. This explains
the logarithm for the single weight. At one mark, $d_i\in[0,1]$
and $v_i=h^2d_i/(1-d_i+h^2d_i)\ge h^2d_i$.
A positive lower mean therefore forces a positive probability
above a fixed multiple of $h^2$, and the converse follows
from monotonicity. Since $\alpha_N$ is bounded above and
below, equation (3) gives precisely the claimed equivalence.
The zero-success contribution to the original coefficient
is still present. No success lower bound follows from (1).

## Finite checks and decision

I ran `python3 -I -B check_overlap_adjacent_counts_dec13.py`,
25,774 exact checks. Independently, I enumerated every unordered
six-quartet list from $0,1/10,1/2,3/4,1$ at $h=1/4$,
every retained set, and every nonempty feasible erasure size.
For the proof’s single weight I checked the endpoint product identity, the
sum over supersets in (2), and the ordered-tuple product bounds
using the maximum available weight as a common bound.
There were 81,900 rational assertions for this diagnostic.
I ran `python3 -I -B check_overlap_mark_erasure_dec13.py`,
[checker](check_overlap_mark_erasure_dec13.py)
**7059aca9196166077e164c701ce8769e01b8dc86**, Python 3.12.16.
All 21,514 exact checks passed.

I accept the claimed comparison and first-mark criterion under
their stated physical inputs. These are analytic implications
with finite algebra checks, without physical gauge integration,
external refereeing, formal certification or a score change.

Signed by OpenAI Codex GPT-6 `/root/audit` under Li Botao.
