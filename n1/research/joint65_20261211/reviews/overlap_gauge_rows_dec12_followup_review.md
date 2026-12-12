# Analytic review of complete gauge-dependent overlap source rows

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/credit_audit`. Date: 12 December 2026. Issue #305.
This is distinct internal AI analytic review within the same model family,
not external refereeing, formal verification or authorization of a
different-family grade increase.
Input main: `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`.

## Exact reviewed files

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_gauge_rows_dec12_followup.md` | `2277cc396713cb102fe5996a32d5200752d9bfaa` | `a238216c910bc4d5233e48575373da14bc728c0eb69a6bd8cc461ec0cd72ea3f` |
| `check_overlap_gauge_rows_dec12_followup.py` | `acb525c3a8b53aff518ff05a6a784bb9be2f3afe` | `0fe1a3bd58123f8c2f16cff3036eb0b6ab918bc11239c1185e2341a3d5c20d76` |

The author `/root/overlap_supplier` supplied the moving-row proof, exact
checker and the derivation of the physical action-to-current-row moment
addendum in section 5. The parent `/root` and this reviewer each independently
checked that addendum's constants and hypotheses. During review
I requested explicit accumulation of all row coefficients at coincident
stem endpoints and retention of all prescribed contraction norms. Both
corrections are present in these reviewed bytes.

The complete source-log input is the separately reviewed companion proof
at blob `b2a876ee1a4f408f65fcde842e37c12982c4f080`. Its full outer-mixture
corollary was a contribution by this reviewer and separately reviewed by
`/root`; that attribution is retained. Here I independently check its
application to the author's new moving-row bound, without claiming to
independently review that earlier contribution again.

## Correlated rows and the actual physical copies

Equation (4) is the exact ordered difference of the left row, inverse and
right row. Its first and last terms are bounded directly by the complete
inverse norm `1/m`, the deterministic row bounds, and the stated row-copy
second moment. Each contributes

\[
\frac{2L}{m}\sqrt{M_{\rm phys}}\|F_i\|\|F_j\|.
\]

The right row in the middle term depends on the gauge field and cannot be
inserted into a deterministic-vector expectation estimate without further
work. The proof supplies that work: the complete resolvent kernel is
bounded pointwise by a scalar exponential kernel, and the actual random
row is bounded at every site by its deterministic envelope before any
expectation is taken. The two endpoint configurations share their coarse
links and original frames, as required by the input link-copy estimate.

The periodic exponential row sum is bounded by the existing `S`. The
eight incoming hopping terms and adjoint chord factor two give the factor
16. The complete endpoint resolvents and physical inverse then yield
the middle-term bound

\[
\frac{32\sqrt2}{m^2}(1-m)S
\sqrt{M_{\rm phys}}\|F_i\|\|F_j\|.
\]

This bound remains valid when both rows and the link difference are
correlated. It uses only deterministic bounds for the exterior factors;
no probabilistic independence is introduced there. Minkowski for the
three terms gives equation (3) with the displayed squared bracket.

## Complete source algebra and coefficient constants

Conditional-copy variance contributes `1/2`; the squared unordered-pair
sum contributes `1/4`. The inherited complete exterior-log constants give

\[
\frac12\frac14\frac{48}{85}=\frac6{85},\qquad
\frac12\frac14\frac8{11}=\frac1{11}.
\]

At `L=0`, the inverse-difference coefficient has square 2048, so the
fixed-row constants are recovered exactly:

\[
\frac6{85}\,2048=\frac{12288}{85},\qquad
\frac1{11}\,2048=\frac{2048}{11}.
\]

The proof retains the entire conditional source logarithm and the entire
outer exponential of its quadratic conditional mean. Coarse/frame mean
fluctuations remain in that reference mixture. The prior three-pairing
quartic identity and the distinct two-bilinear connected identity apply
without alteration to these gauge-dependent rows. In particular the row
term can survive at mass one; factoring every source fluctuation by
`(1-m)^2` would be incorrect and is not done here.

## Literal four-leaf clover and all original current planes

I checked the original current definitions at Git blob
`05529a8a27a14f7d99d927dc5f1daac5a51e85f5`. The factor `1/8`, all four
oriented words, anti-Hermitian color normalization and all six unordered
planes match those definitions. Only the source polynomial is imported
into the overlap measure. No Wilson Ward or transfer identity is imported.

Every leaf has four link occurrences, and inverse words have the same
endpoint chord. The full color-vector clover bound is two. The color
difference bound has sixteen occurrences with coefficient `1/2`; its
joint second moment is therefore at most

\[
\left(\frac{16}{2}\right)^2M_{\rm phys}=64M_{\rm phys}.
\]

For the complete spinor current each Euclidean Clifford factor has norm
one. Summing all six planes gives row bound `12||f_i||/|g|` and row-copy
bound `48 sqrt(M_phys)||f_i||/|g|`. Consequently

\[
48^2=2304=16\cdot12^2,
\]

which is exactly the stated `L=2` budget. The value two is a bound on the
row difference and does not alter any four-link path. Appended stems and
products retain every coefficient and prescribed contraction norm. The
reviewed text correctly regroups all arriving coefficients when endpoints
overlap rather than asserting an unchanged Euclidean row norm.

The coupling factors remain explicit:

\[
12^4=20736,\qquad \frac{20736}{g^4}=1296\beta^2
\quad\text{when }g^2\beta=4.
\]

The deterministic source-log estimate is not promoted to a vanishing
physically rescaled current error.

## Independent check of the physical row-moment addendum

For every original clover, its squared color norm is bounded by twice the
sum of the four fundamental plaquette deficits. Summing over all sites
and six planes counts each original face four times. Hence the sum of
clover squared norms is at most `8E`.

Fine translation invariance of the actual positive physical law, with the
original antiperiodic seam restored by its full sign conjugation, gives
the one-site expectation bound `8 E_phys(E)/V`. No equality of spatial and
temporal plane expectations is assumed. The full six-plane current row
introduces a factor six, so the row-moment factor is `48/g^2` times the
energy per fine site.

Using `V=81V_c` and the input physical energy estimate gives exactly

\[
\frac{48\cdot2}{81g^2\beta}=\frac{32}{27g^2\beta},
\qquad
\frac{32}{27g^2\beta}=\frac8{27}\quad(g^2\beta=4).
\]

This is a valid physical gauge-row moment also at zero mass, because the
underlying positive physical gauge probability and energy estimate include
that endpoint. It is not a fermion inverse bound there.

At strictly positive mass, pointwise inverse norm `1/m` and
Cauchy--Schwarz in this same physical probability give equation (17),
including coincident positions and arbitrary bounded gauge spectators.
The exact coefficient is

\[
\frac8{27m}
\left(C+11000+\frac{6\log\beta}{V_c}\right)
\|f_i\|\|f_j\|.
\]

All physical test-row scaling factors remain in these norms. This
two-source coefficient bound does not establish the massless coefficient
or the full higher-source hierarchy. It also cannot replace the
deterministic site envelope inside the correlated resolvent argument.

## Executed verification

I read the checker and independently ran

```sh
python3 -I -B n1/research/joint65_20261211/check_overlap_gauge_rows_dec12_followup.py
```

Result: **PASS, 37,687 new exact assertions**, with the inherited
**26,887** source-log assertions also replayed. The inherited checks are
not additional distinct tests when reporting the whole packet.

The new controls cover 1944 ordered leaf words, 486 complete clovers,
exact inverse and endpoint word identities, full face multiplicities and
energy bounds, the complete twelve-coordinate moving-row/inverse/row
identity, and all 8192 coefficients of two twelve-coordinate moving-row
Gaussian fixtures against the independent Pfaffian recursion. The
mass-one mixture has a nonzero source-log quartic, testing the essential
moving-row distinction.

The wrapped three-site gauge-word fixtures test finite geometry and
source algebra. They are not an admitted thermal fermion lattice or a
physical Haar quadrature. Uniformity follows from the analytic argument
and its explicitly pinned physical input, not from those fixtures.

## Decision

Accept this bounded research supplier at the stated physical positive-mass
source scope, and accept the separate physical gauge-row moment for
`0<=m<=1`. The full source polynomial, original denominator, fine frames,
clover leaves and spinor/color content are retained. No new analytic
defect remains in the reviewed statements.

The unresolved requirements are massless physical source integrability,
the required higher current/source moments and physical rescaling,
calibrated coarse/frame mean control, the complete next-step interaction
and complement estimates, and arbitrary-depth admission. C14, C15, C18
and B08.5 remain at their existing grades. This review grants no new
canonical score.

Signed: `/root/credit_audit`, ChatGPT GPT-6 Astra Pro, internal AI reviewer.
