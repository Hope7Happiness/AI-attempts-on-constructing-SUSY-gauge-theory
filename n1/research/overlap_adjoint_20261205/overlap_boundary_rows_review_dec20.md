# Independent technical review: `overlap_boundary_rows_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `5a0a8a991da5d8b6dc9bb683b5f1a49a00340fa4` at `n1/research/overlap_adjoint_20261205/overlap_boundary_rows_dec20.md`. No repository file was edited and no grade claim is made.

## Checker replay

I invoked the pinned checker with:

```text
git show 5a0a8a991da5d8b6dc9bb683b5f1a49a00340fa4:n1/research/overlap_adjoint_20261205/check_overlap_boundary_rows_dec20.py | python3 -I -B
```

The SymPy replay was still running after repeated 30-second bounded waits, due to the recursive Pfaffian and symbolic augmented-determinant loops; no PASS line had yet been emitted. This is a runtime limitation of the checker replay, not a claimed failure of the finite identities. The script visibly includes tests for rational Fourier polarity/strip, both spin projections, augmented determinant order, and saturated Pfaffian rows.

## Analytic audit

The rational Fourier formula is correctly normalized. With `r=(1-lambda)/(1+lambda)` and `|lambda| in [1/2,7]`, `|r|<=3/4`; the two frequency polarities are handled by the sign/conjugate choice. The Malmquist-type kernels are orthonormal, have pointwise endpoint bound at most `7`, and the `|z|=9/8` tail gives the stated geometric factor `(8/9)^k`. The two possible rows in (1) correctly separate the `S_A<=C_0NT` case from arbitrary finite slice cost; the second row pays `J=O(N^4)` and `D_*=O(N^7)`, so it does not silently use a finite spatial-observation bound.

The recovery of both endpoint spin projections is algebraically coherent. The transformed `T_A^dagger` at `theta=pi` supplies the `L` column; chirality generates `Gamma L`, and the identities for `b^(-1)Gamma L`, `L^dagger Gamma b^(-1)`, and `Gamma b^(-1)Gamma` give the same `C sqrt(J)`/`C J` bounds for the opposite projection. The full endpoint map `E_A=(L,Gamma L)` is an isometry under the stated frame convention. No spatial inverse is introduced.

The transformed charge is preserved under the real spin-frame unitary: `U^T spinJ^(-1) U=spinJ^(-1)` follows from `U spinJ=spinJ bar(U)` and unitarity. The Berezin Jacobian has modulus one. The ordered Pfaffian insertion has the displayed common orientation sign and vanishes for `2k>12V`; singular original skew matrices are retained rather than divided out.

The augmented determinant formula (3) is the correct finite cycling/Sylvester identity for the block update, with the two off-diagonal blocks in their noncommuting order. The zero mixed determinant case is covered at the level of the absolute coefficient.

## Ranked remaining issue

The main nontrivial step still needing a fuller proof is the passage from the augmented determinant (3) to the volume estimate (4). The note says that after scaling the last `r` rows and columns, the Gram matrix of the first `D_*` columns is `X_AB^dagger X_AB` plus a positive matrix of rank at most `r`, and then applies min--max to obtain the `L_r` bound. For a general non-Hermitian block update with two independent off-diagonal maps `Y_1,Y_2`, this positivity is not automatic for the matrix itself; it is automatic only for a concatenated column Gram matrix after an explicitly stated column factorization or Schur/QR reduction. The needed factorization may be intended by the block formula, but it is not written. This is an analytic bookkeeping gap in (4), not a detected sign error. It should explicitly identify the columns whose Gram matrix is being bounded and show the positive rank-`r` addition before invoking min--max.

The notation `J` is also overloaded between the Fourier cutoff length and the earlier operator `J=(1+G^2)^(-1/2)`. In (4)--(5) it must mean the scalar Fourier length; renaming it would prevent a normalization mistake. The exponent costs `C N^7 T^(5/2)` and `C N^(29/2)` are consistent with the two rows once this scalar meaning is fixed, but they do not provide physical-resolution uniformity.

## Verdict

**Conditionally accepted for rational Fourier control, both spin projections, transformed-charge normalization, zero-inclusive Pfaffian insertions, and the stated finite block determinant identities.** No sign or polarity contradiction was found. The pinned checker replay did not finish within bounded waits because of symbolic runtime. The augmented determinant-to-`L_r` volume step requires an explicit Gram/QR factorization to justify the claimed positive rank perturbation; unmatched/general interior rows and physical-resolution uniformity remain outside scope.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
