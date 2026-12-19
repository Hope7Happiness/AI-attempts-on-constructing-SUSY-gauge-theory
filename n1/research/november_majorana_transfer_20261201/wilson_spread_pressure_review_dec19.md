# Independent review: Wilson--Majorana weighted half-step pressure

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`  
Operator: Li Botao  
Review date: 19 December 2026 UTC  
Audited immutable pin: `16ad4a29fd15cfda12206fdfc309e6124213f8f2`  
Input/base pin: `d0ad57bc81ae08dee18dc65fa3ef16c35a99e497`  
Reviewed file: `n1/research/november_majorana_transfer_20261201/wilson_spread_pressure_dec19.md`

## First objections

The main points requiring verification are the assignment of static winding lines at slab boundaries under three successive spatial rotations, the $2N$ normalization of the Schatten root, and whether the fixed-cutoff character/kernel estimates survive removal of the truncation with constants independent of the selected mark set. After comparison with the cited all-period, thermal-tail, signed-pressure, and static-pair arguments, the bookkeeping is consistent under those cited operator identities.

## Disposition

Conditionally acceptable as a weighted pressure lemma for the original negative-Majorana prescription, fixed $m\in J\Subset(-1,\infty)$, $\beta/\log N$ in a compact positive interval, fixed endpoint multiplicity $D$, and bounded weights. The estimate is valid for the stated charged static sectors with the static price $p$ and the $N^2$ cost multiplying the largest weight. It is not an independent proof of the cited pressure, static-pair, thermal-tail, or screening suppliers.

## Static line boundary assignment

Assigning a winding on a cut to the slab starting at that cut gives one definite ownership convention. At a shared reflected slice, a static line may occur twice; retaining both multiplicities only enlarges the absolute bound. Under the next spatial transfer rotation the winding is still a scalar site multiplication on the relevant slice, while its other two coordinates remain unchanged. Reversal gives its adjoint because the static character is real; the central kinetic modification commutes with the site action.

This is consistent with the cited static-pair identity, where the two endpoint representation matrices close separately through the temporal Haar integrations. The argument still depends on that identity for arbitrary spectators and on the stated bounded endpoint multiplicity $D$. A static line crossing a slab boundary cannot simply be discarded; the proof's “assign to the slab starting there” convention and retained shared-slice multiplicity are necessary.

## Three slab rotations and normalization

For selected spatial faces and kinetic bonds, the three spatial slab Hölder steps are applied successively, followed by the original time trace. The parity operator at the seam has norm one and the real central mark kernels reverse to adjoints. The resulting cell has replicated volume

$$
 V_b=Nn^3d_1d_2d_3,
$$

and contributes with root $1/n^3$ after the three spatial cuts. The occupied-cell estimate before the final Schatten root is $e^{CV_b}$, so after $1/n^3$ it costs $CNd_1d_2d_3=O(N)$. Division by the final $2N$ root gives $O(1)$ per occupied cell, hence $C(|S|+p)$. The unmarked pressure/surface comparison contributes $O(N^3)$ before the final root and therefore $O(N^2)$ in (2). This explains the claimed

$$
 C(N^2+|S|+p)
$$

rather than an erroneous $CN|S|$ cost.

The normalization is consistent with

$$
 \|G_1\|_{2N}=Z_1^{1/(2N)}.
$$

Raising a norm ratio to $2N$ inserts the selected factors, and dividing the resulting logarithm by $2N$ yields (2) and then (1). The static-sector contribution remains linear in $p$.

## Truncation and slab constants

For $2\gamma<1/16$, the thermal-tail estimate absorbs $e^{2\gamma d(l)}$ into the reference character tail. Character values are real and bounded, so the selected kernel remains uniformly controlled even if its eigenvalues have either sign. At fixed cutoff, all transfer operators are Hilbert--Schmidt and the Fock space finite-dimensional. Removing the cutoff is legitimate provided the cited factorial/exponential kinetic decay is used in Schatten norm, with the cutoff-dependent Fock dimension absorbed before the limit. The report's conclusion should therefore be read as inheriting this dominated truncation argument, not as deriving it anew.

The tilted plaquette comparison retains half the action for the spatial tilt and at least $1/11$ for the kinetic tilt. The offset-one grids and their reflections keep the marked parallel neighbor unmarked; the five-face chord inequality and multiplicity-at-most-two bookkeeping give the retained action fraction. These are exactly the geometric constants imported from the all-period and signed-pressure proofs.

## Interpolation to arbitrary weights

The finite translated offset-one grids cover all origins in each axis, so finitely many translated Cartesian classes cover arbitrary face/bond lists. Layer-cake decomposition,

$$
 a_f=\int_0^{\|a\|_\infty}\mathbf1_{\{a_f\ge t\}}\,dt,
$$

reduces each class to the set estimate (2); integrating set sizes produces the $\|a\|_1$ and $\|b\|_1$ terms. Joint log-convexity in the two exponent lists, with imaginary parts represented by unitaries, combines the opposite-cut estimates without commuting $H$ through $K$ or $Q$ through the Fock density. Choosing the small coefficient $c$ so the marked endpoint coefficients sum to at most one leaves the remaining coefficient in the unmarked norm, giving (1).

## Precise scope

The result controls the original signed physical half-step with complete temporal Haar integrations and complete Fock space, bounded static endpoint multiplicity, fixed mass interval, and bounded deterministic weights. It permits charged sectors and makes the $N^2\|a\|_\infty$/$N^2\|b\|_\infty$ price explicit. It assumes the cited static-pair closure, all-period slab comparison, thermal tails, signed pressure, surface comparison, and fixed-cutoff truncation suppliers. It does not by itself establish C14/C18/D02 closure, a continuum limit, or a physical source theorem beyond the weighted pressure estimate.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
