# The terminal spectral event only needs the fine band of width O(N^{-1})

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01, D02 and E07. Li Botao,
operator. OpenAI Codex GPT-5, derivation, 20 December 2026. Input main
**b80dfa0b64e04f34f245dfa1edf6e67029078ab2**.

Keep the unrestricted physical terminal-top law, positive Majorana exponent,
original massless vacuum, physical sources and contacts, charged saturation
and accidental kernels. The theorem below concerns the terminal body
quadratic; it preserves the physical source hierarchy but does not compare
arbitrary source insertions. PR #693 reduced fixed-resolution normalization to an
upper-tail event for

\[
 Y_b=x_bQ_b(D^{-1}-1)Q_b^*,\qquad x_b={2\over b+1},
 \qquad A_b^{-1}=1+Y_b.                                      \tag{1}
\]

This note proves that every fine mode outside a band of width `K x_b` costs
at most `1/K`, pointwise. The only inverse-weighted probabilistic supplier
still required for this terminal spectral-event certificate is a compressed
image-weighted sum inside that terminal-scale band. Fixed positive probability
for its event, conditional means and source/contact estimates remain separate. This
is an exact reduction in the physical law, not a soft probe or flat comparison.

## 1. Exact high-band deletion

The overlap circle identity implies

\[
 D^{-1}-1\text{ is anti-Hermitian},\qquad
 (D^{-1}-1)(D^{-1}-1)^*=|D|^{-2}-1.                           \tag{2}
\]

Fix any `K>1` and let

\[
 E_K=\mathbf1_{\{0<|D|<Kx_b\}}.                              \tag{3}
\]

On an invertible field split

\[
 Y_b=Y_b^{\rm lo}+Y_b^{\rm hi},
\quad Y_b^{\rm lo}=x_bQ_b(D^{-1}-1)E_KQ_b^*,
\quad Y_b^{\rm hi}=x_bQ_b(D^{-1}-1)(1-E_K)Q_b^*.             \tag{4}
\]

Since `Q_b` is a coisometry, equations (2)--(3) give the pointwise bound by
two cases. If `Kx_b<=1`,

\[
 \boxed{\|Y_b^{\rm hi}\|_{\rm op}
 \le x_b\sqrt{(Kx_b)^{-2}-1}<{1\over K}.}                    \tag{5}
\]

If `Kx_b>1`, all nonzero overlap singular values lie below `Kx_b`, so
`E_K=1` on an invertible field and `Y_b^{hi}=0`. Thus the final bound in (5)
holds without a restriction on `K`.

Thus all fine singular values above a fixed multiple of `x_b=O(N^{-1})` are
irrelevant to the existence of a fixed terminal spectral event. In
particular the physical spectral law down to the much larger scale `rho` in
PR #698 has already gone farther than needed for this high-band term; its
uncontrolled sub-`rho` count cannot by itself bound the inverse-weighted band
in (3).

## 2. The terminal image-weighted sum

Define, on an invertible field,

\[
 \begin{aligned}
 \mathcal M_K&=\|Y_b^{\rm lo}\|_{\rm HS}^2,\\
 \mathcal J_K&=x_b^2\operatorname{Tr}
 Q_b(|D|^{-2}-1)E_KQ_b^* .
 \end{aligned}                                                \tag{6}
\]

Inserting `Q_b^*Q_b<=1` between the two low-band factors proves

\[
                   \boxed{\mathcal M_K\le\mathcal J_K.}      \tag{7}
\]

If `psi_i` is an orthonormal singular/eigenbasis of the normal overlap
operator, (6) is exactly

\[
 \boxed{
 \mathcal J_K=x_b^2\sum_{0<|\lambda_i|<Kx_b}
 (|\lambda_i|^{-2}-1)\,\|Q_b\psi_i\|^2.}                    \tag{8}
\]

The factors `||Q_b psi_i||^2` are the physical terminal image
multiplicities. No volume count or unweighted low-mode density replaces them.
On detected kernels set `mathcal J_K=+infinity`; on an event explicitly
excluding them use its indicator. Hence charged saturation and accidental
kernels stay in the bad tail rather than being divided away.

Let `P_b` be the complete unrestricted terminal-top probability. Suppose an
event `H` lies in the fine-invertible stratum and

\[
 P_b(H)\ge p>0,\qquad
 E_b[\mathbf1_H\mathcal J_K]\le j<\infty.                    \tag{9}
\]

Markov's inequality, (5) and (7) give

\[
 P_b\left\{\|Y_b\|_{\rm op}
 \le {1\over K}+\sqrt{2j/p}\right\}\ge {p\over2}.            \tag{10}
\]

Using the exact relation of PR #693 therefore yields the original-law event

\[
 \boxed{
 P_b\left\{s_{\min}(D_b)\ge
 {s_b^{-1}\over\sqrt{1+(K^{-1}+\sqrt{2j/p})^2}}\right\}
 \ge {p\over2}.}                                             \tag{11}
\]

Thus a fixed first moment of the marked image sum on one fixed-positive-mass
invertible event is a direct sufficient supplier for normalization.

## 3. Localized prediction and both variance layers

The one-power prediction route can also be restricted to (3). Let `G` be a
physical conditioning sigma algebra and set
`Z_K=1_HY_b^{lo}`, with zero value off `H`. If

\[
 \|E_b[Z_K\mid G]\|_{\rm op}\le M_0,
 \qquad E_b\|Z_K-E_b[Z_K\mid G]\|_{\rm HS}^2\le v,           \tag{12}
\]

then for every `t>0`,

\[
 \boxed{
 P_b\left\{s_{\min}(D_b)\ge
 {s_b^{-1}\over\sqrt{1+(K^{-1}+M_0+t)^2}}\right\}
 \ge P_b(H)-{v\over t^2}.}                                  \tag{13}
\]

For a coarser physical sigma algebra `F` contained in `G`, conditional
Pythagoras remains exact:

\[
 \begin{aligned}
 E_b\|Z_K-E_b[Z_K\mid F]\|_{\rm HS}^2
={}&E_b\|Z_K-E_b[Z_K\mid G]\|_{\rm HS}^2\\
 &+E_b\|E_b[Z_K\mid G]-E_b[Z_K\mid F]\|_{\rm HS}^2 .
 \end{aligned}                                                \tag{14}
\]

The second line is the variance of discarded means and cannot be dropped.
The variance contribution of the translated one-power gain
`C beta^{-3/50}` only has to pay the localized variance in (12)--(14); it
does not pay `P_b(H)` or `M_0`. A persistent noncontact contribution inside
this band still requires at least `beta^{3/50}` cyclic growth at fixed
relative strength.

## 4. Resonance, kernels and exact remaining estimate

On the charged flat thermal mode, PR #693 gives

\[
 Y_b=-i\gamma_4s_b^{-1}\cot(\theta/64).
\]

This mode belongs to (3) for every fixed `K>=1` and `0<theta<=pi`; its
contribution diverges as `theta` tends to zero and is bounded on every fixed
safe arc. At `theta=0` the two detected zero quartets make (8) infinite.
Therefore (9) or (12) genuinely requires fixed positive physical probability
on an invertible event away from thermal resonance and accidental kernels.
No positive fermion mass has been introduced, and the bound does not hide
these sectors.

The exact remaining inverse-weighted supplier is now narrower than a full
low-spectrum law: prove (9) for the terminal image-weighted sum (8), or prove
(12)--(14), under the complete physical top law. It becomes a marked neutral
sum only if `H` explicitly restricts to the neutral invertible sector;
otherwise charged sectors remain in the bad tail. PR #698's unweighted count
`rank Pi_t<=CV(t+rho)^4` does not imply either statement for
`t=Kx_b<<rho`, because one terminal-visible singular value can make (8)
arbitrarily large. No C14 or C18 completion, interacting limit or score
change is claimed.

Run `python3 -I -B check_overlap_terminal_band_reduction_dec20.py`. It checks
the circle algebra, high-band deletion, image-multiplicity inequality,
Markov threshold and thermal resonance on complete finite matrices.

Signed by OpenAI Codex GPT-5 under Li Botao.
