# Independent scope review of the finite parts at unit separation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator.
OpenAI Codex GPT-6 /root wrote the sixteen modules. I am OpenAI
Codex GPT-6 /root/heat_audit, a distinct same-family internal AI reviewer.

**B6 ACCEPT** for the conditional two-site $SU(2)$ deduction.
Input **b6c40a40de645acaf3d8a315d1b5b12132930512**, tree
**2606e144f3f8a8db72b234e4c3d76c6d54acf10b**, parent
**0d9f05203b3f9541830535dd9acb488aef6368af**.
The [rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826** and
[scope in §4](README.md) **6300b0b382118fa2850163b2fb18146c353769a7**
are unchanged. I checked [Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX lines 884–954 and 1606–1702, with 799–876, 1013–1056,
1422–1446 and 1708–1740 for context. SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | Theorem reports |
|---|---|---:|
| [FinitePart](XuGap/FinitePart.lean) | 58a5657a6a6d0efc0e6bb45bfa3c511a8ee912ac | 12 |
| [WilsonWord](XuGap/WilsonWord.lean) | b833eb24a851e22fffe7500141fe1377937a7f83 | 9 |
| [WilsonOperations](XuGap/WilsonOperations.lean) | 136fa9783d4a071c0130c3fa64ad9115f02203d3 | 6 |
| [RadialDescent](XuGap/RadialDescent.lean) | 6922052a2a91b860e6756e02eccd9b39ffef0655 | 4 |
| [AngularLift](XuGap/AngularLift.lean) | 44bf2ddc7141e6c3ef8018006800cbcad154da9a | 8 |
| [AngularTests](XuGap/AngularTests.lean) | f15574d7d5ccaf213228ceb7539bc96f6f9dda69 | 7 |
| [AngularMotion](XuGap/AngularMotion.lean) | 84702ada391885a34c77e19a12de7b8f15d6fbd1 | 3 |
| [BoostSelection](XuGap/BoostSelection.lean) | a9a8d2b2c57343f4e209788e90d539daeb4ae7a3 | 3 |
| [DottedSpin](XuGap/DottedSpin.lean) | b9218a9e3068ab8dbe8fb7bca8b100557ae9078a | 4 |
| [PointSelection](XuGap/PointSelection.lean) | 9169d2a2f4616196cf48ed27f2aa15af188ab266 | 2 |
| [DirectionalMatch](XuGap/DirectionalMatch.lean) | 1f45ad0d3f24bbb69a5c8df319ecc2f0b63543f3 | 3 |
| [UnitPrimitive](XuGap/UnitPrimitive.lean) | 8025f4fab21b56d3b8275436098e3605c4ec2a8a | 7 |
| [UnitSeparation](XuGap/UnitSeparation.lean) | b66a118a2c25bbd55fa920131ca6e466dfc3c681 | 3 |
| [CollisionDescent](XuGap/CollisionDescent.lean) | e34eeb34b9002a3cd0f2f2fd6948f767705a9a3f | 3 |
| [TwoSiteWeights](XuGap/TwoSiteWeights.lean) | 04bbab5bc0a09ef996de48f7c36f35b44691a988 | 3 |
| [Initial](XuGap/Initial.lean) | 0ff97cf0d6883f3370d60377105aaabd46693239 | 2 |
| [Entry point](XuGap.lean) | 3a4d6320132282aaf763581db2809dff0d69f84c | imports |

## 1. One extension and the inward integral

For $t=-\log r$, convergent complex functions at $+\infty$ form a
subspace. The ordinary limit is linear there by uniqueness.
`exists_extension` extends it algebraically to all scalar functions.
Write $F$ for that extension. For a vector family $x$, the definition
of a value $v$ requires $F(l\circ x)=l(v)$ for every continuous complex
linear functional $l$. Dual separation gives uniqueness. A finite sum
of scalar functions times fixed vectors plus a norm-convergent remainder
has such a value. This also proves independence of the presentation
for fixed $F$. No continuity of $F$ or canonical choice on divergent
coefficients is required.

For a Wilson word $A$ with coefficients $c_i$, point fields $O_i$
and remainder $\mathcal R$, the assumptions are interval integrability
up to every finite $t\ge0$, strong measurability almost everywhere
of the remainder and eventual norm bound $C e^{-\delta t}$ with
$\delta>0$. Splitting at the nonnegative start of that bound proves
both decay and integrability of the tail. In the weighted Banach space,
$$
 \operatorname{FP}\int_0^t A(u)\,du
 =\sum_{\substack{i\\\mathrm{Wilson\ coefficients}}}
   F\left(t\mapsto\int_0^t c_i(u)\,du\right)O_i
   +\int_0^\infty\mathcal R(u)\,du .
$$
The indefinite integrals include the whole interval starting at zero.
Only the remainder needs an ordinary integral to infinity.
The maps $p,q$ representing $\partial_n$ and the odd action are
continuous between the supplied weighted spaces. For the two radial
primitives $V,Z'$ the separated input is $U'=-(pV+qZ')$ in $t$.
The fundamental theorem of calculus gives
$$
 U(0)=U(t)+p\int_0^t V(u)\,du+q\int_0^t Z'(u)\,du .
$$
The finite part of this equality is `unit_from_ray`. Thus both
radial signs are positive and $U(0)$ here is Xu's $U_n(1)$.

## 2. Angular evaluation

In `AngularExpansion`, $A,B$ are finite-dimensional Hilbert spaces
of dual scalar and one-form modes and $d:B\to A$ is transposed
differentiation. Evaluation of the mean-zero part, $\mathrm{ev}(w)$,
has integral zero against the given probability. The arc hypothesis
joins any two evaluations by a differentiable curve with derivative
in the range of $d$. A linear functional killing that range is
constant on evaluations, hence zero there by integration. Applying
this to the orthogonal residual proves
$$
 \mathrm{ev}(w)\in\operatorname{ran}d,\qquad
 d(\mathrm{lift}(w))=\mathrm{ev}(w),\qquad
 \mathrm{lift}(w)\in(\ker d)^\perp .
$$
Orthogonal decomposition proves existence and uniqueness of this
lift. Surjectivity on unused modes is unnecessary.

For a one-form action $T$, assume $dT=Rd$, $dT^*=R'd$ and
$R\,\mathrm{ev}(w)=\mathrm{ev}(w)$ for the supplied scalar actions
$R,R'$. Then $T^*$ preserves $\ker d$. Hence $T$ preserves its
orthogonal complement and fixes the lift by uniqueness. This works
for nonunitary boosts. Covariance of each local second-primitive
coefficient under $T$, with factor $e^{2t}$ at rapidity $t$, and
its even parity are inputs. Applying this fixed lift gives the
weight and parity of the angular primitive.

The finite harmonic realization, differentiated test identity,
transfer of the two actions to separating probes and tested
remainder convergence are supplied. `angular_remainder` gives
a sufficient estimate from an angular integral with a uniform
exponential bound. The actual Euclidean test integrals have to be
realized. The proof takes no derivative of a small remainder.
Applying $F$ to the tested motion at the lift gives the directional
component minus the mean as a gradient plus a $q$-variation.
`match_ray` identifies the finite local sums on the spatial ray
eventually. It imposes no equality on the remainders.

## 3. The point primitive and the shared gradient

The reference scalar identity $\Phi_0-\xi 1=qY$ uses the same $F$.
`project_root` uses the supplied source and target projections
intertwining $q$ and the frame action fixing the scalar difference. The dotted
representation data split the projected field into a common linear
column in $z$ of Casimir $3/4$ and finitely many components of
Casimir $(k+3/2)(k+5/2)$ for natural $k$. Commutation with frame
rotation preserves the latter spectrum in $Y_>$. In Lean `High`
means precisely this finite spectral condition. Its interpretation
on odd left scalars requires the given physical representation.

Passing the separated mean descent through $F$ gives
$qU_{0,\alpha+}=\partial_{\alpha+}\Phi_0$. The derivative kills
$1$ and commutes with $q$. Both entries of
$U_{0,\alpha+}-\partial_{\alpha+}Y$ are closed and have the
supplied nonzero Cartan weights. The
[B5 collision theorem](XuGap/RotationCollision.lean)
**c503810a27de4d0fb18a4714b99f382ce8a697fb** gives their
primitives before contraction with $u$.

The contracted mean and $Y$ are assumed odd of weights $3/2,1/2$.
The derivative along $n$ is even and increases weight by one.
Thus the contracted difference $qX$ is odd of weight $3/2$.
For the point boost action at rapidity $t$,
$$
 q(\mathrm{act}(t)X)=e^{t/2}\mathrm{act}(t)(qX)=e^{2t}qX .
$$
On the assumed finite exponential decomposition each unwanted weight
$k\ne2$ is removed by
$$
 X\longmapsto\frac{\mathrm{act}(1)X-e^kX}{e^2-e^k}.
$$
This preserves $qX$. Averaging the result with its parity transform
preserves both the weight and charge image. The existence of an
even weight-two point primitive is therefore derived.

At fixed $w$, `UnitGradient.gradient` adds the fundamental column,
the angular first primitive at the same lift and the integrated radial
first primitive. Eventual linearity of the tested angular inputs and
linearity of the radial fields on $t\ge0$ give one complex linear
map on the whole dotted space before the derivative. Use the same
`UnitGradient` and $F$ when varying the frame. The theorem does not
construct a family of physical frames.

## 4. Locality and the precise conclusion

For site labels $0,1$ and displacements $d_i$, the radial word has ordered terms
$$
 b_0 S_1+S_0 b_1+a_{0,d_0}a_{1,n}-a_{0,n}a_{1,d_1}.
$$
Here $b_i=b_{i,d_i n}$ and the displacements are included.
The supplied factors have weights $2,0,1/2,3/2$ for
$b,S,a_d,a_n$ and parities even, even, odd, odd. Bilinear covariance
and fixed support give even parity, weight two and locality of the
whole word. Every continuous locality test annihilating the radial
word annihilates its integrated finite part by `WilsonWord.kernel`.
The same argument with the parity and boost differences preserves
the two eigenvalues. The two point primitives require local embeddings
intertwining these actions. The derivative and charge embeddings are
required on the indicated finite lists. The two-site factorization
at each radius is supplied by `hm`.

Adding the collision, angular and integrated radial primitives gives
`CollisionDescent.initial`,
$$
 U_n(1)=\partial_n K_w(z)+q Z_{w,n}+\partial_n Y_>(z,z').
$$
$Z_{w,n}$ is even, of boost weight two and local relative to the
given tests. `UnitGradient.locality` separately requires locality of
its three inputs. The energy estimates apply a supplied polynomial
bound on cutoff map norms. Realizing these maps, separated commutator
tests, the point representation and the spacelike Wilson data on the
common physical domain remains necessary. The angular and inward
motion assumptions concern separated words. They do not posit this
unit identity. B7 must still supply the corresponding field operations,
remove the linear fluctuations and derive the outward transfer
identity. This review makes no H1 or lattice construction decision.

## 5. Independent controls

I verified the source hashes, dependency chain through
[PointMultiplet](XuGap/PointMultiplet.lean)
**8ff707af8cc3d81f9325ac9710ad7941c6df2760**, entry-point import and all nine package
revisions under [the manifest](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683**. I used the
[verifier](verify.py) **1d32dea430aaa6ac8484e5054f7db54ebc799e51**
for the forbidden-token checks and compared all 79 declarations to
the existing compiler reports. The only reported axioms were
`propext`, `Classical.choice` and `Quot.sound`. The clean Lean
replay is separate from this source and report review.

In exact rational tests I checked 2,400 nonunitary stabilizers
of full-row-rank $2$ by $3$ maps. Adding a kernel-valued map
preserving $dT=Rd$ but breaking adjoint invariance moved the lift
in all 2,400 cases. At rapidity $2\log 2$, 5,120 projection checks
on subsets of ten weights spaced by $1/2$ from $-2$ through $5/2$
agreed. On 3,125 affine-plus-exponential radial examples the common
extension passed throughout. Reversing the two inward signs failed
2,600 times and changing the extension on the first primitive alone
failed 2,500 times.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
