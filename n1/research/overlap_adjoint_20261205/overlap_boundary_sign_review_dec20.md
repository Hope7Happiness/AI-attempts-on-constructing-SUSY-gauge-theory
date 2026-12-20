# Independent adversarial review: `overlap_boundary_sign_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by
OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently
reviewed immutable science commit `79574523e07a4293d7290b981d19598704e4051d`,
file `n1/research/overlap_adjoint_20261205/overlap_boundary_sign_dec20.md`.
No repository file was edited and no grade or milestone claim is made here.

## Pinned checker

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_boundary_sign_dec20.py
```

Result:

```text
6422 exact scalar equalities
```

The checker tests Hardy partial fractions, projection/complement identities,
commutator kernels, Hardy reality, finite graph factorization, mixed Hermitian
signs, oblique factorization, noncommuting phases, opposite plane examples,
unitarity/involution, common antiunitary square, paired bases, and the finite
Majorana determinant power. It does not prove the infinite-dimensional
Fredholm limit or the imported Wilson-gap/analytic-strip estimates.

## Algebraic sign and order audit

The sign in the graph block is consistent. The reversed boundary frame gives
`mathcal W=diag(W_A,-W_B)`, and the lower-right sign in (1) follows from the
`+Delta_BA S` mixed-resolvent convention. The finite rank determinant reduction
has `1-i C^(-1)(V_+ W_A+W_B V_-)`, with `W_A` and `W_B` on their displayed,
noncommuting sides. Replacing `W=(1-U)/(2i)` yields the second expression in
(2); no illegal commutation of `U_A,U_B,V_+,V_-` is used. The checker explicitly
includes noncommuting phases, opposite plane signs, and both determinant forms.
I found no sign or order contradiction.

The Hardy kernel convention is also internally consistent. The kernel
`-i pv/(t-u)` has multiplier `-sign(xi)` under the stated Fourier convention,
anticommutes with `S`, and the partial-fraction identity produces the claimed
resolvent kernel. The quotient across `u=-t` is the resolvent identity, so no
unregulated pole remains in the commutator kernel. The checker verifies the
finite analogues of these signs and identities.

## Common quaternionic structure and polarity

The donor antiunitary `j v=spinJ bar(v)` has square `-1`; adding spectral
reflection gives `mathcal J f(t)=j f(-t)`. With the real thermal sign and
adjoint shifts, it commutes with `S,Q_H,P_A` while antiunitarity reverses the
scalar `i`, thereby exchanging `E_+` and `E_-`. The induced common antiunitary
on the positive frame has square `-1` and conjugates each transported sign to
its adjoint. The finite checker verifies the common square, reality, paired
bases, and transported signs. The polarity is correct conditional on the
stated donor reality and spin-frame conventions.

The actual spin frame is handled correctly: the minus sign is attached to the
reversed boundary spin frame before forming `mathcal W`; the physical charge
and original positive Majorana orientation are retained. The note does not
silently replace a real rotation by a complex one.

## Finite exponent

For finite common quaternionic Hermitian involutions, the positive eigenspaces
have even complex dimension. Paired exterior bases give a nonnegative overlap,
and the two-plane decomposition supplies equal factors in each quaternionic
pair. The square-root determinant consequently equals the paired exterior
overlap, with the fourth power before the Majorana square root. The unequal
dimension case correctly gives zero when an unpaired positive direction
remains. The finite exponent and polarity are correct.

## Ranked objections and scope

### Objection 1 — material analytic completion missing

Equation (5) is explicitly only finite-dimensional. Applying it to (4)
requires a common finite-rank/Fredholm compression controlling both individual
backgrounds and the mixed small singular values. The note itself says this
reduction is not supplied. Thus the boundary-sign identity is not yet an
infinite-volume or uniformly finite-lattice determinant theorem. This is the
principal blocker.

### Objection 2 — conditional Hardy/operator-domain input

The Hardy commutator identity is first proved on compactly supported tests and
then extended by density, using square-integrable factors from the doubled
Wilson gap. This is valid if the stated admitted-field gap and finite slice
costs hold uniformly. Those are imported analytic inputs, not consequences of
the checker. Their exact domains should remain attached to any later use.

### Objection 3 — antiunitary compression qualification

The common antiunitary argument is algebraically sound, but its descent to the
same positive compressed space depends on the stated commutation/intertwining
of `mathcal J` with all frame maps and on preserving the domain of the finite
rank determinant. This is checked in finite examples, not proved as a uniform
Fredholm statement. It is a conditional technical dependency, not a detected
sign error.

### Objection 4 — finite determinant square-root branch

The finite quaternionic pairing fixes the nonnegative branch. For an actual
regularized determinant, continuity and branch control must be supplied before
passing to a limit, especially when the numerator is singular. The note
correctly says the numerator may be singular, but does not provide that
regularization theorem.

## Verdict

**Conditionally accepted as a finite-dimensional boundary-sign identity and
operator-algebra calculation.** The pinned checker passes 6,422 exact scalar
equalities; no genuine sign, polarity, Hardy-kernel, noncommuting-order, or
finite-exponent contradiction was found. The result does not establish the
claimed infinite/Fredholm determinant bound until the common finite
compression, uniform background control, and determinant-branch limit are
proved under the imported Wilson-gap and slice assumptions.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao,
20 December 2026 UTC.
