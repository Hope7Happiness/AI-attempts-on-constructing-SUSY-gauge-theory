# A single periodic cut and the two positive squared norms

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the four characters](overlap_volume_target_dec25.md)
and [plane §§1–3](overlap_gram_plane_dec25.md). We derive
the spatial version of [November (125.3)](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
with the periodic sign still present. The inequalities here
hold at finite lattice and finite heat time.

## 1. The spatial axis

Consider direction $r+1$, for $0\le r<3$. Rotate the spin
frame by a proper signed coordinate permutation carrying
the fourth basis vector to this axis. One can use
$(1+\gamma_{r+1}\gamma_4)/\sqrt2$ with conjugation on the
Clifford matrices. It preserves $\Gamma$ and commutes with
the quaternionic structure since both gammas do. Thus it
preserves the filled line, the initial pair, the signed
mass and the real coefficients of the scalar gauge action.
The spin characters on the remaining directions are carried
along as well. They are identical on the two sides of the
comparison. Use the reflection $\Theta$ in this frame with
the positive and negative halves unwrapped as in plane §1.
Fix the two seams on crossing bonds only, with a plus sign
at the entry for each of the two characters. In particular
on either interior a field test of given local coordinates
reads exactly the same links and spin components.

Let $F,G$ be any two gauge invariant half words, or finite
sums of them. Use either of the field conventions in
plane §1, consistently on the two sides. Put
$$
        K_r(F,G)=\widetilde N_r((\Theta F)G).
$$
In this formula the positive representative is reflected
using the specified interior coordinates. It need not
define a positive adjoint for $r$. The channel vectors in
plane (6) are identical for $r$ and $r+1$ since the two
interior operators, the face vectors and the initial and
final states coincide. In (5) of plane the generator for
$r$ is
$$
             A_-+A_++C_0-C_1 ,
$$
whereas for $r+1$ it has $+C_1$ at the exit.
Indeed the backward hop across this seam changes sign,
as does its adjoint. In the product with $l$ heat steps
each choice of a nonunit exit channel now contributes a
factor $-1$. Write $b(\beta)$ for the number of these
choices in the exit string $\beta$. Thus
$$
 \begin{aligned}
 K_r(F,G)
   &=\lim_{l\to\infty}\sum_{\substack{\alpha,\beta\\
                       \mathrm{boundary\ strings}}}
    (-1)^{b(\beta)}
        \langle K_l[F]_{\alpha\beta},K_l[G]_{\alpha\beta}\rangle,\\
 |K_r(F,G)|^2&\le
       K_{r+1}(F,F)\,K_{r+1}(G,G).                                 \tag{1}
 \end{aligned}
$$
The second line is Cauchy–Schwarz with a unitary diagonal
sign at every $l$. Mixed parities pair to zero, and the two
parities use disjoint sets of strings by the final half-parity
condition. Thus the inequality holds also on sums of both.
The bounded heat-layer errors tend to zero with either sign.

Auxiliary words on histories use the buffers and local
dependencies in [buffer (1)](overlap_gram_buffer_dec25.md),
blob **14c4ebce9b5a33ac1f97f09c6948b71512718cbf**.
They pass to (1) because all conditional choices meet
only interior links and the reflection of each lifted path
takes its endpoint signs along. This proof requires common
numerical parameters even when the spin character is changed.
In an already antiperiodic direction the identical argument
uses $K_r$ on both factors on the right.

## 2. Vacuum and one-sided readings

Time is always antiperiodic, so every $\widetilde Z_r$ is
nonnegative by plane (6). On the delayed sequences of
division §1,
$$
       0<\widetilde Z_0\le\widetilde Z_1
                  \le\widetilde Z_2\le\widetilde Z_3 .              \tag{2}
$$
Apply (1) to $F=G=1$ at each step. At a single switch
the proportion of the squared norm of the unit carried by
odd exit strings is exactly
$$
 \lim_{l\to\infty}
  \frac{\sum_{\alpha,\beta:\ b(\beta)\ {\rm odd\ exit}}
                      \|K_l[1]_{\alpha\beta}\|^2}
       {\sum_{\alpha,\beta\ {\rm boundary\ strings}}
                      \|K_l[1]_{\alpha\beta}\|^2}
       =\tfrac12\left(1-\frac{\widetilde Z_r}{\widetilde Z_{r+1}}\right).
                                                                    \tag{3}
$$
This follows by subtracting the two unit sums before
taking limits. The denominator has a strictly positive
limit by (2). The parity constraint on the unit requires
**equal** parities at entry and exit, allowing two odd
strings.

Set $\widetilde E_r=\widetilde N_r/\widetilde Z_r$ and
$D_r=\log(\widetilde Z_{r+1}/\widetilde Z_r)$. With one
word equal to the unit, (1) becomes
$$
     |\widetilde E_r(G)|
          \le e^{D_r}
         \widetilde E_{r+1}((\Theta G)G)^{1/2}.                     \tag{4}
$$
In an already antiperiodic direction use the same character
on both readings with cost one. A replacement by cost one
in (4) does not follow from the positive-type face
representation. The signs in (3) are in the fermion
channels.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
