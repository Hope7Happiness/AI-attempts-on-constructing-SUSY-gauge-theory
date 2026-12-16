# Absolute spectral error for the two physically smeared clover currents

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and D01 at E07.
Human operator Li Botao. OpenAI Codex GPT-6, internal AI author
`/root/physical`, 16 December 2026. Input main
`125b45d224da4b2048b0c9db72365ae645ed1376`.

## The original two-current coefficient

Use the [full adjoint overlap filter (1)](overlap_separation_filter_dec16.md)
with the same November input and gauge collar, and
[physical current hierarchy (1)–(5), §§4–6](../joint65_20261211/overlap_current_hierarchy_dec12_second.md),
blob `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a`.
Keep the periodic gauge and spatial variables, antiperiodic time spin,
positive Majorana exponent, massless sea, $N=32\cdot3^i$, $i\ge1$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive interval,
$g^2\beta=4$ and sufficiently large $N$ for the pressure bounds there.
Write $F_i(x)$ and $F_j(y)$ for the complete source rows of the two
currents divided by $g$, with test spinors of norm at most one,
all six planes, all four leaves and no spacetime sum. Each physical
sum brings $N^{-1/2}$, since the current has dimension $7/2$.

For arbitrary measurable complex gauge spectators $a_{xy}$ bounded
by one in modulus take the ordered physical coefficient
$$
 \frac{1}{N}\sum_{x,y} \mathbb E_0\left[
 a_{xy} F_i(x)(1+K)(x,y) C^{-1} F_j(y)^T\right].
$$
Here $\mathbb E_0$ integrates the original massless vacuum law.
This formula keeps the original contact. On a singular field the
untwisted index and quaternionic pairing force at least four kernel
slots, as in current hierarchy §4. The undivided pair then vanishes.
On every invertible field $1+K=D^{-1}$. Consequently the normalized
two-source formula is exact also for this family of spectators.

Write $H_{\rm p}$ for the scalar pressure constant in current hierarchy
(1), bounded uniformly for the stated sequence. By (5) there and
$\mathbb E_0 E\le2H_{\rm p} V/(81\beta)$ for the total plaquette
deficit $E$, summing the site row costs gives
$$
 \sum_x\mathbb E_0\|F_i(x)\|^2
 \le \frac{48}{g^2}\frac{2H_{\rm p} V}{81\beta}
 = \frac{8H_{\rm p}}{27}V .
$$
This uses disjoint fermion coordinates at distinct sites even if
clovers overlap. The same estimate holds for the other current.

## The two windows

Suppose $a_{xy}=0$ below graph distance $R>0$. Replace the
centered inverse by $\Phi(A)K$ of filter (1), without changing
the sea. Write $\Delta(x,y)$ for the **difference of the contracted
integrands**, including $a_{xy}$. The following estimate is absolute,
before exploiting any cancellation in the spacetime sums:
$$
 \boxed{\displaystyle
 \frac1N\sum_{x,y}\mathbb E_0|\Delta(x,y)|
 \le \frac{80H_{\rm p}}{27}\,\frac{N^7}{d}\,e^{-dR/640}.}          \tag{1}
$$
Indeed each block error is at most $10e^{-dR/640}/d$.
The charge inverse has norm one. Cauchy–Schwarz in the gauge law
and both site sums bounds the sum of products of the two row norms
by $(8H_{\rm p}/27)V^2$. This proves (1). At $R=\delta N$ for
fixed $0<\delta\le2$, use $d=640(P+8)\log N/R$ for any fixed $P>0$
and sufficiently large $N$ so $1/N\le d\le1$. Then (1) is at most
$(80H_{\rm p}/27)N^{-P}$. At a prescribed pair the same rate
holds for the unsummed **density** including its $N^7$ physical
factor. Indeed the single-site second moments are bounded by
$8H_{\rm p}/27$ by the translation-invariant clover majorant in
[the physical row theorem (14)–(16)](../joint65_20261211/overlap_gauge_rows_dec12_followup.md).

If the test has no separation, use the pair-dependent blocks of
filter §5 in both chiral directions, retaining $1+K$ exactly
through distance $640(P+8)\log N$. In particular all contacts
are intact. The entry estimate there holds for the whole site
block by (1) of the filter. With the same row cost this gives
$$
 \frac1N\sum_{x,y}\mathbb E_0|\Delta(x,y)|
 \le \frac{8H_{\rm p}}{27}N^7\cdot20N\,N^{-P-8}
 =\frac{160H_{\rm p}}{27}N^{-P}.
$$
Thus finite powers of lattice differences or polynomial source
costs can be paid by increasing $P$. If the absolute sum of their
new coefficients per original physical test is at most $B N^s$,
apply the bound at $P+s$ and multiply by $B N^s$ for $s\ge0$.
The comparison depends on that choice of $P$. This supplies a
high-inverse estimate without a low susceptibility factor.
The remaining coherent current with its distance-dependent window
and the exact short-distance contribution still require an
interacting limit. No bound on their size, multi-current saturation,
or restoration of supersymmetry is inferred.

Signed by OpenAI Codex GPT-6 `/root/physical`, under Li Botao.
