# Independent technical review of local Wilson occupations

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `139749b7feffccb2b77d2f6c84d82f4980908e18`
Parent: `812acebb084eda8bf90a4a36812a89b25d2085db`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_cube_occupation_dec20.md`: `1d2c03d966cd55948de387824dcd58982eecaabc`
- `check_wilson_cube_occupation_dec20.py`: `722513e8818a304b27a21b2226250d7ec2fdb373`

The exact replay command was:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_cube_occupation_dec20.py
```

It returned `PASS 6456`, covering free spinor identities, both transfer-center orders, off-diagonal states, grid counts, derivative-tail exponents, and power/telescoping bounds.

## Transfer orders, colors, and spectators

The two center identities preserve order. With positive factors on the two cuts, Schatten Hölder gives the two orientations tested in the checker. The canonical tree rotation acts simultaneously on color and spectator indices, so the transported row is equivariant in the sector $S+x$ and no spatial translation average is used. The row norm is unchanged by the orthogonal adjoint color matrices.

The path length is at most $3DR\le u^{-1/2}$, with $u=(h+\epsilon_N)^{1/2}$. Since $R=\lfloor\delta^{-1/48}\rfloor$ and $\delta=h(1+\log\beta)+\epsilon_N^2$, one has $u\le CR^{-12}$. The path estimate therefore gives

$$
\|W(A)-A\|_{S,k}+\|V(A)-A\|_{S,k}
\le CR^{3/2}Ru\le CR^{-9}.
$$

The factor $R^{3/2}$ is paid on the full output in the enlarged spectator sector; the proof does not silently project intermediate ranges.

## Nonflat rows and frame comparison

The spatial flatness estimate in a cube of radius $DR$ gives $\mathbb E E(Q)=O(R^{-12})$. Sorting at most $O(R^2)$ coordinate swaps in the tree loop therefore gives framed internal-link chord root mean square $O(R^{-4})$. On the kinetic cut the plaquette root mean square is $O(R^{-6})$ before the same sorting, again yielding $O(R^{-4})$.

The finite stencil and inverse bounds are uniform because $B_m\ge(1+m)1$. The resolvent identity transfers the maximum internal-link chord to $S(U)^{\pm1}$ and fixed powers. Outside the cube, exponential conjugation supplies $O(e^{-cR})$ decay. For deterministic nonflat rows, the summable kernel bound

$$
\sum_x |f(x)|e^{-c\operatorname{dist}(x,y)}
$$

controls the row components before Cauchy--Schwarz. Thus the stated $O(R^{-4})$ comparison is valid under the inherited flatness and transport estimates and does not require translation invariance.

## Low momentum and derivative tails

For $a=R^{-2/3}$, the free dispersion bound $E_m(k)\le a\Rightarrow|k|\le C_Ja$ gives omitted-band squared row norm $O((a+1/N)^3)=O(R^{-2})$. Derivatives of the cutoff spectral function cost $a^{-q-2}$; with $q=36$, the periodic Fourier tail beyond distance $R$ is

$$
R^{3-36}a^{-38}=R^{-23/3}\le R^{-7}.
$$

The half-step truncation error is therefore $O(R^{-7})$ per recurrence term. Summing $O(R)$ steps gives $O(R^{-3})$, while the terminal norm is $e^{-c aR}=e^{-cR^{1/3}}$. The omitted band contributes $O(R^{-2})$, which dominates and proves the final occupation scale in (1).

The same argument for the adjoint coordinate and $s\mapsto-s$ controls the creation rows. The free thermal occupation of the omitted band is exponentially small in $Na$ plus the same $O(R^{-2})$ small-band contribution.

## Findings and limitations

I found no concrete defect in either transfer order, spectator/color equivariance, nonflat-row estimate, low-momentum count, derivative-tail exponent, or power bookkeeping. The proof is conditional on the inherited static transfer, local-flatness, path, resolvent, and free-dispersion estimates. The checker verifies finite matrix orders and arithmetic, not those general analytic inputs. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
