# Uniform locality and the conditional fine gauge gap for the averaged free family

**24 November 2026. The complete quadratic family of the new normalized compact
kernel; no nonlinear integration conclusion is inferred from this lemma.**

Use the exact block and Fourier conventions of averaged_compact_block.md.
Set its kernel parameter \(\kappa=1\). All bounds hold for every number of steps
and every finite periodic volume permitting those steps. The scalar Fourier
calculation occurs in each of the three adjoint color directions; all are
present. Flat commuting holonomies give shifted momentum grids and satisfy
the same bounds.

## 1. The full free kinetic form

Let \(j\) be the number of performed blocks and \(b=3^j\). Write \(F_\mu(k)\) for
the diagonal multiplier whose quadratic form on closed, zero-period currents
is the complete covariance in the preceding note, including every added noise.
At \(j=0\), it is \(1/\widehat\Delta(k)\). For positive \(j\), explicitly,

\[
\begin{aligned}
F_\mu(k)&=\frac1{b^2}\sum_{l\bmod b}
 \frac{w_b(q_\mu)\prod_\nu w_b(q_\nu)}{\widehat\Delta(q)}
 +\sum_{s=0}^{j-1}\frac1{3^{2s}}\sum_{l\bmod3^s}
 w_{3^s}(q_\mu)\prod_\nu w_{3^s}(q_\nu),\\
w_b(q)&=t_b(q)t_b(-q),\qquad q=(k+2\pi l)/b
 \quad\hbox{with the displayed block size in each sum}.
\end{aligned}                                                     \tag{1}
\]

There are four alias indices in each sum. On real momenta \(w_b=|t_b|^2\).
For complex momenta the definition without conjugating the argument gives
the holomorphic continuation. Put \(\alpha=(2/\pi)^{12}\). The preceding
complete covariance calculation states

\[
 \frac{\alpha}{\widehat\Delta(k)}\le F_\mu(k)
 \le\frac{19}{\widehat\Delta(k)}                                  \tag{2}
\]

for real nonzero \(k\).

For a fixed nonzero momentum define the two column lists
\(d_{+,\mu}=e^{ik_\mu}-1\) and \(d_{-,\mu}=e^{-ik_\mu}-1\).
On real momenta they are complex conjugates. Gaussian integration over the
complete gauge parameter, or completion of its square, gives the kinetic form

\[
 H_j(k)=\operatorname{diag}(F_\mu^{-1})
 -\frac{(F_\mu^{-1}d_{+,\mu})_\mu
              (d_{-,\nu}F_\nu^{-1})_\nu^T}
             {\sum_\nu d_{-,\nu}F_\nu^{-1}d_{+,\nu}}.             \tag{3}
\]

This is a quadratic form on full gauge fields, with zero action in gauge
directions; it does not specify a reduced physical field integral. Complete
gauge-orbit factors remain in normalized free-source ratios. The same
square completion and (2) give full quadratic-form inequalities

\[
 \frac1{19}\operatorname{curl}^\dagger\operatorname{curl}
 \le H_j\le\frac1\alpha\operatorname{curl}^\dagger\operatorname{curl}.
                                                                  \tag{4}
\]

They hold also in gauge and flat zero directions, where both sides vanish.

## 2. Cancellation of the apparent singularity near zero momentum

In the complex domain \(\sum_\mu |k_\mu|\le1/32\), separate the physical alias
in the first sum of (1), while keeping all others in the remainder. Set

\[
\begin{aligned}
 A_b(k)&=b^2\widehat\Delta(k/b),\\
 P_\mu(k)&=w_b(k_\mu/b)\prod_\nu w_b(k_\nu/b),\\
 F_\mu(k)&=P_\mu(k)/A_b(k)+E_\mu(k),\\
 r_\mu(k)&=(P_\mu(k)+A_b(k)E_\mu(k))^{-1}.
\end{aligned}                                                     \tag{5}
\]

The remainder \(E_\mu\) contains every other fine alias and every noise.
These are algebraic decompositions of the complete matrix, not removal of
modes. For \(b=1\) the alias remainder is empty. Explicit uniform bounds are

\[
 |P_\mu-1|\le1/15,\quad |A_b|\le1/992,\quad
 |E_\mu|\le3,\quad |r_\mu|\le2.                                  \tag{6}
\]

Expand each \(w_b\) as the average of \(\exp(i(r-s)k_\mu/b)\).
The coefficient sum for \(P_\mu-1\) is at most
\(\exp(2\sum|k_\mu|)-1\le1/15\). The sine series gives
\(|A_b|\le(\sum|k_\mu|)^2\exp(\sum|k_\mu|)\le1/992\).
For a nonzero centered alias \(l\), put \(q_0=2\pi l/b\). The exact sine bound
gives \(\widehat\Delta(q_0)\ge16|l|^2/b^2\). For a displacement with
\(\|z\|_1=\sum_\mu|z_\mu|\le1/32\),

\[
 |\widehat\Delta(q_0+z/b)-\widehat\Delta(q_0)|
 \le e^{1/32}\left(
 \frac{2\sqrt{\widehat\Delta(q_0)}}b\|z\|_1+\frac{\|z\|_1^2}{b^2}\right)
 <\frac1{32}\widehat\Delta(q_0).                                 \tag{7}
\]

Thus \(|b^{-2}/\widehat\Delta(q_0+z/b)|\le1/15\).
Finite Fourier orthogonality and Cauchy–Schwarz give
\(\sum_l|w_b(q_\mu)\prod_\nu w_b(q_\nu)|
 \le\exp(4\|\operatorname{Im}k\|_1)\).
The alias remainder is bounded by \(8/105\); all noises together by
\((9/8)\exp(1/8)\le9/7\). Their sum is less than 3.
Finally \(1/15+3/992<1/10\), proving the last bound in (6).

There is the exact identity

\[
 \sum_\mu\frac{d_{-,\mu}d_{+,\mu}}{w_b(k_\mu/b)}
 =b^2\widehat\Delta(k/b)=A_b(k).                                 \tag{8}
\]

At vanishing coordinate arguments the factors are defined by the finite
sums. Thus the scalar denominator of (3) factors as

\[
\begin{aligned}
 \sum_\mu d_{-,\mu}F_\mu^{-1}d_{+,\mu}&=A_b(k)^2T(k),\\
 T(k)&=\frac1{\prod_\nu w_b(k_\nu/b)}
 -\sum_\mu\frac{d_{-,\mu}d_{+,\mu}E_\mu}
                   {P_\mu(P_\mu+A_bE_\mu)}.
\end{aligned}                                                     \tag{9}
\]

Indeed \(F_\mu^{-1}=A_b r_\mu\) and
\(\sum d_-r_\mu d_+=A_bT\). The first term of \(T\) differs from one by
at most \(1/30\), and the second has modulus at most \(25/6944<1/200\).
Consequently

\[
 |T-1|<1/24,\qquad |T^{-1}|<2.                                  \tag{10}
\]

After substitution, the nonsingular continuation of (3) is

\[
 H_j(k)=A_b\operatorname{diag}(r_\mu)
 -\frac{(r_\mu d_{+,\mu})_\mu(d_{-,\nu}r_\nu)_\nu^T}{T}.          \tag{11}
\]

Its entries are holomorphic throughout the domain, including every zero
of \(A_b\). Equations (6), (10) and
\(\sum|d_+|^2,\sum|d_-|^2\le1/960\) imply \(\|H_j\|<1\) there.

## 3. One explicit strip away from zero

Define conservative constants independent of \(j\):

\[
\begin{aligned}
 \delta_0&=(4096\pi^2)^{-1},&
 r_0&=(8192\pi)^{-1},&M&=8/\delta_0,\\
 L&=128/\alpha+65536M/(\alpha^2r_0),\\
 \delta&=\min\{r_0/2,\ \alpha r_0/(64M),\
                         \delta_0^2/(38L),\ 1/128\},\\
 M_H&=32/\alpha+1245184/(\alpha^2\delta_0^2).
\end{aligned}                                                     \tag{12}
\]

For a real principal momentum with \(\sum|k_\mu|\ge1/64\),
its Euclidean norm is at least \(1/128\); hence
\(\widehat\Delta(k)\ge\delta_0\). Every alias satisfies
\(\widehat\Delta(q)\ge\delta_0/b^2\).
On the polydisc \(|z_\mu-k_\mu|\le r_0\) the total displacement is at most
\(\sqrt{\delta_0}/32\). The estimate (7) keeps denominators away from zero;
finite Fourier orthogonality proves \(|F_\mu(z)|\le M\), including noises.
Cauchy's estimate on the half polydisc gives
\(|\partial_\nu F_\mu|\le2M/r_0\). If
\(\sum|\operatorname{Im}z_\mu|\le\delta\), then

\[
 |F_\mu(z)|\ge\alpha/32,\quad |F_\mu(z)^{-1}|\le32/\alpha,\quad
 |\partial_\nu F_\mu(z)^{-1}|\le2048M/(\alpha^2r_0).               \tag{13}
\]

At real momentum the denominator of (3) is at least
\(\widehat\Delta(k)^2/19\ge\delta_0^2/19\).
Each coordinate derivative is bounded by \(L\), using
\(|\partial(d_-d_+)|\le4\) and \(\sum|d_-d_+|\le32\).
Therefore

\[
 \left|\sum_\nu d_{-,\nu}F_\nu^{-1}d_{+,\nu}\right|
 \ge\delta_0^2/38,\qquad \|H_j(z)\|\le M_H.                       \tag{14}
\]

If \(\sum|\operatorname{Re}z_\mu|<1/64\), the near-zero calculation
applies because \(\delta\le1/128\). The analytic expressions agree on
overlaps by (3) and (11). Thus there is one periodic holomorphic symbol on

\[
 \sum_\mu|\operatorname{Im}z_\mu|<\delta,\qquad \|H_j(z)\|\le M_H. \tag{15}
\]

Cauchy shifting by \(\delta/8\) in each of four coordinate signs gives
infinite-lattice coefficients bounded by
\(M_H\exp(-\sigma|x-y|_1)\), where \(\sigma=\delta/8\).
Finite-volume kernels are periodizations. Their weighted row and column
sums are bounded by the corresponding infinite-lattice sums.

## 4. A uniform next-step gap in the actual forest chart

At the next block fix the increasing-coordinate fine forest used by the
Majorana average. The compact gauge-orbit variables remain in the original
integral as normalized Haar variables. There are 244 nonforest fine links
per 81-site cell; the new soft kernel has not solved away a coarse link.
The conditional free quadratic matrix on these coordinates is

\[
 H_j\big|_{\mathrm{forest\ coordinates}}+B_3^\dagger B_3.         \tag{16}
\]

Here \(B_3\) is exactly the derivative of the new kernel. In this chart root
connector line integrals vanish, so it is the arithmetic average of all 81
translated straight paths of length three.

Let \(T_3u\) be the old straight coarse-edge sum, used only as an auxiliary
test of the same complete field \(u\). Take \(u_T\) supported on the four
old last edges per cell, with \(T_3u_T=T_3u\).
The previously certified 192 loop bound applies to \(u-u_T\).
Using \(\|\operatorname{curl}\|^2\le16\) gives

\[
\begin{aligned}
 \|u\|^2&\le2\|u-u_T\|^2+2\|u_T\|^2\\
 &\le768\|\operatorname{curl}u\|^2+12290\|T_3u\|^2.
\end{aligned}                                                     \tag{17}
\]

For each offset, the difference between its translated path with connectors
and the old straight path is filled by at most 18 elementary plaquettes:
move a length-three line through at most two steps in each transverse
direction. The plaquettes lie in a box of side at most six. A fixed
plaquette belongs to at most \(4\cdot3^4=324\) such coarse-edge boxes.
Average over all 81 offsets and apply Cauchy–Schwarz before summing:

\[
 \|(T_3-B_3)u\|^2\le5832\|\operatorname{curl}u\|^2,\qquad
 \|T_3u\|^2\le2\|B_3u\|^2+11664\|\operatorname{curl}u\|^2.        \tag{18}
\]

It follows that

\[
 \|u\|^2\le143351328\|\operatorname{curl}u\|^2
                         +24580\|B_3u\|^2.                     \tag{19}
\]

Combining this with (4) proves

\[
 \boxed{\left\|\left(H_j\big|_{\mathrm{forest}}
                   +B_3^\dagger B_3\right)^{-1}\right\|
                       \le2723675232.}                         \tag{20}
\]

Every nonforest link and color occurs. The remaining gauge-orbit variables
are retained by the exact compact change of variables. This is a bound for
the actual new repeated free family, not for a repeatedly substituted
first-step Wilson Hessian.

## 5. Exponential inverse locality and linear reconstruction

Put \(q=e^{-\sigma/2}\) and define

\[
\begin{aligned}
 Q_H={}&4M_H e^{\sigma/2}
 \left[\left(\frac{1+q}{1-q}\right)^4
       +\frac{8q(1+q)^3}{(1-q)^5}\right]
       +\frac{11}{9}e^{11\sigma/2},\\
 \tau={}&\min\left\{\sigma/2,\
           \frac1{2(2723675232)Q_H}\right\}.
\end{aligned}                                                     \tag{21}
\]

The first term bounds the kinetic kernel's weighted first distance moment,
including four edge orientations and at most unit edge-midpoint displacement.
For the block term the absolute row sum of \(B_3\) is at most 3 and its column
sum at most \(1/27\). Thus those of \(B_3^\dagger B_3\) are at most \(1/9\),
with support distance at most 11, giving the second term.

Conjugation of (16) by multiplication with
\(\exp(\tau\operatorname{dist}(e,e_0))\) changes its operator norm by at most
\(\tau Q_H\le1/(2\cdot2723675232)\).
A Neumann series gives the complete conditional covariance

\[
 \boxed{\|G_j(e,e')\|\le5447350464
             \exp[-\tau\operatorname{dist}(e,e')].}              \tag{22}
\]

This uses the three-color block norm. The linear conditional mean is exactly
\(G_jB_3^\dagger\bar A\); (22) and the displayed finite row and column bounds
give volume- and step-independent exponentially weighted reconstruction
bounds.

The nonlinear kernel normalization, interacting fermionic background
dependence and connected exterior integration norm remain separate inputs.
Equations (15), (20), and (22) settle free gauge locality and the conditional
gap for the new exact map. They do not prove that interacting outputs remain
in a proposed small-field class.
