# Independent technical review: Wilson holonomy thermal rectangle

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `2723903ba33b75e43ae681bba77096e6dc7b3405`.
Technical commit: `8b63983f6013323e94d9a6e656999bd02916e4d0`.
Proof blob: `72fabff876162d91df5ca9744b0b677321e1c78e`.
Checker blob: `19f5f797663c914e9663141c10aa2f68c161361c`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_rectangles_dec20.py
```

Receipt: `PASS 212522 exact assertions`.

## Technical audit

The periodic-space physical trace is compared to the one-axis-antiperiodic
trace by a cut chosen at macroscopic distance from every fixed charge. For a
fixed number of slots, the excluded-gap count is (O(N/(1+n))) per slot,
so a valid gap exists for sufficiently large (N). Reflection then gives
the two-sided upper bound with divisor (Z_2); the fixed groups and their
mirrors separate as (N) grows, and the group Coulomb energies are preserved
by the axis reflection. Coincident slots are handled by finite irreducible
decompositions. This step is conditional on the cited reflection and group
comparisons and on positive thermal traces.

The conversion from (Z_2) to (Z_1) is explicitly conditional on

```text
(beta/N) log(Z_2/Z_1) -> 0.
```

The stated mass ranges use the cited four-dimensional one-loop exclusion,
shifted and residual winding estimates, defect cost, spatial endpoint, and
plane endpoint bounds. The coefficient alpha-star is from the four-dimensional
integral and is not identified with the three-dimensional Green function.
The positive-mass range, the interval above the shifted negative endpoint,
and the large negative-mass spatial/plane-endpoint ranges are separated
correctly. The remaining window is not silently promoted: the divisor-(Z_2)
bound is retained there, while the physical (Z_1) conclusion is conditional.

For saturation, the spectral expansion with an isometric singlet insertion
(P) is an exact probability moment. With
(r=\lambda_i/\lambda_j) and (w_j=\lambda_j^N/Z_1), it gives

```text
W_P(d) = sum(w_j |P_ij|^2 r^d),
W_P(0)=1,
W_P(d) <= (Z_R/Z_1)^(d/N).
```

At (d=N), (PP^\dagger) is a projection, so the endpoint is bounded by
(Z_R/Z_1) even when the cuts coincide; equality with the full trace is not
claimed. The lower bound in the rectangle rate is inherited from the cited
neutral singlet-insertion comparison. Combining it with the (Z_R/Z_1)
upper bound and the physical spin comparison gives the same rate for every
singlet vector at the least eigenvalue, including (d=N/3) when (3\mid N)
and (d=N). This also supplies the lower direction needed for the stated
trace limit. It remains conditional on transfer-support positivity and the
cited neutral comparison.

For two equal spins, the energy decomposition is exact:

```text
E_j = 2 C_s R(x,y) + 2 G(x,y) C_j,
R(x,y)=2(G_0-G(x,y)).
```

Since (G(x,y)>0), the singlet is the minimum. For adjacent endpoints the
normalization gives (R=1/3), hence the singlet cost is
(2C_s/3=s(s+2)/6). With (\beta=4\log N) and (d=N/3), the displayed
physical exponent (-s(s+2)/6) follows. The character divisor (s+1) is
retained, and the report correctly does not infer a sign for the distinct
clover--gluino Ward numerator.

The checker validates the distant-cut construction, full-period projection,
moment identity, interpolation and log-convexity, endpoint projection, all
tested Casimir spectra, adjacent constants, dimensions, and clock scaling.
It does not independently establish the cited physical mass estimates,
transfer positivity, Green-function positivity, or neutral lower comparison.

## Verdict

No finite sign, projection, energy, Casimir, or normalization defect was
found. The thermal-rectangle saturation theorem is correct at the stated
scope, with the physical (Z_1) statements conditional on the explicit
ratio limit and inherited analytic suppliers. The Ward-numerator sign and
the remaining mass window are correctly left unresolved.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
