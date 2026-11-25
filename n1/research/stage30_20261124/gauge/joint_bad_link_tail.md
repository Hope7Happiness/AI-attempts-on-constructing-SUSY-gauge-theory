# Simultaneous bad-link suppression in the complete lifted vacuum fiber

**24 November 2026. Consequence of the boundary-controlled Poincare theorem.**

This note uses the actual lifted vacuum-fiber law in
[actual_fiber_poincare.md](actual_fiber_poincare.md).
The hard admissibility boundary, nonlinear gauge action, Haar density
and complete gapped fine heat weight remain in the integral.
No product-Gaussian comparison with an exponential volume loss is used.

For any set \(I\) of \(m\) free fine links and any fixed positive
radius \(r\) in the explicit range below,

$$
\boxed{
\mathbb P_{\mathrm{lift}}\{|u_e|\ge r\text{ for every }e\in I\}
\le
6^m\exp\!\left[-\frac{c_0 m r^2}{48g^2}\right].
}
\tag{1}
$$

This estimate applies at identity coarse links. The all-background
Poincare theorem is stronger in its external field range, but the
centering argument used here relies on exact global color invariance
of the vacuum fiber.

## 1. The spectral bound survives the required linear tilts

Keep all constants from the preceding note. Define

$$
J_*=48B_2KT_L.
\tag{2}
$$

For a full Lie-algebra-valued array \(t_e\), consider the real tilted
potential

$$
V_t(u)=V(u)-\sum_e(t_e,u_e).
\tag{3}
$$

The Hessian does not change. In the localized boundary trace proof,
the extra drift term contributes at most

$$
J_*\sup_e|t_e|\;\mathbb E|w|^2.
\tag{4}
$$

Indeed
\(|X_p\cdot t|\le K\delta T_L\sup_e|t_e|\);
multiply by \(8B_2/\delta\) and use the same six-fold plaquette
overlap. This gives exactly (2).
Thus the already proved lower bound \(c_0/(4g^2)\) is at least
\(c_0/(8g^2)\) after the tilt whenever

$$
\sup_e|t_e|\le\frac{c_0}{8J_*g^2}.
\tag{5}
$$

If \(B_2=0\), then \(J_*=0\), the boundary contribution vanishes,
and no restriction (5) is needed.
For every allowed tilt the actual normalized law satisfies

$$
\operatorname{Var}_t f
\le\frac{8g^2}{c_0}\mathbb E_t|\nabla f|^2.                \tag{6}
$$

All normalizations in (3)--(6) are finite positive integrals on the
same whole admissible fiber.

## 2. Centering, the exponential moment, and the exact constants

Global adjoint color rotations preserve the identity-coarse-link
fiber, the forest coordinate prescription, the gauge action, the
fine heat weight, and Haar density. Therefore each vector
\(\mathbb E_{\mathrm{lift}}u_e\) is invariant under all adjoint
rotations of \(\mathfrak{su}(2)\), and hence

$$
\mathbb E_{\mathrm{lift}}u_e=0.                            \tag{7}
$$

Choose one unit Lie-algebra direction at each of the \(m\) specified
links and put

$$
S(u)=\sum_{e\in I}(a_e,u_e),\qquad |a_e|=1.
\tag{8}
$$

The complete gradient has squared norm \(m\).
If
\(\Psi(t)=\log\mathbb E_{\mathrm{lift}}e^{tS}\), then

$$
\Psi(0)=\Psi'(0)=0,\qquad
\Psi''(t)=\operatorname{Var}_{ta}S
\le\frac{8g^2m}{c_0}.
\tag{9}
$$

Integrating the last bound twice gives

$$
\mathbb E_{\mathrm{lift}}e^{tS}
\le \exp\!\left[\frac{4g^2m t^2}{c_0}\right],
\qquad
|t|\le\frac{c_0}{8J_*g^2}.
\tag{10}
$$

If a vector in the three-dimensional Pauli metric has length at least
\(r\), then at least one of its six signed orthonormal coordinate
directions has pairing at least \(r/\sqrt3\).
Use these directions solely to cover the event; the field is not
restricted to any of them. There are \(6^m\) choices for the \(m\)
links. For each fixed choice the event implies
\(S\ge mr/\sqrt3\).
Markov's inequality and (10), at the exact value

$$
t=\frac{c_0r}{8\sqrt3\,g^2},
\tag{11}
$$

give the exponent

$$
-\frac{mr}{\sqrt3}t+\frac{4g^2m}{c_0}t^2
=-\frac{c_0mr^2}{48g^2}.
\tag{12}
$$

Equation (11) is allowed when

$$
0<r\le\frac{\sqrt3}{J_*}.                                 \tag{13}
$$

One may also take \(r<K\delta\), so the event is not automatically
empty. The common threshold can be reduced once so any chosen fixed
fraction of \(\delta\) satisfies (13).
The union over the \(6^m\) choices proves (1).

## 3. Spatial combinatorics without a volume loss

Join two free links in the auxiliary adjacency graph when they occur
in a common elementary plaquette. Its degree is at most
\(\Delta=18\): a link belongs to at most six plaquettes, each
containing at most three other links.

The number of connected \(m\)-link sets containing one fixed link is
at most \(\Delta^{2(m-1)}\). To prove this, select the deterministic
lexicographic spanning tree of each connected set and traverse it
depth first. The resulting walk has length \(2(m-1)\), determines
its visited vertex set, and has at most \(\Delta\) choices at
each step. No factor equal to the total number of lattice links
occurs.

For any \(a\ge0\), (1) therefore implies

$$
\begin{aligned}
&\sup_{e_0}\sum_{\substack{I\ni e_0\\ I\text{ connected}}}
 e^{a|I|}
\mathbb P_{\mathrm{lift}}\{|u_e|\ge r\text{ for all }e\in I\}
\\
&\hspace{1cm}\le
\frac{6\exp[a-c_0r^2/(48g^2)]}
 {1-6\Delta^2\exp[a-c_0r^2/(48g^2)]},
\end{aligned}                                                \tag{14}
$$

provided the denominator is positive.
Thus the spatial sum of the indicated bad-link events can be made
small by a volume-independent coupling condition. The bound is for
the actual normalized lifted law.

## 4. Every fixed lifted density/source coefficient is retained

At a fixed fine field, the retained Majorana density is the full
terminating exterior exponential

$$
\exp[-\chi^TCD\chi/2].
\tag{15}
$$

For any \(2k\) retained test rows \(v_1,\ldots,v_{2k}\),
its coefficient in those rows is a Pfaffian. Since
\(\|CD\|\le2\), the full Pfaffian Gram bound gives

$$
|\text{the coefficient of (15) on }v_1,\ldots,v_{2k}|
\le 2^k\prod_{j=1}^{2k}\|v_j\|.
\tag{16}
$$

This includes every retained degree and is valid at a physical
Dirac zero. It is a coefficient bound, not an inverse estimate.
Multiplying (15) by the bad-link event and taking lifted expectation
therefore gives

$$
|\text{that bad-link-weighted coefficient}|
\le
2^k\prod_j\|v_j\|\;
6^m e^{-c_0mr^2/(48g^2)}.
\tag{17}
$$

The same statement keeps arbitrary fine gluino sources. Their exact
bordered Gaussian has the complete retained quadratic form, the
gapped fine covariance, and the retained/fine mixed mean. In fine
units let \(M=9600\), a bound for \(\|L_f^{-1}\|\).
On the direct sum of the retained site row space and the specified
fine row space, its skew block operator has norm at most

$$
\Gamma=2+5M.
\tag{18}
$$

The retained block costs at most two, the two mixed blocks together
at most \(4M\), and the fine block at most \(M\).
The actual mixed normalization \(2/\sqrt3\) is bounded by two;
no term is dropped. Thus each complete \(2k\)-row bordered coefficient
obeys (17) with \(2^k\) replaced by \(\Gamma^k\) and with the
direct-sum norms of the complete rows.
The bound is factorial free and retains all zero-mode-saturating
source possibilities at this density stage.

If the number \(k\) of row pairs is bounded by \(s|I|\), and all row
norms are at most one, their cost is at most
\(\exp[s|I|\log\Gamma]\). It can be included in (14) by replacing
\(a\) by \(a+s\log\Gamma\). This is a concrete joint local
coefficient estimate for sources carried by the bad-link set.

## 5. Exact limit of the conclusion

Equations (1), (14) and (17) are finite-coupling results, uniform
in the size of the vacuum fiber. They improve the older comparison
of its density by \(\exp(CV_c)\) times a product Gaussian.
They include the actual hard admissibility indicator and heat
factor.

They do not estimate the fully normalized physical source ratios.
To obtain those ratios one must still integrate every retained
Majorana variable and divide by the physical partition function.
Applying (16) to a coefficient whose degree grows with the entire
volume reintroduces an extensive factor. That loss has not been
cancelled here.

Nor does (14) prove the needed locality of connected all-degree
interactions. It bounds simultaneous bad-coordinate events; an
all-degree source-weighted cluster representation for the complete
coarse density is a further assertion.

Finally, the centering in (7) is special to the vacuum fiber.
General prescribed coarse fields require a controlled center, and
the full coarse ensemble also contains backgrounds outside the
small chart and nonzero topological sectors. These missing inputs
are precisely why this note earns no C12 completion credit.
