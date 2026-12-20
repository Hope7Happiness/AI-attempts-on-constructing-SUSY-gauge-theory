# Independent technical review of finite charge adjoints and all-mass curl

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issues: #270, #16, #305
Commit: `2d4baabdf60ddfec52718c539fd89f1159fa7bb4`
Proof blob: `2d5a2ec26a7215a3f1ec4e5ac3a9d3c841256272`
Checker blob: `6065e7901e74f8a1095b36d6aa07c13aacbee286`
Date: 20 December 2026 UTC

## Exact replay

```text
git show 2d4baabdf60ddfec52718c539fd89f1159fa7bb4:n1/research/joint65_20261211/physical_1212/charges/check_time_adjoint.py | /opt/homebrew/bin/python3 -I -B
```

Output:

```text
{'partner involution': 2, 'unitary charge': 2,
 'curl square': 2, 'dispersion': 8, 'projector': 8,
 'rank': 8, 'temporal spin trace': 8,
 'lower exponent': 852, 'upper exponent': 852,
 'opposite sign': 852, 'forward sign': 852,
 'free shell': 568, 'UV integral': 284,
 'Plancherel loss': 5964, 'Jacobian square': 5964,
 'shell units': 5964}
PASS 22190
```

## Finite adjoint, Fourier orientation, and free limits

The checker verifies both Wilson and overlap charge-conjugation matrices, partner involution, unitarity, the spatial curl square, massive dispersion projectors, rank two, and the temporal spin trace. The orientation in the proof is consistent: the ket profile uses the forward factor with bilinear square $-q(2b^2+q)$, while conjugating the finite test changes the sign to $q(2b^2-q)$ and produces a hyperbolic sine for $0<q<2b^2$.

For $d\le bE\le2d$, the shell has mass $b^{-7}$ under the stated free cumulative law. The six conjugated factors give exponential growth in $b$ up to a harmless change of the positive constant in the exponent, so the displayed lower bound

$$
\|Q_{\xi,b}^*\Omega\|^2\ge c b^{-13}e^{cb}
$$

is a valid weaker consequence of the sharper six-factor estimate. The forward ket estimate is likewise compatible with the stated $b^{-13}$ upper bound; the checker confirms the shell and ultraviolet powers. The identity

$$
\langle\Omega,Q_{\xi,b}Q_{\xi,b}^*\Omega\rangle
=\|Q_{\xi,b}^*\Omega\|^2
$$

requires that the finite smeared field and its core adjoint have $\Omega$ in the relevant domains, as assumed in the preceding compact-time construction. It is not an identity about the limiting charge closure without that domain qualification.

The two cumulative laws in (1) are imported free-limit data. The finite checker does not derive them. It therefore verifies the consequences of the free limits, not the thermal-to-free convergence or the Wilson/overlap normalization that produces the coefficients $1/(560\pi^4)$ and $1/(280\pi^4)$.

## All-mass curl construction

The proposed continuation integrates the free Majorana curl over $0<M<\infty$. For a compact smooth test, rapid Fourier decay in all four variables makes the creation and annihilation functions square-integrable with every energy weight, provided the direct-integral measure is precisely the stated flat $dM$ measure and the field normalization has no additional ultraviolet weight. Under that assumption, finite mass truncations preserve graded locality, and distributional convergence preserves the spacelike anticommutator support. Antisymmetry gives conservation, and the temporal component is a spatial divergence, so the stabilized local vacuum contact vanishes.

Those are analytic direct-integral assumptions, not finite consequences of the checker. In particular, a different mass spectral weight, a nonuniform normalization of the Majorana fields, or an ultraviolet counterterm could invalidate the claimed graph bounds while leaving the finite matrix identities unchanged. The phrase “free Majorana mass mixture” must retain the exact direct-integral measure and field normalization for the continuation to be valid.

## Lower bound for arbitrary real time profiles

Equation (4) has the correct $b^6$ spatial scaling when $b^{-1}h(t/b)$ is replaced by an arbitrary real $f$ supported in $[-b,b]$ and the spatial profile remains $\chi(x/b)$. The tested spin trace gives the factor $2|p|^2$. Plancherel and the estimate

$$
\|\widehat f\|_\infty^2\le 2b\|f\|_2^2,
\qquad
1=\left|\int f\right|^2\le2b\|f\|_2^2
$$

give the lower bound on the interval $|p|\le(2b)^{-1}$. The change of variables $u=bp$ cancels all powers of $b$, yielding the positive constant in (6). The checker verifies the corresponding shell units, Plancherel loss, Jacobian inequality, and exponent bounds.

The statement is a free-model obstruction for a fixed nonzero-integral spatial shape. It does not prove an interacting obstruction unless the interacting theory has the same all-mass curl representation and spectral normalization. The final assertion about simultaneously small complex orientations also needs the stated averaging step: if both $f$ and $\bar f$ orientations are small, their real part is small, and the real-profile lower bound applies. It is not a lower bound for one arbitrary complex orientation by itself.

## Finding

`PASS 22190`. The finite adjoint orientations, Fourier signs, massive spin projectors, shell normalization, and lower-bound arithmetic are consistent. The all-mass continuation and the free-limit cumulative laws are analytically plausible under the explicitly stated direct-integral normalization, rapid-decay, locality, and domain assumptions, but none is established by the finite checker. The vacuum adjoint product and continuation must retain their common-core and finite-adjoint domain qualifications. No concrete finite sign, normalization, or algebraic defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
