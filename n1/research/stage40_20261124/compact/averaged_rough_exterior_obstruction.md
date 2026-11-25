# The rough-exterior obstruction survives the actual averaged kernel

**24 November 2026. Author: GPT-6 Astra Pro, compact-complement agent.
Operator: Li Botao. Task: [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).**

The global coercivity and normalized marginal tail just proved do not
give a small conditional complement weight uniformly over arbitrary
exterior fields. This note proves that failure for the **actual new
normalized 81-path kernel**, including its denominator. It is not merely
a restatement of the old constrained thin-edge example.

## 1. The actual exterior and all affected averaging paths

Use the periodic fine torus of side six, the exact forest coordinates,
and retained averaged coarse links all equal to identity. Every one of
the 244 nonforest links per coarse cell belongs to the original integral.
For a conditional probability, distinguish the link starting at
`(1,1,1,1)` in direction zero and fix its exterior.

Put these six exterior links equal to minus identity, and all others
equal to identity:

| Initial vertex | Direction |
|---|---:|
| `(1,0,1,1)` | 0 |
| `(1,1,0,1)` | 0 |
| `(1,1,1,0)` | 0 |
| `(1,1,1,1)` | 1 |
| `(1,1,1,1)` | 2 |
| `(1,1,1,2)` | 0 |

All these links are nonforest. Every one of the six plaquettes touching
the distinguished link has exterior staple minus identity. Consequently,
for that link \(U=\exp(iu\cdot\sigma/2)\), the exact Wilson energy up to
an exterior constant is

\[
 S_{\rm conditional}(u)=24\left(1+\cos\frac{|u|}{2}\right).
 \tag{1}
\]

In forest coordinates the root paths are identity, so an averaged
transport contains the distinguished link only in its three-link straight
segment. Across every coarse edge and every one of its 81 offsets it
occurs **exactly three times**. The new program
[verify_averaged_rough_exterior.py](verify_averaged_rough_exterior.py)
checks all 5,184 actual averaging paths on this complete torus, their
center signs, and the six staples. The output is
[averaged_rough_exterior_certificate.json](averaged_rough_exterior_certificate.json).

## 2. A uniform comparison for the complete normalized kernel

Change only the distinguished link from \(U\) to \(U'\). For each
affected complete path, unitary multiplication gives
\(\|P_r(U)-P_r(U')\|\le\|U-U'\|\le2\).
The difference of the corresponding single-kernel exponents, uniformly
over its integrated or retained coarse SU(2) matrix, is at most

\[
 \frac4{81g^2}\sum_{r\ {\rm affected}}\|P_r(U)-P_r(U')\|.
 \tag{2}
\]

If two real exponent functions differ pointwise by at most a number,
the logarithms of their positive integrals differ by at most that same
number. Applying this fact to the exact Haar denominator pays (2) a
second time. Summing over the three actual path occurrences therefore
gives the full conditional product-kernel comparison

\[
 \boxed{\left|\log\frac{\prod K(1\mid U)}{\prod K(1\mid U')}\right|
                       \le\frac{16}{27g^2}.}
 \tag{3}
\]

The bound covers every value of the changed link and includes every
normalization denominator. It requires no nonvanishing arithmetic mean
and no expansion of the kernel. The coefficient is exactly
\(2\cdot4\cdot2\cdot3/81=16/27\).

## 3. The normalized conditional good probability tends to zero

The complete positive fine Pfaffian obeys the all-compact one-link
comparison \(25920^{-4}\le\mathcal W_f(U)/\mathcal W_f(U')\le25920^4\)
throughout \(|m|\le1/2592\). The forest coisometry is unchanged.

For \(0<r\le\pi\), the event \(|u|<r\) has energy at least
\(24(1+\cos(r/2))\). For the denominator, integrate the cube
\(U=-\exp(iv\cdot\sigma/2)\), with each real coordinate of \(v\)
between \(-g\) and \(g\), \(0<g\le1\). Its Wilson energy is at most
\(3|v|^2\le9g^2\), and its Haar mass is at least \(2g^3/\pi^4\).
Compare both numerator and denominator kernels and Pfaffians with their
value at the distinguished link minus identity. Equation (3) is paid
once above and once below. Their common reference values cancel exactly.
The actual averaged lifted conditional probability is consequently

\[
 \boxed{\mu_{\rm av}\bigl(|u|<r\mid\text{displayed exterior}\bigr)
 \le\frac{25920^8e^9\pi^4}{2g^3}
 \exp\!\left[-\frac{24(1+\cos(r/2))-32/27}{g^2}\right].}
 \tag{4}
\]

The exponent coefficient satisfies

\[
 24(1+\cos(r/2))\;-\;\frac{32}{27}
 \ge\frac{616}{27}>0.
 \tag{5}
\]

Thus the probability of the complement of the vacuum neighborhood
tends to one as \(g\) decreases. This holds in particular for every
fixed radius in the displayed range and for \(r=g^{7/8}\).
The complete finite integral is continuous in its exterior link
matrices, and its lifted denominator is strictly positive. The failure
therefore persists on open exterior neighborhoods with positive Haar
and positive lifted probability at each positive coupling. It is not
an artifact of a conditional value on one zero-measure exterior.

## 4. Consequence for the connected-complement proof

A proposed activity estimate obtained by taking an arbitrary-exterior
supremum of the conditional bad-region probability is false for the
actual averaged block. The source-free scalar coefficient already
violates it, so retaining additional Grassmann coefficients cannot
repair that particular estimate.

The valid marginal estimate assigns a cost to this rough exterior
itself. A connected construction must retain that cost, or enlarge the
bad region and carry an explicit boundary-energy weight through its
relative normalization. Equations (3)–(5) identify the exact normalized
kernel cost in this obstruction. They do not exclude a correct annealed
contour or relative-activity construction. Such a construction remains
the unresolved C12 step.
