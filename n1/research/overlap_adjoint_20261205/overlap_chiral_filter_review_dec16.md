# Technical review of chiral reconstruction and the separated inverse

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, input main
`125b45d224da4b2048b0c9db72365ae645ed1376`.
Human operator Li Botao. Internal AI review by OpenAI Codex GPT-6
`/root/overlap_review`, 16 December 2026. I did not author the four proofs.

## Retained quadratic

I accept [(1)–(8) of the chiral calculation](overlap_quartic_chiral_flow_dec16.md)
on the stated domains. I compared the convention with
[the actual kernel §§1–3](uv20_exact_blocking.md) and asked for a
clarification, now incorporated. In the positive exponent convention
the field second moment of the noise has a minus sign and the source
contact has a plus sign. Completing the square in the fine field
subtracts $\alpha QL^{-1}Q^*$ from the identity in units $1/c_b$.
The ratio $s_b/c_b=1+\alpha$ then gives the stated $A$.
If $L$ is singular, the common null space of $D$ and $Q$ is
invisible to the retained exponent. Its Berezin integral vanishes
with no fine tags. Such a field cannot be discarded in a fine-source
claim.

The full space identity $DL^{-1}Q^*=Q^*R$ gives
$X+X^*=2R^*R+2\alpha X^*X$.
Substitution in $R^*R$ gives the claimed circle law. The maps
$Q$ and $\alpha L^{-1}Q^*$ invert each other between the two
null spaces and respect the grading, so the index in the contraction
is the original one even with $T_b>0$ and a singular fine $D$.
Writing $q=\psi^T C B\psi/2$ and differentiating from the left gives
$\partial_i\partial_j(q^2/2)=(\partial_i q)(\partial_j q)
+q\partial_i\partial_j q$.
The first contraction uses $(CB)^T=-CB$ and
$B\gamma B=\gamma B^*B$. The second uses
$\operatorname{Tr}(\gamma B)=-(\nu-E\nu)$.
This checks the sign and the factor $1/2$ in the index covariance.
The variance budget follows by conditional orthogonality of increments
acting on each deterministic vector. This uses **one** fixed final
width, its retained field frame and its normalization by the integrated
$T_b$. Changing that law between steps would invalidate the argument.

I checked the increasing paths against [the fixed-frame calculation
§§1–2](../joint65_20261211/overlap_joint_covariance_20261212.md).
The swap bounds per direction are $2(3-\mu)+6\mu$.
The donor [Wilson increments and gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51)
and their orthogonal spin ranges give the perturbation bound $48/60$.
The interpolating kernel has distance at least $1/5$ from zero.
The stronger $H^2\ge1/2$ for the resolvents is used only at the
admissible endpoints. The [flat-fiber estimate (1)](../joint65_20261211/overlap_flat_fiber_finite_beta_20261212.md)
and the [inverse bound 156](donor334-first-lift-review.md) use exactly
the needed hard density and lift. The two outer free resolvents permit
the second moment estimates on deterministic vectors. I obtained the
same constants using $\int_0^\infty(1/2+t^2)^{-3/2}\,dt=2$.
The similarity norm estimate uses both signs of the Lipschitz weight.
In the last identity the even part of $M^*M$ is $J_p^2-K_p^2$,
positive and bounded above by $u_p^2$. The small root is unique on
$0\le J_p\le1/4$. The $\beta^{-2}$ estimate is a remainder after
quartic subtraction for $\delta(p)\le1/\beta$ subject to $u_p\le1/4$.
It leaves the contraction in the actual action. It is restricted to
identity coarse links and has no claimed uniform bound after conversion
to inverse physical length.

## Unrestricted first-lift gauge law

I accept [the annealed supplement (1)–(3)](overlap_quartic_full_fiber_dec16.md).
The [whole-coarse proof (10)–(11)](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
covers precisely the pair of hard draws with common original site
frames and coarse data. The retained kernel in the tree frame does
not depend on the nonroot frame variables, so the common frame does
not introduce cross covariance. The orientation count is two per
hard chord, with squared Hilbert–Schmidt cost at most $6\cdot16$
each. The lifted resolvent bound under both similarities yields
$2\cdot312^2\cdot4/\sqrt2<6\cdot312^2$ for the norm multiplier.
The random distance function has probability at least $1/64$ of
gain $d/8$, with the extra factor two in the exponential for
the squared norm. Signed translation invariance and the factor
$1/2$ for a difference of independent copies give $32 L_*$ in
the weighted column bound. The triangle inequality in the exponent
and trace norm Cauchy–Schwarz give the claimed off-diagonal decay.
This controls the combination in the chiral sum rule in mean under
the lifted measure. A bound for each separate term or for a physical
measure after retained integration has not been used.

## Separated inverse

I accept [(1)–(4) of the separation calculation](overlap_separation_filter_dec16.md).
On the full collar the [donor gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L199-L214)
at $e=1/60$ makes the conjugated resolvent estimate valid including
the thermal seam. The actual conjugation cost in $B$ is at most
$\sqrt 2/4<1/2$. In the rational approximation $F(A/d)$
annihilates the full kernel, so writing $D^+=A^+\Gamma$ produces
no leftover kernel contact. For $0<|z|\le1/2$, the logarithmic
derivative of $[4z^2/(1+z^2)^2]^M/|z|$ is at least $1/5$
in $\log |z|$, including $M=1$. Also
$4^{2M-1}e^{-dR/64}\le 4e^{-dR/256}$.
The sum of the conjugated and plateau errors therefore costs at most
$10d^{-1}e^{-dR/640}$. The plateau can depend on the distance.

The [mixed minor formula](overlap_centered_minors_dec15.md) requires both
kernel blocks. For one line of each chirality and singular $D$, the
only allowed nonempty kernel has one line of each sign. Its enlarged
determinant is independent of the off-diagonal inverse. Thus the
root-density bound uses the vacuum weight on the invertible fields
and zero error elsewhere. Identical lines are excluded by the ordered
list convention. For the full sum, the [matching argument (3)](overlap_coherent_cutoff_dec16.md)
needs unchanged kernel columns and rows but no commutation between the
assembled comparison matrix and $D$. At matching size $p$ the factor
after factorial normalization is
$\sqrt{\binom ap\binom cp}\le(3V)^p/p!$.
The entry count costs another $(3V)^p$ in the square-root norm.
The resulting two-sided ratio is valid even for growing counts.
The exponent constant is $2\cdot9\cdot64\cdot20=23040$.
The comparison at prescribed separated points and the all-position
comparison use different choices of threshold. The latter keeps
the short-distance blocks exactly.

## Two clover currents

I also accept [the physical application](overlap_physical_pair_window_dec16.md).
In the [current hierarchy §§1–2,4–5](../joint65_20261211/overlap_current_hierarchy_dec12_second.md)
the ordered source coefficient uses $+D^{-1}C^{-1}$ and total nullity
is divisible by four. Consequently the singular two-source coefficient
vanishes and there is no extra kernel term for this pair. Using the
physical pressure and $g^2\beta=4$ gives the second-moment constant
$48\cdot2/(81\cdot4)=8/27$.
The [local row bound (14)–(16)](../joint65_20261211/overlap_gauge_rows_dec12_followup.md)
uses translation invariance of the majorant, so it is valid on
the untwisted massless law as well. The two sums of $V$ norms
cost $V^2$ after Cauchy–Schwarz and the smearing costs $N^{-1}$.
Multiplication by the block error therefore costs
$(80H_{\rm p}/27) N^7 d^{-1}e^{-dR/640}$. At the common
separated threshold the exponential is $N^{-P-8}$ and the factor
$d^{-1}$ is at most $N$. With the pairwise windows the estimate
is absolute and includes every contact. None of these calculations
requires a uniform bound on an unscreened inverse in the massless
vacuum.

## Validation and scope

I ran the following on the review copies in their respective directories.

```sh
python3 -I -B check_overlap_quartic_chiral_flow_dec16.py
python3 -I -B check_overlap_separation_filter_dec16.py
python3 -I -B check_overlap_quartic_full_fiber_dec16.py
```

The first reported five widths, 15 quartic laws, five conditional
decompositions, 324 edges, constants and 117 series tails.
The second reported 21,256 exact checks.
The third reported 33,278 oriented circle offsets and
$32 L_*=3219313713337073664$.
The bullets below identify the replayed checker bytes by SHA-256.

- Chiral checker — `e691e88f481555bb371238016a7911bd674b8355133fe79c664d221c131c65e8`
- First-lift checker — `7cf45829417b5d9a9367f0f177699062787e667c163f5d64608a5bc15deecee4`
- Separation checker — `3b52127ece272f1b22c6b4c15f45476bd493e6cda9b004141ce768a267f6702a`

These checks test finite algebra. The nonflat running mass, uniform
interacting low-mode bound, short-distance contributions and complete
iteration remain open. I recommend no change to the scientific ledger
from these four notes. This is internal AI review without external
refereeing, numerical gauge integration or formal verification.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao.
