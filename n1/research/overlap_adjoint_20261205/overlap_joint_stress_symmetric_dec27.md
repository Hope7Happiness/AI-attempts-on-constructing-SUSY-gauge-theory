# The local translation and spin terms and the kernel of symmetric stress contacts

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Jets (1)–(5)](overlap_joint_stress_jets_dec27.md)
  **9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**.
* [Transport (1)–(4) and §4](overlap_joint_stress_transport_dec27.md)
  **6dd0765ca4a57fba179b3266357d5bb04c8edb5f**.
* [Freedom (1)–(2)](overlap_joint_stress_freedom_dec27.md)
  **556ddf606ea744dcd424d074ad8f2401c87b7893**.
* [Orders (1)–(5)](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Angular §§1–2, (1)](overlap_full_action_angular_dec26.md)
  **c8fba3ce8c9d555f1e94685377ab3d878ab79918**.
* [Covariance (1), (5)](overlap_full_action_covariance_dec26.md)
  **1557853631869268666bd7bf68d3ff42cfce6106**.

## 1. The local identity

Keep the products, top bounds, test and exterior
conventions of Jets and Transport. First work with
the representative labels of Transport in the
covariant presentation $T^\circ$. Use the ordinary
linear spin action $\Sigma_{\rho\nu}$ of Angular,
extended by antisymmetry and zero for equal axes.
The stress position is $x_0$, the other ordered
positions $I$ carry $F_I$ on $\Phi$. Write $f$
for a smooth compact scalar profile and fix
a frame direction $\nu$. Thus $f$ is the
$\nu$ component of a local translation.
For the derivative index $\rho$ the
notation $\Sigma_{\rho\nu}^{(i)}F_I$ means
to apply the spin action only at $i$.

**Theorem.** The following is an identity in
all the original exterior pairings, also with
coincidences among any of the displayed positions:
$$
 \begin{aligned}
 &\sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ frame}}}
    T^\circ(\Theta_{\mu\nu}\,F_I)((\partial_\mu f)(x_0)\Phi)\\
 &=-\sum_{\substack{i\in I\\\mathrm{positions}}}
            T^\circ(F_I)(\partial_{x_i^\nu}(f(x_i)\Phi))\\
 &\quad+\frac12
   \sum_{\substack{i\in I\\\mathrm{positions}}}
   \sum_{\substack{\rho=1,\ldots,4\\\mathrm{Euclidean\ frame}}}
     T^\circ(\Sigma_{\rho\nu}^{(i)}F_I)((\partial_\rho f)(x_i)\Phi)\\
 &\quad+
  \sum_{\substack{\varnothing\ne A\subset I\\\mathrm{incident\ labels}}}
   \epsilon(A,I\setminus A)
   \sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ frame}}}
     T^\circ\big(K_{\mu\nu}(F_A)\,F_{I\setminus A}\big)
                (\partial_\mu f\,;\Phi) .
 \end{aligned}                                                       \tag{1}
$$
The last line consists of **symmetric** tensor
contacts $K_{\mu\nu}=K_{\nu\mu}$, with the same
shuffle, multiplicities and output convention
as Transport. A term of $K$ takes further
derivatives of the indicated $\partial_\mu f$
at the weighted common point $y$ and normal
derivatives of $\Phi$ on $A$. Its output is
a centered field in $U$ or a number. The bound is
$$
  \text{output top}+\text{normal order on }\Phi
            +\text{further order on }\partial_\mu f
    \ \le\  w_A=4+
       \sum_{\substack{i\in A\\\mathrm{labels}}}(\Delta_i-4).         \tag{2}
$$
All terms use the prescribed products. In particular
$K$ is evaluated from those products. It is not a
free stress normalization. In a general vector
profile its coupling uses only the symmetric
gradient, since the two indices of $K$ are symmetric.
Every rigid rotation has zero symmetric gradient
and the factor $1/2$ in (1) gives one spin action.

## 2. Construction at all orders

For a fixed $A$ use the coefficient polynomial
of Transport, with variables $p_\lambda$ for
derivatives of $f$ as in Jets (3). At homogeneous
order $k\ge1$ put
$$
  C_\nu(p)=
     \sum_{\substack{|\alpha|=k\\\mathrm{profile\ derivatives}}}
              C^\circ_{\nu,\alpha}(F_A)\,p^\alpha .
$$
All identities below are in the output coefficient
space, including normal polynomials in the other
variables and numerical terms. Use the Euclidean
frame metric for contraction. At $k=1$ take
$$
        K_{\mu\nu}=
           \tfrac12\big(C^\circ_{\nu,e_\mu}(F_A)
                     + C^\circ_{\mu,e_\nu}(F_A)\big).
$$
The complementary antisymmetric part is precisely
the spin term in (1) by Transport (1). In the
original presentation one uses Jets (5) instead,
as detailed in §4 below.

For $k\ge2$ let $\partial_{p_\mu}$ mean a derivative
of the coefficient polynomial, and put
$$
 \begin{aligned}
    p\cdot C &=
       \sum_{\substack{\lambda=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
                          p_\lambda C_\lambda(p),\\
    K_{\mu\nu}(p) &=
       \frac{\partial_{p_\mu} C_\nu+\partial_{p_\nu} C_\mu}{k-1}
        -\frac{\partial_{p_\mu}\partial_{p_\nu}(p\cdot C)}
                      {k(k-1)} .                                    \tag{3}
 \end{aligned}
$$
Indeed $p\cdot\partial_p$ acts by degree. Contracting
the first numerator in $\mu$ with $p$ gives
$k C_\nu+\partial_{p_\nu}(p\cdot C)-C_\nu$,
and contracting the second gives
$k\partial_{p_\nu}(p\cdot C)$. Hence
$$
      \sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
                  p_\mu K_{\mu\nu}(p)=C_\nu(p).                      \tag{4}
$$
Substitute profile derivatives for the remaining
$k-1$ powers of $p$, acting only on the first
argument of the final test in (1). This proves
(1). The bound $w_A+1-k$ of Transport plus
$k-1$ gives exactly (2). The expressions are
finite at every fixed list of tops. Because
(3) uses only the common Euclidean contraction
and symmetrization, it intertwines the proper
rotations, spin actions on coefficients and
reflection with its conjugation. Detection
and the formula preserve graded permutations
and the sublist rules.

## 3. Entire kernel in the symmetric contact term

Suppose another choice in the same block
coordinates satisfies (1) and (2) for all
lists. At each degree $l$ in $p$ denote the
difference by $L_{\mu\nu}(p)$. It is symmetric.
By the joint test detection of Jets (4)
in Transport §3 the contraction with $p$
is zero coefficient by coefficient. At
$l=0$ this immediately gives $L=0$.

For $l\ge1$, temporarily write $\partial_\lambda$
for $\partial_{p_\lambda}$ in this paragraph.
Form the polynomial
$$
 \begin{aligned}
 B_{\rho\mu\sigma\nu}
   &=\partial_\rho\partial_\sigma L_{\mu\nu}
      -\partial_\mu\partial_\sigma L_{\rho\nu}\\
   &\quad-\partial_\rho\partial_\nu L_{\mu\sigma}
      +\partial_\mu\partial_\nu L_{\rho\sigma}.
 \end{aligned}
$$
It is antisymmetric in each adjacent pair
and symmetric under exchange of the pairs.
Differentiating the vanishing contraction
once gives
$$
     \sum_{\substack{\rho=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
       p_\rho\,\partial_\mu L_{\rho\nu}=-L_{\mu\nu}.
$$
Twice differentiating the zero double contraction
of $L$, or differentiating this identity and
contracting again, gives
$$
    \sum_{\substack{\rho,\sigma=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
      p_\rho p_\sigma\,\partial_\mu\partial_\nu L_{\rho\sigma}
        =2L_{\mu\nu}.
$$
The four terms of $B$ contracted on $\rho,\sigma$
therefore give $l(l-1),l-1,l-1,2$ times $L$,
respectively, counting the indicated signs.
Consequently
$$
    L_{\mu\nu}=
     \frac{1}{l(l+1)}
      \sum_{\substack{\rho,\sigma=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
                 p_\rho p_\sigma B_{\rho\mu\sigma\nu}.               \tag{5}
$$
For $l=1$ all second derivatives vanish.
For $l\ge2$ every double contraction of the
form (5) with those pair symmetries gives
a symmetric tensor annihilated by contraction
in $\mu$, by commutativity of the variables.
The bound on the polynomial before contracting
twice is (2) with $w_A-2$ in place of $w_A$.
This is a description of the complete kernel
in the given coordinates. It requires no
division by a momentum or by its length.

For example a singleton of top three has
$w_A=3$. Its field outputs can have no
ambiguity since the least even field top
is three. Its numerical kernel can have
orders two and three before any further
symmetry restrictions. For two supercurrents
$w_A=4+2(7/2-4)=3$ as well. For five
bilinears $w_A=-1$, so the entire block
in (1) is absent.

## 4. What is changed by a different choice

For the original products $T$ and **any**
original labels, take the coefficients of
Jets (3) in §§2–3 of this note. In (1)
replace the spin line by the incident sum
of one half the left side of Jets (5)
on $(\partial_\rho f)(y)$, summed over
$\rho$, with zero for $\rho=\nu$. Thus
on representatives this includes the
actual $B_X$ of Angular on nonsingletons.
All other terms of (1) have the same form
using $T$ and the recalculated $K$. This
is a direct identity of the original
functional. The change between the two
identities is that of Transport §4 on the
**entire** test. In particular (5) is a
freedom in expressing a fixed divergence
by a symmetric contact tensor. It gives
no freedom to change the measured value
of the undifferentiated stress product.

For a single distinguished stress one
could subtract the last line of (1) at
the level of the insertion on an arbitrary
tensor test, using $K$ with that test in
place of $\partial_\mu f$. This is supported
on incident sets, is symmetric and has the
allowed degree (2). It leaves just the
ordinary local translation and spin terms
on the covariant presentation. Such a
distinguished choice by itself does not
define an exchange-symmetric change on
several stresses. In (1) **no such subtraction
is made**. Thus permutations and different
orders of taking actual divergences refer
throughout to the same completed products
of Jets §3 and Transport §4. The single-field
improvements of Freedom (2) concern a different
question from the kernel (5).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
