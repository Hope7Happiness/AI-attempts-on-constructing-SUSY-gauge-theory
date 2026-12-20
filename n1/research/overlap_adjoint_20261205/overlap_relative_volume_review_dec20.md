# Independent technical review: relative determinant volume

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact commit
`573cd1a622bef524649753d74f64d84d5298833e`, whose parent is
`fe8a7cd1bb535965b7909bb02a6dfecef2d6f309`.

Programmatically recovered blob hashes:

```text
overlap_relative_volume_dec20.md        61fe3fdeb1a4b1293c39db3c4a6492540dcccd9d
check_overlap_relative_volume_dec20.py  c35b94c378409d510477b5551b4b79e21aeeae50
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_relative_volume_dec20.py
```

Result:

```text
{'complement count': 1960, 'two lists': 280,
 'column doubling X': 80, 'column doubling Y': 80,
 'bilinear Laplace': 80, 'cycling': 80, 'relative phases': 36,
 'mixed zero': 22, 'diagonal phase': 8, 'crossed parameters': 18,
 'phase removal': 55, 'sample rank': 55, 'squared average': 55,
 'Hilbert Schmidt factors': 55, 'radius majorant': 105,
 'product expansion': 105, 'retained count': 70,
 'discarded weight': 1645}
PASS 4789
```

## Technical findings

The block identity is correctly ordered:

$$
F_{AB}=\det\begin{pmatrix}1+X&X\\Y&1+Y\end{pmatrix},
\qquad X=P\Delta_A M_{AB}P,\quad Y=P\Delta_B M_{AB}P.
$$

It follows by the finite determinant identity for the rank-$D$ product
$\binom XY(1\ 1)$, without commuting $X$ and $Y$. The complementary Laplace
expansion pairs the $k$-column minors with the complementary $k$-row minors,
including their signs. The replay tests nonsymmetric complex inverses,
crossed parameters, phase removal, and mixed zero determinants.

The row-volume estimate is valid on the full complex polydiscs. Doubling the
appropriate half gives the $2^{-k}e^{3C_0K}$ coefficient norm; the trace-class
perturbation product supplies the exponential singular-value bound. In the
countable-variable case, the majorant
$\prod_i(1-r_i)^{-1}\le e^{2L}$ and the square-root summability in (4) justify
the nuclear coefficient expansion. Variables with radius zero can be omitted.

The sample-matrix argument is sound. Retaining terms of weight at least
$e^{-C_1H}$ leaves rank at most
$R=\lceil e^{CH[1+\log(1+D/H)]}\rceil$ and discarded trace norm at most
$1/4$. The diagonal condition $|F_{AA}|\ge3/4$ gives a trace-norm lower
bound for the sample matrix after a diagonal phase removal. Ky Fan tail
control and Cauchy--Schwarz then yield the squared-average lower bound
$1/(4R)$. The diagonal contribution vanishes as the sample size tends to
infinity, and the uniform determinant bound converts the second moment into
the claimed half-power lower bound.

The argument does not assume a nonzero mixed determinant or a spectral gap at
$A\ne B$; singular mixed cases are included. The checks explicitly cover
complementary minors, relative phases, retained/discarded rank, Hilbert--
Schmidt factors, and the geometric radius majorant.

## Assumptions and limitations

No concrete block-order, border-expansion, complex-variable, singular-rank,
or nuclear-majorant error was found. The result assumes the stated joint
holomorphy, norm convergence in countably many coordinates, measurability, and
the diagonal lower bound $|F_{AA}|\ge3/4$. The exact checker is finite
dimensional and does not prove those analytic hypotheses or any subsequent
gauge-integral/physical normalization consequence.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
