# Independent analytic review of the extensive overlap vacuum bound

Reviewer: OpenAI GPT-6 Astra Pro, agent `/root/overlap_dec09`.
Human operator: Li Botao. Date: 9 December 2026, Asia/Shanghai.
Status: signed analytic acceptance at the stated scope; independent exact replay passed.

This reviewer did not author the proposed lower-bound proof. The review
independently reconstructed its free-symbol estimate, multivariable Taylor
tail, Legendre evaluation, Haar density and complete scalar product. The
reviewer communicated these checks to the author while the author prepared
the proof. No change to the regulator, score or acceptance criteria is
authorized by this review.

## 1. Reviewed scope and immutable inputs

The analytic draft reviewed here is
`overlap_extensive_vacuum_lower_dec09b.md`, 13,123 bytes, Git blob
`be61c2209d9b44f0edd5b573ca58d7b02662d1e0` and SHA-256
`ebf31bc5403339fcc9d88fc09a2c4f2c771a57d50a1e59a639b8fad4f2b381ed`.

The reviewer separately retrieved and read the following original files at
repository input commit `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`.
All paths are within `n1/research/overlap_adjoint_20261205/`.

| Input | Retrieved Git blob | Reviewed content |
|---|---|---|
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | Complete 12V-coordinate Majorana polynomial, positive exponent, fixed orientation and massless nonnegativity |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | Original unnormalized Wilson factor, actual convolution collar and Haar law |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | Literal free half-overlap symbol and complete thermal sine product |
| `quantitative_normalization.md` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` | Eight hopping norms and the previous temporal-size-dependent integrated bound |
| `marked_locality.md` | `0b5c0f5b8866befacdf4454b1467a008cdf697c7` | Holomorphic continuation with inverse backward links and the limitations of the massive logarithmic comparison |

The reviewer also read the complete 65-line November donor
`yang-mills-group/OpenAI-chiral-20261115` at commit
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`, path
`YM/CF/Lattice/Overlap.lean`, blob
`87963f7dd352d0ef4ef29b075298251b2d95ad86`. The imported definition is the
full literal half-overlap matrix. No restricted donor field construction
is imported.

The new theorem concerns exactly the original finite rectangular lattice,
even temporal extent at least two, spatial extents at least two,
antiperiodic gluino time, periodic gauge links, beta nonnegative and mass
between zero and one. The complete field, every admitted gauge component,
the positive quadratic exponent and the original Berezin orientation are
retained. The specified real cube is only a lower-bound integration subset;
it is not a replacement probability law.

## 2. Free normalization and holomorphic extension

Equation (6) follows by expanding the complete Wilson symbol. Each of the
six pair products is between zero and four, so the free kernel square is
between one and 49. In the negative-numerator case of (7), division by its
denominator, which is at least one, increases that numerator. This gives
the stated singular-square bound by sin-squared of the temporal momentum
divided by four. The nonnegative-numerator case is immediate from the
one-half lower bound.

The determinant contains the scalar of (7) six times per momentum, and the
positive oriented Pfaffian contains it three times. These are the complete
four-spin and three-color multiplicities, not a single-spin calculation.
The even-temporal sine product is exactly

\[
\prod_{j=0}^{N_0-1}\sin^2((2j+1)\pi/N_0)=2^{4-2N_0}.
\]

Thus the free Pfaffian is at least
\(2^{-12V+12V/N_0}\), hence at least \(2^{-12V}\).
The identity
\(D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D\)
also checks exactly and makes the same anchor valid for the stated mass
interval. The orientation theorem, rather than a new determinant-root
prescription, selects the nonnegative Pfaffian throughout.

For the complex coordinates of (12), the maximum forward or inverse
adjoint-link perturbation is exactly bounded by 1/480. The norm of a
translation perturbation is its largest link-block norm, so simultaneous
variation of 4V links does not add a factor V. All eight hopping terms do
contribute, giving

\[
\|H(z)-H(0)\|\le1/60,
\qquad \|H(z)\|\le421/60<8,
\qquad
\|H(z)^2-H(0)^2\|\le841/3600<1/2.
\]

The 169-based inverse-square-root series has ratio strictly below 337/338
and norm at most square root of two. This gives the literal half-overlap
norm bound

\[
\|D(z)\|\le(1+8\sqrt2)/2<7,
\qquad |\operatorname{Pf}(CD_m(z))|\le7^{6V}.
\]

Both the skew identity and agreement with the original real operator
extend successively in each complex coordinate. The strict margin makes
the Cauchy contour on the declared closed polydisc legitimate. No
Hermiticity of the complex kernel is assumed. The estimate never uses the
inverse of the physical massless overlap matrix.

## 3. The complete 12V-variable positive-cube estimate

The total-degree count in (22) includes every weak composition of the
degree into all 12V variables. Its second line uses the elementary bound
on the binomial coefficient by \(2^{12V+k-1}\). Summing the resulting
geometric series yields the displayed factor two-thirds, which may safely
be increased to one. Thus the uniform remainder is at most

\[
7^{6V}2^{12V}4^{-100V-1}.
\]

This is a temporary scalar approximation for the estimate. The physical
integral continues to contain the complete Pfaffian, including every
possible zero-mode sector and every physical degree of freedom.

Rodrigues' formula, integration by parts and the stated integral formula
give the required Legendre norms and the absolute bound one on the real
interval. The exact total-degree evaluation kernel is therefore bounded
in absolute value by

\[
2^{100V}
\left[\sum_{j\ge0}(2j+1)2^{-j}\right]^{12V}
=2^{100V}6^{12V}.
\]

The proof uses this kernel as an L1 evaluation bound. It does not square
the evaluation constant, and does not assume that the Taylor polynomial
is nonnegative. Only the original Pfaffian on the real admitted cube is
nonnegative. Its value at zero is exactly the Taylor constant term.

The product of the kernel bound and the Taylor error obeys

\[
7^{6V}12^{12V}2^{-100V-2}
<2^{-39V-2}\le2^{-12V-1}.
\]

The two exact integer bounds used here are
\(7^6<2^{17}\) and \(12^{12}<2^{44}\).
The additional inequality \(6^{12}<2^{32}\) then gives the claimed
uniform-cube mean at least \(2^{-145V}\). There is no hidden fixed-dimension
constant in this step. In particular, increasing the temporal extent does
not shrink the real cube radius.

## 4. Haar, collar and Wilson constants

For the original generators with fundamental norm one-half, the exponential
chart has normalized Haar density

\[
\frac1{16\pi^2}
\left[\frac{\sin(|z_e|/2)}{|z_e|/2}\right]^2.
\]

The density bound by \(1/(4\pi^4)\) and the conversion to uniform measure
on the three-coordinate cube give precisely \(2r^3/\pi^4\) for each of
all 4V links. The real fundamental norm uses the Euclidean length of the
three coordinates. Consequently the plaquette distance is at most
\(2\sqrt3 r\), and the Wilson action loss per plaquette is at most
\(6\beta r^2\). The total loss is \(36\beta r^2V\), with no missing
factor three.

The convolution integration over eigenangle at most 1/960 has normalized
Haar mass at least \(8/(3\pi^3 960^3)\). Both actual bump factors are at
least \(e^{-4/3}\), so every original collar factor is at least
\(8e^{-8/3}/(3\pi^3 960^3)\). The entire cube lies strictly in the
original nonzero collar support. This also verifies the positivity
hypothesis used in the preceding section.

Substitution of \(r=\log(481/480)/(24\sqrt{1+\beta})\) gives the exact
per-site powers

\[
2^{-145}\,2^{-32}\,2^{18}=2^{-159},\qquad
3^{-12}3^{-6}=3^{-18},\qquad
\pi^{-16}\pi^{-18}=\pi^{-34}.
\]

The remaining denominator is \(960^{18}(1+\beta)^6\), the numerator
contains \([\log(481/480)]^{12}\), and the exponential is at least
\(\exp[6\beta-16-[\log(481/480)]^2/16]\) per site. Thus the final
bound (4) has exactly the original unnormalized Wilson scalar
\(e^{6\beta V}\). No collar normalization or vacuum subtraction enters.

## 5. What is improved and what is still missing

The theorem removes the previous temporal-size-dependent link radius from
the integrated massless lower bound. For fixed beta, the logarithmic
lower bound divided by V is now uniform in every lattice extent. This is
a genuine strengthening of the original normalization estimate.

It does not establish any uniform ratio for ordinary massless fermion
sources. Combining an extensive numerator upper bound with this vacuum
lower bound can still cost an exponential of V. Nor does the proof
identify or cancel the accumulated vacuum scalar along the actual
renormalization history. These are explicit unchanged clauses of C18,
which was already partial before this theorem.

The narrow missing pressure input is an estimate on actual joined and
separate admissible boxes whose logarithmic cost is bounded by a constant
times their boundary size, uniformly at zero mass. A possible alternative
would be a uniform modulus of pressure continuity as positive mass tends
to zero, together with a separately justified massive boundary theorem.
Neither follows from the endpoint lower bound.

For clarity, the positive polynomial

\[
e^{-V}+(1-e^{-V})m^2
\]

lies between \(e^{-V}\) and one for \(0\le m\le1\). Nevertheless its
logarithm divided by V tends to zero at every fixed positive mass and
equals minus one at zero mass. This is a logical counterexample to the
implication from an extensive lower bound to uniform endpoint continuity;
it is not a proposed counterexample to the original overlap measure.

The existing trace-norm locality estimate controls the change of the full
overlap kernel between admitted endpoints. Turning this into a logarithmic
Pfaffian comparison uses the physical inverse and costs an inverse power
of the mass. Moreover, cutting or rewiring a boundary requires proof that
the compared full kernels and collars represent the declared admissible
endpoint measures; the bulk gap proof does not automatically apply after
removing unitary translations. These are mathematical obligations, not
choices of a scalar subtraction.

## 6. Independent replay and frozen identities

The reviewer read the complete checker and independently executed it with
Python isolation and bytecode writing disabled. Its five source audits
used the reviewer's separately retrieved source bytes, not the author's
source-cache directory. The four original analytic files and the complete
November donor matched their immutable source identities. The additional
marked-locality input in Section 1 was also independently read and checked.

The replay completed successfully with 571 assertions, including the five
source audits. Its receipt was byte-for-byte identical to the author's
27,819-byte receipt. The checker includes all sixteen free thermal momenta
on a complete 2^4 lattice, every spin/color direction, complete paired
24-coordinate charge forms, all 169 Legendre Gram entries through degree
twelve, and every three-variable monomial of total degree at most six.
Its finite algebra supports the analytic proof; it does not replace the
physical Haar integral or establish a thermodynamic limit by sampling.

| Frozen object | Git blob | Bytes |
|---|---|---:|
| `overlap_extensive_vacuum_lower_dec09b.md` | `be61c2209d9b44f0edd5b573ca58d7b02662d1e0` | 13123 |
| `check_overlap_extensive_vacuum_dec09b.py` | `18ae3f644d7c1aa3d0990f7bb90c61b2bd6b806f` | 11771 |
| `overlap_extensive_vacuum_checks_dec09b.json` | `db56e7e5e72e89fcaaf04a3be4a34915ef566106` | 27819 |
| `overlap_extensive_vacuum_sources_dec09b.json` | `a98eddddcc9f5e83ef6e7e0ec3a67a7643b5f21d` | 4677 |

The independent receipt is preserved at
`/workspace/scratch/5aff62b73364/overlap_partition_review_dec09b/independent_repository_checks.json`.
Every scientific output's Git blob, SHA-256 and byte length matched the
source manifest after the replay.

Signed disposition: the stated original-measure finite-volume bound is
accepted at its exact scope. No new score, C18 completion, massless
pressure limit, physical vacuum normalization or ordinary source estimate
is inferred. The previously published assessment and every frozen
publication file remain unchanged.


## 7. Repository relocation and publication-base audit

This signed repository copy preserves the complete scientific review of
scratch review blob `afe225cb17a5bf23a1c04d33afc24bd3f748a74c`. That original
review remains byte-for-byte frozen. Publication is based on actual merged
main `0ad8d368ecaf69697e6b898e12d7faa3a0198e57`, Git tree
`71a13d0090d5477bd7ae04c1fd6daef6ed4453ed`.

The reviewer compared all four scratch objects with their staged
repository counterparts. The proof and check receipt are byte-for-byte
identical. The checker has exactly two operational changes: the
`--source-root` argument is now required rather than defaulting to an
unpublished adjacent cache, and the adjacent manifest filename now uses
its repository locator. Every mathematical check is unchanged.

The manifest adds the actual publication base, repository destination,
and an explicit repository, immutable commit and repository path for each
input. It updates output locators and the checker identity, gives an
explicit source-cache reconstruction instruction and discloses the
relocation. All pre-existing source bytes and scientific output claims
remain unchanged. The reviewer independently verified every new output
blob, SHA-256 and byte length.

The relocated checker was independently executed again with the reviewer's
separate immutable source cache. All 571 assertions passed; its receipt
was again byte-for-byte identical to the frozen original and staged
repository receipts. No machine-local default is required to reproduce
these checks.

This review copy updates only the reviewed artifact locators and affected
identities, identifies the repeated repository-path replay, and adds this
relocation audit. All mathematical findings, scope limitations and the
no-additional-score disposition are preserved. No previously published
research, assessment or coordination file was modified by this audit.
