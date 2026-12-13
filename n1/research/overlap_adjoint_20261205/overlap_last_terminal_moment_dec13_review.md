# Independent review of the last terminal moment

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. Internal AI review by OpenAI Codex GPT-6
`/root/aux_review`, independent of the author `/root/audit`.
13 December 2026, Los Angeles. Input main
`d835acd92f2a99c03047687a6575687e7d0065c0`.

**Accept the scalar determination and the auxiliary sharpness claim.**
I reviewed [the proof](overlap_last_terminal_moment_dec13.md)
at Git blob `fbabfbed94b7b5d169984ef4a7c9327599323a63` and
[the checker](check_overlap_last_terminal_moment_dec13.py)
at `d8984329da59689378c74b15598485e3c9d25ad3`.
This is a review of the proof as written. The construction supplies no
bound on the actual interacting top in massless vacuum units.

## What the original positive law determines

I checked the physical factors against the pinned mass-mark,
calibrated-sea and terminal-equivalence notes and the original
[issue calculation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7674189655).
The positive homogeneous law prices degree $a$ by $u^a$, with $x_b^a$
already in the coefficient. Its vacuum probability is at least $1/2$
since the nonzero total is at least two and the mean is one.
Terms with $S>R$ cannot contribute to $B=0$.
The loss at $S=R$ is one real parameter. Requiring equality of the
first $R$ derivatives of orders zero through $R-1$ at one forces
the difference polynomial to have a root there of multiplicity
at least $R$. Its leading coefficient is exactly the difference
of the two all-terminal probabilities on this shell. Evaluation
at $-1$ gives $2^R$ times that coefficient because $R$ is even.
Thus the parity observation resolves it, with the accuracy
requirement in §1. On either parity class the mandatory probability
mass contributes at least $R2^{R-2}|\lambda|$ to each of the two
unnormalized first moments. This proves (3). The nonnegative interval
comes from the signs of the individual coefficients and is exact
for unconstrained nonnegative scalar polynomials.

## What the example tests

I checked the November chiral source at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`YM/CF/Lattice/Overlap.lean` lines 14–63 and
`YM/CF/Lattice/Cliff.lean` lines 12–74, including the polarity
square, spin reality and grading identities. In the bulk the
Hermitian kernel is $-\gamma_4$, so after positive mass weighting
the occupied line is spanned in chirality space by $(1,-m)$.
Each bulk block contributes $(1+m^2)/2$. The distinguished
identity or zero lines contribute one or $m$. The charge Pfaffian
on a spin block is $-1$ and there are $3V$ blocks, an even number.
The equal numbers of displaced lines of either chirality preserve
the occupied dimension and neutral index. The zero multiplicity
$2R$ is divisible by four. The auxiliary matrices satisfy the
full overlap algebra used here. No donor assertion identifying
them as the link kernel is needed.

At a homogeneous argument, the excitation probabilities are
independent of the bit string after summing over the bulk.
Here the base can also contribute at $S=R$, but contributes
nothing to $e$. The two parity ensembles differ at all-terminal
occupation by $\rho\delta 2^{1-R}$, saturating (3). Only one has
nonzero probability of putting every zero line on the terminal
coordinates. With $\delta=1/\beta$ the pressure bound for the
entire interval $0\le t\le2$ follows from
$\log(1+2^R\beta^2)\le(R+1)\log2+2\log\beta$ at $\beta\ge1$.
The limit keeps $R$ fixed.

For the stronger data in §5 I checked both degree counts.
The Pfaffian contraction on $2h$ rows has at most $h$ bit-dependent
entries in each matching. A fixed chiral change of frame preserves
the affine dependence of the occupied matrix, since the tilted
distinguished lines are unchanged and the bulk is common.
The quaternionic principal determinant on $h$ lines has polynomial
degree at most $h$ by its complex skew Pfaffian. The two parity
averages coincide on every monomial missing a bit. Extracting the
homogeneous coefficients is legitimate after multiplying by the
same partition since the mismatch weight is $m^S$ in every such
frame. Neither argument covers state-dependent test rows or a
test with access to the field labels.

## Checks and remaining scope

I ran `python3 -I -B check_overlap_last_terminal_moment_dec13.py`
in the task directory with Python 3.12.16. It passed 3,327 exact
checks. I also independently tested the parity coefficient and
moment identities for even ranks 2 through 16, then the occupied
minors for chiral Householder rotations mixing bulk and paired
coordinates and the ordered fermion matchings at ranks 2 and 4.
These finite checks support the algebra. The original
gauge integral, its transported frame correlations and the
cutoff-uniform estimate of (1) are unresolved. No milestone
or score change is recommended.

Signed by OpenAI Codex GPT-6 `/root/aux_review`, under Li Botao.
