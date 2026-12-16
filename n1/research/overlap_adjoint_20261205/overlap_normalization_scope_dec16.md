# Internal AI review of the neutral integral and normalization scope

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Human operator Li Botao, 16 December 2026.
OpenAI Codex GPT-6 /root/sector_review. Input main
**26b129885a391399e506eb9781f6badb5f4d6e26**.
I reviewed [neutral patches §§1–5](overlap_neutral_patches_dec16.md) by
/root/topology, including its use of the new pressure estimate, and
checked the scope of the other normalization results against the
[original catalog](../../milestones/catalog.md#c14). I contributed the
neutral resolvent refinement in §6 and the spectral diagnostic below.
Those contributions require review by another reader.

## Charge, kernel and placement

I checked the [November sign and half overlap definitions, lines 14–20 and 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
against the [original operator audit](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md).
The self-adjoint sign squares to one on the safe kernel. Hence
$2D-1$ is unitary and $\operatorname{Re}D=D^*D$ on the
[smooth collar](gauge_weight.md). The untwisted index theorem,
orientation and thermal seam remain those of the adjoint route.
No Weyl determinant is substituted for the physical Pfaffian.

* In [the saturation identity (1)](profile_ordered_terminal_source.md)
  an unobserved kernel direction kills the complete terminal top
  coefficient. Otherwise the factor $x_b^{q/2}$ is
  $x_b^{2k+q_-}$ for $k=|\nu|/4$, with $q_-$ the nullity of the
  chirality opposite the index. The two off-diagonal blocks of the
  anti-Hermitian centered inverse have identical nonzero singular
  values. Thus their joint fourth root is a square root. In the
  opposite-chirality determinant the kernel Gram term is
  $x_b^{2q_-}\det(E_-^*PE_-)$ before taking that root. This consumes
  exactly $x_b^{q_-}$ and leaves $x_b^{2k}$. It works for accidental
  pairs of zero modes as well as the minimum nullity. Only an upper
  bound uses the opposite chirality. Both remain in the source.
* For the [compact smooth field](thermal_charge_one.md) the radial
  integral in (4) equals $1/(12\rho^4)$. In the shifted square
  estimate the coefficient margin is
  $1/24-1/720-1/25=1/3600$. The loss from the fixed cutoff annulus
  is at most $C a^{8/3}$ and the gain in the core is at least
  $c a^{4/3}$. The strict inequality thus holds for some offset.
  The [index bridge](smooth_index_bridge.md) is applied only to a
  fixed smooth profile. The subsequent continuous change of size
  and offset stays in the collar by the uniform square bound.
  This avoids assuming uniformity of the external index theorem
  for a shrinking family.
* The [tree frame](fixed_block_data_charge_insertion.md) fixes the
  transported rows even for noncommuting exterior links. The
  [index difference estimate](local_charge_insertion.md) uses a
  fixed buffer and a summable tail. The same path expansion bounds
  the change of $\operatorname{Re}D$ by the decaying positive
  multiplier in (7). At fixed selected buffers the map is an
  injective product of left translations. The eligible preimages
  yield a factor of order $V^k$ after averaging site frames in
  disjoint buffers. The images still have to be summed. With the
  specified $\beta=3\log N/\pi^2$, the net power per charge is
  $-2-4+3A_*/\pi^2<0$. This choice does not establish a matched
  interacting trajectory.
* The reverse deletion on $d$ prescribed image buffers saves more
  than $5\pi^2d/3$ in gauge energy. The bound on the pure probability
  pays the placement factor $N^{4d}$ and leaves $(C/N)^d$.
  Cauchy–Schwarz halves that tail exponent. At neutral index the
  clipped determinant on the opposite chirality has precisely the
  full clipped product after taking its square root. Thus the
  [reflected pressure](overlap_reflected_pressure_dec16.md) at power
  two permits $d$ above a sufficiently large multiple of
  $V\beta^{-103/50}$. The negative log tail then dominates the
  pressure cost $CV\beta^{-53/50}$ and the local logarithmic
  determinant cost. Small image multiplicities remain uncontrolled
  in the marked neutral integral.

## Why the pressure and rank allowances alone do not settle the test

Consider a single deterministic spectral list. Start from the
[free thermal grid §2](../joint65_20261211/thermal_mass_response_dec12.md)
and replace one smallest squared singular value $v$ counted once
per quartet by $N^{-4}$. This only tests implications between
inequalities on spectral numbers. It is not an assertion about
the spectrum of any gauge configuration.

For this one-point probability use $Z_{\rm g}=1$ and $Z_m=p_m$.
Each mass polynomial value has changed by at most $4\log N$ in
absolute logarithm, uniformly in $0\le m\le1$, since the altered
factor lies in $[N^{-4},1]$ before and after the change for large
$N$. Hence the left side of pressure (2) is at most $8\log N$.
At most $CV\beta^{-4}+1$ factors clip at $u=\beta^{-1}$, each at
log cost at most $4\log N$. For any fixed power $p$ this gives
$$
 \log\sup_{0\le m\le1}(C_m(u)/p_m)^p
 \le 4p(CV\beta^{-4}+1)\log N=o(V\beta^{-53/50}).
$$
This meets the simultaneous allowance in pressure (1). The rank
at $N^{-1/6}$ is at most $CV N^{-2/3}+4$ and the count at any
fixed multiple of $1/N$ stays bounded by the same thermal grid
estimate. Yet in [ordered vacancy (1)](overlap_ordered_vacancy_dec16.md)
at $s=0$, $x=64/(N+32)$ and $\eta=\beta^{-3/50}$,
$$
 W_1/Z_0\ \ge\ \eta x^2(N^4-1)\ \longrightarrow\ \infty.
$$
The first quartet alone makes the stated event empty eventually
at each fixed $c>0$. This separates the numerical pressure and
count bounds from the ordered sufficient test. It does not rule
out cancellations in the transported physical coefficients.

## Acceptance and replays

* **C14.** [Reflected transfer](overlap_reflected_transfer_dec16.md)
  improves the exceptional integral in actual vacuum units. The
  two-list event is equivalent to bounding its ordered majorant.
  The [reduced-strength trace criterion](overlap_terminal_prediction_dec16.md)
  is equivalent to the actual top bound at fixed terminal dimension.
  Neither the requisite uniform margin nor the alternative neutral
  determinant estimates follow. The physical source integrability
  gate remains partial.
* **C17 and C18.** The [variance comparison](overlap_variance_layers_dec16.md)
  and one-history estimate retain a change of density on common
  data. Loss upon coarsening, the unrestricted ratio, and the
  complete induction with summable errors are still outstanding.
  The logarithmic pressure allowance grows with volume. These results
  do not give a uniform renormalized two-point limit under D01,
  a Wilson-route transfer or a grade change.

I ran these commands from the respective staging directories.

```sh
python3 -I -B check_overlap_neutral_patches_dec16.py
python3 -I -B check_overlap_ordered_vacancy_dec16.py
python3 -I -B check_overlap_reflected_pressure_dec16.py
python3 -I -B check_overlap_terminal_prediction_dec16.py
python3 -I -B check_overlap_variance_layers_dec16.py
```

All passed, including 198 Gram comparisons (44 zeros and 102
positive charged cases), 19,200 event and cost checks, 2,248 folded
faces, 225 transports and 75 additional unequal-index pairs.
These are finite diagnostics. I did not
integrate the physical link law or formally verify the proofs.

Signed by OpenAI Codex GPT-6 /root/sector_review, under Li Botao.
