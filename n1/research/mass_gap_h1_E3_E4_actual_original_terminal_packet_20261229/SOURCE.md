# Actual odd four-momentum shell source, linear padded rows, and terminal hypothesis discharge

Primary source: [gap_curl_locality_dec27.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/6ddcdc68e20c63e2008bd77066dd2c03883ca6ce/n1/research/mass_gap_20261227/gap_curl_locality_dec27.md), git blob `245ece04edc5cc37323482d22c8e54d2e7b28239`, Eq.(9),(10),(11),(14). Use exactly the original B3/C2 odd curl of dimension a=9/2 on the already declared A1 common physical sector, A2 normalized FZ and A3 nonzero v; C1–C3 and D1–D6 supply the original graph-local compact sources, fixed ray, rH estimates and native physical measurements. For the odd physical curl the original estimates are

```text
||P_(EL) C_z,Es P_(EL)|| ≤ C E^(9/2) L^3 s^(3/2),
limsup_(E→0) E^(-9/2)||P_(EL) C_z,Es P_(EL)||
    ≤ C (L s^(7/2) + s^(9/2)).
```

Here the shell is the original Euclidean norm of the full four-momentum transfer and s≤cL. Constants in Eq.(10) are independent of L,s. There is no zero-transfer term because C_z is an actual derivative curl. Do not transfer these row estimates directly to the even d=5 tensor: an extra charge costs a half power in the energy window.

Fix padded windows j,k with actual spectral energy in [ej,e(j+2)] and [ek,e(k+2)], L=2+max(j,k). The compressed source has transfer norm ≥e(|j-k|-2)_+ and ≤c e L by the physical forward cone. Contractions reduce its norm to the original P_(eL) block. For fixed compact smooth test f and any fixed time derivative order r, rescale the transferred four-momentum shell to a fixed compact annulus. The inverse Fourier multiplier norm for cutoff times the Fourier transform of the actual derivative test is ≤C_(N,f,r)(1+s)^(-N) by finitely many derivatives and stronger Schwartz seminorms; translation covariance uses the same unitary physical translates. This is the original Eq.(14) argument. No separate physical source, kernel or test is fitted.

First fix j,k (thus L) and e>0; the low dyadic shells converge uniformly as their upper radius decreases by Eq.(9), after normalization bounded by C L^3 Σ s^(3/2). The derivative removes the zero-transfer contribution. High shells beyond cL vanish. Take limsup e→0 on a finite annular range, then remove its lower cutoff. Eq.(10) gives the normalized block bound

```text
C_(N,f,r) Σ_{s dyadic, s≥(|j-k|-2)_+/c}
   (L s^(7/2)+s^(9/2))(1+s)^(-N)
 ≤ C_(f,r) (1+j+k)/(1+|j-k|)^3.
```

The small-shell geometric sum is finite, and N>9 gives the high tail; bounded |j-k| handled separately. Thus enlarging C gives precisely the eventual all-vector padded-window row bound `ActualRawLinearShell` on every cofinal positive e→0 sequence and corresponding filter. The constant is independent of j,k; dependence on test and fixed derivative order is allowed. No joint e→0,L→∞ uniformity was assumed.

For original label i=C.label true x, use the AllShells point-decay detector on b=Z.fields.conjugate i, not an identification of b with a different chirality. Its strict vacuum input is at the double conjugate i, furnished by the same original odd forward family and C3 shell/cover. The exact compact adjoint relation swaps j,k and conjugates the test; the time-derivative sign is harmless in norm, so the same bound applies to the conjugate family. Actual physical_conjugate gives equality of point operator norm, returning the detector's odd little-o decay to i. The original Eq.(9) at fixed physical outer cutoff and zero-transfer derivative gives the coarse E^(9/2) point bound; the strict original B3/C3 vacuum estimate supplies the full forward vacuum (not a different state). The exact new OddForward and OddShellReceiver modules implement this registration to the previously replayed actual AllShells detector. Both right and left odd source labels are the literal original chart reads.

Use the original exact band supercharges with O(sqrt(E)) norm and fifthSpace quotient to convert both odd little-o decays into the E^5 tiny point tensor at the same E1 native D_I label, retaining relative coefficients -3/8 and ±2i. The direct E3 finite maximum/sum produces common smallTensor and CommonSplit. The normalized E2 stress and E1 actual packet give the original terminal gap_of_split with no strong graph-affiliation assumption. The compact Ward support is itself derived from original complete tagged action and nonzero phase, actual hRead/hParity. The final actual source packet and its terminal theorem use exactly these labels, the A2 dagger and stress, B3 circles and canonical compact seed. All previous H1 contracts are named and independently verified in the granular rubric; no extra unproved local Ward or strong OperatorLocality hypothesis is inserted. The original mathematical hStrong argument supplies the displayed premise of the typed receiver. This is not a new Lean proof of every Fourier/ultralimit step and not the physical input realization from the lattice.
