# The thermal Ward reference and an unavoidable discrepancy at physical time

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2d52866867a67410928b43a1cee60bc93e99553d**.

## 1. Two sheets and the original readings

This independently checks the [thermal-clock calculation
by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7669073767).
We prove its reference signs and show that its proposed
transfer hypothesis **fails**, even with arbitrary
recentering of each cumulative discrepancy.

Use the [signed comparison (1), (5)–(8)](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**
and the [prescribed-clock appendix (27)–(32)](wilson_prescribed_clock_response_dec13.md)
**fecae7e15811c179558f5276024435ef7f5729b7**.
Keep periodic links and spatial fermions, antiperiodic
time, $\beta=4/g^2=4\log N$, $3\mid N$, $t=N/3$,
$m=\mu/N^4$ with $\mu$ in a fixed compact real interval.
All the limits below on this window are uniform there.

Write $C_i,L_i$ for the full and electric **reference**
readings in units of $g^2$, and $U_i,V_i$ respectively
for their negative centered unit differences. Use the
continuous momentum integral of [sheet (3)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**,
at total spatial momentum zero. With $E=E_g+E_f$ the
sum of the gauge and fermion energies, set
$f_t(E)=e^{-tE}/(1+e^{-NE})$. The forward densities
before the time multiplier are those of signed (6),

$$
 \frac3{b s_g s_f}
 \begin{pmatrix}
   A_f(\mathrm B-\mathrm E)\\
   -A_f\mathrm E\\
   (\mathrm E+\mathrm B)s_f+2\mathrm B s_g\\
   \mathrm E s_f+\mathrm B s_g
 \end{pmatrix}
 \frac{d^3k}{(2\pi)^3}
                     \quad(C_1,L_1,C_2,L_2).                       \tag{1}
$$

Here $h_i=2\sin(k_i/2)$, $r_i=\cos(k_i/2)$,
$H=|h|^2$, $b=1+m+H/2$, $\cosh E_g=1+H/2$,
$2b\cosh E_f=b^2+1+|\sin k|^2$, $s_g=\sinh E_g$,
$s_f=\sinh E_f$ and $A_f=b-\cosh E_f$ in the
spatial Euclidean metric. The two clover factors are

$$
 \mathrm E=(1+H/4)\sum_{i\ {\rm spatial\ axes}}r_i^2(H-h_i^2),
 \qquad
 \mathrm B=\sum_{i<j\ {\rm spatial\ planes}}r_i^2 r_j^2(h_i^2+h_j^2).
$$

Multiply the first two entries by $f_t(E)-f_t(-E)$ and
the last two by $f_t(E)+f_t(-E)$. Indeed the second
sheet exchanges the adjoint and direct rows. The
adjoint acts by $-C\gamma_0$ exchanging the spin
halves for both fields. In the direct Gram table
of signed §3 the electric and magnetic diagonal
differences reverse under this exchange, their sums
are unchanged, and both mixed orders have the same
real trace on each half. Thus also the reading with
just one mixed order has these parities. This agrees
with the [exact reflection law (10)](../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md)
**559730c22753e2559903b381b06d4f3cdb5af2f7**.
For $U_i,V_i$, each sheet acquires its signed $\sinh$
of energy. Equivalently interchange the sum and
difference and multiply by $\sinh E$.

## 2. Uniform scaling and signs

Since $|\sin k|^2=H-\sum_{i\ {\rm spatial\ axes}}h_i^4/4$
and $r_i^2=1-h_i^2/4$, direct subtraction gives

$$
 \begin{aligned}
 2b A_f &=2m+m^2+mH+
          (H^2+\sum_{i\ {\rm spatial\ axes}}h_i^4)/4,\\
 \mathrm E-\mathrm B
  &=\frac14\sum_{i<j\ {\rm spatial\ planes}}
   \left[r_i^2 h_j^2(H+h_j^2)+r_j^2 h_i^2(H+h_i^2)\right]
                           \in[0,H^2].
 \end{aligned}                                                       \tag{2}
$$

Take $k=q/N$, $u=|q|>0$. Along a convergent sequence
of $\mu$ with limit $\mu_0$, the dispersion equations
give $N E_g,N E_f,N s_g,N s_f\to u$ and $b\to1$.
In particular $2b(\cosh E_f-1)=(m+H/2)^2+|\sin k|^2$.
Consequently

$$
 N^4 A_f\longrightarrow
  \mu_0+(u^4+\sum_{i\ {\rm spatial\ axes}}q_i^4)/8,\qquad
 N^2\mathrm E,N^2\mathrm B\longrightarrow2u^2 .
$$

The mean fourth power of each unit direction cosine
is $\frac12\int_{-1}^1 x^4dx=1/5$, so the mean first
limit is $\mu_0+u^4/5$. With $v=|k|$, signed (8)
and (2) give $s_g\ge c v$, $s_f\ge c(v+|m|)$,
$|A_f|\le C(|m|+v^4)$ and
$cv\le E\le C(v+|m|)$. Thus, in order, the four
densities in (1) without the Fourier element are
bounded in modulus by constants times

$$
          (|m|+v^4)v^2,\qquad |m|+v^4,\qquad v,\qquad v .
$$

Each time combination costs at most $2 e^{-cNv/3}$,
and the difference operation at most an additional
$C(v+|m|)$. After the indicated powers of $N$ and
the Jacobian $N^{-3}$, a polynomial in $u$ times
$e^{-cu/3}$ dominates the integrands extended by
zero to all of momentum space. Dominated convergence
along every such sequence proves uniformity.

For the radial integrals put

$$
 J_{j,\pm}=\int_0^\infty
       u^j\frac{e^{-2u/3}\pm e^{-4u/3}}{1+e^{-2u}}\,du .
$$

Before the multipliers, the vector densities multiplied
by $N$ tend to $24u,12u$. The electric scalar multiplied
by $N^4$ has angular mean tending to $-6(\mu_0+u^4/5)$.
Use $N\sinh E\to2u$ and radial measure $u^2du/(2\pi^2)$.
Writing the uniform limits as differences tending to zero
when the right side depends on $\mu$, we obtain

$$
 \begin{aligned}
 N^4(C_2,L_2)&\longrightarrow(12,6)J_{3,+}/\pi^2,\\
 N^5(U_2,V_2)&\longrightarrow(24,12)J_{4,-}/\pi^2,\\
 N^8 V_1&\longrightarrow-6(\mu J_{3,+}+J_{7,+}/5)/\pi^2,\\
 |C_1|&\le C N^{-9},\quad |L_1|\le C N^{-7},
                 \quad |U_1|\le C N^{-10}.
 \end{aligned}                                                       \tag{3}
$$

In the original product order,

$$
 \begin{aligned}
 N^9(C_2 V_2-C_1 V_1)&\longrightarrow144 J_{3,+}J_{4,-}/\pi^4>0,\\
 N^{13}(U_1 V_2-U_2 V_1)&\longrightarrow
               144 J_{4,-}(\mu J_{3,+}+J_{7,+}/5)/\pi^4,\\
 N^4\frac{U_1V_2-U_2V_1}{C_2 V_2-C_1 V_1}
               &\longrightarrow\mu+K,\qquad K=\frac{J_{7,+}}{5 J_{3,+}} .
 \end{aligned}                                                       \tag{4}
$$

To enclose $K$, denote by $S_s(n)$ the first $n$
terms in the alternating series

$$
  S_s=\sum_{\substack{j\ge0\\{\rm thermal\ images}}}
       (-1)^j[(3j+1)^{-s}+(3j+2)^{-s}] .
$$

Expanding the geometric denominator gives
$J_{s-1,+}=(s-1)!(3/2)^s S_s$ for $s=4,8$,
with absolute summability of the integrated terms.
Repeated integration by parts gives the factorial.
The terms decrease strictly in magnitude, so rational
arithmetic gives

$$
 807.36073040<
 \frac{1701\,S_8(200)}{2 S_4(201)}
 <K<
 \frac{1701\,S_8(201)}{2 S_4(200)}
 <807.36073043 .                                                     \tag{5}
$$

The reference signs at $-809$ and $0$ and the reference
bounds (30) of the appendix follow. Given the proposed
little-oh discrepancies, (31)–(32) would transfer the
strict denominator and endpoint signs, and every root
would have $N^4m\to-K$ by uniformity. This implication
is valid. Its premise is contradicted below.

## 3. A sharp lower bound independent of the cumulative offset

Use the actual two-weight energy measure $\mu_{\rm act}$
and the continuous reference $\nu$ for a reading of (1)
before multiplication by $f_t$. These include both sheets.
The actual measures have uniformly bounded total variation
by [current §2](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**
and finite polarization. For each fixed $0<d<1/320$,
the [exterior estimate (7)](wilson_exterior_edge_dec13.md)
**f3d78af4382a42ef9dcbe48d0dbc83b989024a2d**
with $d<c<c'<1/320$ gives, for some $\gamma>0$,

$$
  |\mu_{\rm act}|([-d g^2,d g^2])\le C e^{-\gamma N g^2},
 \qquad
  \int e^{-N|E|/6}\,d|\mu_{\rm act}|(E)\le C e^{-\gamma' N g^2}.      \tag{6}
$$

Use $a/g^2\to c$ there and reduce the positive exponent
to absorb the fixed powers of $1/g$. For the second
bound split at $d g^2$.

For a measure $\sigma$ write $F_\sigma(x)=\sigma((-\infty,x])$
and take the left limit $F_\sigma(0-)$ when forming the
centered primitive. Fubini on both half-lines gives

$$
 N\int_{\mathbb R}e^{-N|x|/6}
          |F_\sigma(x)-F_\sigma(0-)|\,dx
       \le6\int e^{-N|E|/6}\,d|\sigma|(E).                           \tag{7}
$$

There is equality for positive $\sigma$, including a
possible atom at zero. For either vector reading the
reference $\nu$ is even, positive and atomless. Its
centered primitive is odd. Pair $x,-x$ and use
$|y-z|+|-y-z|\ge2|y|$ to see that the minimum over
constant offsets $z$ is attained at the center.
By (6)–(7) the actual centered primitive changes this
minimum by at most $C e^{-\gamma' N g^2}$. Therefore

$$
 \boxed{\displaystyle
  \lim_{N\to\infty} N^4\inf_{z\in\mathbb C}
      N\int_{\mathbb R}e^{-N|x|/6}
          |F_{\mu_{\rm act}-\nu}(x)-z|\,dx
       =\begin{cases}
            69984/\pi^2 & C_2,\\
            34992/\pi^2 & L_2 .
         \end{cases}}                                               \tag{8}
$$

Indeed for $C_2$ multiply the reference integral on
the right of (7) by $N^4$ and use the two branches
of (1). The limit is

$$
 \frac{6\cdot2\cdot12}{\pi^2}
       \int_0^\infty u^3 e^{-u/3}du
    =\frac{144\cdot 3!\,3^4}{\pi^2}.
$$

The other reading has half the coefficient. The same
domination as in §2 applies, with the new exponential.
In particular the uncentered discrepancy of (27) can
never be $o(N^{-4})$ on this window.

The electric scalar also fails its $o(N^{-7})$ test.
For $x>0$ the limit of $N^7[F_\nu(x/N)-F_\nu(0)]$ is

$$
 -\frac1{\pi^2}\left[\mu (x/2)^3+\frac{3}{35}(x/2)^7\right] .
$$

Indeed integrate the angular mean in §2 up to $u=x/2$.
The boundary sphere is null and $NE\ge c u$. The limit
is even in $x$ by the signed sheet parity. The absolute
scaled primitive is bounded by $C(|x|^3+|x|^7)$ by the
same support constraint and (1)–(2). Thus convergence
holds in the norm with weight $e^{-|x|/6}dx$.
Distance to constants is Lipschitz in this norm.
The limiting polynomial on the positive half-line is
nonconstant for every $\mu$. Its distance to constants
is strictly positive, uniformly by compactness in $\mu$.
Equations (6)–(7) remove the actual centered primitive
also on this scale. The failure is therefore independent
of all three choices of cumulative offset.

## 4. Scope of the global and local comparisons

For the global error $\epsilon_N$ of signed (5), already
at $m=0$ the full vector reference obeys

$$
 \lim_{N\to\infty} g^{-8}\nu((-d g^2,d g^2])
    =\frac{24}{\pi^2}\int_0^{d/2} u^3\,du
    =\frac{3d^4}{8\pi^2}.
$$

Use $k=g^2 q$ in (1), so $E/g^2\to2|q|$, and the same
bounded-ball argument. The actual mass on this band
is exponentially small by (6). The vector reading is the
sum of four diagonal rows, each of squared coefficient
norm two. Thus its cumulative error is at most
$8\epsilon_N$ at either endpoint. Letting $d$ increase
to $1/320$ after the limit inferior yields

$$
  \boxed{\displaystyle
     \liminf_{N\to\infty}\frac{\epsilon_N}{g^8}
      \ge\frac3{128\pi^2\,320^4}.}                                   \tag{9}
$$

In particular the hypothesis $t^7\epsilon_N\to0$
in the prescribed-clock expansion forces
$t=o((\log N)^{4/7})$. It cannot justify physical time.

There is a wider relative obstruction. Fix $0<d<1/640$.
Uniformly for $-d g^2\le m\le1/2592$ one has

$$
  0\le\frac{c_2/g^2}{C_2}\le C e^{-\gamma N g^2}
               \qquad (t=N/3)                                      \tag{10}
$$

for some $\gamma>0$. Indeed choose $2d<c<c'<1/320$.
The decay rate $a=\log(1+m+c g^2)$ in exterior (6)
exceeds $E_*=|\log(1+m)|$ by at least a fixed positive
multiple of $g^2$. For $m\ge0$ use the mean value
theorem, and for $m<0$ use
$(1+m)(1+m+c g^2)\ge1+(c-2d)g^2-dc g^4$.
The positive vector reference dominates half the forward
integral, bounded below by a constant times
$t^{-4}e^{-t E_*}$ in signed §4. This proves (10).

These results strengthen the [previous bare-window
obstruction (8)–(9)](../stage45_ordered_physical_ward_20261128/ordered_ward_physical_window.md)
**69a137e6182051e8dc6a6da3c71b249aa699b0e5**.
The actual amplitudes being small does not determine
their quotient. No sign of the complete numerator at
negative physical mass, or regularity of its denominator
on the additively shifted window, follows.

[Finite checks](check_wilson_thermal_discrepancy_dec13.py)
test the two sheet factors, exact enclosures and
the offset calculation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
