# Independent combined scope review of the Wilson static chain

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Combined pin: `456fd9711536fe368fef3ec41b08e86a5aa13780`
Parent: `eadb55ab0e92ecc9ab1ec85e25e69b92586f5373`
Relative input main: `4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e`
Ledger: `n1/milestones/ledger.json`, map version `1.7.0`
Date: 20 December 2026 UTC

## Paired replay

All twelve proof/checker pairs were replayed from the combined pin with

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_{name}_dec20.py
```

The exact receipts are:

| pair | proof blob | checker blob | result |
|---|---|---|---|
| static maxima | `64ecc12d81dd397abfa26f7fdfab7845747f6a03` | `0245b3e7299de4494a221557faf7251ee803deab` | `PASS 33498` |
| cube filling | `e67c0dff4d51484a5647095e86b58d69bf35cafb` | `692aef07756d91bd3578fa1313bed709133fa672` | `PASS 13266` |
| cube replacement | `43021b77821b5f24e20d16b4dd26baaab92e4d8b` | `b273ed4b55fb901efb2cd587d9261c4f9a5db48f` | `PASS 41356` |
| cube flatness | `7db1c3dc27304616fbb60cfb63b9a29603f9094a` | `1721b52b1cfc26229b39ef6fd388bce5c8b667f0` | `PASS 60082` |
| cube paths | `e6a51b9feb344267f394c5acf1c062b1e8957d4c` | `c015577ba5ef21267c40523550cff891d48f136e` | `PASS 16200` |
| cube occupation | `1d2c03d966cd55948de387824dcd58982eecaabc` | `722513e8818a304b27a21b2226250d7ec2fdb373` | `PASS 6456` |
| cube charge | `ee54308ddf9bb79a013aa0534acdf9921996f379` | `31e2bde0f81cd3605c9ec7d963641a3d855735e9` | `PASS 24254` |
| static reality | `ab7dc320b0c43e88457c3a0989e714dc474bd68a` | `6076b4857177e4c6eb90c75a4b67aa67d050ec39` | `PASS 19114` |
| static current | `b26d12a706f732c373a440e3653e0a2b623787ed` | `e56c1170b7e0899b6ee9d472a8874ebbbb80eb9a` | `PASS 2335` |
| static flow | `d8230965183fe962bf3ae18d90bd915c4941db59` | `c70c5ff3c22e1e147020464a5d47da2b7d40be63` | `PASS 7132` |
| static separation | `f885d5f70152541fa361cec1b1e485cc399bf993` | `7c82b6700f00cc63242d9bd2805c9b5e5707243a` | `PASS 16996` |
| static exclusion | `f46d0a4781df3e9299c34aa4e802dce7e807160d` | `65e0d7176ff0733bc2e408812402e835ad73458a` | `PASS 67430` |

These are finite algebra/combinatorial replays. They do not promote any continuum, cutoff-uniform, physical-normalization, or route-acceptance claim.

## Clarification check

The separation clarification in the combined pin explicitly supplies the common-competitor step. For the subsequence with

$$
\rho_N=h^{-1}\log\left(\frac{\tau_{l^{(p+t)}}}{\tau_l}\right),
\qquad |\rho_N|\longrightarrow0,
$$

every competitor of the modified bounded list is a competitor of the input, hence

$$
\frac{\tau_{l'}}{\tau_{l^{(p+t)}}}
\le \exp\bigl((\eta_N+|\rho_N|)h\bigr),
\qquad \eta_N+|\rho_N|\longrightarrow0.
$$

This closes the previously unstated local-maximality inheritance. The gain (\gamma) is quantified only on the fixed-partner subsequence, which is sufficient for the contradiction. This disposition is appended to `wilson_static_separation_review.md`.

## Combined scientific chain

The dependency chain is coherent at its stated conditional level:

1. Static maxima supplies local trace ratios, electric moments, derivative-word expansions, and high-ratio tails.
2. Cube filling, replacement, flatness, paths, occupation, and charge supply fixed-support spatial control and bounded Fock/Gauss terms in prescribed static sectors.
3. Reality and current reduce the low-static transfer form to real force/current data, conditional on uniform transfer errors, high-ratio tails, matrix commutation, and the flat-gauge density passage.
4. Flow and separation use Gauss, the current, spin-channel compression, and the three-dimensional Fourier minimum to exclude nonminimal and nearby static charges. Exclusion then gives the weighted suppression of counted/high-spin sectors and the holonomy deletion estimate.

The technical reports identify no finite sign or order counterexample. The unresolved analytic dependencies are material: fixed-test limits are repeatedly taken before path/curl or polynomial limits; representation-changing columns require uniform cross-term control; unscaled current limits require more than link flatness; and local fixed-lattice estimates do not themselves provide physical-spacing or full source-hierarchy convergence. The reports therefore support a conditional local static theorem, not the complete Wilson continuum chain.

## Exact ledger acceptance and route scope

At ledger map version `1.7.0`, the Wilson route records remain:

- **B08.5: partial.** Actual critical-trajectory locality/full physical-source control and identification of the complete renormalized soft-mass coefficient remain absent.
- **C14: partial.** The retained finite source sectors and nonnegative-mass normalized bounds are partial inputs; physical normalized source/composite estimates on a domain containing the interacting critical trajectory, including any absolute-to-signed comparison, remain open.
- **C18: partial.** Partition and local-sector estimates do not establish normalized continuum source ratios along the multiscale refinement trajectory.
- **D01: partial.** Fixed-spacing bounds and selected bare correlations do not establish convergence of the complete physical two-point family after removing the spacing cutoff.
- **D02: partial.** Finite-degree/source evidence does not establish uniform physical-spacing convergence of the full all-degree source hierarchy.
- **D07: partial.** Finite-spacing Wilson input does not give reflection positivity of one common complete continuum hierarchy, including graded contacts and zero-mode-saturated terms.

These acceptance clauses are not met by the twelve local notes. In particular, the retained static trace is not the neutral partition: exclusion bounds are normalized to the retained (b(l)=0) identity trace, which may include isolated charges. Replacing it by (Z_1=Z_0^{\rm stat}) is explicitly disallowed by the proof. Likewise, finite checker passes do not establish the signed physical measure, actual critical tuning, source normalization, or continuum limits required by the ledger.

## Decision

The combined result is a valid conditional static-sector strengthening with all twelve finite checker pairs replayed. It does not close B08.5, C14, C18, D01, D02, or D07, and no route-scope promotion or completion credit is justified. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao

## Dated addendum: potential and parity extensions

Date: 20 December 2026 UTC

### Pins and replays

The unconditional-tail potential continuation is
`4edd1991955552e6af6884689b45737103503738`, parent
`87df62f7967247e7e05c9877d81e0f13b6593d35`:

- proof blob: `e3e15a71c2aac33819644152802226ac0dc72193`;
- checker blob: `15d7875047a2a521ee8d47b87bcb7ca050d41895`;
- exact replay: `python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_potential_dec20.py`;
- result: `PASS 24926`.

The two-site parity continuation is
`443207d07e6bdbba143bafa679d1293b97701e9a`, parent
`4edd1991955552e6af6884689b45737103503738`:

- proof blob: `8843a3261dfe6722ee34cbfd2ec11d43a0f41d2f`;
- checker blob: `eb273a8de7d08b7c17891684a214d46471c61edd`;
- exact replay: `python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_parities_dec20.py`;
- result: `PASS 56533`.

### Scope disposition

The potential continuation repairs the former opposite-parity tail issue by appending fundamentals at both endpoints, restoring the input parities before applying local maximality. Static distance (3) supplies the lower comparison, and the larger threshold gives an (e^{-Nh}) tail after the (h^{-1}) form division. This is a valid conditional extension; its inputs are still fixed-path transport, finite output decomposition, and static-distance estimates, not a complete physical normalization theorem.

The parity continuation proves the conditional two-site asymptotics

$$
-\frac32R-o(1)\le\frac{\beta}{N}\log\frac{P(x,y)}{E}
\le\frac12R+o(1),
$$

and the equivalence between exponential neutral dominance (E/Z_1-1\le e^{-cN/\beta}) and strict upper endpoint (\limsup (\beta/N)\log(P/E)<R/2). The checker verifies finite weighted-selection, fusion, and resistance algebra only. The strict endpoint itself is not proved: it is reduced to the still-unestablished normalized estimate (E/Z_1-1\le e^{-cN/\beta}).

Against the literal Wilson clauses, these results remain below completion:

- **B08.5:** neither result proves actual critical-trajectory locality/full physical-source control or identifies the complete renormalized soft-mass coefficient.
- **C14:** the parity result supplies a conditional static two-site test, not physical normalized source/composite bounds on a domain containing the interacting critical trajectory, nor an absolute-to-signed comparison.
- **C18:** (E/Z_1) is an explicit retained-versus-neutral normalization question; the result characterizes the needed exponential dominance but does not establish it along the multiscale trajectory.
- **D01:** fixed-displacement static parity asymptotics do not establish convergence of the complete physical two-point family after removing the spacing cutoff.
- **D02:** two-site fusion and fixed-path estimates do not provide uniform all-degree physical-spacing transport of the full source hierarchy.

The addendum therefore changes no ledger route status and supplies no completion credit. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
