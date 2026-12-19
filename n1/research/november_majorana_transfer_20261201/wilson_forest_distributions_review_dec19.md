# Independent review: Wilson forest distributions and spatial gauge cylinders

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited commit: `2a4a1f059878a0e76f4d60b2b93103dbadc6bbcb`\
Unmodified main input: `8c02cde62997d0fd06d35b9dffd71227f2a44377`\
Reviewed files: `wilson_forest_distributions_dec19.md`, `check_wilson_forest_distributions_dec19.py`

## Checker

Command:

`python3 -I -B /private/tmp/check_forest_distributions_2a4.py`

Result: `222520 exact checks passed`.

Category counts:

`injection 16072`, `order 16072`, `first 93528`, `undivided 4096`, `saturation 7`, `group 1`, `triplet 9`, `metric 81`, `distance 33506`, `ties 33506`, `sum 1078`, `slow 4094`, `mesh 4094`, `volume 4094`, `pair 4094`, `spatial 4094`, `time 4094`.

## Verdict

Conditionally acceptable as a distributional spatial-cylinder lemma. No blocking finite-algebra error was found in the contact signs, injection ordering, singlet averaging, gauge-mesh identities, or cyclic-distance estimates. The proof does not close C14, C18, D01, D02, D03, D04, or D10 by itself, and no score change follows.

## Contact signs and arbitrary tests

The Grassmann reduction uses

$$
e^{\xi^T D_W C^{-1}\xi/2}Z(\eta,\xi;U)
=e^{-\xi^T C^{-1}\eta}Z(\eta;U).
$$

For $k\le l$, moving the selected ordinary slots to the front gives the tested sign

$$
(-1)^{k(k-1)/2}\operatorname{sgn}(\pi),
$$

while each adjacent equation--ordinary pair has positive contact $C^{-1}$ in the stated order. The checker tests all injections through $l<8$ and direct undivided exterior-algebra identities, including saturated zero-mode examples. The resulting contact factor $a^{3/2}a^{5/2}=a^4$ and the vanishing of odd unpaired degree are consistent.

The test seminorm is explicit rather than an unrestricted claim over all test norms:

$$
\mathcal S_R(\Phi)=\max_{S}\left\|(1-\Delta_{\mathbf x})^2\Phi\right\|_\infty,
$$

where $S$ ranges over subsets of ordinary spatial variables. The full-subset term gives the stated absolutely summable three-dimensional Fourier majorant in every unpaired spatial variable. Time variables are controlled by compact support and the later cell-quadrature term $C_Ra\|\nabla\Phi\|_\infty$. Thus the bound is sufficient for the displayed smooth compact-support tests; it is not a uniform theorem for arbitrary seminorms or nonsmooth distributions.

## Gauge projection and powers

The independent site-gauge changes at an isolated time are legitimate changes of variables in the full signed integral: incident temporal links transform as well and remain Haar-integrated. Consequently the argument does not assume independent gauge histories. The averaged unpaired adjoint row has zero value at identity because the adjoint triplet has no invariant vector, while an invariant scalar gives $\overline c$.

The path/tree estimate

$$
\left|\text{averaged row or scalar difference}\right|
\le C\sum_f\sqrt{2E_f},
\qquad E_f=1-\tfrac12\operatorname{tr}_{\mathbf2}U_f,
$$

has the correct unitary bound $\|1-U_f\|=\sqrt{2E_f}$ for $SU(2)$. The relative row normalization is accounted for by the $a^{-3/2}$ spatial counting factor. Pairing with the cited slice exponential moment yields the stated $L^q$ growth $C_R\sqrt{q/\beta}$.

For a relative operator $M$, the Schatten step is valid for $q\ge2$:

$$
\|M(\rho')^{1/q}\|_q^q
\le \operatorname{Tr}\!\left(\rho'|M|^q\right).
$$

This is the Araki--Lieb--Thirring comparison with exponent $q/2$. The proof does not take an unjustified noncommutative pointwise power; it uses the scalar fiber bounds before applying the trace estimate. Choosing $q=N/d$ leaves nonnegative density powers because $d\le N/2$.

## Cylinder limits

For a cylinder grid, $b=3^{j-s}$ and $n=36\cdot3^{r+s}$ satisfy $N=nb$. In both stated limit prescriptions, $n=O_s(1+\log N)$ eventually and $b\ge A\beta\log N$; the reflected spatial estimate therefore supplies a vanishing centered-cylinder error. The cyclic-distance sum

$$
2a\sum_{j'\ge1}e^{-j'\log N/(4N)}
=\frac{2a}{e^{\log N/(4N)}-1}
\le\frac{8L}{\log N}
$$

is correct. The contact cell quadrature then gives the displayed error controlled by

$$
\mathcal S_R(\Phi)+\|\nabla\Phi\|_\infty
$$

times $a+\sqrt{L/\beta}+N^{-1/8}+L/\log N$ in the balanced limit.

The proof correctly excludes the simultaneous prescription $r=j$ for the cylinder statement. It retains only the separate claim that bare unpaired rows vanish on that sequence because their site gauge average is identically zero. That does not extend the cylinder estimate to $r=j$.

## Analytical qualifications and scope

1. The decisive bounds are imported. In particular, uniformity of the slice exponential moment $\mathbb E_{\rm slice}e^{c\beta E_f}\le C$, the reflected spatial estimate, the signed normalization, and the relative source-operator bound are not established by the finite checker. Their validity for arbitrary moving $m\in J$ must be retained as hypotheses.

2. The statement that further subdivision preserves each cylinder Haar integral is valid for products of independent normalized Haar matrices, including inverse steps and repeated old edges. It does not imply independence of overlapping physical cylinders inside the thermal law; the proof uses one-cylinder telescoping and the reflected estimate instead.

3. The result concerns spatial gauge cylinders at isolated time slices. Temporal Wilson segments, unrestricted transported four-dimensional gluino means, renormalized current factors, and a separated interacting witness remain outside the proof.

4. Relative to C14/C18 and D01--D04/D10, the result supplies a conditional distributional/contact statement for the specified equation rows, ordinary rows, and spatial cylinders. It does not provide the full Ward root, critical mass trajectory, signed normalization before fine-link integration, physical current hierarchy, continuum/volume reconstruction, or the complete D10/C14/C18 closure.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
