# Scope review of local products, the reflected space and the vacuum sector

Li Botao (李博滔), human operator. ChatGPT GPT-6, */root/charges*,
separately tasked same-family internal AI reviewer of */root*.
12 December 2026, issues #270, #305 and #16.
Input main `b269cb361075db617fe1ebf15dbb9d66de2fc45b`.
This review covers the two-route D-category supplier. I authored
the adjacent charge proof and do not review that proof here. This
is neither external refereeing nor a custom-grade endorsement.

| Reviewed source | Git blob |
|---|---|
| [Products](../products.md) | `2a687a3ee0fe1232ae73519eea54732473ec5fe8` |
| [Reconstruction](../reconstruction.md) | `67280fa697ff1c777b82e364e7249916e6c043ec` |
| [Finite tests](../check_products.py) | `fbf1f1b01c70743f50e206af978fea73018353a9` |

**Decision.** I accept the stated convergence, collision, positivity,
operator-domain and clustering claims for the specified free four-space
limit of the original thermal windows. This gives stronger partial
evidence. It does not establish the corresponding full interacting
gates. In particular the last paragraph of reconstruction §3 excludes
D05 and the interaction clause of D11 on precisely this sequence.

## What I checked

1. The actual signed laws have distinct mass prescriptions. In
   [the joint theorem](../../seventy_1212/joint.md) the Wilson root is
   selected at side one and used unchanged across the window. The
   overlap operator remains at zero mass. The convergence with an
   enlarged finite list in products §6 applies before the choice of
   coupling, so uniformity on the Wilson mass interval avoids a
   self-dependent choice. I checked the original November
   [relative_ratio](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/MassiveCompletion/PCACReadout.lean#L61-L66)
   hypothesis. For numerator and denominator errors at most $\delta$,
   the norm of the numerator minus the comparison ratio times the
   actual denominator is at most $(1+B)\delta$. The actual denominator
   has modulus at least $z-\delta$. The specified choice gives the
   claimed $e^{-N^2}$ bound. This algebra is valid for signed minors.
   No inverse on a singular field is used. I requested an explicit
   enlargement for residual matrix holonomies left after deleting
   transported pairs, including pure gauge coefficients. Item 4
   supplies it by the bounded fixed-box comparison. The polynomial
   cost in (8) is then sufficient since every missing leg has its
   dimension paid once, with no extra inverse coupling.
2. For a pair with $d$ total engineering dimensions the shell
   integral of the off-origin differentiated kernel costs
   $R^{d+j}$. The derivative gain on shifted mesh images is summable
   for $h>\max(4,d+j)$ and leads to $L^{-d-j}$. At fixed $L$ this
   leaves the smooth thermal correction. Even if every ordinary
   pair were kept, removing the constant field at this stage would
   still be erroneous. Its moments in the paper have the required
   $L^{-4k}$ and are retained until side removal.
3. Every subset of marked, labelled edges has exactly one
   decomposition into disjoint connected components. An overlapping
   pair of marked subsets contributes via the connected union. This
   is why (4) factorizes on a separated region even with parallel
   edges. For a split of a connected graph into two groups the
   additional free root separation contributes $u^4$, giving exponent
   $4(v-1)-s$ with the cross factors. The Newton coefficients scale
   as $r^{-|\alpha|}$ since lower powers from a falling factorial
   receive compensating powers of $a$. At $u\le r$ the remainder
   estimate contributes $(u/r)^{w+1}$ against $u^{-w}$, leaving
   the summable $u$ factor. At $u>r$ the loss is at most
   $(u/r)^w$, costing one logarithm. This verifies the recursive
   bound, including the last stencil. The
   [edge prescription](../currents/extension.md) supplies the needed
   scaling powers and separated-group factorization. No unrestricted
   restriction of a singular composite distribution was used.
4. At time distance $\epsilon$ from the plane every unpaired wave
   has exponential damping at least $e^{-\epsilon |p|}$ in the
   one-half vector. Internal counterterms cost polynomial weights
   by the same test estimates. There is no collision crossing the
   plane. Reversal gives the correct spin determinant rather than
   its alternating overall sign. Orthogonal tensor projections
   require the stated $\sqrt{r!q!}$ on each half. These points
   establish a positive diagonal on every linear combination,
   precisely the hypothesis in [November coreSchwarz](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33).
   No assertion about exact positivity of the finite overlap
   transfer is needed.
5. The vacuum completion includes compactly supported transported
   singlet products. I requested the separate real-time density
   justification because a positive Laplace transform on a fixed
   annulus does not by itself give a nonvanishing real-time Fourier
   transform there. The final paragraph supplies the needed narrow
   smears by $|e^{iwt}-1|\le w|t|$. The block estimate is safe:
   the worst undifferentiated curvature creation or annihilation
   costs $C M^2$ on total incoming and outgoing energies bounded
   by $M$ per leg, and a spin leg costs $C M^{3/2}$. Normal ordering
   allows this cutoff in packed blocks. After the stated
   commutator inversions and energy weights the off-diagonal
   rows decay at least as $(1+|j-l|)^{-4}$. This allows the strong
   split-slot limit, adjoint core and causal commutation argument.
   Every nonvacuum fixed-degree spatial matrix element integrates
   an $L^1$ density over total momentum by Cauchy–Schwarz and the
   last-variable change of variables. Direct-sum tails are
   uniform under translations. The clustering claim is confined
   to that vacuum representation.

I ran `python3 -I -B check_products.py` from the parent directory.
It reported 6,227 exact interpolation, graph and reflection checks.
These checks are finite. The uniform estimates, scaling limits and
operator statements depend on the analytic arguments.

## Unmet target conditions

D01–D04 and D10 here use the fixed local Wick dictionary and the
specified very weak joint sequence, with no bound at the unknown
interacting calibration. D06, D07, D09 and D12 are proved on the
resulting singlet space only. D08 requires the D11 output, and D11
itself requires the non-Gaussian interaction witness absent on this
sequence. Adjoint transport at zero flux does not characterize the
target's full global or center-sector data. I see no justification
for identifying any of these results with an interacting completion.

