# Audit of the fixed-chart Lohmann smallness domain

**24 November 2026. Explicit correction/check of the operator domain.**

The primary source was read directly:
[Martin Lohmann, arXiv:1411.1107](https://arxiv.org/pdf/1411.1107),
equations (11)–(12), Theorem 1, and Section 6.1.
Its analytic assumption is a norm bound at every enlarged radius
\(r'+v_1^{-1}\), \(r\le r'\le R\). A majorant \(\omega\) is required;
it does not require the interaction norm to equal \(v_1\).

For the fixed-chart operator in uniform_small_field_operator.md,
\(v_1=g^{1/8}\), \(R=g^{-1/8}\), so all these radii are at most \(2R\).
After the entire \(\phi=0\) value is factored and retained, the analytic
norm on this domain is at most \(2\mathcal E(g,\epsilon)\).
Thus the constant majorant \(\omega(r')=1\) is valid whenever
\(2\mathcal E\le1\). Its geometric stability condition becomes simply
\[
 \mu g^{-1/8}\ge16,
 \qquad \mu=(2723675232)^{-1}.                                  \tag{1}
\]
Here the geometric enlargement at zero distance is one. Using a weaker
positive lower bound for the inverse covariance is harmless in this
sufficient condition.

The common rectangle in \(g\) and \(\epsilon\) can be made explicit.
With the constants already defined in that note put
\[
\begin{aligned}
 E_0&=A_{\rm sub}(a)A_f(4a),\qquad B_0=B_f(4a),\\
 C_1&=69984000\,A_g e^{5184a},\\
 C_2&=A_g(388800e^{5184a}+72e^{64a}),\\
 \epsilon_0&=\min\{(16B_0)^{-1},\ (8A_gE_0)^{-1}\},\\
 g_0&\le\min\left\{
 \frac14,\ (1/1440)^{8/7},\
 (1/(8C_1))^{8/5},\ (1/(8C_2))^{4/7},\
 (\mu/16)^8\right\}.
\end{aligned}                                                     \tag{2}
\]
For every \(0<g\le g_0\), \(0\le\epsilon\le\epsilon_0\), these inequalities
give \(8B_0\epsilon\le1/2\), the fermion contribution
\(A_g\epsilon_f\le1/4\), and the two remaining contributions
\(C_1g^{5/8},C_2g^{7/4}\le1/8\). Hence \(2\mathcal E\le1\).

Fix the theorem's two decay parameters to \(m=m_V=a/16\) and its external
analytic source radius parameter to one. All covariance and geometry
constants are now independent of \(g,\epsilon,j\), and volume.
Further decrease \(g_0\) to satisfy its explicit Section 6.1 inequalities
(23), (26), (31) and its displayed \(v_1\) bound. They involve only these
fixed constants, \(r=g^{-1/16}\), and \(v_1=g^{1/8}\).
The first grow through \(r\) or \(r^2\), while the last decreases with
\(g\); consequently a positive common \(g_0\) exists. These requirements
are numerical inequalities, not hypotheses on an unknown physical
propagator or running trajectory.

This audit supports the rectangle for the stated fixed-chart operator.
It does not remove its separate curved-background/chart-matching gap,
and therefore gives no independent C11 completion.
