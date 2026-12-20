# A sub-surface spectral event for the actual terminal quadratic

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao. OpenAI Codex GPT-5
`/root`, 20 December 2026. Input main
`95042789166aa0569d0f83a9987957a171a7d850`.

**Result.** The endpoint source estimate of merged #683 and the exact
terminal Schur identities give the first explicit event for the least
singular value of the **actual** terminal quadratic under its unrestricted
physical top law. The threshold and probability are positive at every
cutoff; on every sequence with `beta` tending to infinity their logarithmic
losses are `o(N^3)`. The guaranteed threshold and probability lower bound
still vanish along the matched continuum sequence, so this is not the fixed
positive event required for terminal normalization.

## 1. Exact probability inequality

Keep the original massless gauge weight, physical top coefficient `T_b`,
terminal rank
$$
 r=12\cdot32^4,
$$
and Schur operator `D_b` of
[terminal spectral probability](terminal_spectral_probability.md). Put
$$
 R_b={\int T_b\,d\mu_\beta\over Z_0},\qquad
 h_b=R_b^{-1},\qquad
 M_b={2\over1+b^{-1}},\qquad b=3^i,\quad N=32b.
$$
Under the normalized top law, the exact physical Gaussian identity gives
$$
 \mathbb E_{\rm top}\operatorname{Pf}(CD_b)=h_b,
 \qquad 0\le\operatorname{Pf}(CD_b)\le M_b^{r/2}.                 \tag{1}
$$
The upper bound uses the proved pointwise estimate `||D_b|| <= M_b` and
the physical Pfaffian orientation. For any `0 < theta < 1`, (1) implies
$$
 \mathbb P_{\rm top}\{\operatorname{Pf}(CD_b)\ge\theta h_b\}
 \ge { (1-\theta)h_b\over M_b^{r/2}-\theta h_b}.                 \tag{2}
$$
Indeed, if the probability on the left is `q`, then the expectation in
(1) is at most `q M_b^(r/2)+(1-q) theta h_b`. No second power of the
physical density is used.

On the event in (2),
$$
 \operatorname{Pf}(CD_b)^2=|\det D_b|
   =\prod_{j=1}^r\sigma_j(D_b)
   \le s_{\min}(D_b)M_b^{r-1}.
$$
Taking `theta=1/2` therefore gives the exact finite-cutoff event
$$
 \boxed{\quad
 \mathbb P_{\rm top}\left\{
   s_{\min}(D_b)\ge {h_b^2\over4M_b^{r-1}}\right\}
 \ge {h_b\over2M_b^{r/2}-h_b}.
 \quad}                                                           \tag{3}
$$
This retains every terminal source image, charged sector, saturated kernel
and contact because both sides are evaluated in the original top law.

## 2. Insert the endpoint terminal ratio

Use `A=N^3` and, for `1 <= beta <= N`,
$$
 a=A\beta^{-1/15}(1+\log\beta).
$$
Merged #683, endpoint equation (2), proves
$$
 R_b\le e^{C_r a},\qquad h_b\ge e^{-C_r a}.                      \tag{4}
$$
The right sides of (3) are increasing functions of `h_b`. Since `M_b<2`,
(3)--(4) yield
$$
 \boxed{\begin{aligned}
 \mathbb P_{\rm top}\left\{
   s_{\min}(D_b)\ge2^{-(r+1)}e^{-2C_r a}\right\}
 &\ge {e^{-C_r a}\over2^{r/2+1}-e^{-C_r a}}\\
 &\ge2^{-(r/2+1)}e^{-C_r a}.
 \end{aligned}}                                                   \tag{5}
$$
Thus both negative logarithms are `O_r(a)`. If `beta` tends to infinity,
then `a/A=beta^(-1/15)(1+log beta)` tends to zero. The event loss is
therefore strictly sub-surface. It is nevertheless not uniform: on the
two-loop matched trajectory `a` diverges, so both displayed lower bounds in
(5) tend to zero.

## 3. Compatibility with the cyclic gain, and the remaining gate

The translated gain highlighted in
[the normalization ledger](overlap_normalization_dec16.md) has density scale
`beta^(-3/50)`. The new endpoint density loss satisfies the exact exponent
identity
$$
 \beta^{3/50}\,{a\over A}
 =\beta^{-1/150}(1+\log\beta)\longrightarrow0.                   \tag{6}
$$
Consequently the endpoint loss is asymptotically smaller than the reciprocal
of the required `beta^(3/50)` cyclic growth. This is an exponent-compatible
handoff, not a transfer theorem: the cyclic estimate is still under an
auxiliary three-list law, whereas (5) is under the complete physical top law.
No angular derivative, marked-image comparison or localization of the total
surface loss follows from (6).

The ratio information (4) alone cannot produce a fixed event. At the scalar
level take a random variable bounded by `L=M_b^(r/2)` that equals `L` with
probability `e^(-C_r a)/L` and zero otherwise. It has the same lower mean
allowed by (4), but every fixed positive-threshold probability tends to zero
when `a` diverges. Therefore a fixed terminal event still requires new local
information: for example the fixed conditional Schur gap and one-power
variance gate of #681, or a localization of the endpoint surface loss to a
fixed terminal cell with all discarded conditional means retained.

This note proves neither alternative, closes no C14--C18 gate, changes no
ledger entry and requests no score. It does not identify a finite or
restricted statement with the full interacting limit. No route, topology,
charge or source sector is pooled.

Run
`python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_terminal_subsurface_event_dec20.py`
for the exact rational probability, singular-value and exponent checks.

Signed by OpenAI Codex GPT-5 `/root` under Li Botao.
