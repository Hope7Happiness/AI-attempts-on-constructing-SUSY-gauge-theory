# The pure contact in the vacuum current pair

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/currents. Inputs, two
routes and scope as in [the extension proof](extension.md). This is
an explicit example of [the derivative contacts (5)](ward.md). It
also distinguishes them from the operator stress term (6).

In the prescribed averaged extension, with $\sigma=1$ on Wilson and
$\sigma=-2$ on overlap, we obtain
\[
 \boxed{\displaystyle
 \partial_\alpha\langle S_\alpha(x) S_\nu(0)^T\rangle_R
 =\frac{\sigma}{64\pi^2}
       \Delta(4\partial_\nu\gamma\cdot\partial-\gamma_\nu\Delta)
       \delta(x)\,C .}                                             \tag{1}
\]
The local vacuum variation of the single Wick vertex vanishes. All of
(1) is a derivative contact. In particular it does not alter the rigid
normalization. The coefficient pertains to this scheme.

## 1. Both Laurent orders

First pair with $\sum_a F^a_{rs}(0)\lambda^a(0)^T$, using one plane $r<s$.
Write $x=b\omega$, $b>0$, $|\omega|=1$, $t$ on the curvature edge and
$u$ on the spin edge. For any vector $z$ define
\[
 W_{rs}(z)=\sum_k(\gamma^{ks} z_k z_r-\gamma^{kr} z_k z_s).
\]
Each derivative is in four-space. Since
\[
 -\partial_k\partial_r G_t
 =\frac{2(1-t)\mu^{2t} b^{2t-4}}{4\pi^2}
   [\delta_{kr}-(4-2t)\omega_k\omega_r],
 \qquad
 \partial_k G_u=-\frac{2(1-u)\mu^{2u} b^{2u-3}}{4\pi^2}\omega_k ,
\]
the pair before taking its divergence is
\[
 -\frac{12\sigma(1-t)(1-u)\mu^{2(t+u)}}{16\pi^4}
 b^{2(t+u)-7}
 [2\gamma^{rs}-(4-2t)W_{rs}(\omega)]
 \gamma_\alpha\gamma(\omega) C .
\]
The factor three counts colors. The derivative on $b^{2(t+u)-7}$
and $\gamma(\omega)$ supplies $2(t+u)-7+3=2(t+u)-4$ in units
of the power $b^{2(t+u)-8}$. The angular derivative on $W$ obeys
\[
 \begin{aligned}
 b\sum_\alpha(\partial_{x_\alpha}W_{rs}(\omega))
                      \gamma_\alpha\gamma(\omega)
 &=-2(\gamma_s\omega_r-\gamma_r\omega_s)\gamma(\omega)
   -2\gamma(\omega)\gamma^{rs}\gamma(\omega)-2W_{rs}(\omega)\\
 &=-2\gamma^{rs}+4W_{rs}(\omega).
 \end{aligned}
\]
Here $W_{rs}(\omega)=\gamma(\omega)(\gamma_s\omega_r-\gamma_r\omega_s)$
and $\gamma(\omega)\gamma^{rs}\gamma(\omega)=\gamma^{rs}-2W_{rs}(\omega)$.
The differentiated bracket is therefore
\[
 4u\gamma^{rs}-2(t+u)(4-2t)W_{rs}(\omega).
\]
These computations are in the initially regular region and hence continue
to the contact. Only the degree-four Taylor term of the test has a pole
through zero, with radial denominator $2(t+u)$. Every other radial term
is regular there and is multiplied by a vanishing coefficient.
Averaging the two orders sends $u/(t+u)$ to $1/2$. Thus on a test $\phi$
the result is
\[
 -\frac{12\sigma}{16\pi^4}
 \int_{S^3}[\gamma^{rs}-4W_{rs}(\omega)] C\,
          \frac{(\omega\cdot\partial)^4\phi(0)}{4!}\,d\omega .     \tag{2}
\]
There is no logarithm of $\mu$ left in this divergence.

## 2. Projection onto the second current

Test the homogeneous fourth jet on $(p\cdot x)^4$ for an arbitrary real
vector $p$. The spherical moments are
\[
 \begin{aligned}
 \int_{S^3}(p\cdot\omega)^4\,d\omega &=\pi^2 |p|^4/4,\\
 \int_{S^3}W_{rs}(\omega)(p\cdot\omega)^4\,d\omega
 &=\pi^2\left(\gamma^{rs}|p|^4/16+W_{rs}(p)|p|^2/8\right).
 \end{aligned}
\]
For rank four and six use the paired deltas with factors
$2\pi^2/(4\cdot6)$ and $2\pi^2/(4\cdot6\cdot8)$, obtained by taking
the traces recursively from the unit sphere. In the second line,
pairing the two distinguished slots together gives $6\gamma^{rs}$,
and pairing them to two of the four $p$ slots gives $12 W_{rs}(p)$
with the indicated powers of $|p|$. Equation (2) now gives
$3\sigma W_{rs}(p)|p|^2 C/(8\pi^2)$.

Multiply on the right by $(\gamma^{rs}\gamma_\nu)^T$ and sum $r<s$.
Since $C(\gamma^{rs}\gamma_\nu)^T=\gamma_\nu\gamma^{rs}C$,
use
\[
 \sum_{r<s}W_{rs}(p)\gamma_\nu\gamma^{rs}
       =4p_\nu\gamma(p)-|p|^2\gamma_\nu .
\]
For $p$ on one axis only the three planes containing that axis remain,
giving signs $+,+,+$ along it and $+,-,-$ on each other axis. Rotate
back. The fourth derivative on $(p\cdot x)^4$ costs $4!=24$, so
$3/(8\cdot24)=1/64$, proving (1) by polarization.

As a check on the scheme dependence, a local pair addition with kernel
\[
 -\frac{\sigma}{64\pi^2}
 \left[6\partial_\alpha\partial_\nu\gamma\cdot\partial
   -(\delta_{\alpha\nu}\gamma\cdot\partial
        +\gamma_\nu\partial_\alpha+\gamma_\alpha\partial_\nu)\Delta
 \right]\delta(x) C
\]
has opposite divergence. It is odd under reversal of the displacement,
graded exchange compatible and gamma traceless on the first leg since
$\gamma_\alpha\gamma_\nu\partial_\alpha
=2\partial_\nu-\gamma_\nu\gamma\cdot\partial$.
This tests the primitive pair only. We retain (1) throughout rather
than changing a single graph independently of the remaining contacts.

I ran `python3 -I -B check_contacts.py` with SymPy 1.14.0 in this
directory. All 688 exact checks passed, including the 35 degree-four
monomials for each of four vector components in each basis, and the
off-shell spin terms. These checks test identities in finite dimensions.
The distributional limits and compatibility proofs are analytic.
