# The signed Wilson Ward quotient on a growing interval of times

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6 /root, derivation. 12 December 2026, Los Angeles.
Input main **5a30a25aeb748d2d64b7ccd8c702c519a2b53093**.

## 1. Calibration and result

In the [November QCD source, Pearls.lean, Apollo, backs and destiny](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Affina/Pearls.lean#L21-L62)
the unrescaled divergence identities precede division by the mass
sums and differences. Positivity and distinctness give the nonzero
divisors in lines 56–62. Those hypotheses do not apply to a single
massless Majorana field. Here the divisor is the original **mixed**
determinant. We bound it before taking the quotient.

Use the [two readouts and currents (1)–(5)](../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md)
**559730c22753e2559903b381b06d4f3cdb5af2f7**.
Keep the original signed adjoint Majorana integral with Wilson
parameter one, periodic links and spatial spin, antiperiodic time,
$\beta=4/g^2=4\log N$, $3\mid N$, $N\ge36$, $|m|\le1/2592$,
$E_*=|\log(1+m)|$. The proof works also for all sufficiently large
integer periods and $\beta/\log N$ in any fixed compact positive
interval. Keep the original point probe and full spatial sink,
all clover leaves and the unit central difference $\partial_0^c$.
Write $c_i,e_i$ for the two readouts of the full and electric
sinks against the full probe. In particular
$\tau_1=\partial_0^c e_2,\ \tau_2=\partial_0^c e_1$. With the
original thermal partition $Z_N$,

$$
 \begin{aligned}
 P/Z_N^2
   &=(\partial_0^c c_1)(\partial_0^c e_2)
                   -(\partial_0^c c_2)(\partial_0^c e_1),\\
 \widehat\delta/Z_N^2
   &=c_1\partial_0^c e_1-c_2\partial_0^c e_2 .
 \end{aligned}                                                       \tag{1}
$$

For integer $4\le t\le N/2$ we use a single error $\epsilon_N$
from the cumulative two-weight spectra in §2. It is independent
of the time, tends to zero and includes $N^{-4}$. When $t$ is
large enough and $t^4 e^{tE_*}\epsilon_N$ is sufficiently small,

$$
 \boxed{\begin{aligned}
 c (|m|+t^{-1})t^{-8}e^{-2tE_*}
 &\le \frac{\widehat\delta}{Z_N^2g^4}
 \le C (|m|+t^{-1})t^{-8}e^{-2tE_*},\\
 \left|\frac{P}{\widehat\delta}-\sinh(\log(1+m))\right|
 &\le C\left[
    \frac{|m|}{t}+t^{-4}
        +(|m|+t^{-1})t^4e^{tE_*}\epsilon_N\right].
 \end{aligned}}                                                       \tag{2}
$$

Here and below constants can be taken uniform on the whole cap.
In particular the entire interval

$$
              t_0\le t\le \lfloor\log(1/\epsilon_N)\rfloor             \tag{3}
$$

is available for all sufficiently large $N$, with fixed sufficiently
large $t_0$. Its upper end diverges. Indeed $E_*\le1/2591$, so
$t^j e^{tE_*}\epsilon_N$ tends to zero there for **every** fixed
$j\ge0$. The error on the second line of (2) is then at most
$C(|m|/t+t^{-4})$. Thus for some fixed $K$ the numerator has
the sign of $m$ throughout $K t^{-4}\le |m|\le1/2592$, with

$$
               \frac{|P|}{Z_N^2g^4}
       \ge c |m|(|m|+t^{-1}) t^{-8}e^{-2tE_*}.                       \tag{4}
$$

This follows by the mean value theorem on $\sinh(\log(1+m))$,
increasing $t_0$ and then $K$, and finally enlarging $t_0$ to
keep both ends inside the cap. The numerator is continuous in
$m$ by the original finite integrals. It has at least one zero
between the two signs and **every** zero on the cap is regular
in the sense $\widehat\delta>0$. This makes no assertion about
the mass derivative at a zero. The interval (3) does not contain
the prescribed $t=N/3$ for large $N$.

## 2. An absolute error at all separated times

Use the [current form (2) and spin reconstruction (8)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**
and the [sheet measures (1)–(4)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**.
For each unit list $z$ on the eight electric and magnetic outputs
use zero total spatial momentum. Let $\mu,\nu$ be the actual and
reference measures of the **adjoint** row $R(z)^\dagger$, in
signed energy $E=-\log r$ for transfer ratio $r$. Use

$$
 \epsilon_N=N^{-4}+
 \sup_{m,z,x}\big|\mu((-\infty,x])-\nu((-\infty,x])\big|,           \tag{5}
$$

where $x$ is real and the other bounds are as above. One can
include the stated compact coupling interval in the supremum.

The reference has no atoms. Its two energies are
$\pm(E_g(k)+E_f(k))$, where $E_g=\omega(k)$ is the free
gauge energy, $E_f=E_m(-k)$ the Wilson energy. They are
nonconstant and real analytic off the origin on the punctured
three-torus, and the weights have bounded densities in momentum.
For the level-set assertion, at every point of a level some
finite directional derivative is nonzero, by analyticity and
connectedness. On a small box it keeps its sign. Each line in
this direction meets the level only finitely often by Rolle's
theorem. Use a countable cover and Fubini. The origin is null.
The reference depends weakly continuously on $(m,z)$ by bounded
convergence away from zero momentum. Along any converging
subsequence of these parameters the sheet theorem gives the
same weak limit for both measures on the compactified energy
line, using $r/(1+r)$. The reference supports lie in a common
finite interval. Partition this interval with extended end
points so that each piece of the limiting measure has mass
below any prescribed positive tolerance. Convergence at the
finitely many cuts and monotonicity control every other cut.
Compactness of the parameter set therefore proves
$\epsilon_N\to0$.

The exact multipliers for $c_i/g^2,e_i/g^2$ and their negative
time differences multiplied by $t$ are

$$
      f_t(E)=\frac{e^{-tE}}{1+e^{-NE}},\qquad t\sinh E\, f_t(E).
$$

Their total variations on the energy line are bounded by an
absolute constant. The first is log concave with maximum at
most one. The magnitude of the second is log concave on each
half-line, zero at its two ends, and bounded by
$t|E|e^{-(t-1)|E|}$. Integration by parts against (5) and
polarization thus cost at most $C\epsilon_N$ even for the mixed
forms. Both multipliers act on the actual thermal measure with
both time placements.

In the reference only, replace $f_t$ by
$\mathbf1_{E>0}e^{-tE}$. For $E>0$ the error costs at most
$e^{-(N+t)E}$, and for $E<0$ at most $e^{-(N-t)|E|}$.
The same errors with $t|\sinh E|$ cost at most
$C e^{-N|E|/4}$ on the reference support. The weights are
bounded by $C|k|$ and $|E|\ge c|k|$ by sheet §5. Radial
integration costs $C N^{-4}$. Thus all four readings divided
by $g^2$ and their $t$-weighted differences differ from the
forward integrals by at most $C\epsilon_N$.

## 3. Evaluating the forward integrals

Use the symbols in [ordered coefficient (4)–(7)](../stage45_ordered_physical_ward_20261128/ordered_ward_next_coefficient.md)
**e1043e7926bb2a200acf7243ac2fe1d208772019**.
For $k$ in the principal cube set $h_i=2\sin(k_i/2)$,
$r_i=\cos(k_i/2)$, $H=|h|^2$, $b=1+m+H/2$ and
$S^2=|\sin k|^2$ in the Euclidean spatial metric. Then

$$
 \begin{aligned}
 \cosh E_g&=1+H/2,&
 \cosh E_f&=(b^2+1+S^2)/(2b),&
 A_f&=b-\cosh E_f,\\
 \mathrm E&=(1+H/4)\sum_{i\ \mathrm{spatial\ axes}}r_i^2(H-h_i^2),&
 \mathrm B&=\sum_{i<j\ \mathrm{spatial\ planes}}r_i^2r_j^2(h_i^2+h_j^2).
 \end{aligned}
$$

Write $s_g=\sinh E_g,\ s_f=\sinh E_f$. With
$d^3k/(2\pi)^3$ the original Fourier measure the forward
answers for $c_1,e_1,c_2,e_2$ in the units of §2 are

$$
 \int\frac{3e^{-t(E_g+E_f)}}{b s_g s_f}
 \begin{pmatrix}
   A_f(\mathrm B-\mathrm E)\\
   -A_f\mathrm E\\
   (\mathrm E+\mathrm B)s_f+2\mathrm B s_g\\
   \mathrm E s_f+\mathrm B s_g
 \end{pmatrix}
 \frac{d^3k}{(2\pi)^3}.                                               \tag{6}
$$

For $-\partial_0^c$ insert $\sinh(E_g+E_f)$ in the integrand.
We verify (6) directly from the sheet limit. This avoids any
interchange of the fixed-period weak-coupling and joint limits.

In the [Clifford frame (2)](../continuum_20261124/all_slab_majorana_transfer.md)
take the Pauli matrices $\sigma_i$ and the antisymmetric
two-spin matrix $\epsilon$ with $\epsilon_{12}=1$.
For the [free matrix (4)](../joint65_20261211/wilson_fock_limit_dec12.md)
**f16b0bda11775e81fbec2a49f78dcd4f758888c7**
at $-k$ the projection is $(S_0-e^{-E_f}1)/(2s_f)$.
Multiply on the left by the coherent row matrix
with upper right block $e^{E_f/2}\epsilon$, lower left
$e^{-E_f/2}1$ and zero diagonal blocks, and on the right
by its adjoint. The resulting Gram matrix is

$$
 \frac1{2b s_f}\begin{pmatrix}
 s_f-A_f&-\sigma\cdot\sin k\\
 -\sigma\cdot\sin k&s_f+A_f
 \end{pmatrix}.                                                       \tag{7}
$$

In fact the two diagonal numerators are $e^{E_f}-b$
and $b-e^{-E_f}$, and the off-diagonal follows from
$\epsilon^2=-1$.

Use real unit transverse polarizations $u$ perpendicular
to $h$ after removing the bond phases $e^{ik_i/2}$ from
the curl. Let $v$ have components $r_i u_i$ and let
$w=(\sin k)\times v$. The clover bond row in plane $0i$
is $s_g v_i/\sqrt{2s_g}$, and in plane $ij$ it is
$\mathrm i r_i r_j(h_i u_j-h_j u_i)/\sqrt{2s_g}$.
Indeed the four offsets contribute the cosine factors
and $\sqrt{H(H+4)}=2s_g$. Suppressing $1/\sqrt{2s_g}$,
the electric operator has both off-diagonal blocks
$\mathrm i s_g\sigma\cdot v$, and the magnetic one both
diagonal blocks $-\sigma\cdot w$, with other blocks zero.

In the direct Gram matrix of the outputs the two spin
halves, ordered $+,-$, therefore have traces with common
factor $2/(4b s_g s_f)$ and respective numerators

$$
 \begin{array}{c|cc}
 &+&-\\ \hline
 EE&s_g^2|v|^2(s_f+A_f)&s_g^2|v|^2(s_f-A_f)\\
 BB&|w|^2(s_f-A_f)&|w|^2(s_f+A_f)\\
 EB,\ BE\ \text{each}&s_g|w|^2&s_g|w|^2 .
 \end{array}
$$

For example the mixed trace uses
$-v\cdot((\sin k)\times w)=|w|^2$. Summing the two
polarizations gives $\mathrm E,\mathrm B$ for
$s_g^2|v|^2,|w|^2$ respectively by the projector
$1-hh^T/H$. The term removed by this projector vanishes
in the curl. The actual measure in §2 uses the **adjoint**.
The unitary $-C\gamma_0$ exchanges the halves for both
plane types. Thus the scalar readings take minus the
direct difference, the vector readings the sum. The
electric sink has just one mixed order. The three colors
now give (6).

## 4. Uniform control even when the rest energy dominates

Set $v=|k|$ in this section. The gauge energy satisfies
$cv\le E_g\le Cv$. Moreover $0\le E_f-E_*\le Cv$ and
$c(|m|+v)\le s_f\le C(|m|+v)$. Indeed, for $d=1+m$
and $w_i=1-\cos k_i$,

$$
 2b(\cosh E_f-\cosh E_*)
  =(d+2-d^{-1})H/2+2\sum_{i<j\ \mathrm{spatial\ planes}}w_iw_j .
$$

The right side lies between $c v^2$ and $C v^2$ and
$b,b^{-1}$ are bounded. Equivalently $s_f^2$ is
$\sinh^2 E_*$ plus a quantity between $c v^2$ and $C v^2$.
Also $|A_f|\le s_f$ by $s_f^2-A_f^2=S^2$.
At zero momentum $A_f=\sinh(\log d)$. On the whole cube,

$$
 \begin{aligned}
 A_f&=m+\frac{H^2/4+\sum_{i\ \mathrm{spatial\ axes}}w_i^2-m^2}{2b},\\
 |A_f-\sinh(\log d)|&\le C(m^2 v^2+v^4),\\
 |\mathrm E-2v^2|+|\mathrm B-2v^2|&\le C v^4,\\
 0\le\frac{\sinh(E_g+E_f)}{s_g+s_f}-1
 &=\frac{s_g(\cosh E_f-1)+s_f(\cosh E_g-1)}{s_g+s_f}
 \le C v(|m|+v).
 \end{aligned}                                                       \tag{8}
$$

For clarity let $C_i,L_i$ stand for the integrals in
(6) for $c_i,e_i$ and let $U_i=-\partial_0^c C_i$,
$V_i=-\partial_0^c L_i$. Use $A=t^{-4}e^{-tE_*}$ and
$D=|m|+t^{-1}$ for the two bounds in this paragraph.
The density of $C_2$ is bounded by $Cv e^{-t(E_*+cv)}$
and is at least $cv e^{-t(E_*+Cv)}$ on a fixed ball.
That of $U_2$ has an additional factor bounded above
and below by positive constants times $|m|+v$. Hence

$$
 c A\le C_2\le C A,\qquad c A D\le U_2\le C A D .
$$

Use the shell $1/t\le v\le2/t$ for the lower bounds.
An extra $v^j$ in the upper bounds costs $C_j t^{-j}$
by rescaling the radial integral. Since the differences
of the vector numerators and twice their electric parts
are $(\mathrm B-\mathrm E)s_f$, (8) gives

$$
 \begin{aligned}
 |C_1|&\le C A/t^2,&
 |U_2-2V_2|&\le C A D/t^2,\\
 |U_1|&\le C A(|m|t^{-2}+t^{-6}),&
 |2V_1+\sinh(\log d) C_2|&\le C A(|m|/t+t^{-4}).
 \end{aligned}                                                       \tag{9}
$$

For $U_1$ use $\sinh(E_g+E_f)/s_f\le C$ and
$|A_f|\le C(|m|+v^4)$. For the last bound replace
the factor $\sinh(E_g+E_f)$ in $-2V_1$ by $s_g+s_f$
and $A_f$ by its value at zero using (8). The difference
between $2\mathrm E(s_g+s_f)$ and the third numerator in
(6) is $(\mathrm E-\mathrm B)(s_f+2s_g)$.

By §2 the actual four entries $c_i/g^2,-\partial_0^c c_i/g^2$
and their electric counterparts differ from these integrals
by at most $C\epsilon_N$ for values and $C\epsilon_N/t$
for differences. In the forward formulas (1) the determinant
$C_2 V_2-C_1 V_1$ lies between $c A^2D$ and $C A^2D$,
using $|V_1|\le C A D$. Also

$$
 \left|\frac{U_1V_2-U_2V_1}{C_2 V_2-C_1 V_1}-\sinh(\log d)\right|
       \le C(|m|/t+t^{-4})
$$

by (9), dividing first by $C_2 V_2$ and using
$U_2/V_2=2+O(t^{-2})$. Restoring the actual entries
costs at most $C A D\epsilon_N$ in the scaled determinant
and $C A D^2\epsilon_N$ in the scaled numerator when
$\epsilon_N/A$ is small. This proves (2). The two products
in (1) retain independent integrations throughout.

[Exact tests](check_wilson_signed_clock_window_dec13.py)
check the spin order, curl, dispersion, multipliers and
the determinant calculation. The cumulative error (5)
has no proved rate sufficient for a physical-fraction time.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
