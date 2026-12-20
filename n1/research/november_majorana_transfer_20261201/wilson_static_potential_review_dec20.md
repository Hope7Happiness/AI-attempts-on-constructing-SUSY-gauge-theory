# Independent technical review of the static potential continuation

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `87df62f7967247e7e05c9877d81e0f13b6593d35`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_static_potential_dec20.md`: `8c5e54d571ba0ed6e5a23e1a951e9bb0cb90eb1a`
- `check_wilson_static_potential_dec20.py`: `15d7875047a2a521ee8d47b87bcb7ca050d41895`

Exact replay:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_potential_dec20.py
```

Output:

```text
{'static isometry': 11, 'adjoint compression': 33,
 'equivariance': 33, 'singlet compression': 3,
 'singlet and triplet': 1, 'end signs': 128,
 'current parity': 128, 'shifted positivity': 390,
 'arithmetic norm': 21840, 'background subtraction': 64,
 'singlet creation': 63, 'one adjoint split': 63,
 'fusion current': 1323, 'arbitrary symmetric split': 630,
 'extreme harmonic': 216}
PASS 24926
```

## What the checker verifies

The finite script verifies the moving-adjoint isometry and compression, singlet/triplet identities, endpoint center signs, shifted positivity, arithmetic norm control, resistance background subtraction on a finite torus, the three displayed parity-changing costs, symmetric splitting, and the finite harmonic extreme test. No finite sign or normalization counterexample was found.

For (t_N=\exp((B_0+1)h)), the shifted coefficient is nonnegative on (r\le t_N):

$$
\frac{1-r}{h}+B_0+2\ge
\frac{1-e^{(B_0+1)h}}h+B_0+2>0
$$

for sufficiently small (h). Thus the shifted form is the correct device for absorbing the (O(h)) negative clipped coefficient. The checker’s `shifted positivity` cases test this finite inequality. The fixed finite path combination has only finitely many mixed terms; Cauchy--Schwarz bounds each cross term by its two fixed coefficients, so no growing path support is needed at this step.

## Confirmed analytic gap: parity-changing tail

The proof assumes local maximality only for modifications preserving all site parities when (p=2):

$$
\tau_{l'}\le e^{\eta_N h}\tau_l.
$$

The static-maxima tail estimate for (r>t_N) obtains its output-trace comparison from that hypothesis and explicitly retains the same-parity proviso. In the potential proof, however, §4 transports one fundamental from (x) to (y), changing the parity at both sites. The statement that the derivative/transfer expansion and high-ratio tail therefore hold “for any fixed polynomial multiplication,” including this parity-changing trial, does not follow from the parity-preserving local-maximality assumption. The output irreducible lists lie in a different parity sector, for which no \,\(e^{B_0h}\) or (e^{\eta_N h}\) trace comparison is supplied.

This tail is needed: the parity-changing trial is used in the (h^{-1}) current form, and uncontrolled (r>t_N) entries can survive after the (1/h) division. A separate cross-parity output-trace estimate, or a parity-independent maximality hypothesis, is required. The finite checker does not test this analytic tail.

## Other requested points

The adjoint emission in §3 is internally consistent. The map

$$
A\xi=\frac{1}{\sqrt{C_k}}(J_x^1\xi,J_x^2\xi,J_x^3\xi)
$$

has (A^\dagger A=1), compresses the moving adjoint generator to (J_x/C_k), preserves site parity, and has at most three channels. The checker verifies these identities. The bound on its output trace is conditional on the parity-preserving local-maximality hypothesis.

The harmonic step uses the correct source equation and the three-dimensional integrability of the resistance kernel. The supplied extreme-harmonic argument is a written Liouville proof for nonnegative harmonic functions on (\mathbb Z^3), but the finite-torus checker only tests the constant-mode-subtracted finite analogue; it does not establish the infinite-lattice compactness/extreme-point passage. The assumption that the limiting occupied set is finite is explicit and is not proved for charges escaping every fixed neighborhood.

## Finding

`PASS 24926` establishes the finite algebra only. At the original pin, the shifted (O(h)) form, fixed-path cross-term bookkeeping, adjoint emission, and harmonic source arithmetic were consistent, but the parity-changing high-ratio tail was not supplied. The follow-up pin below supplies that tail and removes the obstruction, conditionally on static distance (3). No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao

## Follow-up review at the unconditional-tail pin

Follow-up commit: `4edd1991955552e6af6884689b45737103503738`

Updated proof blob: `e3e15a71c2aac33819644152802226ac0dc72193`

Checker blob: `15d7875047a2a521ee8d47b87bcb7ca050d41895`

Replay remains:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_potential_dec20.py
```

```text
PASS 24926
```

The new §2 supplies the missing opposite-parity tail independently. For the entire output (R') of the fundamental trial, appending fundamentals at both endpoints restores the input parities. Static distance (3) gives

$$
e^{-Cdh}\tau_{R'}\le
\tau_{R'\otimes{\bf2}_x\otimes{\bf2}_y}
\le C_3^{1/N}e^{B_0h}\tau_l.
$$

The output decomposition is finite at the fixed input cap, and each restored summand is a same-parity competitor. Therefore the larger threshold (\exp((B_0+Cd+1)h)) gives an (e^{-Nh}) upper tail for every fixed (r^a), including after division by (h). This removes the earlier confirmed gap; no parity comparison between (R') and (l) is assumed.

I checked the dependency direction: static distance (3) is proved from its arbitrary-spectator transport/kinetic estimates and does not invoke the potential theorem, so this tail repair is not circular. The finite checker does not test the new tail inequality itself, and the repair remains conditional on static distance (3), finite output decomposition, and uniform fixed-path bounds. No new concrete gap was found.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
