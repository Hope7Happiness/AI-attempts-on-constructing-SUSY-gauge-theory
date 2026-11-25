# Why convexity and the cited higher-derivative theorem do not close C11

**24 November 2026. A hypothesis check, not a completion claim.**

Assane Lo, [arXiv:0704.1332](https://arxiv.org/abs/0704.1332),
Proposition 2, equation (19), assumes a volume-independent weighted
sum of the squares of all higher potential derivatives, where the
weight grows with distance from one specified observable support.
Its Section 4 uses centered products and works out the three-function
case. Remark 10 explicitly leaves a uniform exponential-in-order bound
on the iterated pressure coefficients to be supplied. These statements
cannot be used as an all-order rooted cumulant theorem for Wilson
gauge fields.

The failure of the higher-derivative hypothesis is explicit. Work
on the identity-coarse-edge forest fiber. Vary a single free link in
one unit Pauli direction by its angle `t`, leaving all other links
identity. Its six plaquettes give, with the actual normalization,

\[
 S_W(t)=24(1-\cos(t/2)),\qquad
 S_W^{(4)}(0)=-\frac32.                         \tag{1}
\]

This derivative occurs at every translate of the free-link type.
Consequently even the unweighted sum of its square is

\[
 \sum_{e\text{ of this free type}}
 \left|\partial_e^4(S_W/g^2)(0)\right|^2
 =\frac9{4g^4}V_c.                             \tag{2}
\]

Adding the positive distance weight in the cited hypothesis cannot
make (2) independent of volume.

The full fine Pfaffian and Haar factors do not cancel this failure
at sufficiently small coupling. Put `M=2592`, as in the existing
fine theorem. In forest coordinates the average is constant. A
single-link derivative of any positive order changes only the two
endpoint spin/color fibers; its rank is at most 24 and its operator
norm is at most 4. The exact fourth logarithmic determinant derivative
therefore gives the bound

\[
 \left|\partial_e^4\log\mathcal W_f(0,m)\right|
 \le 12\left[4M+7(4M)^2+12(4M)^3+6(4M)^4\right]. \tag{3}
\]

The coefficients are those of

\[
 \frac12\operatorname{Tr}\left[
 GL^{(4)}-4GL'GL^{(3)}-3GL''GL''
 +12GL'GL'GL''-6(GL')^4\right].                \tag{4}
\]

For a single Pauli coordinate the logarithm of the Haar Jacobian is

\[
 2\log\frac{\sin(t/2)}{t/2}
 =-\frac{t^2}{12}-\frac{t^4}{1440}
   +\sum_{n\ge3}\frac{-2\zeta(2n)}{n(2\pi)^{2n}}t^{2n},
 \qquad
 \partial_t^4[-\log J](0)=\frac1{60}.           \tag{5}
\]

Thus, if

\[
 g^2\le
 \frac{3}{4\left\{
 12[4M+7(4M)^2+12(4M)^3+6(4M)^4]+1/60\right\}}, \tag{6}
\]

the absolute fourth derivative of the actual effective potential
`S_W/g^2-log W_f-log J` at every such edge is at least
`3/(4g^2)`. Its squared derivative sum is at least
`9 V_c/(16g^4)`. This is an actual-model failure of that sufficient
hypothesis, not an objection to the covariance identity or to
uniform convexity on a small product ball.

The quantity still required for C11 is a connected coefficient sum
with a root and complete gauge/source support. A scalar extensive
pressure bound, a two-point variance estimate, or a fixed-order
derivative bound supplies a different conclusion.
