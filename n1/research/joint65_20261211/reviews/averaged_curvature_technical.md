# Independent technical review of averaged curvature and low-mode counting

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C14 and C18.

Operator Li Botao. Independent internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external refereeing or formal verification.

I checked `git show -s` and `git diff --name-status` at `c7b8750ec0cad6f0d9870264be29ee328474884b`. Its parent is `03f8830384eb6d0e47555ed9737eca7ab4a9c1fe` and its grandparent is input main `b9704aa5c4f0916506e6bb999584323ffc5ae4c4`. The first two files below are the only additions since the parent. I matched `git ls-tree` to `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `averaged_curvature_count_dec12.md` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` |
| `check_averaged_curvature_count_dec12.py` | `af0bf26515f0a0f380e64bef0bed8ba01ba85d03` |
| `../overlap_adjoint_20261205/check_low_mode_count.py` | `fd3c6d57597c73afd286a2aa2f587b326e6bbcb1` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/bulk_spectral_limit.md` | `72e939cea48d3784bce11848916e914a3edd8aa6` |
| `../overlap_adjoint_20261205/square_root_terminal_pressure.md` | `f14ea72bb8e297fcab0171e4a9d775d05e30c907` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `mixed_stop_exclusion_dec12.md` | `be3290af8f3a57e7081111d2837e7074e270caee` |

**Verdict.** I accept (1)–(2), the mixed-source exception and (13) within their stated domains. I found no material defect. For $N=32\cdot3^j$, $V=N^4$ and $\beta/\log N$ in a fixed compact positive interval, Wilson counts the actual matrix at $m\in J\Subset(-1,\infty)$. Overlap counts the massless matrix on its plaquette support under laws with $0\le m\le1$. The count includes kernels and full complex multiplicities.

## Noncommuting products and the square root

Using the shifts and commutators of (3), $S_i=1-T_i$ gives $S_i^* S_i=2\,\mathrm{lap}_i$. Hence

$$
 \tfrac12 S_i^*[S_i,\mathrm{lap}_j]
 +\tfrac12[S_i,\mathrm{lap}_j]^*S_i
 =\mathrm{lap}_i\mathrm{lap}_j+\mathrm{lap}_j\mathrm{lap}_i
 -S_i^*\mathrm{lap}_j S_i .
$$

The two skew differences give $-\gamma_i\gamma_j[\mathrm{diff}_i,\mathrm{diff}_j]$ by Clifford anticommutation. The single-gamma terms have the positive commutator signs in (3). The diagonal products equal $2\,\mathrm{lap}_i$. The discarded positive forms therefore have the required order in (5). The absolute coefficient bound is $6(2+1+1+1)=30$. For each path type the endpoint map is a translation. Weighted Cauchy–Schwarz followed by summing over endpoints gives the square estimate in (4), with the local maximum evaluated at the input site.

On the closed overlap support the adjoint cap $1/60$ gives $\|\mathcal K\|\le1/2$. For $|s|\le1/2$,

$$
 1+s/2-s^2\ge1/2,\qquad
 1+s-(1+s/2-s^2)^2=s^2(7/4+s-s^2)\ge0 .
$$

Apply operator monotonicity first to $H_0^*H_0\ge1+\mathcal K$, then scalar functional calculus to $\mathcal K$. No commutation between these matrices is needed. In the polar identity $4DSD^*=S+X+H_0+H_0^*$, the four hopping pairs have norm one each and the onsite part is three. Thus $\|S\|\le7$. Using normality and $X=\mathrm{chir}\,S\,\mathrm{chir}$ gives the coefficients $14,-1/4,1/2$ of (6).

## Signed compression across the spin seam

A lifted box has no winding cycle. With temporal starting site $x_0$ and internal temporal offset $j$, the site sign $(-1)^{\lfloor(x_0+j)/N\rfloor}$ cancels every internal seam sign. This local change leaves the thermal spin structure outside the box intact. Containment is tested before reducing backtracks. The adjoint pair has the same containment and the reversed first variation.

More explicitly, for an internal face $f$ oriented in the positive $i,j$ directions, the adjoint Lie algebra action of its linear curl $(BX)_f$ is the first variation of the positive path difference. Reversal cancels the scalar and single-gamma terms in the constant compression. For step signs $s_i,s_j\in\{-1,1\}$ the two-gamma coefficient is $-s_i s_j/4$ and the oriented curl has sign $s_i s_j$. The four base corners of the face therefore contribute in total to the linear part of $\sqrt v\,\overline{\mathcal K}_Q$

$$
 -\frac1{\sqrt v}\,\gamma_i\gamma_j\operatorname{ad}((BX)_f).
$$

Here $v$ is the number of sites and $\operatorname{ad}$ acts on color by the Lie bracket. This gives the bounded linear map of (8) directly. Each product of at most three transports has remainder bounded by $Cd^2$ for link log bound $d=C_{A_0}\ell^{5/2}/\sqrt\beta$, with $\ell=\lfloor\beta^{1/12}\rfloor$.

## Exceptional integral and the form estimate

The displaced precision $\beta(1-C/\ell)$ gives covariance at most twice the curl projection for $\sqrt\beta BX$. The real output dimension of (8) is at most $288$. For sufficiently small positive tilt the Gaussian determinant costs at most $2^{144}$ per box. The squared remainder costs $\beta vd^4\le Cv/\ell^2$. The bad-box tilt can simultaneously leave $3\beta E_Q/4$ in the action. The open comparison then bounds the log moment by $CV\eta$ for $\eta=(1+\log\beta)/\ell$, including the pure denominator. There are at most $V$ translations of a fixed partition, with $\log V=o(V\eta)$.

Choose the full energy shell first. On it the same-mass estimate (5) and vacuum comparison (1) of the parent cost at most $CV\eta$ in log uniformly for $0<u'\le\eta^{1/4}$. Off it the unmarked product bound $(9+|m|)^{6V}$ is absorbed by the pure tail. Exponential Markov inside the shell now yields (7) and (2). Increasing the exponent by the fixed mixed-word cost pays every subset and contact in the stated budget. The overlap top denominator costs at most $2^{r/2}$ in vacuum units for fixed $r=12\cdot32^4$. Negative Wilson mass uses an absolute numerator divided by a signed integral.

Averaging translations controls the energy in the twenty-step strip by $CE/\ell$. Omitted paths and their local maxima touch only bad interiors or this strip. The squared scalar cost is at most $C(\sum_{Q\ \mathrm{bad}} E_Q+E/\ell)$. On a good interior $W^2\le C\ell^4/\beta$. For the linear form the constant compression costs its norm, whose squared site sum is bounded by (7). The ordinary box Poincaré estimate costs $\ell^2$ and conversion to covariant differences costs $Cd^2$ inside its bracket. The cross term uses $\|\mathcal K_Q\psi_0\|\le C\|\psi_0\|/\sqrt\beta$ for the box mean. In (11),

$$
 \ell^4/\sqrt\beta\le\ell^{-2},\qquad
 \ell^4 d^2/\sqrt\beta\le C\ell^3/\beta,\qquad
 \ell d/\sqrt\beta\le C\ell^{7/2}/\beta,\qquad
 \ell^8/\beta^2\le\eta/\beta .
$$

This proves absorption in (9) using only internal edge differences.

## Counting and derivative

For Wilson the remaining coefficient of $L$ is at least $2(1+\min J)-\epsilon>0$. For overlap apply (9) to both chiral partners in (6) and absorb at small $\epsilon$. With the scalar potential $P=B'+a+N^{-2}$ of (12), congruence gives the count at singular threshold one, including equality. Unitary path domination bounds the diagonal heat trace by

$$
 12e^{-v/N^2}\left(N^{-1}+\sqrt{\pi/(8v)}\right)^4\le192v^{-2}.
$$

Splitting at $vP(x)=1/4$ gives low operator norm at most $1/2$ and high squared Hilbert–Schmidt norm at most $768\sum_{x\ \mathrm{sites}}P(x)^2$. The high part on the counted subspace has minimum norm at least $1/2$, yielding the factor $3072$.

For a squared massless singular value $s$, the massive square is $s+m^2(1-s)$. For $a=m^2>0$ the identity $\log p(D_m)=\tfrac14\log\det(D_m^*D_m)$ gives exactly $1/(12V)$ in the differentiated sum after division by $3V$. The low part through $h\le1/2$ costs at most

$$
 C h+C\frac{N^{-4}+\eta/\beta+e^{-AV\eta}}a .
$$

This follows from the cumulative fraction at $t=\sqrt x$, using $1/(h+a)+\int_0^h (x+a)^{-2}dx=1/a$, including the zero atom. The uniform bulk estimate applies above a fixed Lipschitz cutoff by taking a ternary box side within a factor three of $\beta^{1/4}$. Take $m_N\downarrow0$ with $\beta m_N^2/\eta\to\infty$, then let $h$ decrease to zero. For $m_N=\beta^{-1/2-1/32}$ the ratio is exactly $(\ell/\beta^{1/12})\beta^{1/48}/(1+\log\beta)$. The physical interval with $0<M_1<M_2$ follows by integrating the constant and $1/a$ terms between $M_1^2/N^2$ and $M_2^2/N^2$.

## Replay and limits

I ran `python3 -I -B check_averaged_curvature_count_dec12.py`. All 19,235 assertions passed. I also ran an independent `python3 -I -B -` calculation using integer coefficients of oriented link variations with all coefficients multiplied by four. For side, starting site and box lengths I used $(8,(7,6,6,7),(3,3,3,3))$, $(10,(9,8,9,8),(2,3,4,3))$ and $(12,(1,0,0,0),(3,2,2,3))$, time last. Of 9,360 retained pairs, 1,872 contained unreduced backtracks and 2,000 had a negative seam sign. I verified endpoint and seam cancellation for each pair and equality of all summed first-order edge coefficients to the formula above over 468 internal faces. These finite tests do not certify the gauge integral or the limit.

C14 and C18 remain partial. The residual count can grow as $V\eta/\beta$. The derivative limit does not reach fixed $M/N$ or integration down to zero. The terminal ratio, Wilson critical trajectory and uniform normalization of retained words remain open.

Signed by `/root/overlap_review`, OpenAI Codex, independent internal AI technical reviewer under Li Botao.
