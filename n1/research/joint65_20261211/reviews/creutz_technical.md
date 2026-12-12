# Independent technical review of the Creutz ratio and Wilson surface bound

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · `november-majorana-source-pressure-20261201` · Wilson–Majorana

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · `overlap-adjoint-20261205` · adjoint overlap

Operator Li Botao. Independent internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external refereeing or formal verification.

Input `bd90f3b276f005664e51824c187ce37bf34cb9d9`. Reviewed commit `940d35d6940f4b633e14038a24a0a79726f1aec8`. I checked the parent with `git show` and matched `git ls-tree` against `git hash-object` for the files in `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `check_creutz_response_dec12.py` | `96ef0def873ca39109b4cc8e881b793f31b87e4e` |

**Verdict.** I accept both proofs on their stated domains. I found no material defect. The Creutz comparison uses $N=32\cdot3^j$, $V=N^4$ and $u=\beta/\log N$ in a fixed compact positive interval. The Wilson mean uses a spatial plane and $|m|\le M/\beta$ for fixed $M$. Overlap uses zero mass and its own plaquette collar. The Wilson surface estimate applies to all integer periods at least three, $\beta\ge0$ and $m>-1$.

## Open charts and bad boxes

For an open box with $v$ sites and $h$ internal links off the spanning tree, each transverse link after the first slice supplies one independent mixed plaquette. Recursing on the first slice leaves exactly $h$ plaquettes, by normalized Haar invariance. The open Gaussian $G$ has $3h$ coordinates and the scalar tree curl $B$ has norm at most $\sqrt{24}$. For bad boxes use the threshold $\beta E_{\rm box}>Av$ with $A$ a fixed large constant. Thus

$$
 G\ge(c\beta^{-3/2})^h,\qquad
 \frac1G\int_{\rm bad}e^{-3\beta E_{\rm box}/4}dU_{\rm box}
 \le e^{-Av/4}(C/c)^h,\qquad h\le 4v .
$$

The exponent can be made as negative per site as needed. For $L=\lfloor\beta^{1/12}\rfloor$, the good-box tree filling uses at most $6L$ faces per edge. The log bound $d=C_A L^{5/2}/\sqrt\beta$ gives

$$
 \sqrt\beta\,d^2=C_A^2 L^5/\sqrt\beta\le C_A^2/L,\qquad
 \beta d^2/L=C_A^2L^4 .
$$

For the log array $X$ the quadratic expansion error per face $f$ is bounded by $C\beta(d^2|(BX)_f|+d^4)$, giving (3). For the lower comparison each tree-gauge coordinate is a linear combination of the curls with squared coefficient norm at most $CL$. The projected covariance gives variance at most $CL/\beta$. The boundary penalty has negative log mass at most

$$
 C(v/L)\log(1+C\beta^2 L).
$$

The penalized boundary variance is at most $\beta^{-3}$. The probability of leaving either log restriction is bounded by $Cv(e^{-c L^4}+e^{-c\beta})$. Crossing faces contain only prescribed small links or tree identities. These estimates give (4) with $\eta=(1+\log\beta)/L$.

## Tilt, rank and normalization

For $R=\lfloor(\log N)^{1/144}\rfloor$ and rectangle lengths $l,t\in\{R,R+1\}$, translating the partition keeps each rectangle with the same fraction $\rho$. Each axis with $n$ intervals excludes exactly $n l$ starts for length $l<L$. With $W_{l,t}$ the site-averaged half-trace, averaging the internal sums divided by $\rho$ recovers $S=V\beta(1-W_{l,t})$ exactly. Exponential convexity works for both real tilt signs. The internal sum is bounded by $(lt)^2\beta E_{\rm box}$, leaving at least three quarters of the action for a real tilt $a$ with sufficiently small $|a|R^4$. The loop product has error at most $CR^2d^2$ from the linear expression. Squaring gives $C(Y+R^4)/L$ in the scaled energy for Gaussian quadratic term $Y$.

Deleting the crossing face entries maps the periodic curl range onto the open ranges. The periodic curls vanishing on those entries are common to both spaces. Their codimension in each is at most the number of deleted entries. For their projections $P$ and $P_{\rm box}$,

$$
 \operatorname{rank}(P-P_{\rm box})\le
 2\,\#\{\mathrm{crossing\ faces}\}\le CV/L .
$$

With $A_{\rm int}$ the internal filling sums, $\|A_{\rm int}\|\le lt$. Thus the trace error is at most $CVR^4/L$. The periodic trace retained is exactly $\rho$ times the full trace by translation invariance. The normalized transverse inverse-Laplacian sum in (5) is bounded because each nonzero three-dimensional shell costs at most $C/N$, including a separate $C/N$ bound at transverse zero. Longitudinal Parseval then bounds the Gaussian mean per site by $\mu_{l,t}\le CR$.

The Gaussian matrix in §3 has trace at most $CV(R+R^4/L)\le CVR$ and norm at most $CR^4$. The trace of its square is at most $CVR^5$. Expanding $-\log(1-s\lambda)/2$ for each eigenvalue $\lambda$ at Gaussian coefficient $|s-a/\rho|\le C|a|/L$ gives (6). The linear term with three colors cancels $aV\mu_{l,t}$ up to $C|a|VR^4/L$. Before centering, Jensen and the individual box trace bound $CvR^4$ give a lower factor $e^{-Cv}$ even at negative tilt. Choosing $A$ large absorbs the additive bad-box term relative to this factor.

I checked (7) against §§2–3 of `retained_pressure_dec12.md`. For clipping height $u'\le C_0/L$, the shell costs $\beta^{-1/2}+u'^2\beta^{-1/4}+u'^4$ per site, bounded by $C\eta$. Outside the shell the tilt spends at most $\beta E/4$ before centering. A further $\beta E/4$ pays the tail and the remaining half gives the controlled gauge partition ratio. Taking the modulus for a complex parameter uses only its real part. The unit anchor at zero concerns the fully integrated original vacuum. The clipped integral need not equal one.

## Exceptional words and the signed derivative

At $a=\sqrt{\eta/R^5}$,

$$
 aR^4=R^{3/2}\sqrt\eta\longrightarrow0,\qquad
 \frac{aR^4}{L\eta}=\frac{R^{3/2}}{\sqrt{L(1+\log\beta)}}\longrightarrow0,
 \qquad aR^{5/2}\sqrt\eta=\eta .
$$

Both signs and four rectangles give the claimed exponential tail by choosing the threshold $K$ in (8). At each retained width $L\le b\le N/32$, the $2k$ physical mean rows contribute at most $b^{-k}W_k\le C(1/L)$ in clipped-product notation. Contact Pfaffians have modulus at most one on both routes. Expanding and summing subsets costs at most $4^{12V/b^4}$ per width, and

$$
 \log(1+\log_3 N)+(12V/L^4)\log 4=o(V\eta).
$$

This controls the exceptional integral for the individual coordinate subsets summed over widths, including vacuum-null fields and bounded spectators. It leaves the interior of (8) unestimated.

For Wilson, with the kinetic convolution in the middle of the physical transfer $T$ and identical real spatial multiplier $F$ on every slice, I checked §1 of `../wilson_signed_magnetic_contact/README.md`. For the centered tilt,

$$
 Z(a)=\operatorname{Tr}_{\rm physical}
     (e^{aF/2}T e^{aF/2})^N
     =\|T^{1/2}e^{aF/2}\|_{2N}^{2N}>0 .
$$

The three-lines bound uses right unitary multiplication, so the two real secants control the signed derivative at zero. The original signed vacuum is retained. For overlap, positivity gives Jensen directly. For the site-averaged overlap top mean, the fixed terminal rank $r=12\cdot32^4$ costs a constant by the contact expansion and $T_b\ge2^{-r/2}p(D)$. This proves (9) in the stated cases.

## Creutz constant and common target

The parallel-side current pairs produce the coefficient three in (10). A forward length difference adds each offset from $-R$ to $R$ once. Both directions at the square give six. The periodic Green error per entry is at most $C(1+R)/N$ by summing cell variations of the integrable gradient. Pair counting therefore costs $CR^3/N$. For the transverse dispersion $\omega>0$ in §4 and side offset $h\ne0$,

$$
 \frac{1-e^{-\omega}}{2\sinh\omega}=\frac1{1+e^\omega},\qquad
 \frac1{4\pi^2h}\int_0^\infty s e^{-Rs}\sin(hs)\,ds
 =\frac{R}{2\pi^2(R^2+h^2)^2}.
$$

The second equality extends to $h=0$. The absolute Fourier error integrates to at most $C(R^{-4}+R^{-5})$, uniformly in $h$. Thus the scaled mixed difference has leading coefficient

$$
 \frac3{\pi^2}\int_{-1}^1(1+y^2)^{-2}\,dy
 =\frac{3(2+\pi)}{4\pi^2}.
$$

The logarithm and tilt errors after scaling are bounded by $C(R^{9/2}\sqrt\eta+R^4/\beta)\le C'/R$ because $L$ is between fixed multiples of $R^{12}$. The ratio in (1) uses the negative mixed log and $\log N/\beta=1/u$.

Set $f(u)=3(2+\pi)/(4\pi^2u)$, $u_0=3/\pi^2$, $D_*=-f'(u_0)$ and $d_N=R^{-1/2}$. With the Wilson mass held fixed while varying the coupling, the two endpoint values at $u_0-3d_N/D_*$ and $u_0$ differ from $f(u_0)+3d_N$ and $f(u_0)$ respectively by at most $Cd_N^2$. Both routes bracket the target interval. The excluded image on each has length at most $(D_*/12)(3d_N/D_*)=d_N/4$. I checked the use of `ward_mass_compact_residue.md`, `ward_mass_response.md` and `ward_root_near_physical_coupling.md`. For $6\mid N$ the two nontrivial entire overlap readings exclude only finitely many more targets on this compact interval. The axial numerator vanishes at zero mass. The remaining common targets have measure at least $d_N/2$. At the first crossing the derivative is strictly below $-D_*/12$. This proves local invertibility without a uniform neighborhood or Ward determinant margin.

## Signed rectangular surface estimate

I checked §§1–4 of `signed_surface_dec12.md` against `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md`. All four transfers are for the all-antiperiodic comparison. The Fock lower factor $e^{-18V}\min(1,1+m)^{6V}$ and upper factor $(m+8)^{6V}$ keep the canonical normalization. The tree angle bound uses $8/(3\pi^3)>1/32$. The radial upper bound uses $\pi^{5/2}/2^{5/2}$ times $\beta^{-3/2}$ for $\beta\ge1$. There are $3V+1$ off-tree links and $3(V-1)$ selected periodic faces also on unequal periods.

For axial period $n\ge3$ and transverse volume $A$, write $p(n)=\log Z_4/(nA)$ for the all-antiperiodic log density. All transfer eigenvalues are nonnegative. Bounding each $n$th power by the third power times $\lambda_{\max}^{n-3}$ and retaining the largest eigenvalue below gives

$$
 0\le p(n)-p(\infty)
 \le\frac3n[p(3)-p(\infty)]
 \le\frac{3C_m}n+\frac{9\log(1+\beta)}{2nA}.
$$

Here $C_m=48+18+3\log 32+3\log16+6\log[(m+8)/\min(1,1+m)]$ includes the tree gauge action and Fock costs. The lower error proportional to $1/(nA)$ in (2) disappears at infinity. The upper error at period three survives only in the first telescoping difference. Monotonicity identifies the iterated limits with the appropriate infima. Each spatial seam costs $24/((m+1)L_i)$ in pressure density. This gives (1), including the fixed-time and temporal endpoint versions at $\beta=0$ as well.

For (4), `../overlap_adjoint_20261205/chatterjee_box_determinant.md` gives the scalar open log determinant per site $-2K_4+O((1+\log L)/L)$. The three-color determinant power $-3/2$ gives $+3K_4$. The Haar and Gaussian constants are $3\log(1/(2\pi^2))+(9/2)\log(2\pi)$. Six Wilson skew pairs give three times the log squared symbol. The surface and vacuum errors fit inside the stated remainder.

## Replay and limits

I ran `python3 -I -B check_creutz_response_dec12.py` in the reviewed directory. All 194,046 finite identities passed. I reviewed the enumerated open boxes, translated partitions, sampled nonnegative spectra, rational periodic Green grids of sides 3, 4 and 6, and scalar identities. These checks do not certify the interacting integrals or their limits.

I also checked the local November `Runs.lean` input, blob `b12a6b350499b95c4c2f7d7b79d8650ce16da347`, lines 74–135. The common real target does not establish the complex mass budget there. C14, C16 and C18 remain partial on both routes. The measured physical length tends to zero. Physical-scale recursion, Wilson Ward tuning and all-history normalized source bounds remain outstanding. A surface error per site can still give an absolute log error of order $N^3$.

Signed by `/root/overlap_review`, OpenAI Codex, independent internal AI technical reviewer under Li Botao.
