# Independent technical review: Wilson static sectors

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed commit
`466e8887f495a26a188a6fed9f0680ac6ea0f2e0`, whose exact parent is
`33293204296a2de9f60cb67970ce7beef149f742`.

Programmatically recovered blob hashes:

```text
wilson_static_sectors_dec20.md        3529e4c5c0f9a556957bc9fdd39e1848706df8a7
check_wilson_static_sectors_dec20.py  8c98357bda4482c92afed7d856b42b445a684086
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_sectors_dec20.py
```

Result:

```text
{'isometry': 3656, 'diagonal': 3656, 'raising': 3656,
 'lowering': 3656, 'Fock coupling': 3203, 'Gauss': 3203,
 'threshold': 2997, 'direct gain': 2997, 'decomposition': 70,
 'electric shift': 171, 'Bessel comparison': 1026,
 'Bessel order': 1026, 'ODE inequality': 1026,
 'inverse fusion': 8928, 'total': 8928, 'dimension': 8928,
 'site drop': 8928, 'list drop': 5229, 'preimages': 69,
 'averaged multiplicity': 2592, 'weighted absorption': 2,
 'trace fraction': 2, 'center parity': 5148}
79097 exact static-sector checks
```

## Technical findings

The SU(2) normalization is consistent throughout. With doubled spin $k$, the
Casimir is $k(k+2)/4$, the spin-$p/2$ factor has Casimir $p(p+2)/4$, and the
symmetric-tensor compression is

$$
A^\dagger S A=\frac{p}{k}J_x.
$$

The checker verifies the isometry, diagonal, raising, and lowering identities
for $p=1,2$. The link action change

$$
H_e=P_e^\dagger J_e^2P_e-J_e^2
  =\frac{p(p+2)}4+2J_e\!\cdot S
$$

has the correct Casimir difference for all tested fusion channels.

The six-bond Gauss estimate is correctly normalized. On singlets,
$\sum_eJ_e=-J_x-J_{\rm F}$, so the compressed sum is

$$
\sum_e A^\dagger H_eA
=\frac{3p(p+2)}2-\frac{2p}{k}
  \left[\frac{k(k+2)}4+J_{\rm F}\!\cdot J_x\right].
$$

The bound $J_{\rm F}$ spin $\le2$ gives the stated threshold $k\ge12$ for
$p=1$ and $k\ge15$ for $p=2$, with the gain at least $k/72$. The replay
checks both the coupled-Casimir bound and these threshold constants.

The transfer step preserves the intended direction. The kinetic conjugation
$K^{1/2}XK^{-1/2}$ is controlled by the output/input static trace ratio to the
$1/M$ power, and averaging its six bond norms followed by convexity gives
$q_k^M Z_l^{\rm stat}$ bounded by the averaged output traces. The proof does
not introduce a spatial spin change or an all-antiperiodic comparison.

The Bessel constants are consistent with the electric Casimir shifts. For
$p=1$, the ratio ODE

$$
r'=1-r^2-\frac{2(n+1/2)}{\beta}r
$$

and comparison with $1-(n+1/2)/\beta$ yield the raising and lowering bounds.
For $p=2$, the two-step recurrence gives the stated analogue. The checker
tests the positive-series order, the ODE crossing inequality, and the exact
comparison $I_{a'+1}(\beta)/I_{a+1}(\beta)\ge1-2H_e/\beta$ on the declared
finite parameter grid.

The restrictions are preserved by reduction: $|l|$ never increases and can
remain equal when the neighboring output label increases by $p$, the
$p=2$ parity pattern is unchanged, and events outside the selected site and
its six neighbors remain unchanged. Fusion preimage multiplicities and the
dimension factors give $(p+1)^3q_k^{-M}$, leading to the tail bound. For the
weighted trace, the potential drop is at most $2\log q_k$ and the finite-cap
argument followed by monotone convergence is valid. The replay verifies
inverse fusion, list/site drops, preimages, averaged multiplicity, and the
$\delta/(1-\delta)$ weighted absorption.

The conclusion is correctly restricted to the unrestricted or explicitly
restricted positive transfer trace. The note explicitly does not identify
this trace with the original neutral thermal partition when the exterior
event constrains every neighbor of the selected site.

## Assumptions and limitations

No concrete algebraic or normalization error was found. The result assumes
the cited signed Wilson transfer, positive temporal convolution, spatial
bound $B_m\ge(1+m)1$, trace-class convergence, and smooth-vector/finite-cutoff
justifications from the referenced transport and Wilson-frame results. The
finite replay does not prove those analytic inputs, nor does it establish a
uniform continuum limit, an original-neutral-partition comparison, or a
physical C14/C18 closure. The decay statement uses $M=N$ and
$\beta/\log N$ in a compact positive interval as stated.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
