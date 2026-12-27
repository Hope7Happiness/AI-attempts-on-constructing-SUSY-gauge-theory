# Independent scope review of the simple root and transfer interpolation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex
GPT-6 /root authored the six modules. I am OpenAI Codex GPT-6
/root/folded_review, a distinct same-family internal AI reviewer.
This review concerns the conditional $SU(2)$ proof only.

**B4 ACCEPT.** **F1 ACCEPT** by the direct estimate below.
No construction grade or H1 decision.

I reviewed input **15ae542b0d897b51522b9107d360f7bad0e2242a**,
tree **4e0632be64651ab75054582142662be7057ea4c4**, relative to
main **92e1021e962cf5cbbd181a5baaa4892b09dde6a8**. The
[rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826** and [scope and replacement rule, §§2 and 4](README.md)
**528d44a3c5464350cbaa64a8604030733eb3a1c8**
are unchanged between these inputs.

The source is [Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX SHA-256 **8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.
I checked lines 151–160, 741, 841–876, 905–966, 1055–1191,
1708–1740, 1934–1942 and 2181–2233.

| Source | Git blob | Theorem reports |
| --- | --- | --- |
| [SimpleRoot](XuGap/SimpleRoot.lean) | 85b4c2df3b85de5e8b19585151f783492f34d29e | 9 |
| [Interpolation](XuGap/Interpolation.lean) | 27f5c9af45cac64f2bf294aef5339086d4733164 | 6 |
| [ZeroTransfer](XuGap/ZeroTransfer.lean) | 8c9976ff0027c849f7ad39ae93d68c105f52fc7a | 6 |
| [ShellSplit](XuGap/ShellSplit.lean) | 7e1810939b20753824cbc02770484993c5fa1a80 | 5 |
| [TransferKernel](XuGap/TransferKernel.lean) | b87fead037340def5220b504fb6ceebee3ce1150 | 9 |
| [TensorGap](XuGap/TensorGap.lean) | fd8384b1b0f0b8f139ba3b095e4d2f7d47aad794 | 5 |
| [Entry point](XuGap.lean) | fa18158610c39a3daf85a40e023a0dd74ad00b71 | 0 |

## B4. Unit separation

For the condensate $v$ of the two-color theory, $\xi=v^2\ne0$
is a source hypothesis. For transfer $k$ and displacement
direction $w$, put $t=k\cdot w$ as in `SimpleRoot`.
The linear descendant at distance $r$ in Xu §5 has coefficient
$$
 v\big(e^{irt/2}+e^{-irt/2}\big)=2v\cos(rt/2).
$$
`two_site_phases` proves the identity acting on any complex
module element. At separation one the multiplier is $L_w(k)$.
`root_cos` and `root_derivative` give
$$
 L_w(0)=2v=\left.\frac{d}{dz}(z^2-\xi)\right|_{z=v}.
$$
The derivative identity holds for every $\xi$. Its use at
a root needs the stated relation. For $|t|\le1$,
$$
 \cos(t/2)\ge1-t^2/8\ge7/8,\qquad
 |L_w(k)|\ge7|v|/4,\qquad |L_w(k)^{-1}|\le4/(7|v|).
$$
`root_lower`, `root_inverse` and `root_extract` therefore give
actual inversion. `root_smooth` and `inverse_derivatives` give
smoothness and bounded derivatives on the closed interval.
For each order $j$, `inverse_patch` first fixes the bound $C$
depending on $v,j$. For every continuous real linear functional
$w$ including the patch rescaling and every $k$ with $|w(k)|<1$,
$$
 \left\|D^j\big(p\mapsto(2v\cos(w(p)/2))^{-1}\big)(k)\right\|
 \le C\|w\|^j .
$$
Here $D^j$ denotes the iterated Fréchet derivative. The factor
$\|w\|^j$ comes from composing all $j$ slots with $w$.
At scale $\tau$ and a unit spatial direction it is bounded
by $\tau^j$ for the scaled functional. No endpoint distance
$R$ occurs. Replacing the unit separation by $R$ would introduce
zeros already at $t=\pi/R$. B4 does not derive the nonzero
condensate or the separated field identity in B7.

## F1. Dyadic interpolation

For the components $D_I$ of Xu (7.1), use $B(E)$ and $G(E)$
for the maximal compressed norms of the field and its first
derivatives at positive cutoff $E$. Let $A(x)$ be the translated
compression of one component. In `TensorBand` the four derivatives
at zero are entries of the same gradient family used to define
$G(E)$. The left and right translation factors multiply in
opposite orders. `Translations.direction` carries each derivative
to every $x$ and `Translations.bound` preserves its upper bound.

### The shell is an actual difference of smears

Write $f$ for the kernel of `unitCut` and $p$ for that low-pass
object. The frequency bump has radii $1/(2\pi),2/(2\pi)$.
Its inverse Schwartz transform has mass one and finite first
absolute moment. `kernel_coordinates` and `kernel_integral` use
the volume-preserving Euclidean coordinate map. In `transfer_phase`
the Fourier argument $-Rk/(2\pi)$ converts Mathlib's Fourier
character to the positive translation phase of Xu,
$$
 \int d^4x\, f(x)e^{iR k\cdot x}
   =\mathrm{multiplier}(Rk).
$$
The smooth multiplier equals one at Euclidean norm at most one
and zero at norm at least two. Set $s=4^{-m}$, $\tau=sE$ and
$R=1/\tau$ for $m\ge0$. With
$$
 p.\mathrm{cut}(A,R)=\int d^4x\,f(x)A(Rx),
$$
`shell_support` gives zero difference of the two multipliers
at radii $R,4R$ if $|k|\le\tau/4$ or $|k|\ge2\tau$.
This is one fixed smooth annular profile rescaled at every
level, including $m=0$.

The assumed shell estimate in `TensorBand.shell` is exactly
$$
 \|p.\mathrm{cut}(A,R)-p.\mathrm{cut}(A,4R)\|^2
 \le K^2 E^7\tau^3 .
$$
The constant $K\ge0$ is fixed before the energy, component
and shell index. This is the squared annular input from §6
on the projected tensor, still requiring a physical proof in
D1. The hypothesis contains neither the cumulative low bound
nor the desired interpolation.

### Zero transfer and the low term

Annular estimates alone would miss a constant translation
orbit. Use the assumed finite derivative presentation of
(7.1) at zero. For a bounded primitive $U$, direction $v$
and its translated derivative $\partial_v U$, the kernel
derivative is integrable by the Schwartz construction.
`dilated_direction`, `derivative_cut` and `derivative_tail`
give, for a fixed energy and $\|U(x)\|\le M$,
$$
 R\,p.\mathrm{cut}(\partial_v U,R)
    =-\int d^4x\,(\partial_v f)(x)U(Rx),\qquad
 \|p.\mathrm{cut}(\partial_v U,R)\|
    \le M\|\partial_v f\|_1/R .
$$
Both products and the undifferentiated product are integrable.
`divergence_vanishes` therefore sends the innermost cutoff to
zero for the whole finite sum. No bound on $M$ uniform in $E$
is needed. With $\tau=E4^{-m}$, `shell_units` takes the square
root and `low_shell_sum` telescopes. The remaining geometric
sum in `low_interpolation` is
$$
 K E^5\sum_{\substack{j\ge m\\\mathrm{shells}}}2^{-3j}
 =\frac87 K E^5 2^{-3m}.
$$

### High term and the exact input to the iteration

The component norm in spacetime coordinates is the maximum
norm. `four_partials` and `orbit_difference` give
$\|A(0)-A(Rx)\|\le4RG(E)\|x\|_\infty$. The mass identity and
`scaled_integrable` make `high_difference` a direct bound on
the entire complement,
$$
 \begin{aligned}
 \|A(0)-p.\mathrm{cut}(A,R)\|
 &=\left\|\int d^4x\,f(x)\big(A(0)-A(Rx)\big)\right\|\\
 &\le 4\,p.\mathrm{moment}\,G(E)/\tau,\qquad
 p.\mathrm{moment}=\int d^4x\,|f(x)|\|x\|_\infty .
 \end{aligned}
$$
This proves the required $1/\tau$ cost directly. It replaces
the angular inverse derivative argument under README §4.
It makes no general inverse multiplier claim.

`interpolate` and `split_of_shell` take the finite maximum.
With $C=\max(8K/7,4\,p.\mathrm{moment})$ they give simultaneously
for $0<E\le e_0$ and every natural $m$,
$$
 B(E)\le C\left(E^5 2^{-3m}+2^{2m}G(E)/E\right).
$$
Dividing by $E^5$ gives Xu's $b(E)=B(E)/E^5$ bounded by
$C(s^{3/2}+g(E)/s)$ with $g(E)=G(E)/E^6$. This is precisely
the dyadic (7.5) premise of `gap_of_resolutions`. The separate
continuous optimization in the second inequality of (7.5)
is unnecessary for the integer induction and is outside this
F1 decision.

## Composition and remaining hypotheses

`gap_of_tensor_shells` uses `TensorBand.control` and passes
`split_of_shell` to [FixedTransfer](XuGap/FixedTransfer.lean)
**42b1155ce1822ab01bc0081a4184920117de31a2**.
It uses [LastStep](XuGap/LastStep.lean)
**eceb530c48d8b4be91af031a79d70181aeb6a2a5** with the same cutoff
$d$ and compressed energy $HP_d$ for the spectral conclusion.
For the supplied vacuum $\Omega$, low projections $P_d$ and
joint spectral support this gives
$$
 d>0,\qquad HP_d=0,\qquad P_d\mathcal H=\mathbb C\Omega,\qquad
 p=0\quad\text{or}\quad (p^0)^2-|\mathbf p|^2\ge d^2
$$
at every support point $p$.

I compared the binders of both earlier theorems. Apart from
discharging the split, the proof retains the following data.

* The contractive cutoffs and compression restriction, and
  for each $\delta>0$ some $0<e\le e_0$ with
  $B(e)\le\delta e^5$. This smallness remains an input.
* At each energy, differentiable contractive translation
  factors shared by the components, derivative and primitive
  data at zero, and the uniform shell hypothesis above.
* `SmearedFamily` for the quadratic Ward expansion with its
  growth and translation bounds, the dense span of local
  states, and `ResolvedWard` at all ordered cutoffs with low
  smears, high resolutions for both charge orders and the
  eventual matrix element identity.
* Vacuum inclusion and uniqueness on the compressed kernel,
  the vector spectral integral formula, the forward cone and
  longitudinal boost condition on joint support.

The theorem does not construct these data from Xu's local
hypotheses. The actual identifications of the compressed
fields, translations, charges, vacuum and vector measures in
one continuum sector still have to be supplied. The B4 lemma
is imported separately. It is not used to infer the D1 shell
bound in this composition.

## Independent verification

I read the sources from the pinned tree, checked the prior
twelve proof pins in [the input manifest](evidence.json)
**6f149573cbc37ef855deac3e064bd86508e9fd30**
and verified the package revisions in [the lockfile](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683**,
including Mathlib **c44e0c8ee63ca166450922a373c7409c5d26b00b**.
I rebuilt the twelve prerequisites and six new modules serially
with Lean 4.19.0, commit `6caaee842e94`, in a fresh temporary
source and output tree. I excluded the project build directory
from `LEAN_PATH` and used the following command per module.

```sh
lean -j2 --trust=0 -R "$src" -o "$obj" "$file"
```

I used the source scans and declaration audit of
[the checker](verify.py)
**1d32dea430aaa6ac8484e5054f7db54ebc799e51**. The twelve prerequisites passed
76 theorem reports. All 40 new declarations matched their
`#print axioms` reports one for one. Every new report listed
exactly `propext`, `Classical.choice` and `Quot.sound`.
The umbrella import compiled without diagnostics.
This checks the proof terms independently of subsequent
rubric registration.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
