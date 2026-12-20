# Independent technical review of the terminal-path comparison

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `c768e8d58b70ff9def7c888389435a2e8a19ac7e`
Proof blob: `9c699ce9d05a5b2278cdf08dcca0e34844ffce4e`
Checker blob: `0a05ef2142be3e0331f23ba7eac7f6786bffd868`
Date: 20 December 2026 UTC

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_terminal_dec20.py
```

Output:

```text
{'all endpoints': 26325, 'ordered suffix': 6642,
 'unique prefix': 846612, 'visits': 24, 'weight squared': 24,
 'positive sum': 3375, 'energy tilt': 1105,
 'Haar power': 1105, 'contact': 1105}
PASS 886317
```

## Hierarchical paths and temporal gauge

The checker verifies the ternary path decomposition for all tested (b), endpoint coverage, unique prefix reconstruction, ordered prefix/suffix multiplication, visit counts, and the weighted-square budget. The proof keeps the selected time slice fixed, gauges temporal links inside the cell to identity by parallel transport, and leaves the selected spatial array unchanged. The comparison is therefore made for the original row on that slice, with the temporal spin sign carried separately.

For each changed spatial step the decomposition has the form

$$
\text{actual prefix}\,(U-U')\,\text{comparison suffix},
$$

with all matrices in the original endpoint-to-root order. Grouping by projected prefix and ternary level is consistent with the uniqueness test. The passage from the finite path count to the analytic coefficient estimate

$$
\sum_l a_l^2/\omega_l\le C(1+b^2E),
\qquad \sum_l\omega_l\le C
$$

remains conditional on the stated telescoping transport estimate and the fixed color/spin frame construction.

## Slice comparison and nonorthogonal readings

The positive quadratic-form step

$$
A(v)\le\left(\sum_l a_l^2/\omega_l\right)
\left(\sum_l\omega_lA(v_l)\right)
$$

is a direct weighted Cauchy--Schwarz estimate. The transfer theorem can then be applied to each single-slice row because the comparison vectors depend only on that slice. Overlapping rows from different prefixes do not require independence; positivity permits dropping the (E\le N^{-2}) restriction after the bound is obtained. Contact terms and dependent/nonorthogonal rows are covered by the preceding centered-reading convention.

For (E>N^{-2}), the electric lower bound yields (\Delta\ge c/(2N^2)) for sufficiently large (N), after absorbing (Ve^{-cN}). Together with the shifted lower bound, this gives the stated suppression

$$
\exp\left(CV\log L-\frac{cL}{2N^2}\right)
$$

when (L\ge C_0N^6\log N). This includes the empty reading.

## Corrected and original probabilities

Under the corrected law (d\nu_L=e^{-L\Delta}d\mu_\beta), the event (E\le N^{-2}) has complement bounded by (e^{-cL/N^2}) for both (p_0) and (T_b), using (T_b\le1) from the positive occupation expansion and the lower normalization in the proof.

Under the original (d\mu_\beta) law, the direct Haar estimate inserts

$$
\mathbf 1_{\{E\le N^{-2}\}}
\le e^{V-N^6E}.
$$

Descending-time Haar integration gives the stated (3(N-1)A) factors, each with the required (N^{-9}) scale at coefficient (N^6), and comparison with the top-density lower bound yields the (e^{-cV\log N}) estimate. This is conditional on the cited gauge-factor lower bound and on the exact terminal normalization, but the powers and signs are consistent.

## Finding

`PASS 886317`. The checker passes. The hierarchical path multiplicities, temporal gauge prescription, ordered prefix/suffix decomposition, weighted path estimate, nonorthogonal/contact treatment, slice reduction, corrected-law suppression, and original-law Haar estimate are internally consistent. The analytic conclusions remain conditional on the cited coherent-sampling, transfer, electric, Haar, and terminal-normalization inputs. No concrete algebraic defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
