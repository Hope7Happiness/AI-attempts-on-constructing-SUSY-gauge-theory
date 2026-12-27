# Independent scope review of the two-site transfer identity

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator.
OpenAI Codex GPT-6 /root wrote the thirteen new modules. I am
OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family internal
AI reviewer. I also reviewed the [B6 finite parts](formal_finite_review_dec27.md)
**61148e8b6461055b8e3576f3f30b387d88a293db**.

**B7 ACCEPT** for the conditional two-site $SU(2)$ deduction.
Input **5468978dda198b6833a68a355bcc4b7df047a450**, tree
**32044a68a614cb9687fbac202c1b189e9f622b01**, parent
**8e185752a17cdf53740f5d277fb5f648d1a7b234**.
The [rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826** and
[scope in §4](README.md) **a9aab27b20d0c465676068fa3529c3235f6e2496**
are unchanged. I checked [Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX lines 789–954 and 1606–1702, with 699–745, 1009–1055,
1422–1440 and 1706–1767 for context. SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | Theorem reports |
|---|---|---:|
| [PairedDescent](XuGap/PairedDescent.lean) | 7b8e5d3b015e66da5e5e60220954642c90c9c8f9 | 5 |
| [SeparatedSite](XuGap/SeparatedSite.lean) | 55394285100dcc3dc8a37b35b07a8247d08767d8 | 4 |
| [RelativeMotion](XuGap/RelativeMotion.lean) | 09cdc142bc96f439df2aa0af30524bd240ff828c | 4 |
| [DirectionalSite](XuGap/DirectionalSite.lean) | 0930d8d12c7a98f1ee481a73684f57769f1f7165 | 4 |
| [TestMotion](XuGap/TestMotion.lean) | ad46d047eb3f8849df7cbbf87ad4ce8ee0c0dbdf | 3 |
| [SmearedPair](XuGap/SmearedPair.lean) | 8a06de985f06aab7b59c76f2c05896917cd23a23 | 4 |
| [MotionLimit](XuGap/MotionLimit.lean) | 95e2176342d5a72ceac43f1f744bd763c32fb394 | 4 |
| [InnerMotion](XuGap/InnerMotion.lean) | df0bdb34d6a0aa555ea1cbf77f59775197b809bf | 4 |
| [OffsetTransfer](XuGap/OffsetTransfer.lean) | 3a7c73fecfbd720e44180664274b92a14c1db008 | 4 |
| [RootTest](XuGap/RootTest.lean) | 6262758747a2402cc15fb1d9b3dc0c9d94d6819e | 4 |
| [RayGradient](XuGap/RayGradient.lean) | f0f571f9bb738fa70d6101ca60ec434fd653c3d1 | 3 |
| [TransferIdentity](XuGap/TransferIdentity.lean) | cdb26599c3bf17c8462e1988b60998ece55870dc | 3 |
| [MainIdentity](XuGap/MainIdentity.lean) | e88029e72fcdb2038eba601cf1c7e0b8bd36a2e6 | 1 |
| [Entry point](XuGap.lean) | cd920e290ed3db56ecfd6e68fd8e3e98cdfb4a99 | imports |
| [Build configuration](lakefile.toml) | 47590324cddc73fb863e483b5ff92204cc837b64 | library |

## 1. Descent on the common domain

[GradedVariation](XuGap/GradedVariation.lean)
**c0afdf9dbf882f65d2700f4b369f39c2835ddb2a**
uses $\partial_\mu X=i[P_\mu,X]$. For the physical dotted
charge $\bar Q_-$, the pair differential of PairedDescent is
$$
 (X,Y)\longmapsto e^{i\pi/4}(\bar Q_-X-Y\bar Q_-,\ X\bar Q_- - \bar Q_-Y).
$$
Swap gives the parity sign on $(X,X)$ and $(X,-X)$. Their first
components after variation are the rotated commutator and
anticommutator, respectively. The second components have the
new parity. The two odd phases multiply to $i$, giving the mixed
action $2\partial_{\alpha\dot\beta}$. Projection to the first
component preserves the order of products.

The finite-list descent, split and simultaneous displacement use
[ChiralRootDescent](../../../lean/ChiralRootDescent.lean)
**9d1b809332df630f25d8606a28280784f4fecebf**.
For a Ferrara–Zumino multiplet with the special curl input,
[CurlPrimitive](XuGap/CurlPrimitive.lean)
**60a10c0c89aa5bebee05a97aa231cedd21488a0d**
gives the full ordered curl. Lean indices $0,1$ denote $+,-$.
For rotated minus and plus actions $q,q'$ and anomaly coefficient
$c_X\ne0$, the one-form is $a_\mu=-q'J_\mu/(2c_X)$. In the contraction of the two-form, the displacement
$w$ comes first and the retained direction $n$ second. Thus at
each site, writing $a=a_n$, $e=a_w$, $b=b_{wn}$,
$$
 qS=0,\qquad qa=\partial_n S,\qquad qe=\partial_w S,\qquad
 \partial_w a=\partial_n e+qb .
$$
This constructs the single-site input on domain endomorphisms by
`FZ.site`. The subsequent smear families require these identities
at their sites. Physical realization of an entire family is a
separate input.

## 2. Opposite displacements

For $\sigma=S-v\mathbf 1$ the same identities hold after centering.
At $x=X+rw/2$, $y=X-rw/2$ the split gives
$$
 U_n=v(a_x+a_y)+W_r,\qquad W_r=a_x\sigma_y+\sigma_x a_y .
$$
For equal velocities the odd terms of the second primitive are
$e_xa_y-a_xe_y$. For motion of $y$ alone,
$$
 \partial_n(\sigma_x e_y)+q(\sigma_x b_y-a_xe_y)
 =a_x\partial_w S_y+\sigma_x\partial_w a_y .
$$
Subtract twice this identity from simultaneous motion and multiply
by $r/2$. This gives
$$
 \begin{aligned}
 N_r&=\tfrac r2(e_x\sigma_y-\sigma_xe_y),\\
 M_r&=\tfrac r2(b_x\sigma_y-\sigma_x b_y+e_xa_y+a_xe_y),\\
 q(e_xa_y+a_xe_y)
 &= (\partial_w S_x)a_y-e_x\partial_n S_y
    +(\partial_n S_x)e_y-a_x\partial_w S_y .
 \end{aligned}
$$
The two center derivatives in the last line cancel those in
$\partial_n N_r$ after the same scaling. The other terms give the
opposite velocities on $S$. Both $b$ factors multiply fluctuations.
No odd operators have been permuted.

## 3. Two radial limits

`TestOrbit` assumes differentiable test translations and their
infinitesimal covariance. Only the two tested ordered products
in $W$ require continuous real bilinear maps on the smear space.
Differentiating the test at negative displacement supplies the
minus. Composition with $t\mapsto e^t/2$ supplies $r/2$ once.
`SmearedPair.tested` uses intertwining on the two ordered words
of $N$ and four of $M$. Write $p,q$ for the continuous complex
linear maps from the weighted primitive space $E$ to the readout
space $H$ representing the center derivative and odd variation.
The result is the actual derivative
$$
  \frac{d}{dt}W_{e^t}=p N_{e^t}+q M_{e^t}.
$$
[RadialDescent](XuGap/RadialDescent.lean)
**6922052a2a91b860e6756e02eccd9b39ffef0655**
integrates the smear identity. On $(0,\log R]$ for $R\ge1$,
`RayLimit` supplies strong measurability almost everywhere, a
common integrable majorant for the norms and pointwise convergence
in $E$. Dominated convergence passes both integrals to the limit.
The unit descendant, the two singletons at unit separation and
$W_R$ have supplied limits in $H$. Hence
$$
 v(a_{X+w/2}+a_{X-w/2})=
 U_n(1)+p\int_1^R N_r\,\frac{dr}{r}
       +q\int_1^R M_r\,\frac{dr}{r}-W_R .
$$
At $R=1$ this recovers the split exactly.

Inside unit separation use zero subtraction, $t=-\log r$
and the derivative of $-U_n(e^{-t})$. For each finite $b\ge0$
the point limit gives $U_n(1)$ as $U_n(e^{-b})$ plus both
integrated primitives with positive signs. Only then apply the
common finite part. This replaces the inward point derivative
hypothesis of [Initial](XuGap/Initial.lean)
**0ff97cf0d6883f3370d60377105aaabd46693239**.
`CollisionDescent.main_identity` uses the B6 directional
matching, mean identity, angular displacement and weight
selection with the same finite part. The hypothesis `join`
identifies the two unit values. It does not prescribe their
decomposition.

## 4. Transfer tests and scope

For transfer $k=p'-p$, the real pairing with an offset $a$ uses
the dual translation coordinates. [TransferPatch](XuGap/TransferPatch.lean)
**11849c8e682863a618d0182db0a812aa0d233867**
uses the inverse Fourier transform with $2\pi$. For test $f$,
$$
 \mathcal F^{-1}(e^{ik\cdot a}f)(x)
   =(\mathcal F^{-1}f)(x+a/(2\pi)).
$$
Evaluating the translated function at $-2\pi x$ then shifting
the integration variable gives the offset $+a$. Boundedness
and continuity give integrability. The two singletons are
identified with these reads by `hx` and `hy`. This gives the
multiplier at offsets $\pm w/2$ independently of $R$,
$$
 L_w(k)=2v\cos(k\cdot w/2),\qquad L_w(0)=2v .
$$
The assumption $v^2=\xi\ne0$ gives $v\ne0$.
[SimpleRoot](XuGap/SimpleRoot.lean)
**85b4c2df3b85de5e8b19585151f783492f34d29e**
gives $|L_w(k)|\ge7|v|/4$ on $|k\cdot w|\le1$.
`CompactTransfer.divide` constructs the smooth compact quotient
there without enlarging support. `transfer_division` requires
the identity for every test on that support.

The final theorem gives Xu's identity on one supplied test,
$$
 \begin{aligned}
 L_w(k)a_n={}&p\left(K_w(z)+\int_1^R N_r\,\frac{dr}{r}\right)\\
   &+q\left(Z_{w,n}+\int_1^R M_r\,\frac{dr}{r}\right)+pY_>-W_R .
 \end{aligned}
$$
Its first primitive is the sum of two linear maps in the dotted
spinor. `RayGradient.Realizes` identifies each centered smear,
each displacement component and the lift at the chosen frame.
Limits on every dotted input give linearity of the integral.
The even local weight-two conclusion concerns $Z_{w,n}$ in $E$.
The transfer convolution may be placed on the outgoing $H$
reads. Locality after applying this convolution is not asserted.
The higher-spin condition concerns the point component before
embedding.

B7 derives the logarithmic motion, subtraction and transfer
identity without assuming that identity. C2 must still control
intermediate energies by locality and justify the separated
product limits. The majorants above concern finite intervals.
They supply no low-energy estimate uniform in $R$. H1 still
requires common physical fields, smears, actions, limits and
compatible tests and frames, including the translated singletons
and the two unit readings. This review does not establish a
mass gap or change a lattice grade.

## 5. Checks

I matched the thirteen modules to their 47 declaration reports
and the successful build log. The only reported axioms were
`propext`, `Classical.choice` and `Quot.sound`. I checked all
seven immediate predecessor pins, the nine package revisions
under the [manifest](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683** and the source
restrictions of the [verifier](verify.py)
**1d32dea430aaa6ac8484e5054f7db54ebc799e51**.
The fresh Lean replay is separate from this review.

With seed 305122703 I checked 128 simultaneous or opposite
motions on graded six-by-six matrices after factoring out
the common phase. Reversing either odd sign or omitting
centering of the $b$ terms failed all 128 checks. Tests on
the four-element cyclic Fourier transform passed for 256
offsets and sums. Reversing the individual phase failed 64
times. In 432 exact rational integrations of monomials on
the two rays, doubling the velocity failed 384 times and
reversing the far endpoint sign failed all 216 outward tests.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026, 13:35:18 UTC.
