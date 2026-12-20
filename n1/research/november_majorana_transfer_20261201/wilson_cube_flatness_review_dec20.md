# Independent technical review of local Wilson cube flatness

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `dc49e9c9dab9c0cbcd6b82a14e43a429e8045e79`
Parent: `ee30d686022cb4f02d100529e4d7e5a1cf066cb5`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_cube_flatness_dec20.md`: `7db1c3dc27304616fbb60cfb63b9a29603f9094a`
- `check_wilson_cube_flatness_dec20.py`: `1721b52b1cfc26229b39ef6fd388bce5c8b667f0`

The exact replay command was:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_cube_flatness_dec20.py
```

It returned `PASS 60082`, covering strict nesting, disjoint boundary planes, interior endpoints, shell termination, probability allocation, Young absorption, scale balance, and the two-cut powers.

## Orientation, support, and nesting

For the shifted side-$2n$ cubes centered at $(j,j,j)$ with $|j|\le n/4$, each coordinate face lies on a distinct plane $j\pm n$. Thus the boundary square sets are disjoint, the cubes strictly contain $Q_n$, and they lie inside $Q_{4n}$. The checker verifies these inequalities and the interior-endpoint property for bonds in the replacement set.

Every square in $Q_n$ meets an interior bond of each admissible intermediate cube, while squares missing the replacement set are confined to the boundary layer. The last-scale trial therefore leaves at most $Cm'^2$ uncontrolled squares, as stated.

## Tail iteration and endpoint estimates

The finite union over intermediate centers costs at most $(n/2+1)(2n)^{-5}e^{-z}$. The outer recursion has the form

$$
E(Q_n)\le C(n^3\delta+z/\beta)+C_2n^{-1/4}E(Q_{4n})^{3/4}.
$$

Young absorption with coefficient $4^{-5}$ contributes $C/n$. Iteration then has volume ratio $4^{-2}$, tail ratio $4^{-5}$, and inverse-length ratio $4^{-6}$, giving

$$
E(Q_n)\le C(n^3\delta+z/\beta+1/n).
$$

At the final scale, replacing all nonboundary bonds by identity costs $O(m'^2)$; this is absorbed by $m'^3\delta$ because $N\delta\ge1$ in the stated coupling regime. Choosing the first dyadic $n\ge\max(4,2r,\delta^{-1/4})$ gives

$$
n^3\delta+\frac1n\le C(r^3\delta+\delta^{1/4}),
$$

which yields (1). The checker verifies the scale and absorption inequalities over the tested ranges.

## Kinetic cut and general spectra

The spin-one Casimir comparison gives

$$
\frac14\beta^{-2}\langle l_e(l_e+2)\rangle_{S,k}
\le C(\beta^{-1}+\epsilon_N).
$$

The maximizing-sector direct sum has at most nine terms of the same parity pattern, so its logarithmic cost is $O(1/N)$; the general spectator cost is $O(\epsilon_N)$. Integrating the spatial tail at $r=1$ gives $\langle E_f\rangle_{S,s}=O(\delta^{1/4})$. Static transport and the eigenvector identity transfer this to the kinetic cut, with difference $O((\beta^{-1}+\epsilon_N)^{1/2})=O(\delta^{1/4})$.

For a fixed contractible box, a tree gauge fixes the link frame at one root. Each remaining link is a bounded product of conjugated plaquettes and inverse plaquettes, so chord subadditivity and the cut estimates give squared-mean link deviation $O_{\mathrm{box}}(\delta^{1/4})$. This is a fixed-lattice-spacing local statement, not flatness on a physical-size box.

## Findings and limitations

I found no concrete orientation, support, nesting, endpoint, small-side, maximal-sector, or exponent defect. The proof remains conditional on the cited replacement estimate, static Casimir/transport bounds, and the kinetic-cut transfer identity. The checker establishes the finite geometry and arithmetic only; it does not independently prove those inherited analytic inputs. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
