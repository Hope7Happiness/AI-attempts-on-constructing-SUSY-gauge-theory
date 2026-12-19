# Review: `overlap_cut_integral_dec19.md`

Reviewed source at full commit pin
`7aa17125a5370687a0aec531ac6e736c23cac1b6`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_integral_dec19.md`.
The source uses average note `38e720e02f6993c4cb499f5c23cc7b9daa000bc6`,
corner-pressure input, and main `859831affc8a35d4a4a461713a7fb379eba04ca4`.

## Verdict

The singular-tail algebra, power choice `j_0=sqrt(Ns)`, and use of the
two-half positive integral are consistent. The estimate is conditional
on the cited corner-pressure moment and two-cut average. It is an
upper bound for the original unsquared gauge measure and does not claim
cutoff-independent normalization or physical-source closure.

## Tail and powers

With increasing singular values and
`p^[r]=prod_{i>r} sigma_i^(1/2)`, flooring at `u=1/beta` gives

\[
p^{[r]}\le u^{-r/2}C_0(u)e^{-W_r/2},
\qquad
W_r=\sum_{i>r}\log^+(u/\sigma_i).
\]

The deleted factors only enlarge the right-hand side. The cited moment
bound for `C_0(u)` and the `u^{-r/2}=beta^{r/2}` factor give the stated
exceptional tail after choosing the threshold `C_3(Vs+r log beta)`.
The slice-cost complement is separately bounded with `p^[r]<=1`, so no
gauge factor is squared.

For `j_0=ceil(sqrt(Ns))`, each retained singular slot below
`e^{-c j_0}` contributes at least `c j_0-log beta` to `W_r`; hence

\[
n_D(e^{-c j_0})\le r+C W_r/j_0,
\qquad
\sum_{j_0\le j<J}n_D(e^{-cj})\le rJ+C W_r.
\]

The average cost is therefore

\[
N^3j_0+\frac{Vs}{j_0}
\le C N^{7/2}\sqrt{s},
\]

with the additional deletion term `rN log N` as stated.

## Original integral

The set of halves is defined individually by its slice cost and mean
graph cost. Pairing two halves in the same boundary bin gives the lower
graph determinant estimate; integrating the two independent internal
halves produces

\[
\left(\int_{\mathcal D}w_A\sqrt{p_{AA}}\,dA\right)^2.
\]

The crossing weight is bounded above by `e^{6 beta N^3}` and average
(5) converts this square to the original single vacuum normalization.
The field variables are never truncated in the physical integral, and
the crossing-link Haar removal has unit Jacobian.

The optional direct estimate in §3 is only as strong as the cited
collar exponential-moment bound; it does not independently prove the
pressure comparison. The final physical-source estimate inherits the
finite-rank/contact hypotheses and explicitly leaves C14/C18 open.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
