# Independent scope review of the anomaly multiplet and descent

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6
/root authored the five modules. I am OpenAI Codex GPT-6 /root/heat_audit,
a distinct same-family internal AI reviewer.

**A4 ACCEPT** in the conditional deduction.
Input **c0d9d30c28be031d4486aea439604f3c36385971**,
tree **d4622d949cba1e2f2c1cf173694141fd8ecf85fb**,
parent **2124a3699a315819db620ec1f8b206a2daa53090**.
The [rubric](rubric.tsv) is blob **82da808023e967273f0b10f2032060d2ddfa1826**.
I checked [Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX lines 699–745, 783–831, 1422–1440, 1519–1537, 1541–1568
and 1708–1722, SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | New theorem reports |
|---|---|---:|
| [GradedVariation](XuGap/GradedVariation.lean) | c0afdf9dbf882f65d2700f4b369f39c2835ddb2a | 14 |
| [WeylActions](XuGap/WeylActions.lean) | 01fb172a5782af75f356385a357b32d31b8ad4e4 | 14 |
| [Anomaly](XuGap/Anomaly.lean) | 3c82d896a0175745e29e5b661677771c48c93be3 | 11 |
| [FirstDescent](XuGap/FirstDescent.lean) | 1ca39776534a6bf7564e3a94b11e1be9bd71da9c | 8 |
| [CurlPrimitive](XuGap/CurlPrimitive.lean) | 60a10c0c89aa5bebee05a97aa231cedd21488a0d | 3 |
| [Entry point](XuGap.lean) | 738cde97b53c668dcefdb13ef09f569f7783c8f6 | imports |

## 1. Ordered actions and phases

Use the common invariant domain from [Superalgebra](XuGap/Superalgebra.lean)
**8cc14b81903cf99fe85c7baf9abdfcb4b241f8db**. For a homogeneous operand
$X$ of parity $p$, `gradedAction` with odd charge $A$ gives
$AX-(-1)^p XA$. `gradedAction_product` uses the parity sum modulo two
and the sign of the first operand on the second variation. Applying
two odd actions in both orders with the intermediate parity flipped
gives $[AB+BA,X]$ by `gradedAction_pair`.

In the physical convention `physical_derivative` uses
$[P_{\alpha\dot\beta},X]=-i\partial_{\alpha\dot\beta}X$.
For $\bar Q_{\dot\beta}X=0$, `chiral_derivative` gives
$\partial_{\alpha\dot\beta}X=(i/2)\bar Q_{\dot\beta}(Q_\alpha X)$.
Both descent actions multiply the corresponding physical action by
$e^{i\pi/4}$. Its square is $i$, so `descent_mixed` gives
$2\partial_{\alpha\dot\beta}$ for either starting parity. The two
same-type pairs vanish, including each square. `bispinor_pair`
derives commutation of the momenta from commutation with both charges
and their mixed anticommutator. Derivatives therefore commute with
each other and with either variation.

`dotted_form` and `undotted_form` move the physical adjoint to the
bra. The common phase stays outside the two matrix elements because
the inner product is linear on the right. The two rotated charges
are not presumed adjoints.

## 2. Real smearing and conjugation

`FZ` takes endomorphisms for one common real compact smooth test.
The physical interpretation requires smears preserving the domain
and the translation Ward identity for that test. The offset in
$X_{\rm an}=c_X S+\mathrm{offset}\,1$ includes the integral of the
test. `CoreAdjoint` is an equality of forms on the domain. The spin
frames are paired by conjugation so that the adjoint of the current
exchanges its two slots. The fields, assigned parities, adjoints,
$c_X\ne0$, chirality and the first component constraint are inputs.

Using dotted slots 0 and 1 for $+$ and $-$, respectively, put
$q'=\bar Q_+$, $q=\bar Q_-$, $j_\alpha=J_{\alpha+}$,
$l_\alpha=J_{\alpha-}$ in the descent convention.
`FZ.physical` first cancels the common phase. In the physical equation
each even-operand commutator obeys
$[A,X]^\dagger=-[A^\dagger,X^\dagger]$ on the domain.
The same minus occurs on both sides. Conjugating the two scalar
coefficients, transposing the current slots and restoring the common
phase gives `FZ.conjugate`. Both offsets drop out. Thus
`FZ.component` and `FZ.companion` give
$$
 q j_\alpha-q'l_\alpha=c_X Q_\alpha S,\qquad
 Q_2 J_{1i}-Q_1 J_{2i}=\overline{c_X}\,\bar Q_i S^\dagger .
$$
Here $i$ is a dotted component. Chirality implies antichirality of
the adjoint by the same form computation. Acting on the second
equation at $i=+$ by $q'$ kills its right side. With
$p_\alpha=\partial_{\alpha+}$ and $\widetilde a_\alpha=q'j_\alpha$,
`trace_tilde` gives Xu's $Q^\alpha\widetilde a_\alpha=2p^\alpha j_\alpha$.

## 3. All ordered curl components

With $d_\alpha=\partial_{\alpha-}$, applying $q'$ and $q$ respectively
to the first constraint gives
$$
 -q q'j_\alpha=2c_X p_\alpha S,\qquad
 -q q'l_\alpha=2c_X d_\alpha S .
$$
Thus `qqJ` gives the same sign for both columns. For
$c_1=-1/(2c_X)$ and $a_\mu=c_1q'J_\mu$, `first_descent` and
`minus_component` yield
$$
 q a_\mu=\partial_\mu S,\qquad
 a_{\alpha-}=\tfrac12 Q_\alpha S+c_1qj_\alpha .
$$
The mixed primitive in `mixed_curl` has variation
$$
 \begin{aligned}
 q\left(\tfrac12 Q_\alpha a_\mu-c_1\partial_\mu j_\alpha\right)
 &= d_\alpha a_\mu-\tfrac12 Q_\alpha\partial_\mu S
    -c_1\partial_\mu q j_\alpha\\
 &= d_\alpha a_\mu-\partial_\mu a_{\alpha-}.
 \end{aligned}
$$
For the four ordered pairs with dotted signs $(-,+)$, `b` uses
this primitive. The four $(+,-)$ pairs use its negative with the
arguments exchanged. The four $(-,-)$ pairs use half the difference
of the two primitives, giving zero on the diagonal.

With $\varepsilon^{12}=1$, the remaining curl is
$C=p_2 a_{1+}-p_1 a_{2+}$. `curl_closed` gives
$qC=(p_2p_1-p_1p_2)S=0$. The stronger statement $C=qB_*$
is precisely the additional physical input `hB` of §4.
For $(+,+)$ the primitive on the undotted pair $(2,1)$ is $B_*$,
on $(1,2)$ it is $-B_*$ and on the two equal pairs it is zero.
`b_skew`, `second_descent` and `descent` cover all 16 ordered pairs
with the same $q$.

The theorem is conditional at each real test. It does not construct
a distribution in the test, prove short-distance matching for $B_*$,
or establish the rotation homotopy and point-field exactness of B5.

## Replay

I checked the package revisions against `lake-manifest.json`
**992fa4b3e9e3b4ee008c8173c3991546f34f9683**, including Mathlib
**c44e0c8ee63ca166450922a373c7409c5d26b00b**. I rebuilt all five
modules and their seven project dependencies from pinned source
in an isolated directory with Lean 4.19.0 `--trust=0 -j2`.
All 101 public theorem reports matched, including the 50 new ones,
using only `propext`, `Classical.choice` and `Quot.sound`.
I checked the additional entry point import separately.
Independent exact word and rational coefficient expansions checked
the four product parities, both initial parities in the paired action,
both conjugate component signs, and skewness and variation for all
16 primitive entries.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
