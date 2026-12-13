# Analytic review of the thermal Ward reference and the discrepancy obstruction

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Reference derivation by Li Botao and ChatGPT GPT-6.2. Proof of the comparison obstruction and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(10).** The reference endpoint signs and the conditional transfer argument in [comment 7669073767](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7669073767) hold. The required weighted discrepancies fail even after independent complex recentering. This leaves the signs of the actual mixed numerator and denominator at the shifted mass unresolved.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input read by the issue comment | `160addf3f62372f35f9bef81ad3b6382faa6ed7f` | `dc9f590a7f56b5503282f32181d443908ed39dab` |
| Input main | `2d52866867a67410928b43a1cee60bc93e99553d` | `1b77608e8822184e17414121d127527e4dacd99e` |
| Direct parent | `c68eab48b803799c70382522d9c06c698604b898` | `69b13e276cd4211f3c599b37b53735183b28ccd1` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4709d787ccafd6a54749943b41435d4f3cd1a361) | `4709d787ccafd6a54749943b41435d4f3cd1a361` | `8eb1e1889a432a19fd2682b00881acc069052053` |

The retrieved comment body dated `2026-12-13T08:37:06Z` contained 6,013 UTF-8 bytes with SHA-256 `f3138dc201ff0cf60a707b0f4e09dd53aa8e517f6fab8780f9aae9cd642310bc`. All four files cited by the comment are unchanged between its input and the reviewed commit.

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_thermal_discrepancy_dec13.md` | `94bf1cf37b86a1dd1815054983c4fd7a0edc0ebe` |
| `check_wilson_thermal_discrepancy_dec13.py` | `82c242adf51af8d88c946c9b4054ed16b9375f74` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` |
| `check_wilson_signed_clock_window_dec13.py` | `fdd2d69217bc5aab12c41a08b91b6d25d04490a8` |
| `wilson_prescribed_clock_response_dec13.md` | `fecae7e15811c179558f5276024435ef7f5729b7` |
| `check_wilson_prescribed_clock_response_dec13.py` | `19faa6729fbdefdd5280c233016cdf7d906aacc4` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` |
| `wilson_exterior_edge_dec13.md` | `f3d78af4382a42ef9dcbe48d0dbc83b989024a2d` |
| `check_wilson_exterior_edge_dec13.py` | `d61f68ea35c88deeff1c9156551cf0768d7cc511` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` |
| `check_wilson_shifted_winding_dec13.py` | `d0bbc3f6d0a37a2b6bbd03ce0fc57680ed1c0c8f` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md` | `559730c22753e2559903b381b06d4f3cdb5af2f7` |
| `../stage45_ordered_physical_ward_20261128/ordered_ward_physical_window.md` | `69a137e6182051e8dc6a6da3c71b249aa699b0e5` |

## Direct and reflected orders

Keep periodic links and spatial spin, antiperiodic time, $\beta=4/g^2=4\log N$, $t=N/3$ integral, $m=\mu/N^4$ and $\mu$ in a fixed compact interval. Use the continuous zero-total-momentum sheet measure. The readings $C_i,L_i$ are the reference full and electric sinks against the full probe in units of $g^2$. Write $U_i,V_i$ for their respective negative centered unit differences.

In the Pauli frame of the signed comparison let $v$ denote the clover polarization after the bond cosines and $w=(\sin k)\times v$. In the direct spin Gram matrix the electric and magnetic blocks have diagonal half-traces, with the common factor $2/(4b s_g s_f)$ removed,

$$
 \begin{array}{c|cc}
  &+&-\\ \hline
 EE&s_g^2 |v|^2(s_f+A_f)&s_g^2 |v|^2(s_f-A_f)\\
 BB&|w|^2(s_f-A_f)&|w|^2(s_f+A_f)\\
 EB,\ BE&s_g |w|^2&s_g |w|^2 .
 \end{array}
$$

Here $s_g,s_f$ are the hyperbolic sines of the two positive energies, $b=1+m+H/2$ for squared lattice momentum $H$ and $A_f=b-\cosh E_f$. I checked both mixed orders by matrix multiplication. The triple Pauli trace uses $-v\cdot((\sin k)\times w)=|w|^2$. Summing transverse polarizations replaces $s_g^2|v|^2,|w|^2$ by the two clover factors $\mathrm E,\mathrm B$.

The positive-energy sheet uses the adjoint row. Its spin operation $-C\gamma_0$ exchanges the halves, with conjugation leaving the real traces unchanged. The scalar therefore takes the negative direct difference, yielding $A_f(\mathrm B-\mathrm E)$ and $-A_f\mathrm E$. The vector takes the sum, with two mixed orders for the full sink and one for the electric sink. Restoring three colors gives (1). Reversing the energy swaps the scalar sign alone, as in the original reflection law (10).

For total energy $E=E_g+E_f>0$ the reflected multiplier is $f_t(-E)=e^{-(N-t)E}/(1+e^{-NE})$. Direct subtraction gives

$$
 \frac{(f_{t-1}(E)\pm f_{t-1}(-E))-(f_{t+1}(E)\pm f_{t+1}(-E))}{2}
 =\sinh E\,(f_t(E)\mp f_t(-E)).
$$

This interchange fixes the numerator sign.

## Scaling, denominator and conditional transfer

For $h_i=2\sin(k_i/2)$ and $r_i=\cos(k_i/2)$ use $H=|h|^2$, $r_i^2=1-h_i^2/4$ and $\sin k_i=r_i h_i$. Then $2bA_f=b^2-1-|\sin k|^2$, which gives the first line of (2). In the electric minus magnetic difference the term $r_i^2h_j^2$ with $i\ne j$ carries multiplier $(1+H/4)-r_j^2=(H+h_j^2)/4$. Each $j$ occurs twice, giving $0\le\mathrm E-\mathrm B\le H^2$.

Set $k=q/N$ and $u=|q|$. Along any convergent mass parameter sequence, with limit $\mu_0$, the scaled fermion factor $N^4 A_f$ tends to $\mu_0+(u^4+\sum_{i\ \mathrm{spatial\ axes}}q_i^4)/8$. Its angular mean is $\mu_0+u^4/5$. At $u>0$ both $Ns_g,Ns_f$ tend to $u$, both $N^2\mathrm E,N^2\mathrm B$ tend to $2u^2$, and $N\sinh E$ tends to $2u$. Thus the two vector densities times $N$ tend to $24u,12u$ and the electric scalar density times $N^4$ has limiting angular mean $-6(\mu_0+u^4/5)$.

Near zero, putting $v=|k|$ in the scalar bounds, $v^2/(s_gs_f)\le C v/(v+|m|)\le C$. The full scalar has a further factor bounded by $Cv^2$ from (2). Each vector is bounded by $Cv$. The difference factor is bounded by $C(v+|m|)$, and $E\ge cv$ supplies exponential decay. These bounds control the scaled integrands by polynomials in $u$ times $e^{-cu/3}$ with the Jacobian $N^{-3}$. They include the region $v<|m|$. Subsequence convergence on the compact mass interval is therefore uniform.

For the stated $J_{j,\pm}$ the radial Fourier factor $u^2du/(2\pi^2)$ gives exactly

$$
 \begin{aligned}
 N^4(C_2,L_2)&\longrightarrow (12,6)J_{3,+}/\pi^2,\\
 N^5(U_2,V_2)&\longrightarrow (24,12)J_{4,-}/\pi^2,\\
 N^8 V_1&\longrightarrow -6(\mu_0J_{3,+}+J_{7,+}/5)/\pi^2 .
 \end{aligned}
$$

The bounds on $C_1,L_1,U_1$ have powers $-9,-7,-10$. Thus $C_1V_1$ and $U_1V_2$ are bounded by constants times $N^{-17},N^{-15}$. The leading products $C_2V_2$ and $-U_2V_1$ have respective powers $-9,-13$ and coefficients

$$
 \frac{144}{\pi^4}J_{3,+}J_{4,-},\qquad
 \frac{144}{\pi^4}J_{4,-}(\mu_0J_{3,+}+J_{7,+}/5).
$$

The denominator limit is strictly positive. This verifies (3)–(4) with both original products retained.

## Independent enclosure

For $s=4,8$, substitute $x=e^{-2u/3}$ into the positive-sheet sum. Then

$$
 \frac{J_{s-1,+}}{(s-1)!(3/2)^s}
 = \int_0^1\frac{(1+x)(-\log x)^{s-1}}{(s-1)!(1+x^3)}\,dx .
$$

I used the exact identity

$$
 \frac1{1+x^3}
 =\sum_{\substack{0\le j<120\\\mathrm{geometric\ terms}}}
     \frac{(1-x^3)^j}{2^{j+1}}
   +\frac{(1-x^3)^{120}}{2^{120}(1+x^3)} .
$$

The integrated remainder lies between zero and $(1+2^{-s})2^{-120}$. Binomial expansion uses $\int_0^1 x^k(-\log x)^{s-1}dx=(s-1)!/(k+1)^s$. The resulting rational bounds give

$$
 807.3607304150647324854873108665
 <K=\frac{J_{7,+}}{5J_{3,+}}<
 807.3607304150647324854873108666 .
$$

They lie inside both the alternating bounds from 10 and 11 terms in the comment and from 200 and 201 terms in (5). Hence the reference numerator is negative at $-809$ and positive at zero. The proposed discrepancies would make the errors in the two scaled products tend uniformly to zero by appendix (31). Division by the strictly positive denominator margin then makes the scaled quotient differ from $\mu+K$ by a quantity tending uniformly to zero. Continuity gives the conditional root and every such root would satisfy $N^4m\to-K$. This use of the appendix is valid.

## Actual weight and optimal recentering

For $0<d<c<c'<1/320$, $a=\log(1+m+c g^2)$ and $m=\mu/N^4$, one has $a/g^2\to c$ uniformly. The exterior estimate (7) at $L=d g^2$ has exponential factor

$$
 \exp\!\left[-\frac N2(a-dg^2)+
  \left(\frac N2-\lfloor N/2\rfloor\right)(a+dg^2)\right].
$$

The positive prefactor costs at most a constant times $g^{-4}$, absorbed by a smaller exponential rate. Polarization gives the same total variation bound for each fixed mixed reading. On the complementary energy set the weight $e^{-N|E|/6}$ is bounded by $e^{-dNg^2/6}$ and the total variations are uniformly bounded by the current measure result. This proves (6). It excludes appreciable weight on this band without claiming empty spectral support.

For a finite measure $\sigma$ and its cumulative $F_\sigma$, subtracting $F_\sigma(0-)$ gives $\sigma([0,x])$ when $x\ge0$ and $-\sigma((x,0))$ when $x<0$. A mass at $E=0$ is counted once on the positive side. Integration of each resulting half-line kernel gives $6e^{-N|E|/6}$ including the leading $N$. This proves (7) with equality for positive measures.

For the positive even atomless vector reference $\nu$ the centered primitive is odd. The pair at $x,-x$ has total modulus at least twice the modulus at $x$ under any common complex shift, with equality for shift zero. Distance to the subspace of constants changes by at most the norm of a perturbation. By (6)–(7) the actual centered primitive contributes exponentially little at every fixed power of $N$. The minimum thus has the same leading coefficient as the reference norm. With the two sheets and $NE/6\to u/3$ the coefficients for $C_2,L_2$ are

$$
 \frac{6\cdot2}{\pi^2}(12,6)
 \int_0^\infty u^3e^{-u/3}du
 =\frac{(69984,34992)}{\pi^2}.
$$

For the electric scalar the opposite sheet signs make the centered primitive even. On the positive half-line integrate the electric scalar density to $u=x/2$, obtaining the limit of the primitive times $N^7$ at $x/N$,

$$
 -\frac1{\pi^2}\left(\mu(x/2)^3+\frac3{35}(x/2)^7\right).
$$

The moving boundary sphere has zero volume and $NE\ge cu$ restricts the domain to $u\le Cx$. The scaled primitive is bounded by $C(|x|^3+|x|^7)$ on both sides, enough for weighted norm convergence.

An independent explicit lower bound works for every complex offset. On $0\le s\le1$, the polynomial $(9s^2-10s+2)/2$ has modulus at most one, with its minimum $-7/18$ at $5/9$. Its integrals against $1,s^3,s^7$ are respectively $0,0,7/360$. Restrict both half-lines to $|x|\le48$, bound the weight below by $e^{-8}$, and test against this polynomial at $s=|x|/48$. It cancels the offset and the entire mass term. The limiting weighted distance is at least

$$
 \frac{2e^{-8}}{\pi^2}\frac{3\cdot48^8}{35\cdot2^7}\frac7{360}
 =\frac{48^8}{38400\pi^2 e^8}>0 .
$$

This proves the failure of the scalar discrepancy test independently of the vector obstruction (8).

## Global bound and the wider shifted interval

At $m=0$, setting $k=g^2q$ gives two vector sheets with threshold $u=d/2$. The reference band coefficient after division by $g^8$ is $24(d/2)^4/(4\pi^2)=3d^4/(8\pi^2)$. The four full-spin diagonal readings each use coefficient norm squared two. The cumulative error is therefore bounded by $8\epsilon_N$ per endpoint and $16\epsilon_N$ on the band. Removing the exponentially small actual weight and taking $d\uparrow1/320$ after the lower limit gives (9). Since $g^8=(\log N)^{-4}$, the hypothesis $t^7\epsilon_N\to0$ forces $t/(\log N)^{4/7}\to0$.

For (10) choose $2d<c<c'<1/320$. At $m\ge0$ the rate difference $a-E_*$, with $E_*=|\log(1+m)|$, equals $\log(1+c g^2/(1+m))$. At $-dg^2\le m<0$ its exponential is

$$
 (1+m)(1+m+c g^2)
 \ge1+(c-2d)g^2-dc g^4 .
$$

Both give a uniform positive lower bound on $(a-E_*)/g^2$. The vector reference dominates half its forward integral, at least a fixed positive multiple of $t^{-4}e^{-tE_*}$. The actual numerator $c_2/g^2$ is nonnegative and at most $C g^{-4}e^{-ta}$ by exterior (6). At $t=N/3$ the exponential gain absorbs $t^4g^{-4}$, giving (10). This comparison does not control a quotient of suppressed actual readings.

## Executed checks

```sh
base=2d52866867a67410928b43a1cee60bc93e99553d
rev=4709d787ccafd6a54749943b41435d4f3cd1a361
sub=n1/research/november_majorana_transfer_20261201
input=160addf3f62372f35f9bef81ad3b6382faa6ed7f
git diff --check "$rev^" "$rev" || exit 1
git diff --exit-code "$input" "$rev" -- "$sub/wilson_signed_clock_window_dec13.md" "$sub/wilson_prescribed_clock_response_dec13.md" n1/research/joint65_20261211/wilson_sheet_limit_dec12.md n1/research/stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_wilson_{thermal_discrepancy,exterior_edge,shifted_winding,signed_clock_window,prescribed_clock_response}_dec13.py "$sub"/check_wilson_current_threshold_dec12.py; do
 git show "$rev:$file" | python3 -I -B - || exit 1
done
```

The four reference inputs matched. Whitespace passed. The six immutable programs passed **25,403**, **122,262**, **96,722**, **77,272**, **62,270** and **6,551** assertions respectively.

Independent runs with `python3 -I -B -` verified 24 symbolic Pauli trace identities, eight polarization and dispersion identities, four exact sheet identities, and the rational enclosure above. Using seed $2701216$, I tested 30,727 centered primitive, complex offset and constant identities, including atoms at zero and weighted median minimization for signed arrays. I also checked 28,799 shifted rate inequalities. Seed $2701217$ gave 6,016 exact product and perturbation checks on both original determinants. These calculations do not evaluate the interacting gauge integral.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
