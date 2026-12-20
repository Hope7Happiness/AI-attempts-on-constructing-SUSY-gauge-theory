# Independent technical review of spatial Wilson-link replacement

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `ee30d686022cb4f02d100529e4d7e5a1cf066cb5`
Parent: `21e4962187a618c223a640178a1730befb85d57a`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_cube_replacement_dec20.md`: `43021b77821b5f24e20d16b4dd26baaab92e4d8b`
- `check_wilson_cube_replacement_dec20.py`: `b273ed4b55fb901efb2cd587d9261c4f9a5db48f`

The exact replay command was:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_cube_replacement_dec20.py
```

It returned `PASS 41356`. The replay covers spectator-spin compression, product dimensions and parity, support moves, matrix order, Schatten comparison, and local bond incidence.

## Added-spin reduction and support

For a spectator tensor of doubled spin at most $D_0$, the total spin entering the Gauss Casimir estimate is bounded by $s=2+D_0/2$. The six-bond Casimir change in (4) is bounded by $-k/72$ for $k\ge L=\lceil32+8s\rceil$. The checker verifies the threshold and the resulting Bessel reserve.

Tensoring a spin-$j$ spectator with an added spin-$k$ has dimension identity

$$
\sum_{u=|j-k|,\,2}^{j+k}(u+1)=(j+1)(k+1),
$$

with at most fifteen irreducible outputs when $j<15$, fixed parity, and $j_x\ge k-14$ in the large-added-spin regime. The reduction moves lower the large local label while not increasing total doubled spin; the checker verifies these representation statements.

The iteration may move support away from the initially exceptional site set $Y$. This does not invalidate the comparison because the final bounded list is compared with the global maximizing trace, not required to remain supported on $Y$. The proof should be read with that global-maximizer dependence explicit.

## Center projection and trace comparison

The spatial link rotation acts by left multiplication on changed bonds. Bi-invariance of the temporal difference kernel makes its unitary commute with $K$, while choosing $Y$ as the initial vertices makes it commute with site rotations off $Y. Thus the center/singlet projections can be inserted as claimed. The matrix replay deliberately uses noncommuting $K$ and $B$ and verifies the translated order.

For positive $T$ and the relevant Schatten exponents, Hölder gives

$$
\frac{\operatorname{Tr}P_ST^{N-1}A^\dagger TA}{Z_S}
\le
\frac{\|P_ST^{N-1}\|_{N/(N-1)}\|PT\|_N}{Z_S}
=\left(\frac{\operatorname{Tr}PT^N}{Z_S}\right)^{1/N}.
$$

The equalities require the stated commutation/compression relations for the projections and $T$; under those inherited static-transfer hypotheses the estimate is correct. The checker verifies the corresponding finite matrix order and Schatten inequality.

The static-iteration comparison $F(U')\ge e^{-C_Ja}F(U)$ is the required positive-form step. It depends on the inherited uniform lower bound $B_m\ge(1+m)1$ along the real interpolation. No new finite checker establishes that operator inequality.

## Haar averaging, maxima, and entropy

For fixed $U$, the changed links become independent normalized Haar variables after integrating the fixed left rotations. The minimum of $E_I(U')$ exists by compactness. A chord ball of radius $1/\beta$ in $SU(2)\simeq S^3$ has measure at least $c\beta^{-3}$ for the stated coupling range. On the product of these balls, telescoping the face products and using four spatial incidences per changed bond gives

$$
E_I(U')\le E_I^{\min}(U)+\frac{4a}{\beta}.
$$

Hence the entropy price is $Ca(1+\log\beta)$ and exponential Markov gives the tail in (2). The local-incidence checker verifies the four-face count.

## Findings and limitations

I found no concrete defect in the added-spin reduction, support-growth treatment, center projection, translation order, Hölder estimate, Fock-ratio comparison, maximizer argument, or Haar entropy bound. The result is conditional on the inherited positive transfer, static Casimir, uniform spatial lower-bound, and normalized-Haar inputs. The checker does not prove those analytic operator estimates; it proves only the finite algebraic and combinatorial consequences. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
