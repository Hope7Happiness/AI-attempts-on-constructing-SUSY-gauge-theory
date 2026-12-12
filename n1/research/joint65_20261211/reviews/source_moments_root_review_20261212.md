# Root analytic review of the complete current and source extensions

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, `/root`.
12 December 2026. Independent internal AI analytic review of
`/root/wilson_supplier`'s theorem; separate review of the overlap mixture
corollary jointly supplied by `/root/overlap_supplier` and `/root/credit_audit`.
These are separate agent reviews within one model family. No external human
refereeing or formal verification is asserted.

Scientific inputs are pinned to main
`b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`.
The current canonical ledger is blob
`247ea74b8bf2b5a803ebe017fe132760790d4cd4`; its assessment is blob
`a3e2847d4abcce66bd25621d40487c007ae7eb17`.

## Wilson two-current and higher time-moment theorem

Reviewed [the complete proof](../wilson_time_moments_dec12_followup.md)
at SHA-256
`6c625052f1dd682183a573200f73748d9b9a1c9b0e0cf4456c57ebc517bdc6a1`.
The input temporal, static and tail blobs are respectively
`a969bf6b875f832b55075eabd00533b7b8161232`,
`50a8bd4ef4273842443377c63415e876332d9eaf`, and
`bdd92061d8a44a6f38bc55222cb440319b45cd2e`.

I independently checked both adjoint orientations. The endpoint electric
placements and their adjoints have the same complete angular-label bound;
the middle placements and their adjoints are controlled by the same scalar
spatial-face envelope. Thus the two inherited thermal second moments,
not only one, apply. Hilbert–Schmidt three-lines interpolation gives the
geometric products in equations (3) and (4) with the displayed exponents.
The full-space bounded resolvent regularization controls both squared
moduli and converges in the two thermal Hilbert–Schmidt norms. It does not
remove any physical states or source sector.

The actual two placement offsets give positive complementary transfer
exponents when both center gaps are at least three. Cauchy–Schwarz then
removes all gap dependence for these two-current terms. The argument
controls the original oriented expectation, with the original thermal seam.
It uses no positive replacement for the signed spacetime Pfaffian.

For coincident and adjacent centers the input requires its complete joint
Berezin word, which the followup retains. There are exactly five bad second
centers for each first center at the allowed periods. Their original
two-current bound is polynomial of degree five in beta. This gives the
stated finite-p contact remainder, including the endpoint p=2. The
logarithmic coupling family makes this remainder vanish; no pointwise
same-time bound is inferred.

For the general k-current endpoint I recomputed the scalar integral by
splitting at inverse beta. The exact expression in equation (8), the
largest-gap factor, k factorial cyclic overcount, and complete contact
union bound are correct. The displayed p=2 and p>2 estimates follow
without omitting any time tuples. My calculation of this elementary sum
and my component-free presentation suggestion were communicated to the
author; the author's new two-current observation preceded those suggestions.

## Original physical overlap logarithm versus its full outer mixture

Reviewed [the overlap proof](../overlap_physical_source_log_dec12_followup.md)
at Git blob `b2a876ee1a4f408f65fcde842e37c12982c4f080`.
The [separate analytic review](overlap_physical_source_log_dec12_followup_review.md)
checks its conditional theorem and full exterior algebra. That reviewer
also contributed equation (9); I separately checked that equation.

After the entire retained Berezin integration, the probability is the
original physical Pfaffian law. The actual coarse links and original fine
frames are shared before drawing independent hard copies. Under the stated
positive-mass source budget, the complete quadratic has norm at most one
eighth. The complete generating polynomial and the exact outer mixture of
conditional quadratic exponentials are each within one seventh of the unit.
The joining segment has inverse norm at most seven sixths. Multiplying the
centered exponential remainder by the mean exponential costs eight sevenths;
the centered Taylor bound is six elevenths. Therefore

\[
\frac{6}{11}\frac{8}{7}\frac{7}{6}=\frac{8}{11},
\qquad 256\frac{8}{11}=\frac{2048}{11}.
\]

This proves the exact coefficient in equation (9). The second logarithm
retains the full actual coarse/frame distribution and its fluctuations;
no assertion of a global Gaussian physical law follows. The distinction
between the four-linear-source logarithm and the connected composite
bilinear is correct: all three covariance pairings enter the former, while
the latter keeps the two unsubtracted Wick exchange terms. The full
fixed fine-row source family, positive mass and stated row budgets remain
part of the theorem.

## Complete overlap gauge words, clover rows and actual current moments

I separately reviewed the final [gauge-row extension](../overlap_gauge_rows_dec12_followup.md),
Git blob `2277cc396713cb102fe5996a32d5200752d9bfaa`, and its checker,
Git blob `acb525c3a8b53aff518ff05a6a784bb9be2f3afe`.
The three-term endpoint identity keeps both moving rows and both complete
inverses. Its correlated right row is bounded site by site before any
link expectation; the inherited resolvent envelope then applies without
an independence assumption. Conditional variance and the full unordered-pair
sum multiply its squared copy bound by one eighth. The resulting conditional
and global logarithm constants are six eighty-fifths and one eleventh.
At zero word budget these give exactly the companion fixed-row constants.

For the complete original clover polynomial, every leaf has four ordered
link occurrences, every plane has four leaves, and the current keeps six
planes and all four spinor positions. The full row envelope is twelve
times the test norm divided by the absolute coupling. Its copy-difference
bound is forty-eight times that norm times the square root of the link
moment, divided by the absolute coupling. Thus the effective row budget two
is an inequality for the complete four-link words. It does not shorten any
word. Actual stem endpoints and collisions of their transported rows are
correctly included in the deterministic site envelopes.

I also independently checked the new averaged physical current result.
The squared color norm of one clover is at most twice its four plaquette
deficits. Summing over all sites and planes counts every original face
exactly four times. Fine translation invariance, with the full sign
conjugation restoring the temporal seam, needs no rotational symmetry.
The six-plane row inequality therefore gives forty-eight times the mean
total gauge energy divided by the squared coupling and fine volume.
Substitution of the inherited original physical energy bound and the
fine-to-coarse volume ratio gives

\[
\frac{48\cdot2}{81}=\frac{32}{27},
\qquad \frac{32}{27\cdot4}=\frac{8}{27}.
\]

The last step uses the unchanged convention that squared coupling times
beta equals four. The physical gauge-row second moment is valid at zero
mass. The original two-current coefficient then follows at positive mass
by the full inverse norm and physical Cauchy–Schwarz. This is a two-current
source bound with its actual physical partition and no growing coupling
factor. It keeps the inverse-mass factor and the test-row norms. It neither
extends the inverse to zero mass nor pays the current's engineering scaling.
The row-moment bound is not substituted for a deterministic envelope in
the earlier correlated inverse proof.

## Executed checks and acceptance

I independently ran from the repository root:

```text
python3 -I -B n1/research/joint65_20261211/check_wilson_time_moments_dec12_followup.py
1918 exact assertions passed
python3 -I -B n1/research/joint65_20261211/check_overlap_physical_source_log_dec12_followup.py
26887 exact assertions passed
python3 -I -B n1/research/joint65_20261211/reviews/check_time_moments_root_20261212.py
4681 independent exact assertions passed
python3 -I -B n1/research/joint65_20261211/check_overlap_gauge_rows_dec12_followup.py
37687 new exact assertions passed; 26887 inherited assertions replayed
```

The root checker uses a separate implementation of full noncommuting rational
trace fixtures, both adjoint moment orientations, exact endpoint bounds,
cyclic counts and contact counts. The overlap checker retains all 4096
coefficients in each of six twelve-coordinate Gaussian fixtures and compares
them with independently recursive Pfaffians. These are finite algebra checks;
none evaluates the physical Haar integral or supplies the analytic uniformity
on its own. The uniform new statements depend on the cited analytic inputs.
There are 71,173 distinct assertion events across the four checkers;
the inherited source-log assertions are counted once in that total.

Accept both research suppliers at their stated scopes. The Wilson theorem
does not construct an admissible Ward root, a negative retained mean, or
the inverse-spacing current normalization. The overlap theorem does not
reach the original zero-mass source domain, control the remaining outer
mixture, or prove admission at arbitrary blocking depth. Consequently no
unchanged C14–C18 or B08 acceptance statement completes. No nondefault
grade is proposed. Canonical Wilson remains 701/10 and overlap 352/5;
the gaps to 75 remain 49/10 and 23/5.
