# Finite-group scope of the separated semi-chiral comparator

This is the finite representation input to [the D05 Wick comparator](semichiral.md). Original derivation: Li Botao, operator; Google Antigravity (Gemini), author in [#283 Proposition 4.1A and equations (31)–(34)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/44c89a1f7d6e4ab8d8e8e6228d50ba05534dd0c5/n1/research/november_semichiral_supercurrent_contacts_20261201/supercurrent_semichiral_composite_ward.md). Dot's independent exact enumeration is in [verify_semichiral_characters.py](verify_semichiral_characters.py). No other result from #283 is incorporated.

Write \(H_4^+\) for the orientation-preserving signed coordinate permutations and \(G_{48}^+\) for its subgroup preserving the temporal axis as an unoriented line. Their orders are 192 and 48 respectively. Let \(V=\mathbb R^4\); the two three-dimensional spaces \(\Lambda^2_\pm V\) use the bases \((01\pm23,02\mp13,03\pm12)\). Orthogonal maps with determinant \(+1\) commute with the Hodge star, and the induced matrices on each sector in these bases are signed permutations. Determinant \(-1\) exchanges the two sectors; an individual sector is not a module for the full improper group.

Decompose the traceless symmetric square of each sector into diagonal trace-free \(E^\pm\) and off-diagonal \(T_2^\pm\). For the signed \(3\times3\) permutation \(P_\pm\), the two characters are obtained by first counting the fixed diagonal coordinates and subtracting the trace, and then subtracting the diagonal block and trace from \(\mathrm{Sym}^2\). Explicitly
\[
 \chi_{E^\pm}=\sum_i(P_\pm)_{ii}^2-1,\qquad
 \chi_{T_2^\pm}=\tfrac12[(\operatorname{tr}P_\pm)^2+\operatorname{tr}(P_\pm^2)]-1-\chi_{E^\pm}.
\]
The character of the comparison stress representation \(\mathrm{Sym}^2_0 V\) is the same symmetric-square formula on the four-dimensional vector matrix, less the trace. Averaging character products over the stated group gives:

| Pair | \(H_4^+\) | \(G_{48}^+\) |
|---|---:|---:|
| \(E^+,E^-\) | 1 | 1 |
| \(T_2^+,T_2^-\) | 0 | 1 |
| \(E^+,\mathrm{Sym}^2_0 V\) | 0 | 1 |
| \(T_2^+,\mathrm{Sym}^2_0 V\) | 0 | 1 |
| \(E^+,\mathbf 1\) and \(T_2^+,\mathbf 1\) | 0 each | 0 each |

In the \(H_4^+\)-equivariant short-distance scheme this permits \(E^+\) and \(E^-\) to share a calibration block; it does not permit the \(T_2^-\) or stress terms in this row. Choose and fix the calibration coefficients separately, then carry exactly the same coefficients into the physical test and the Wick comparator. On the AP torus the smaller group allows additional overlaps; this finite calculation neither estimates their amplitudes nor proves a thermal suppression power, finite-lattice Spin(4) covariance, or H-OPE-T.
