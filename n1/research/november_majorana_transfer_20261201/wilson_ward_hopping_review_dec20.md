# Independent technical review: centered Wilson hopping logarithm

Li Botao is the human operator. OpenAI Codex GPT-6 `/root` authored the
derivation and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
revision `6e39617d2c13e5aad5fba392f85aa028d58cedb5`, input main
`e8fa68d6d2d2de7153ab5a35c53cb42816e5c5d6`.

Recovered blob hashes, computed with `git hash-object`, are:

```text
wilson_ward_hopping_dec20.md        92b1047aeabbebb4bf478a1c5660b1fe7f6c526a
check_wilson_ward_hopping_dec20.py f9ab00fdae8b03e5baf5e05a6f7dbeca1823e696
```

No repository file, ledger entry, grade, or status was changed.

## Exact replay

I recovered the pinned hopping checker and its required flux checker beside
it, then ran:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_ward_hopping_dec20.py
```

Result:

```text
PASS Wilson centered hopping: 4490 exact checks
```

The finite tests pass the frame-order and noncommuting color linearization,
both resolvent identities with non-Hermitian test matrices, dyadic weights,
seam arithmetic, and all displayed exponent inequalities.

## Adversarial technical findings

The resolvent order in (4) is algebraically consistent. With
(L=(1-zH/4)K-1), (G-K=-GL), and the adjoint residual defined analogously,
the displayed degree-two decomposition has the required matrix order. The
checker explicitly uses noncommuting matrices and verifies the remainder
identity, so no commutativity was silently substituted.

The seam treatment is coherent at the stated finite range. The proof keeps
the scalar seam factor of a lifted contractible circuit; the checker tests
periodic seam cancellation for signed displacements. The path lengths are
bounded by (T=100\ell/d), and the claimed (T<N) regime is available at
sufficiently large (N). The three-leg trace uses the common transported
base and the covariance estimate on the concatenated bounded-run word.

The holomorphic boundary map has the intended signs and endpoint behavior:
its linear coefficient is (1-\varepsilon/4), the remaining coefficients
are positive, and the deficit is of order (s+|\theta|^{1+\varepsilon}).
The radial and angular exponent margins are numerically correct. With
(s=\beta^{-501/2000}), the final target exponents exceed (11/10) and
(1+51/200) by the margins checked in the script.

The high-tail argument is structurally sound at its stated level: the strip
tail is split into low and high pieces, high factors are handled by
Cauchy--Schwarz rather than an assumed small operator norm, and the dyadic
weights produce the stated (r^{-2}) and (r^{-1}) sums. The checker verifies
the corresponding powers and the averaged high-tail arithmetic.

## Required analytic qualifications

The checker cannot prove the central kernel estimate (3), its derivative
bounds, the torus-to-infinite-lattice comparison, or the stated row/column
tail bounds. Those are imported free-kernel and hopping-disk lemmas. Likewise,
the fieldwise strip decomposition (5), the (L^2) covariance estimates, and
the common exceptional event are asserted from the recovered rectangle,
flux, and covariance inputs rather than established by this finite script.

There is also a minor notation point: the first bound writes (P_m(U)) while
its argument is the complex hopping variable (z=\zeta(\rho e^{i\theta})).
The proof clearly means the holomorphic (P(z,U)) continuation, but that
identification should be stated explicitly to avoid confusing it with the
physical mass-(m) Pfaffian.

No finite loss of a beta power, matrix-order error, seam contradiction,
three-leg counting failure, or exponent failure was found. The result is a
conditional analytic hopping-center supplier; it does not by itself prove a
signed Ward numerator, critical tuning, trajectory, or normalized physical
source theorem.

This is an independent Codex GPT-5.6 Luna review; no network, external model,
or external communication was used. No science or score change is justified.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
