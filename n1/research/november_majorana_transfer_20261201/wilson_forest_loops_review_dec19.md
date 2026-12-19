# Independent technical and scope review: signed Wilson loops

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #270, `november-majorana-source-pressure-20261201`
- Reviewed commit: `e096352f15505d32de17851bc10abc836ecc84ee`
- Declared main input: `5499556fc6ed37878882ba07fe82be77ec0047fc`
- Kinetic input: `86e5396aae6502d04d61d794ef939fd1f0fce400`
- Additional main input: `8c02cde62997d0fd06d35b9dffd71227f2a44377`
- Reviewed paths:
  - `n1/research/november_majorana_transfer_20261201/wilson_forest_loops_dec19.md`
  - `n1/research/november_majorana_transfer_20261201/check_wilson_forest_loops_dec19.py`

## Command and result

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_forest_loops_dec19.py
```

Result: `118983 exact checks passed`.

Captured categories include path packing (`density 2700`, `vertices 111475`, `rectangles 209`), kinetic marks (`isometry 2`, `order 2`, `kernel 8`, `direct square 1`, `reverse square 1`), centering/moments (`centering 11`, `Cauchy 11`, `moment 77`, `parity 44`), and noncommuting Jensen (`noncommuting 135`, `Jensen 135`).

## Technical audit

### Reverse-square commutator and lower bound

The reverse-square identity is ordered correctly: (V(A)^\dagger W(A)=1) on the harmonic core, and each bond contributes (W(\bar X)W(\bar Y)^\dagger). Moving the second factor left produces the stated commutator; the no-commutator term is (M_P), while the remaining terms are controlled by the kinetic commutator estimate and the positive (M_e) form. The finite checker deliberately tests distinct forward/reverse squares with noncommuting matrices and verifies their expansion.

The Cauchy inequality (1\le W_s(1)\langle V(A)^\dagger V(A)\rangle_k), followed by the reverse-square upper bound, gives (W_s(1)\ge e^{-C_sL/\beta}). Jensen in the spectral ratio then yields (W_s(t)\ge W_s(1)^t). These steps are valid conditional on the cited static-pairs sector isometry and the closable harmonic-core products.

### Time Haar projection and kinetic tilt

The (T^r(TYT)^h) representation for odd and even thermal periods is consistent with the alternating marked/unmarked transitions. (Y) is a positive product on disjoint path bonds; the temporal Haar rotation puts both endpoint matrices on the temporal sides without changing the other-bond/Fock factors. The checker confirms the centering and parity identities, including odd (N).

The lower tilt uses spectral Jensen on the kinetic eigenstate mixture and the second moment (2), giving the quadratic remainder in (4). The upper tilt uses the graph-density absolute bound in (Z_4) units and the spin comparison once, as written in (5). No extra independent-factor assumption was found. The cited temporal Haar rule and graph-density estimate remain analytic inputs.

### Odd trace and range estimates

The extra (T) for odd (N) is included in the trace formula. The upper range (6) follows from optimizing (z), and (7) is explicitly presented only as a spectral-probability statement, not as a mean bound on long paths. The note correctly limits (8) to even spin (s), (t\le C_0L/\beta), and (L\le c_0\beta\log N); it expressly makes no claim uniform at (t=N/3).

## Scope

The proof retains the original signed Wilson integral, negative Majorana exponent, charge division, full Fock space, temporal Haar integrals, and physical thermal spin. It supplies conditional loop bounds and short-time/even-spin transfer estimates. It does not provide a fixed-degree thermal physical-source bound for all spacetime gluino means, a regular critical mass trajectory, signed normalization before fine-link integration, continuum/volume reconstruction, or the full C14/C18/SUSY completion.

## Verdict

**Conditionally acceptable as a signed Wilson-loop technical lemma; no blocking reverse-order, Haar-projection, kinetic-tilt, odd-trace, or scope error found.** The checker passes 118,983 exact checks. The cited static-pairs, kinetic commutator, graph-density, and temporal Haar inputs remain hypotheses; no grading change follows.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
