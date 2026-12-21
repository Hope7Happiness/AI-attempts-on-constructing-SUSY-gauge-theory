# Independent technical review: neighboring continued Wilson kernels

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `2723903ba33b75e43ae681bba77096e6dc7b3405`.
Technical commit: `b18c1a0f97fd126e70ccc6004e83fa76f480534e`.
Proof blob: `2874f7bb66d4e43911922641c0cf020a94342e8f`.
Checker blob: `e4a94bf4ab3a31d3c43ba56dd66a840f7e655985`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_halves_dec20.py
```

Receipt: `PASS 6191 exact assertions`.

## Technical audit

The two-endpoint continuation uses independent real arguments in the two
halves of the kinetic kernel, followed by separate continuation to (+i) and
(-i). The prefixes remain evaluated at compact original links. For real
argument (t), the plaquette half-trace is real, so the linear term has zero
real part after multiplication by (i). The second-derivative bound gives a
quadratic shift cost for each selected bond. The same estimate applies to the
opposite endpoint and to inverse backward links.

The substitution is valid for disjoint bonds even when segments share sites:
each oriented link has its own original prefix, and the inverse rule for a
backward occurrence preserves the prefix identity. Fixed orientations are
allowed throughout. The resulting continuation is conditional on the cited
factorial convergence of the half kernels and fixed-cutoff Hilbert--Schmidt
properties.

The cyclic trace calculation keeps the Gauss projector in its stated order.
It uses (K^{1/2}P_{\rm G}P_{\rm G}K^{1/2}=KP_{\rm G}) and never commutes the
projector through the complex pullback. Expanding the Haar projectors yields
the ordered static holonomy characters; their product is bounded by the
static dimension (d_l), without replacing the signed Pfaffian by an
absolute Pfaffian. The periodic spin contributes only a norm-one parity
operator. The finite static slots may be arbitrary and coincident; the
finite-dimensional multiplicity divisor is retained.

The transverse transfer step is valid even when the scalar multiplication is
not invariant under site rotations: place the Gauss projection between slices,
or compress each multiplier to the invariant subspace, and use that

```text
|| P M P || <= ||M||.
```

Schatten Holder in the chosen fixed perpendicular direction then gives the
transfer trace with (Z_2), since only the transferred spatial spin sign
changes. This is a conditional operator argument: positivity of the real
transfer, the rotation/parity identification, and the preceding static and
kernel representations are inherited inputs.

For the insertion estimate, the scalar kernel ratio at (U(i)) is bounded by
the same quadratic cost. Holomorphic continuation at fixed exterior links and
Cauchy--Schwarz against the two real (B)-forms handle arbitrary ordered
Majorana rows, coincident rows, and coefficients measurable in unselected
links. The adjacent half carries the opposite continuation sign after the
dagger is placed outside; its static list need not equal the neighboring
list. Thus adjacent marked slices require no empty interval, but the claim
remains conditional on the cited joint insertion and spatial-continuation
bounds.

The checker validates both endpoints, adjoint arguments, opposite
continuation, backward-link and prefix identities, independent kernel
composition, Haar contraction, noncommuting projection order, ordered
character traces, and multiplicity/trace divisors. It does not independently
prove the continuum holomorphic convergence, transfer positivity, the
Gauss-projector representation, or the scalar-compression operator estimate.

## Verdict

No finite sign, endpoint, prefix, projection-order, scalar-multiplication,
static-slot, or normalization defect was found. The neighboring-half kernel
bound is technically consistent at its stated fixed-direction and
conditional analytic scope.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
