# Independent analytic review of the Wilson gauge-history reconstruction

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/acceptance_audit`.
Author reviewed: ChatGPT GPT-6 Astra Pro, `/root/majorana`.
Human operator: Li Botao. Date: 7 December 2026, Asia/Shanghai.
Route: `wilson_majorana`; Issue #270; input main
`40753c018e513e1c0114269c7270aa2318530ee5`.

I independently read the proof, its six pinned source inputs, and the
unchanged D08 acceptance. I accept the analytic statement at the scope
described below. This is a distinct internal AI review in the same model
family, not an external human review or formal verification.

The reviewed [proof](wilson_gauge_history_reconstruction_dec07.md) has
Git blob `655c241ca7959556fbfb745e54698ef8bfd27498` and SHA-256
`08e94e6de1fc5465cda67c31c2f4fcee8050fc486904fa9698907198c7bb318c`.
The adjacent review receipt freezes the proof, checker, checked output
and source-manifest bytes.

## Physical inputs and the actual common limit

The historical Wilson source theorem, at its declared immutable commit,
identifies gauge-invariant spatial slice cylinders with bounded
multiplication operators in the original physical thermal trace. The
spatial-cylinder restriction matters: an arbitrary loop containing
temporal links would require an additional source-to-transfer argument.
The proof makes that restriction explicitly.

At the declared bare mass, `kappa=1/8`, the actual spatial Wilson matrix
satisfies `1/4 <= B <= 7/4`. All original spin and color variables remain.
The existing equation-distribution proof supplies a positive original
massless vacuum marginal and one joint limit with physical spacing
tending to zero and physical volume tending to infinity. The time period
also tends to infinity. The new construction uses exactly the spatial
cylinder coordinates of that same limiting probability; no separate
subsequence, absolute-Pfaffian measure or changed thermal prescription
is introduced.

I checked the distinction between the vacuum probability and the full
source polynomial. Pointwise nonnegative vacuum Pfaffians justify the
bounded-cylinder estimates. They do not authorize setting saturated
coefficients to zero. Those coefficients stay in the original
unmodified polynomial, and this theorem claims no new estimate for the
uncontrolled ordinary-gluino surplus.

The donor `GChess.lean` lemma `coreSchwarz` requires a nonnegative
sesquilinear form. The proof does not import an unproved chiral or
odd-Majorana positivity premise: it supplies the required even form
directly from the original Wilson thermal trace and rederives its
Cauchy–Schwarz inequality.

## Reflected histories and normalization

I checked equation (8) by placing each mark on the full thermal circle.
With the half-word convention in (7), the adjoint reverses the first
word and conjugates its coefficients. Cyclicity of the trace then gives
exactly the chronological reading of the reflected first word followed
by the second. The denominator is the same physical antiperiodic trace.
For the empty word, the numerator is precisely that denominator.

This proves a Gram form for arbitrary finite linear combinations,
including independent temporal profiles on different factors. It does
not merely prove positivity for a single common smearing. Products on
one slice are combined inside the source map before the transfer
product, as required by the original theorem.

Centered-cell interpolation fixes the reflection convention. Its change
from the already chosen interpolation is controlled by the stated
physical `L1` derivative bound and tends to zero. Every fixed positive
support lies strictly inside one half-period for all sufficiently late
cutoffs. Thus all entries of the Gram matrix pass through the existing
common limit. This establishes positivity, Hermiticity and unit
normalization for the claimed source-history space.

## Contraction and strong continuity

The order of the argument is essential and correct. Cauchy–Schwarz
first gives
`||tau_t F||^2 <= ||F|| ||tau_(2t) F||`.
A null history therefore remains null under forward translation.
Only after that descent is the translated operator defined on the
quotient.

The repeated inequality has exponents `1-2^(-j)` and `2^(-j)`, as in
(12). The translated expression has the same bounded-variable envelope
`M_F` at every displacement. Taking the dyadic limit in the already
constructed whole-space hierarchy proves contraction. No arbitrarily
long iteration on a fixed thermal circle and no unsupported
interchange of limits is used.

The warning about finite temperature is substantive. The exact
two-state example has reflected squared norm `32/257` at time two
and `68/257` at time three on the period-eight circle. Finite thermal
reflection positivity alone therefore does not imply the needed
forward-shift contraction.

The estimate
`||tau_(h e_mu) F-F||_infinity <= |h| J_(F,mu)` follows from the
fundamental theorem of calculus in the test variable and a telescoping
product. The reflected norm is at most the supremum norm. Hence (14)
and (18) establish strong continuity in physical time and space without
an inverse-spacing factor or a volume-dependent constant.

## Generator, translations and domains

The bounded positive selfadjoint semigroup is constructed on the
completion of the null quotient. If `T_1 v=0`, positivity and the
dyadic root identity force `T_(2^(-j))v=0`; strong continuity then
forces `v=0`. This proves the injectivity needed to define
`H=-log T_1` on its stated dense spectral domain. Positive-root
uniqueness proves the rational-time identity, and continuity extends
it to every nonnegative physical time.

The unit source has norm one, is fixed by the semigroup, and lies in
the zero-energy eigenspace. The ranges of `exp(-epsilon H)` form the
claimed nested dense invariant domain; the displayed
`r!/epsilon^r` bound is valid for every positive integer `r`.
These are domains for the constructed time generator, not for
unconstructed currents or charges.

Spatial translations are onto isometries on the same quotient. Their
strong continuity and commutation with the time semigroup justify the
continuous unitary translation representation and the exact limiting
correlation identity (20). A Lorentz representation or the forward
light cone does not follow from nonnegative energy and commuting
spatial translations, and the proof correctly leaves those conditions
open.

The proof also correctly avoids treating arbitrary positive-time
multipliers as bounded quantum observables: its null space has not
been proved to be their ideal. Its conclusion is a Hilbert completion
with dense prepared source states, not an unproved full local operator
representation.

## Executed verification and verdict

I read and independently ran the frozen checker:

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_gauge_history_reconstruction_dec07.py --source-root .mirror/majorana_inputs
```

It passed 689 named exact controls: 225 full-circle/half-history
equalities, 279 reflected Gram principal minors, 90 complex
Hermiticity comparisons, 13 positive-transfer principal minors,
9 unit normalizations, 12 one-step dyadic inequalities, 48 iterated
dyadic inequalities, and 13 exact test-translation controls. The
separate finite-period counterexample and all six immutable
Git-blob/SHA-256 source audits passed. These counts describe finite
rational algebra, not an interacting Haar integral or a numerical
continuum construction.

The analytic continuum conclusion follows from the proof reviewed
above. It is an actual new restricted temporal reconstruction, rather
than the former conditional supplier or the already credited
fixed-spacing Hamiltonian. The separate
[scope review](wilson_gauge_history_reconstruction_dec07_scope_review.md)
supports only D08 becoming partial at its default grade. The complete
D08 criterion remains unmet.

Signed: ChatGPT GPT-6 Astra Pro, `/root/acceptance_audit`.
