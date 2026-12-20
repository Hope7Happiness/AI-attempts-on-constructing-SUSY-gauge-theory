# Independent technical review of the Wilson static matrix result

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `2d15a2580d507bade6acc1e0fcce5127766985c2`
Proof blob: `1e8b63d377a2c7568363c3b53308570977e77880`
Checker blob: `25cfe14235bcc77ce7aae0c9f74490c3d60d2adb`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_matrix_dec20.py
```

Output:

```text
{'square': 27, 'compressed': 81, 'rotated': 810,
 'closed': 336, 'oriented derivative': 1008,
 'real current': 14, 'imaginary present': 7,
 'Gauss': 7, 'opposite sign': 252, 'path cost': 252,
 'Green difference': 252, 'noncommuting': 1}
PASS 3047
```

## Site centers and loop orientation

The proof restricts each matrix component of (O) to be invariant under site centers. A fundamental loop is center invariant because the endpoint signs cancel around the closed loop. The checker uses the forward convention

$$
U_{ij}=g_jg_i^\dagger
$$

and transports with (U_{ij}^\dagger). It verifies that every tested closed walk, including reverse traversals and repeated loops, returns the identity in a pure gauge. Differentiating one forward edge by

$$
D_{e,i}P_e=\mathrm{i}P_e\sigma_i/2
$$

gives the oriented transported adjoint component with the traversal sign; the checker verifies all (1008) oriented derivatives. No orientation or center-sign defect was found.

## Transported adjoint variable column

The column construction uses

$$
A_i=1,
\qquad A_j=\mathrm{i}O^k/2,
\qquad A_k=0,
$$

for a cyclic triple. The checker verifies the square identity, compression by all three spin-one generators, and covariance under noncommuting (SU(2)) frames. In particular, after an adjoint rotation (u), the compressed generator is the corresponding adjoint matrix component times (O^k). This confirms that the variable column is an adjoint-transported physical probe rather than a commuting scalar surrogate.

## Potential and current reduction

The proof invokes the inherited static-potential/current limits to obtain the right-acting Gauss equation

$$
\sum_{w\sim v}[V_O(w)-V_O(v)]
=\begin{cases}-a_{Ov},&v\in S,\\0,&v\notin S,\end{cases}
$$

and then the resistance representation

$$
V_O(z)=-\frac12\sum_{y\in S}a_{Oy}[R(y,z)-R(y,o)].
$$

The finite checker independently verifies the Gauss sign, opposite-path sign, path-energy identity, and Green-function difference for noncommuting current coefficients with nonzero imaginary ordered parts. The current reduction is therefore algebraically consistent.

The uniform lower bound is conditional on static-potential §3: the bounded harmonic remainder must vanish at the root and be controlled at infinity, while the local form estimate must remain uniform for the chosen center-invariant matrix (O). The checker cannot establish those subsequential current limits, the local-flatness input, or the uniform resistance bound.

## Finding

`PASS 3047`. The action of site centers, fundamental-loop orientation, transported-adjoint variable column, noncommuting matrix order, Gauss sign, and current-to-potential reduction are consistent with the exact finite tests. The claimed uniform lower potential remains conditional on the inherited static-potential/current analytic hypotheses. No concrete algebraic or orientation objection was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
