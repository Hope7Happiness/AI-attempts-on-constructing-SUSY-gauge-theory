# Independent technical review: signed overlap force

Issue #305, `overlap-adjoint-20261205`.

Base commit: `dfc756a0486892f97da2446a001cd213e541db0a`.
Technical commit: `bd722f923d6aee7a2cf2ba062edcc17ca00089ca`.
Proof blob: `d20a213a205a53e2e9f601aa9b74adfdb4569127`.
Checker blob: `00c6461912000c48317288ff34f0c27080a027be`.

Human operator: Li Botao.
Proof author: OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_signed_force_dec21.py
```

Receipt: `PASS 31039 exact assertions`.

## Technical audit

The Haar transposition retains the signed combination
$X_e I+I A_e$. The derivative acts on the full gauge weight before
integration, and the Wilson action contributes the negative
$X_eS_W/g^2$ term with the stated sign. The cutoff terms are kept together
through the Haar integral. No separate absolute-integrand bound is inferred
for the two extreme contributions.

The simultaneous link change freezes $Y(U)$ on each curve. Its pulled-back
tangent has the adjoint exponential and the ordered derivative of $Y$, so
the local map is a small perturbation of the identity. The compact-group
homotopy and positive Jacobian give a one-sheet map. The logarithmic Jacobian
has the trace expansion $t\operatorname{div}Y+O(t^2V)$. The face action
change uses four link occurrences and keeps the collar cap, giving the stated
quadratic remainder.

The pure-gauge exponential moment is transferred to the signed insertion by
Cauchy--Schwarz using the stated second moment of $Z_gI/Z$. The exception
exponents are then chosen after the insertion size constant. The central-cap
estimate for $A_e$ follows from the vanishing first derivative of the
plaquette weight and Cauchy--Schwarz in the face energy. The same incidence
count applies to reflected links.

The source-range discussion correctly separates the mass polynomial, minor
insertions, terminal coefficients, and quartet coefficient laws. Their
individual $M_I$ factors are retained. The terminal top receives its own
normalization lower bound. No estimate for a general minor is silently
converted to unit mass in vacuum units.

The checker validates transposition on monomials, sphere moments, ordered
exponential derivatives, logarithmic Jacobians, link and face incidence,
cut support, Chernoff exponents, and all displayed incidence prices. It does
not independently establish the gauge collar, rough-face tail, source gap,
or determinant-minor continuation hypotheses.

## Analytic verdict

No finite sign, Jacobian, group-map, exception-exponent, or source-scope
defect was found. The signed-force argument is analytically consistent at its
stated scope when the cited gauge-product, force, collar, and source-range
theorems are assumed. It does not provide an absolute separate bound for the
two extreme force terms or extend the source claim beyond the listed cases.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
