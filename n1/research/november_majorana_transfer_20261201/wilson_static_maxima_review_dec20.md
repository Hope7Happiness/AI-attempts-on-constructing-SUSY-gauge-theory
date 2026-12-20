# Independent technical review of local static maxima

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `2b84b9443101f5c9ec5a533d18d3429cc1fe61d7`
Parent: `64b4b3e4e4e898e6e69eaa56d8b2b57214219b04`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_static_maxima_dec20.md`: `64ecc12d81dd397abfa26f7fdfab7845747f6a03`
- `check_wilson_static_maxima_dec20.py`: `0245b3e7299de4494a221557faf7251ee803deab`

The exact replay command was:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_maxima_dec20.py
```

It returned `PASS 33498`, covering lower spin channels, fusion dimensions, high-label tail reversal, Gaussian derivative algebra, noncommuting matrix order, and second-order powers.

## Finite-output trace comparison and high-spin tail

For a fixed local polynomial or derivative word, its site-rotation orbit spans a finite representation space. The output trace therefore decomposes into finitely many isotypic lists, and local maximality bounds the total output trace by $Ce^{N\eta_Nh}$ times the input trace. Keeping all output eigenstates before singlet restriction is essential and is done in the proof.

For $r=\lambda_i/\lambda_j>t_N=e^{2\eta_Nh+h^2}$, the identity $w_jr^N=\lambda_i^N/Z_l^{\rm stat}$ gives

$$
\sum_{r>t_N}w_jr^d|A_{ij}|^2
\le C\beta^C t_N^{d-N}e^{N\eta_Nh}
\le C'\beta^{C'}e^{-Nh^2}.
$$

The same argument applies after adjoining a fixed dual word and to bounded-band derivative words, using the inherited multiplicity tail. It does not require the output list itself to obey the input spin cap; the local maximality hypothesis is applied to the finite output list.

## Electric moments and large auxiliary spins

Appending the normalized bond matrix in doubled spin $s=2\lfloor\sqrt\beta/2\rfloor$ gives at least $s/4$ lower fusion channels for $n\ge2s$, each with weight at least $1/[2(s+1)]$. The kinetic static-pair bound then yields exponential suppression in $n\sqrt h$ up to $A\beta$; above $A\beta$ the inherited multiplicity tail applies. Below $2s$ the scaled variable is bounded. This establishes

$$
\left\langle(1+\sqrt h\,l_e)^q\right\rangle_{l,k}\le C_q
$$

for every fixed $q>0$. The checker verifies the fusion dimensions, lower-channel subset, weight bound, and tail inequalities for the tested ranges.

## Bessel expansion and transfer powers

Writing $n=l_e+1$, the Casimir is $(n^2-1)/4$, so the Bessel asymptotic

$$
\sqrt{2\pi\beta}\,e^{-\beta}I_n(\beta)
=e^{-z^2/2}\left[1+h\frac{z^4-6z^2+3}{24}\right]+O(h^2),
\qquad z=n\sqrt h,
$$

has the correct leading logarithmic ratio $-h(n'^2-n^2)/4$ for bounded shifts. The derivative estimate follows by differentiating the Gaussian Fourier integral; the noncommuting matrix expansion obeys the exact order

$$
K^{1/2}fK^{-1/2}=f-h[\mathcal C,f]+\frac12h^2[\mathcal C,[\mathcal C,f]]+o(h),
$$

with the opposite sign for $K^{-1/2}fK^{1/2}$. The finite checker verifies the commutator powers and multiplication order on noncommuting matrices.

For $n\le A\beta$, the $\operatorname{arsinh}$ expansion gives an error $O(h+(hn)^3)$; the high-label tail is controlled by the preceding moment estimate. Fixed words in $\sqrt hD_i$ are absorbed by the same polynomial moments, so the estimate holds on thermal columns rather than claiming an operator-norm expansion.

## Findings and limitations

I found no concrete defect in the finite-output trace comparison, weighted tail, large-spin fusion, Bessel coefficient, derivative-word, or noncommuting power bookkeeping. The proof is conditional on the inherited local-maximality trace comparison, static-pair and multiplicity estimates, and thermal transfer representation. The checker establishes finite algebra only; it does not independently prove the Bessel remainder or general thermal-column domination. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
