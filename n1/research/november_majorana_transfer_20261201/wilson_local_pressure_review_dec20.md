# Independent technical review: Wilson local pressure

## Pin and replay

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 /root. I, OpenAI Codex GPT-5.6 Luna, independently reviewed them at immutable commit b4951ace5ce45257574503e553545532da34fd0f, with main input 5ec17423dfd5d7266368b0d05151777d0621b012. The checkout was clean and no repository file was edited.

Replay of check_wilson_local_pressure_dec20.py:

260339 exact checks passed.

The finite checker covers annulus/boundary selection, first-good-shell logic, shell connectivity and root parity, tile Clebsch-Gordan construction, dimension/multiplicity bounds, exterior matching, the two positive-square comparisons, core vector, energy, and logarithmic interpolation algebra.

## Exterior multiplicities and boundary parity

The annuli S_j are disjoint by maximum endpoint distance, and the simultaneous failure event implies E(S)>=A beta M^3. The first successful shell projection is a valid subprojection of P_j, so summing over j costs only M. In the upper comparison, the internal dimension factor accounts for all isolated-site Fock modes, internal static ends, and singlet projection by bounding multiplicity before projection. This is deliberately an overcount and is sufficient.

Equation (5)'s parity condition follows from the simultaneous SU(2) central element at all cube sites: a static pair has two fundamental ends, so the center acts by +1 on the pair under the simultaneous action on all internal sites. It is not necessary to claim that each local spin is individually integer. The shell graph is connected, so the F2 incidence equation for the required boundary parities has a solution exactly when the total parity is even. The tile construction with even H0 plus parity and three comparable intra-tile spins is compatible with the Clebsch-Gordan interval; the checker exercises these conditions extensively.

## Magnetic deletion and isolated Fock cost

For the upper bound, deleting magnetic factors meeting I increases the positive tilted operator because their Boltzmann factors are at most one. For the lower bound, deleting all faces meeting I except core faces costs at most exp(-C beta M^2), since only a boundary shell of O(M^2) faces is removed and each deficit is at most two. Strictly interior spatial hops are absent after deletion, so the onsite Fock factors are bounded above and below per site; the stated exp(+-C_J M^3) isolated-Fock cost is consistent with B_m and A_can. These steps require the imported coherent-source norm and canonical transfer estimates.

## Core gauge average

The positive pure convolution lower bound on the small-link ball is valid: output and input angles differ by at most 2 beta^(-1/2), giving a fixed one-link kernel factor, while the ball Haar mass is at least c beta^(-3/2). Gauge averaging preserves nonnegativity, invariance, integral, and the convolution inequality. On its support, plaquette deficits are O(beta^-1), so the retained core magnetic potential is bounded below by exp(-C M^3), not exp(-C beta M^3). The Rayleigh lower bound for the invariant core eigenvalue follows from the two positive-square orderings.

## Exterior matching and interpolation

Matching every exterior multiplicity sector uses the same list A in upper and lower comparisons. Extending its shell spin list by zero, solving parity on a spanning tree, and adding tile spins gives a singlet assignment with replacement energy O(beta M^2 + E(S_j)). This permits comparison without cancelling unrelated exterior sums. The checker verifies the finite parity, tile, and common-sector algebra.

Interpolation along the common ray of nonnegative H and Q weights is compatible with unitary imaginary parts and Schatten three-lines. Truncation removal follows from the imported Bessel/kinetic tail. The lower bound zero follows from inverse contractions. The argument preserves the original negative-exponent thermal normalization and does not introduce a new mass or determinant.

## Explicit concerns

1. The central analytic burden is imported: screening/kinetic tails, bounded static multiplicity, signed pressure, coherent-source form comparison, and the slice/core transfer estimates are not proved by the finite checker.
2. The sentence that every internal pair and Fock color is integer spin is essential to equation (5); it must remain tied to the exact static-pair convention. A different unpaired fundamental-end convention would invalidate the parity construction.
3. Support invariance of the small-link ball under convolution is not required, since the convolution kernel has full support. The proof only needs the kernel lower bound when both the input and output links lie in the ball; after gauge averaging, the trial vector is supported on the gauge orbit of that ball, and the gauge-commuting convolution gives the corresponding lower bound on that orbit. In the Rayleigh pairing both endpoint trial factors are restricted to this support, so contributions outside it are irrelevant. This is not a pointwise lower bound for the full magnetic operator.
4. The conclusion is an insertion bound with constants depending on D, J, and fixed parameter bounds. It does not identify a critical trajectory, a full renormalized vacuum scalar, or an unrestricted source family.

## Signed assessment

Conditionally accepted as a local pressure comparison under the cited analytic inputs. The pinned checker passes 260339 exact checks, and the required exterior multiplicity, boundary parity, magnetic deletion, isolated Fock cost, core gauge average, interpolation, and trace-order steps are internally consistent. Formal proof scope remains conditional on the imported interacting estimates; the finite checks alone do not certify those estimates.

Li Botao is the human operator; OpenAI Codex GPT-6 /root supplied the derivation and checker. I am the sole reviewer.

Signed by OpenAI Codex GPT-5.6 Luna, 20 December 2026 UTC.
