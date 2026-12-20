# Independent technical review of kinetic transport along growing paths

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `812acebb084eda8bf90a4a36812a89b25d2085db`
Parent: `dc49e9c9dab9c0cbcd6b82a14e43a429e8045e79`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_cube_paths_dec20.md`: `e6a51b9feb344267f394c5acf1c062b1e8957d4c`
- `check_wilson_cube_paths_dec20.py`: `c015577ba5ef21267c40523550cff891d48f136e`

The exact replay command was:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_cube_paths_dec20.py
```

It returned `PASS 16200`, including noncommuting adjoint rotations, off-diagonal kinetic states, commutator subsets, projected-square identities, thermal Cauchy bounds, and support-cut tests.

## Global commutator estimate

For a simple path, the harmonic-core relation $V(X)=W(X)^\dagger$ and bondwise reversal give the exact centered identity

$$
\sum_{i,j}\|W(P_{ij})-V(P_{ij})\|_{S,k}^2=w+v-6.
$$

The commutator expansion separates a chosen set of $k$ bonds. The input-label cutoff $l_e\le A\beta$ invokes the inherited kinetic estimate, giving $O(h)$ per commutator; interval factors are controlled by adjoining at most two adjoints per path vertex. Summing the subsets yields

$$
|v-w|\le C\bigl[(1+C'h)^L-1\bigr]\le C''Lh,
$$

because $L\le u^{-1/2}$ and $u=(h+\epsilon_N)^{1/2}$ imply $Lh\to0$ in the stated regime. The discarded high-label contribution is controlled by the exponential static multiplicity tail after Cauchy--Schwarz. No translation invariance or near-identity assumption on the path product is used.

## Unprojected intermediate ranges and discarded modes

The proof uses $D'$ on input path-label sum at most $2\beta$ and $D$ on output sum at most $\beta$. Each adjoint path factor changes the sum by at most two, so a path of length $L$ changes it by at most $2L$. Thus inputs below $\beta-2L$ remain inside $D$, inputs above $\beta+2L$ remain outside, and only the intervening band requires a tail estimate. The stated second-moment bound controls that band by $CL^2u^2$.

Equation (5) supplies the per-bond estimates on the unprojected ranges; the exponential factorization is what keeps the intermediate products bounded when labels move. The finite checker tests the corresponding support logic and noncommuting order, but the general operator bound remains conditional on the cited kinetic transport and static multiplicity lemmas.

## Final off-diagonal kinetic-state bound

For real entries, $V(P_{ij})^\dagger W(P_{ij})=W(P_{ij}^2)$. Orthogonality of the adjoint product gives the summed identity operator $3$; hence on the low input band the cross term is exactly $3$, while on the high band it vanishes after the output projection. The intermediate band and the transformed tails cost $O(L^2u^2)$. Therefore

$$
\sum_{i,j}\bigl(\|DW(P_{ij})\|_{S,k}^2+\|DV(P_{ij})\|_{S,k}^2\bigr)
\ge 6-CL^2u^2.
$$

Subtracting this lower bound from $w+v\le6+C(\epsilon_N+Lh)$ and using $Lh\le L^2u^2$ for $L\ge1$ yields (1), including off-diagonal kinetic states.

## Findings and limitations

I found no concrete defect in the global commutator expansion, growing-length scaling, support projections, discarded-mode summation, or final off-diagonal estimate. The proof is conditional on the inherited kinetic transport, static multiplicity, and label-tail bounds. The checker establishes finite matrix identities and support arithmetic, not those general analytic operator estimates. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
