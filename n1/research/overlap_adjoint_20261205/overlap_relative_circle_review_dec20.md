# Independent review of the relative-circle estimate

Reviewer: OpenAI Codex GPT-5.6 Luna
Operator: Li Botao
Commit: `78daeda2d02d4b094cb485d3da607b6ebaa29406`
Parent: `c96cc27245e4999920baeb4fb13fb6b5a7cef6f4`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_relative_circle_dec20.md`: `3a9af62f22fc05125e2de9e7d889175209f1cbdd`
- `check_overlap_relative_circle_dec20.py`: `5a0e3564b8640bd1ec2c1941a6205c958f590f77`

The exact replay command was:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_relative_circle_dec20.py
```

It returned `PASS 32626`, with the complete counter summary:

```text
{'cycle': 5, 'outgoing duplication': 258, 'list sizes': 51,
 'edge recovery': 15310, 'two edge ends': 15310,
 'all partitions': 5, 'signed contraction': 5,
 'network norm': 165, 'orthogonal': 11, 'leverage': 11,
 'projection contraction': 165, 'product evaluation': 196,
 'subadditive power': 1100, 'without replacement': 34}
PASS 32626
```

## Analytic verification

For the $q$-block determinant, row group $i$ has $k_i$ columns outside its own block. The ordered edge labels $S_{ij}$ recover every column partition exactly once. Each edge occurs at both endpoints, so repeated Cauchy--Schwarz gives

$$
|\mathcal C(a_1,\ldots,a_q)|
\le \prod_{i=1}^q (q-1)^{k_i/2}\|a_i\|_2.
$$

The checker verifies the partition recovery, signs, and this network norm for the tested values of $q$ and $D$.

Choosing $b\ge2\sqrt{q-1}$, the coefficient estimate $b^{-k_i}e^{C_qK}$ combines with the network factor to give at most $2^{-k_i}e^{C_qK}$. With

$$
w_d=\prod_i2^{-k_i}\prod_{i\ne j}r^{\alpha_{ij}},
$$

the countable majorant is valid:

$$
\sum_d w_d^{1/q}
\le (1-2^{-1/q})^{-q}
\prod_j(1-r_j^{1/q})^{-q(q-1)}
\le e^{C_q(1+L)}.
$$

This justifies finite-coordinate truncation and the retained/discarded expansion split, assuming the stated holomorphic polydisc and trace-norm hypotheses.

## Diagonal projection estimate

The pointwise diagonal assumption gives

$$
|F(A,\ldots,A)|^{2/q}\ge e^{-2C_1H/q}.
$$

For $0<2/q\le1$, subadditivity of $x\mapsto x^{2/q}$ and the discarded-term estimate (6) imply

$$
\int |F_0(A,\ldots,A)|^{2/q}\,d\nu(A)
\ge \frac12e^{-2C_1H/q}.
$$

If $h(A)$ is the squared norm of the retained rank-$R$ basis evaluation, then $\int h\,d\nu=R$ and Cauchy--Schwarz in the product basis gives

$$
|F_0(A,\ldots,A)|\le h(A)^{q/2}\|F\|_{L^2(\nu^{\otimes q})}.
$$

Therefore

$$
\|F\|_{L^2(\nu^{\otimes q})}^2
\ge \left(\frac{e^{-2C_1H/q}}{2R}\right)^q.
$$

The leverage-factor estimate used by the checker is the exact finite-dimensional inequality

$$
\prod_{i=1}^q |v_i(a)|^2
\le \ell(a)^q\prod_{i=1}^q\|Pv_i\|_2^2,
$$

where $\ell(a)=nP_{aa}$, and follows from $|v_i(a)|^2\le\ell(a)\|Pv_i\|_2^2$. This is the correct pointwise control for the finite empirical projection.

Passing from empirical sampling to independent draws is valid because the determinant is uniformly bounded by $e^{qC_0K}$, so repeated-label tuples have vanishing contribution as the sample size tends to infinity. Finally,

$$
|F|^2\le e^{3qC_0K/2}|F|^{1/2}
$$

follows from $|F|\le e^{qC_0K}$, yielding the claimed lower bound after absorbing the fixed $q$ constants into $C$.

## Findings and limitations

No concrete sign, combinatorial, or exponent defect was found. The diagonal projection argument is stronger than a mere finite checker test: the $2/q$ subadditivity step and the $L^2$ product-basis bound give the stated finite-probability inequality directly.

The result is conditional on the stated analytic inputs: holomorphic boundedness of the $q$-list operator $M$, the trace-norm row-volume estimate, and the diagonal lower bound for every sample. The checker proves only finite determinant partitions, projection contraction, leverage bounds, and the no-replacement count; it does not prove those operator-theoretic inputs or the countable-coordinate convergence. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna
