# Analytic review of the shifted Wilson winding and odd-trace bounds

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) and the bounded odd slice-operator estimate.** The mass condition is necessary on the stated subsequences. It supplies neither the interacting Ward trajectory nor an individual odd-state energy gap.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main | `2d52866867a67410928b43a1cee60bc93e99553d` | `1b77608e8822184e17414121d127527e4dacd99e` |
| Direct parent | `94ad49639d54d6a2d0deb5a787c7b785a9ac4022` | `f236d9bc1f72dd3e61e237dd08235652f75f9876` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/92c32109dbac53cd9f26ae89375b65ba4d71eb1f) | `92c32109dbac53cd9f26ae89375b65ba4d71eb1f` | `7b52412bc4f25d0eff07e7bd49969f69d219c8e0` |
| Historical transfer source | `dca73e7869c364b5a1a712f1da1ce65a6974ef6a` | `e6f0199b151ee3bde10eb28b750632a07d4d7a4e` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` |
| `check_wilson_shifted_winding_dec13.py` | `d0bbc3f6d0a37a2b6bbd03ce0fc57680ed1c0c8f` |
| `wilson_covariant_edge_dec13.md` | `be16e92015dd5c80f91023adca936f9ce0fb6647` |
| `check_wilson_covariant_edge_dec13.py` | `8f1b6d8c4b2359642d0c5683601472ce347a3806` |
| `wilson_angular_moment_dec13.md` | `8c61d191f92e930d7d02bc487107a062a5aeb294` |
| `check_wilson_angular_moment_dec13.py` | `55d37ae032a155ee881165f2b88b2dcca1ab5dd5` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `check_wilson_signed_pressure_dec12.py` | `c34a77f95de7d8d250dd6759cf92d1d46292ec1f` |
| `wilson_signed_pressure_sources_dec12.json` | `b6e9457d6fe00806ce42fe8fd20ce63cb983b136` |
| `../wilson_local_gauge_marginal/README.md` | `8393ae439dccc08b75f87427447bc717fb9dd9af` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

## Common kinetic event and signs

Keep $\beta=4/g^2$, $\beta/\log N$ in a fixed compact positive interval, $|m|\le1/2592$, $0<c<1/320$, and $b=m+c g^2>0$. Then $g\to0$, $Ng\to\infty$ and the covariant edge bound $\varepsilon=N^4\exp(-b_c/g^4)$ tends to zero. Use the event $G$ that every free-boundary box in that proof has lower kinetic edge above $c g^2$. Its complement obeys the same bound by the box proof itself.

Removing crossing edges drops nonnegative covariant squares. Each box lies in a product of proper intervals. A scalar unitary phase on a cut inside such an interval can be removed by rephasing the sites on one side. The resulting real color form acts on real and imaginary parts separately and repeats on each spin component. Therefore on $G$ the Hermitian part of the Wilson matrix exceeds $b1$ simultaneously for all unitary seam phases. There is no union over phases.

For real spin signs $\eta$, the full Pfaffian $p_\eta=\operatorname{Pf}(-CD_W^\eta(m))/\operatorname{Pf}(C)$ has square $\det D_W^\eta(m)$ in dimension $12N^4$. Chirality conjugates the Wilson matrix to its adjoint, so that determinant is real. At large positive mass $p_\eta$ is real and positive by its leading term $(-m)^{6N^4}$. Its imaginary part is a polynomial in the real mass and therefore vanishes identically. On $G$ the continuation from large mass has no zero down to $m$.

The box estimate for $J=1$ gives positive gauge volume of $G$. All sixteen absolute normalizers are thus positive. With $d\mu_{\rm g}$ the original Wilson gauge measure, applying the estimate separately to each $|p_\eta|$ yields

$$
 Z_\eta\ge\int |p_\eta|\,d\mu_{\rm g}
 -2\int_{G^c}|p_\eta|\,d\mu_{\rm g}
 \ge(1-2\varepsilon)\int |p_\eta|\,d\mu_{\rm g}>0 .
$$

## Reciprocal determinant and open annulus

At one selected seam use multiplier $w\ne0$ on forward hops and $w^{-1}$ on reverse hops. Transposition of each real adjoint link is inversion. The transposed forward shift becomes the reverse shift with the same scalar $w$, which is the reverse multiplier for parameter $w^{-1}$. For the selected axis $i$ the spin identity $(1\mp\gamma_i)^TC=C(1\pm\gamma_i)$ gives

$$
 D(w)^T C=C D(w^{-1}),\qquad \det D(w)=\det D(w^{-1}).
$$

No complex conjugation occurs here. Each seam coefficient acts between two slices through $N^3$ sites, three colors and two projected spin components. In the column expansion, any term selecting more than $6N^3$ columns of either seam coefficient vanishes. Thus the Laurent degrees in both directions are at most $6N^3$.

Write $w=e^{s+\mathrm i\phi}$ and index the slices $j=0,\ldots,N-1$ along the selected axis. Take the similarity with diagonal entries $e^{sj/N}$ on the right and their inverses on the left. Off the seam the forward multiplier is $e^{s/N}$. Across the seam it is $e^{s+\mathrm i\phi}e^{-(N-1)s/N}=e^{s/N+\mathrm i\phi}$. The reverse multipliers are their inverses. Relative to the unitary seam, the norm of this change equals

$$
 \max\bigl(|e^{s/N}-1|,|e^{-s/N}-1|\bigr)=e^{|s|/N}-1 .
$$

Indeed the two transports are unitary on orthogonal spin ranges and preserve those ranges. The unperturbed least singular value is at least $b$ by accretivity. The change has norm below $b$ when $|s|<N\log(1+b)$, giving the open annulus $q<|w|<q^{-1}$ with $q=(1+b)^{-N}$.

If the Laurent degree is $l$, reciprocity gives equal nonzero extreme coefficients. Multiplication by $w^l$ yields $2l$ nonzero roots counted with multiplicity. There are no self-reciprocal roots since $\pm1$ lie inside the annulus. Each pair contributes one $z_j$ with $|z_j|\le q$, including possible boundary roots. At $w=\pm1$ the two factors become $(1\mp z_j)^2$. Taking moduli and positive endpoint square roots gives the single-axis log bound $l\log((1+q)/(1-q))$, also zero for $l=0$. No extension of the Majorana sign to complex seams is used. For all four changes and $q\le1/2$,

$$
 |\log(p_\eta/p_\xi)|\le24N^3\int_{-q}^q\frac{dt}{1+t}
 \le\frac{48N^3q}{1-q}\le96N^3q .
$$

## Absolute absorption of the difference

For $N^3q\le1/1000$, $e^{96N^3q}-1\le96N^3q/(1-96N^3q)\le192N^3q$. Hence on $G$, $|p_\eta-p_\xi|\le192N^3q\,p_\xi$. The two spin bilinears on one link give two factors affine in the adjoint rotation after cofactor reduction. The resulting quaternion degree is at most four in each link, and taking the difference preserves it. The common exceptional-set estimate applies to the absolute law of $J=p_\eta-p_\xi$ regardless of cancellations or the size of its nonzero normalizer. A vanishing absolute integral is immediate. For $\varepsilon\le1/8$,

$$
 \begin{aligned}
 \frac{\int|p_\eta-p_\xi|\,d\mu_{\rm g}}{Z_\xi}
 &\le \frac{\int_G|p_\eta-p_\xi|\,d\mu_{\rm g}}{(1-\varepsilon)Z_\xi}\\
 &\le\frac{192N^3q}{(1-\varepsilon)(1-2\varepsilon)}
 \le\frac{2048}{7}N^3q .
 \end{aligned}
$$

Changing the first denominator from $Z_\xi$ to $Z_\eta$ costs at most the previous bound times $\int|p_\eta|\,d\mu_{\rm g}/Z_\eta\le4/3$, since $|Z_\eta-Z_\xi|\le\int|p_\eta-p_\xi|\,d\mu_{\rm g}$. The resulting coefficient $2048/3$ lies below $1152$. This proves both inequalities in (1), including when $q$ is much smaller than $\varepsilon$.

## Parity and limiting mass

The copy of the physical transfer theorem matches the cited historical blob exactly. Section 5 retains the Haar integral over temporal holonomies, hence the projection to physical states, for every positive integer time period. For periodic spatial signs the ordinary fermion trace closes antiperiodically, while inserting $(-1)^F$ closes periodically. The canonical mass factor is the same in both. With $T$ the positive even physical transfer and $p_-$ the odd thermal probability,

$$
 \frac{Z_{\rm periodic}}{Z_{\rm antiperiodic}}
 =\frac{\operatorname{Tr}((-1)^F T^N)}{\operatorname{Tr}T^N}=1-2p_- .
$$

For $N^3q\le1/1000$ equation (1) gives $p_-\le192N^3q$. For the other branch $1000N^3q>1$ and $p_-\le1$. Thus (4) holds.

If $p_-\ge hN^{-p}$ with fixed $h>0$, $p\ge0$, then for $b>0$ take logarithms in (4). For $b\le0$ the positive part $[b]_+=\max(b,0)$ vanishes. Consequently for each fixed $c<1/320$ with $c>0$, eventually

$$
 0\le\frac{[m+c g^2]_+}{g^2}
 \le\frac{2((3+p)\log N+\log(1000/h))}{Ng^2}
 \longrightarrow0 .
$$

Here $\log(1+[b]_+)\ge[b]_+/2$ since $[b]_+\le1$ eventually, and $1/g^2$ is bounded by a constant times $\log N$. This gives $\limsup m/g^2\le-c$ for each fixed $c$ on the same subsequence. Taking $c\uparrow1/320$ afterwards proves (5).

For a bounded odd slice operator $B$ the numerator of the quadratic form is the squared Hilbert–Schmidt norm of $T^{s/2} B T^{(N-s)/2}$. Its two parity blocks exchange the two subspaces. Trace Hölder with powers $N/(N-s)$ and $N/s$ gives, writing $p_+=1-p_-$,

$$
 \frac{\operatorname{Tr}(T^{N-s}B^\dagger T^s B)}{\operatorname{Tr}T^N}
 \le\|B\|^2(p_+^{1-s/N}p_-^{s/N}+p_-^{1-s/N}p_+^{s/N})
 \le2\|B\|^2 p_-^{s/N}
$$

for $0<s\le N/2$. Inserting (4) gives the stated exponential. If $m\ge-c'g^2$ with $0<c'<c$, then $\log(1+b)\ge(c-c')g^2/2$. For $\|B\|\le N^d$, the positive terms in the log bound are at most a fixed multiple of $1+\log N$. The negative term has magnitude at least a positive constant times $s/\log N$, which dominates when $s/(\log N)^2\to\infty$. At fixed positive physical separation the stated side growth gives exactly this condition. A nonzero limit excludes every such subsequence for each $c'<1/320$, proving the same necessary shift.

## Executed checks

```sh
base=2d52866867a67410928b43a1cee60bc93e99553d
rev=92c32109dbac53cd9f26ae89375b65ba4d71eb1f
sub=n1/research/november_majorana_transfer_20261201
hist=dca73e7869c364b5a1a712f1da1ce65a6974ef6a
src=n1/research/stage25_20261124/source_transfer_theorem.md
test "$(git rev-parse "$hist:$src")" = "$(git rev-parse "$rev:$sub/signed_pressure_dec12_inputs/source_transfer_theorem.md")" || exit 1
git diff --check "$rev^" "$rev" || exit 1
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_wilson_{shifted_winding,covariant_edge,angular_moment}_dec13.py; do
 git show "$rev:$file" | python3 -I -B - || exit 1
done
for file in check_wilson_signed_pressure_dec12.py wilson_signed_pressure_sources_dec12.json; do
 test "$(git hash-object "$sub/$file")" = "$(git rev-parse "$rev:$sub/$file")" || exit 1
done
python3 -I -B "$sub/check_wilson_signed_pressure_dec12.py" --source-root "$PWD"
```

Whitespace and historical byte identity passed. The shifted winding, covariant edge, angular and signed pressure programs passed **96,722**, **84,039**, **15,820** and **337** assertions respectively. The signed pressure program included all nine source audits.

I ran independent exact checks through `python3 -I -B -` with the following data.

* At $m=-1/2592$ take the three spatial adjoint rotations by $\pi$ about $(5,0,0)/5$, $(3,4,0)/5$, $(0,3,4)/5$, respectively. Use these rotations on successive temporal links in cyclic order starting with the second. For each choice of three signs all leading principal minors of $\tfrac{11}{4}\mathbf1$ minus the signed sum of spatial rotations are positive. Since the rotations are symmetric, interpolation in the three momentum cosines bounds the spatial kinetic form strictly above $1/4$ for every unitary spatial seam. Temporal kinetic energy is nonnegative.
* Over the field modulo $65521$, on sides $3,4$, take all eight transverse spin choices and all three transverse momentum labels, each ranging over the $N$th roots of its spin sign. Each $12N$ block has Laurent degrees at most six in each direction. I interpolated each at $1,-1,2,\ldots,12$ and checked at $23,-11,1/23$. Inverting the three momentum phases pairs transposed blocks. I also checked the seam similarity with per-step multiplier seven. Multiplication over all transverse modes gave reciprocal Laurent coefficients with actual degree $6N^3$ for each spatial spin choice. This calculation gave **5,218** checks.
* Six additional direct Pfaffian checks included both $972\times972$ site matrices on side three with periodic space. The normalized periodic and antiperiodic residues $46177,38716$ squared to $65426,4739$, the independently computed determinant residues. These finite-field identities test algebra. The positivity and annulus estimates above use the complex matrices.
* With random seed $2701215$, exact rational tests gave **23,985** signed absorption checks including zero differences and simultaneously saturated exceptional probabilities for the two absolute laws and their absolute difference, **21,792** trace checks with opposite parity dimensions three and four and rectangular blocks of Householder matrices, and **15,600** checks of the two branches of the parity bound and its inversion.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
