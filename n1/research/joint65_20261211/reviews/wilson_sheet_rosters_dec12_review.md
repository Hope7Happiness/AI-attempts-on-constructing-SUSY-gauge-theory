# Independent AI technical review of the vanishing Wilson sheet time moments

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9), including (4) for all time tuples and the supremum inside the normalized time sum. The differentiated profiles are held fixed through each difference. The limit takes $\beta\to\infty$ with $\beta\le B_0\log N$. The result holds for every finite $p\ge1$ at $k=2$ and for $1\le p<2(k-1)/(k-2)$ at $k\ge3$. Odd orders vanish identically. The square moment and stated product pairing follow for every fixed order.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6e3952499c9c7de555dab31db2e1e9c9b807f720) `6e3952499c9c7de555dab31db2e1e9c9b807f720` adds the proof and checker to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5ec54f28f853fb993318368092c85a306177ab19) `5ec54f28f853fb993318368092c85a306177ab19`, the joint sheet contact estimate. The [static iteration](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8195a4f55ea6d3fab9a95a95048a2cb3b71e135d) is `8195a4f55ea6d3fab9a95a95048a2cb3b71e135d`. All later references in the table agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05edd12652ce05f09b14cd6e60ed7b399e4714e) `f05edd12652ce05f09b14cd6e60ed7b399e4714e`. I compared `git ls-tree` and `git hash-object` on the files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` |
| `check_wilson_sheet_rosters_dec12.py` | `1407033673e5a7d50054a32c88b2593b7888f91d` |
| `wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` |
| `wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` |
| `wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `wilson_two_sided_time_dec12_second.md` | `1eb269bd52c98777aa073a07a9537a12ea0fdc54` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

## Weighted label bound and all-time estimate

For an endpoint the two moduli preserve the complete tuple of doubled spins. On that tuple the upper bound from contacts (3) is a scalar. Raising that scalar and the moduli squared to $q/2$ works block by block, without operator monotonicity for powers above one. The total bond weight is bounded by the finite vertex degree times the profile norm squared. The all-period kinetic tail gives the first line of (2) by convexity, using $l\log(1+l/\beta)\ge l^2/(2\beta)$ below $\beta$ and $l\log(1+l/\beta)\ge l\log2$ above. The term $q/\sqrt\beta$ is at most $\sqrt q$ throughout the stated range.

For any fixed power $a\ge1$ the static single-link projection bound gives

$$
 \frac{\|G R_e^a\|_{2N}}{\|G\|_{2N}}
 \le C_a\beta^{a/2}
   +C\sum_{\substack{u>A\beta\\\mathrm{doubled\ spins}}}
       e^{-cu}\left(\frac{u+1}{\sqrt\beta}\right)^a
 \le C'_a\beta^{a/2}.
$$

Indeed the projection to one exact label is a subprojection of its upper tail. This calculation works in each fixed static sector, including the empty one. There is no union over all bonds. For an ordered product $Y$ of $a$ endpoint sums the squared norm on each tuple is at most the product of the $a$ scalar bounds. Expand the latter. In each term the product of $a$ squared radii is bounded by the arithmetic mean of their $2a$th powers, also for repeated bonds. The sum of all product weights is bounded by $C^a$. Taking congruence by $G$ first, positive eigenvalue order and then the Schatten triangle inequality give

$$
 \|Y G^\dagger\|_{2N}^2
 =\|G Y^\dagger Y G^\dagger\|_N
 \le C_a\sup_e\|G R_e^a\|_{2N}^2
 \le C'_a\beta^a\|G\|_{2N}^2 .
$$

Finite label restrictions converge by the displayed tail bound. The opposite order follows by adjunction. For $a=1$ multiplying by $G$ and using $\|G\|_{2N}^2=\|T\|_N$ proves the second line of (2). For all $a$ this replaces the maximum-label estimate in the contact trace, preserving the joint shared kernels, fixed static spectators, profile masks and pair exclusions. The remaining sector ratios cost $\beta^\epsilon$ up to a constant, giving (4).

At a fixed configuration absorb the square root in (5) into each profile value, dividing the corresponding odd block by that same positive scalar. The coefficients are uniformly bounded since a scaled clover or differentiated spatial log weight costs at most a constant times the sum of $\sqrt{\beta E_h}$ over its bounded list. The coherent variation of $F$ inserts two rows jointly with the original row and costs $C/\sqrt\beta$. The odd-block bound applies after normalizing the modified profile, with a zero profile giving zero. Squaring gives (5). The scalar bound dominates either modulus of the spatial multiplication. Convexity and the spatial exponential moment in the all-period theorem control its thermal powers. Its pointwise norm is bounded by $C_J\sqrt\beta$. Thus (2) also holds at the middle placement.

## Powers and spectral limit

In the paired transfer bases the marked step has entries $\sqrt{\tau_i\tau_j}R_{ij}$. A placement at offset $\xi$ contributes $\tau_i^\xi (X_\xi)_{ij}\tau_j^{1-\xi}$. Dividing at the matrix-element level gives the left shift $(\xi-1/2)/N$ and its negative on the right in (6). Normalization by $Z_1$ cancels in those shifts. No unbounded inverse of the transfer is applied to a thermal vector.

For $q=1/(a+b)$ in $[2,\beta]$, interpolate $|X|^{qz/2}\rho^{z/2}$ at $z=2/q$ between the operator and Hilbert–Schmidt norms, then apply polar decomposition. The result is the right endpoint bound from the thermal modulus in (2). The adjoint gives the left endpoint. Interpolating the split weight within the same Schatten class proves the first branch. The spectral regularization of the two-sided time proof converges at both endpoints by dominated convergence in the thermal moduli. For $q>\beta$ each shifted power is at least $3/(2N)$. The terminal estimate spends $1/N$ of one power, leaving total reciprocal index $a+b-1/N$ in normalized density powers of norm one. This proves (6) at either branch. Only the interpolation argument is inherited from the two-sided estimate. The inputs to it here hold on every stated period.

At $u=1/4$ the product of thermal square roots satisfies

$$
 \sqrt{w_iw_j}=(w_i+w_j)\frac{r^{N/2}}{1+r^N}.
$$

The ratio is bounded by $1/2$ everywhere and by $e^{-Nh/2}$ outside $|\log r|\le h$. First take the upper limit using the bounded total mass and the uniform small-energy estimate for the full sheet, then send $h$ to zero. The two weights and the full mark are essential here. For $0<u<1/4$ the interpolation weight on the vanishing endpoint equals $2u/(1-2u)$, strictly between zero and one. Indeed

$$
 \left(1-\frac{2u}{1-2u}\right)\frac u2
     +\frac{2u}{1-2u}\frac14=u .
$$

The reciprocal indices interpolate from $u$ and $1/2$ to $2u$. For fixed $u$, (6) applies to the other endpoint once $N\ge4/u$. Imaginary powers are unitary and finite spectral compressions have the same bounds, proving (7).

## Complex time and the original differences

Between successive marked steps are $d_i-1$ empty transfers. Multiplying the two adjacent halves gives $G T^{d_i-1} G^\dagger=(T')^{d_i}$, yielding (8) at the actual times. The same identity applies to the shifted integer gaps. Place the seam inside an empty gap before lifting the times. The allowed shifts preserve this order and leave room for both halves of the clover. For even $k$ a cyclic movement of one row past the other $k-1$ rows produces sign $-1$, canceled by the antiperiodic continuation across the reference seam. Odd $k$ vanishes. Thus the signed continuation remains fixed for the difference stencil.

On the disks $|z_i|<d/8$, each real gap is between $3d_i/4$ and $5d_i/4$. Their sum is $N$. Splitting in half yields real powers at least $6/N$ when $d\ge16$, with the two powers at each mark summing to at most $1/2$, including equality for $k=2$. Reserving $2/N$ on each side for (6) leaves strictly positive smoothing powers on compact subdisks. The factorial kinetic decay and bounded spatial density imply finite trace of every positive transfer power at fixed cutoff. Finite spectral approximations therefore converge locally uniformly in trace norm. This verifies holomorphy without requiring a bounded bare $R_i$.

The reciprocal indices sum to one. The inverse sum of the two assigned real powers is at most $8N/[3(d_{i-1}+d_i)]$. This gives (9). On $d\ge\delta N$, each half has real part at least $3\delta/8$, leaving room for $u=\delta/4$ on both sides of one row. The residual powers cost one by Hölder, the other rows are uniformly bounded, and (7) makes the product vanish.

For $d\ge32(j+1)$ the centered differences average the mixed derivative over independent real shifts in $[-1,1]$ per differentiation. The profiles must be held fixed. Each net shift has modulus at most $j$ and $j+d/16<d/8$. Cauchy's formula gives a factor $\left(\prod_i j_i!\right)(16/d)^j$. It pays the stated weight, and also $N^j$ at macroscopic separation.

## Summation and endpoints

A pair with cyclic distance below $32(j+1)$ has at most $64(j+1)-1$ offsets for one label at fixed other label. The union bound costs $C_{j,k}/N$. The absolute stencil coefficients sum to one before any wrap, so (4) at every shifted tuple bounds this contribution by $C\beta^{p(k/2+\epsilon)}/N$, tending to zero. The argument also covers shifts producing exact contacts.

For $k=2$ both sums of adjacent gaps equal $N$. The majorant is constant for all finite powers. In general the largest gap fixes two neighboring factors and is determined by the remaining $r=k-1$ gaps. At an interior position $i$ in the chain the adjacent exponents add to $p[(i-1)+(r-i)]/(2r)$, the same value as at either endpoint. Thus $\alpha=p(k-2)/(2(k-1))$. For $p=2$, $1-\alpha=1/(k-1)>0$. At the excluded upper endpoint $\alpha=1$ the integral comparison would fail. For the admitted powers the restricted right sums cost at most $h^{1-\alpha}/(1-\alpha)$. When $d<\delta N$ with $\delta<1/k$, at least one non-largest gap is restricted. This bounds the upper limit of the separated near contribution by $C\delta^{1-\alpha}$. The far part vanishes before taking $\delta$ down to zero.

Every estimate was uniform in mass and the complex spatial profiles on each tuple. Cauchy–Schwarz in normalized time counting gives the asserted pairing. For product profiles the square norm of the product of their spatial norms factors into the individual normalized time sums. Zero rows contribute zero. The conclusion concerns the stated lattice units and supplies no physical inverse-spacing powers.

## Checks executed

All **34,740** submitted assertions passed. My independent exact calculations passed **19,307** assertions.

* **1,249** checked weighted scalar majorants for noncommuting ordered products through length four, repeated radius powers, both adjoints, rectangular congruences, trace convexity and the terminal Hölder step, including trace tests at periods 36 and 37.
* **2,016** checked exact paired transfer matrices, both spectral weights at even and odd periods, all three placement shifts, both endpoint inequalities, interpolation at multiple indices, cyclic products with two through six odd insertions, parity and seam shifts.
* **16,042** checked 1,512 vertices of the real shift cubes, the index and reserve inequalities, both branches of (9), Cauchy radii, mixed spectral difference stencils, cyclic collision counts, the chain power and the discrete integral bound, including the excluded threshold.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
