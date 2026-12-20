# Independent technical review: Wilson static electric moments

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the theorem
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed commit
`3c21066ef47955e48cccb6bfc017bd348b14dedb`, whose exact parent is
`74aef13fac0e5561bfcacad70484a7b9f594fea2`.

Programmatically recovered blob hashes:

```text
wilson_static_electric_dec20.md        e080d072a2c3aa079791cfacca64f0b786e923e4
check_wilson_static_electric_dec20.py  b3a3df9cb46c7181ab29bec1fde7052c4a336d88
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_electric_dec20.py
```

Result:

```text
{'spacing': 8, 'lower': 714, 'small': 99, 'weights': 615,
 'band': 615, 'dimension': 615, 'price': 615, 'grid': 615,
 'bounded cost': 615, 'character': 676, 'kernel': 676,
 'tensor': 26244, 'difference': 26244, 'parity': 26244,
 'multiplicities': 6561, 'matching': 6561,
 'translation potential': 8192, 'fusion potential': 24576,
 'endomorphisms': 216, 'mixing': 3, 'range': 3, 'lost block': 3,
 'direct sum': 9, 'isometry': 3, 'joint compression': 3,
 'noncommuting density': 3}
130728 exact electric and translation checks
```

## Technical findings

The positive bond multiplier is correctly normalized. Character orthogonality
gives the factor

$$
M_{e,s}(j)=\sum_{j'}
\frac{j'+1}{(j+1)(s+1)}\frac{\lambda_{j'}}{\lambda_j},
\qquad \lambda_j=\frac{2e^{-\beta}I_{j+1}(\beta)}\beta,
$$

with the full allowed spin-product range. The checker verifies the character
coefficient extraction and the kernel identity. For $r=\lceil\sqrt\beta\rceil$,
the small-spin band has the stated dimension and bounded price, yielding the
no-extra-$\log\beta$ positive comparison in (3). The spacing and Bessel lower
bounds pass the exact rational replay on the tested parameter family.

For an arbitrary bond set, separate appended slots make the product isometry
valid even when bonds share sites. The joint compression of the noncommuting
bond kernels is tested explicitly; it gives the product of the individual
$M_{e,s_e}(j_e)$ multipliers without commuting the spatial matrices. The
fusion estimates retain the dimension factors and establish

$$
|l'_x-l_x|\le\sum_{e\ni x}s_e,
\qquad
|l'|\le|l|+2\sum_{e\in E}s_e,
$$

with the stated parity and path-matching bounds. The replay checks all
tensor-product multiplicities, parity transitions, matching distances, and
the $d(k)$ potential inequalities.

The positive weighted summation is consistent. Completing the square for
$s\le\beta$ and using $d(s)\ge s\log2$ for $s>\beta$ yields a cost bounded by
$\exp[C(1+\beta\epsilon_N^2)]$ per selected bond, rather than a separate
$\log\beta$ loss. Finite electric truncations commute with the diagonal
multipliers, and the proof states the monotone/trace-class limit needed to
remove the truncation.

The complex spatial-translation estimate preserves operator order. The
translated range can mix charge blocks, so the proof uses a positive range
projection comparison rather than falsely commuting the projection through
the translation. The checker verifies a noncommuting density, the lost-block
inequality, direct-sum Schatten factors, and the joint compression. The
adjoint relation and the endomorphism range $0,2,\ldots,2j_e$ are also
checked, giving the stated arbitrary-label and unbounded-shift form of (7).

## Assumptions and limitations

No concrete positivity, normalization, fusion, ordering, multiplicity, or
range-projection error was found. The theorem still depends on the cited
static-distance comparison, all-harmonic kinetic commutator bound, positive
temporal transfer, finite-band convergence, and trace-class/monotone-limit
arguments. The exact checker tests finite character, tensor, matrix-order,
and exponent identities; it does not prove those analytic inputs. The result
does not bound the fine Pfaffian divided by the original partition, and by
itself does not establish physical C14/C18 closure or a continuum limit.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
