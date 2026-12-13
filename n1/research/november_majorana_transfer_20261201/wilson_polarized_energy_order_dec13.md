# The integrated electric and magnetic energy difference required to lose the lower Wilson sign

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**35acdbb7e3b8adbaa034f16573adc366e185650c**.

## 1. The physical clock and the shorter comparison

Keep the [two output assignments and original lower mass](wilson_endpoint_reversal_dec13.md)
**a863c2667f8f8a18aac9e63a5c8532ca2d284e87**.
Thus $3\mid N$, $t=N/3$, $\beta=4\log N$, $g^2=4/\beta$,
$m=-1/2592$, $d=1+m$, $a=-\log d$ and $s_a=\sinh a>0$.
Use the original signed law with periodic gauge links,
periodic spatial and antiperiodic temporal spin, all
clover leaves and outputs, the full spatial sink and the
point probe. Write $k=T_N$ for the last integer of the
[full-cap comparison (1)–(6)](wilson_power_clocks_dec13.md)
**1bfdf9718860d7a855370e2c22abe80be90548b1**,
$X=\beta^{1/64}$ and $T=\lfloor N/2\rfloor$.
In particular $k\to\infty$ and $k\le C\sqrt\beta$.

In spin half $\gamma_0=s$ take the two diagonal adjoint
measures $\lambda_s,\eta_s$ in that order, electric and
magnetic for $s=+1$, magnetic and electric for $s=-1$.
Each sums the two positions in the indicated half.
For signed transfer energy $E$ and integer separation $v$
set

$$
 \begin{aligned}
 f_v(E)&=e^{-vE}/(1+e^{-NE}),\qquad
 A_v(\nu)=\int \sinh E\, f_v(E)\,d\nu(E),\\
 L_s(v)&=A_v(\lambda_s),\qquad S_s(v)=A_v(\eta_s).
 \end{aligned}
$$

Use $J_s(v)$ for the real mixed entry with the same
multiplier. The [original full forms $F_s$, negative
centered differences $R_s$ and full–electric negative
differences $W_s$](wilson_ward_secants_dec13.md)
**4d4076ae3516b42ea1f5d877a5e11deb2d3a573e**
are taken at $v$, so

$$
        R_s=L_s+S_s+2J_s,\qquad
        W_+=L_++J_+,\qquad W_-=S_-+J_- .
$$

All $L_s,S_s,R_s$ are strictly positive on $4\le v\le t$
for all sufficiently large $N$. At $k$ one has

$$
 \boxed{\displaystyle
 (L_s,S_s,J_s)(k)=\frac{18s_a e^{-ka}}{\pi^2d k^4}
 \left(1+O(k^{-1}),\frac5{s_a^2k^2}+O(k^{-3}),
                         \frac2{s_a k}+O(k^{-2})\right).}            \tag{1}
$$

Thus $J_s(k)/\sqrt{L_s(k)S_s(k)}\to2/\sqrt5$.
In the original quotient,

$$
             \frac{P_k}{\widehat\delta_k}
       =-s_a+\frac{4(1-\cosh a)}{k}+O(k^{-2}).                       \tag{2}
$$

For each $k\le v\le t$ sum the integer effective energies
of the two diagonal responses, with their indicated signs,

$$
 \Delta_s(v)=\sum_{\substack{k\le j<v\\\mathrm{integer\ time\ steps}}}
 \left(\log\frac{L_s(j)}{L_s(j+1)}
             -\log\frac{S_s(j)}{S_s(j+1)}\right).
$$

For **any** sequence of such $v$ including $v=t$, along
any subsequence satisfying the condition in the left column,

$$
 \boxed{\begin{aligned}
 P_v\ge0\quad &\Longrightarrow\quad
 \liminf\left(\max_s \Delta_s(v)-2\log k\right)
                 \ge\log(s_a^2/5),\\
 P_v\ge0\ \text{or}\ \widehat\delta_v\le0\quad
 &\Longrightarrow\quad
 \liminf\left(\max_s \Delta_s(v)-2\log k\right)
                 \ge\log((3-2\sqrt2)s_a^2/5).
 \end{aligned}}                                                       \tag{3}
$$

Unconditionally, for a fixed $C$,

$$
 \boxed{\displaystyle
 \Delta_s(v)\le (v-k)
       \left(\frac4k+\frac1X+\frac C{k^2}+\frac1{X^2}\right)+o(1)}
                                                                         \tag{4}
$$

uniformly on the same interval. In particular for any
fixed $0<\gamma<2$ both $P_v<0$ and $\widehat\delta_v>0$
hold at every integer with

$$
        0\le v-k\le \frac{(2-\gamma)\log k}{4/k+1/X} .              \tag{5}
$$

The clock in (5) is still $o(N)$. The physical test in (3)
uses only diagonal responses, including both thermal images.

## 2. Strictness and the uniform full means

Use the [actual eight-output theorem (2)–(4), (6)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**
and [signed propagation (2)](wilson_power_propagation_dec13.md)
**0a4574d3e67749cd1001a4acce7f64757e2f7bab**.
For each unit list, the positive-energy interval
$[a/2,a+a/16]$ carries at least a fixed positive mass.
Indeed take (6) there at width $a/16$ and subtract the
mass below $a/2$, bounded by $C\beta^3 e^{-T(a/2-1/X)}$.
This gives a lower bound $c e^{-17av/16}$ for the positive
part of the derivative form. On $E<0$,
$|\sinh E| f_v(E)\le f_T(E)$ since $T-v\ge1$.
The negative part therefore costs at most
$C\beta^3 e^{-T(a-1/X)}=o(e^{-17av/16})$ uniformly.
This proves $-\partial_0^c M(v)>0$ and hence
$J_s(v)^2<L_s(v)S_s(v)$ by restriction to real pairs
and summation over the two positions.

Let $d_s(v)=R_s(v)/F_s(v)$. This is the mean of $\sinh E$
in the full adjoint measure tilted by $f_v$. It is decreasing
in the weak sense, since the next measure is tilted again
by $e^{-E}$ and the covariance of an increasing and a
decreasing function is nonpositive. More explicitly,
twice that covariance is the mean over two independent
copies of $(\sinh E-\sinh E')(e^{-E}-e^{-E'})$.
The two time gaps ensure integrability. At $v=t$ the
actual derivative theorem gives $d_s(t)=s_a+o(1)$.
The calculation next gives $d_s(k)=s_a+O(k^{-1})$.
Consequently $d_s(v)=s_a+o(1)$ uniformly on $[k,t]$.

## 3. The coefficients at the comparison time

In §2 of the lower-mass proof the two positive reference
densities with respect to $d^3p/(2\pi)^3$, $u=|p|$, are

$$
        \frac{6u}{d}+O(u^3),\qquad
        \frac{3u^3}{2d s_a^2}+O(u^5).
$$

By the [electric–magnetic trace table in §3](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**
the single real cross entry for either half has numerator
$\mathrm B s_g$ with the common factor $3/(2b s_g s_f)$,
where $\mathrm B$ is the spatial clover sum,
$b=d+2\sum_{i\ {\rm spatial\ axes}}\sin^2(p_i/2)$,
$s_g=\sinh E_g$, $s_f=\sinh E_f$ for the gauge and
fermion energies there. Thus this density is
$3u^2/(d s_a)+O(u^4)$. The adjoint exchange of halves
does not change it.

For the forward integral $E=E_g+E_f=a+u+O(u^2)$,
$E-a\ge cu$ globally. Replacing $e^{-k(E-a)}$
by $e^{-ku}$ costs $Cku^2 e^{-c'ku}$ at small $u$ by
the mean value theorem, with an exponentially small
integrated remainder away from the origin. Insert
$\sinh E=s_a+u\cosh a+O(u^2)$. With the radial measure
$u^2du/(2\pi^2)$ and
$\int_0^\infty u^j e^{-ku}du=j!k^{-j-1}$, the leading
coefficients after extracting $s_a e^{-ka}/(2\pi^2 d)$
are

$$
       6\cdot3! k^{-4},\qquad
       \frac{3\cdot5!}{2s_a^2}k^{-6},\qquad
       \frac{3\cdot4!}{s_a}k^{-5}.
$$

Each error is smaller by a factor $O(k^{-1})$.
For the full difference $R_s(k)-s_a F_s(k)$ the inserted
factor starts with $u\cosh a$. Thus division by $F_s(k)$
gives $4\cosh a/k+O(k^{-2})$ since the leading density of
the full form is $6u/d$. In the same way inserting
$1-e^{-(E-a)}=u+O(u^2)$ into the derivative integral
of the first diagonal gives the relative factor
$4/k+O(k^{-2})$.

These estimates pass to the actual forms. In fact (4)–(6)
of the full-cap comparison at $k,k+1$ cost at most
$C e^{-ka}\epsilon_N e^{4k/X}$ for each integral by
polarization, including the forward replacement and the
extra bounded factor $e^{4/X}$ at $k+1$. Here the same
uniform cumulative error $\epsilon_N$ satisfies
$k^7\epsilon_N e^{4k/X}\le1$ by the two bounds defining
$k$. The resulting absolute error is at most
$C e^{-ka}k^{-7}$. For the first diagonal write $L_s^+$
for its derivative with only $E>0$ retained. The omitted
part at either time costs at most $C\beta^3 e^{-T(a-1/X)}$.
We have proved (1) and

$$
 \begin{aligned}
 d_s(k)&=s_a+4\cosh a/k+O(k^{-2}),\\
 \log\frac{L_s^+(k)}{L_s^+(k+1)}
       &=a+4/k+O(k^{-2}).
 \end{aligned}                                                       \tag{6}
$$

Put $p_s=W_s/R_s$. At $k$ equation (1) gives
$p_+=1-2/(s_a k)+O(k^{-2})$ and
$p_-=2/(s_a k)+O(k^{-2})$. In the original determinant
products, retaining the two independent signed histories,

$$
 \begin{aligned}
 \frac{P_v}{2Z_N^2g^4R_+R_-}&=p_- -p_+,\\
 \frac{\widehat\delta_v}{2Z_N^2g^4 F_+ F_-}
                &=d_-p_-+d_+p_+ .
 \end{aligned}                                                       \tag{7}
$$

At $k$ the second right side equals
$s_a+4\cosh a/k+O(k^{-2})$. Multiplying the first by
$d_+d_-$ and dividing by the second proves (2).

## 4. The two distinguishable failures

At any of the indicated times set
$\rho_s=\sqrt{S_s/L_s}$, $q_s=J_s/\sqrt{L_sS_s}$.
Strict positivity gives $-1<q_s<1$. For $\rho_s\le r<1$
in both halves,

$$
 \begin{aligned}
 \frac1{1+r}
 &\le p_+=\frac{1+q_+\rho_+}{1+2q_+\rho_++\rho_+^2}
                \le \frac1{1-r},\\
 \frac{-r}{1-r}
 &\le p_-=\frac{\rho_-^2+q_-\rho_-}{1+2q_-\rho_-+\rho_-^2}
                \le \frac r{1+r}.
 \end{aligned}
$$

The first fraction decreases in $q_+$ and the second
increases in $q_-$ by differentiation. Therefore $P_v<0$.
For $r<\sqrt2-1$ the determinant is positive eventually,
since by §2 its right side in (7) is at least

$$
          s_a\frac{1-2r-r^2}{1-r^2}+o(1)>0 .
$$

Both cutoffs on $r$ are sharp for this real Gram argument
at equal $d_s$. At $\rho_+=\rho_-=1$ and $q_s=0$ the
numerator vanishes. At $\rho_+=\rho_-=r<1$ with
$q_+\uparrow1$ and $q_-\downarrow-1$ the determinant
bound is attained in the limit. This concerns algebraic
ranges only.

By telescoping and (1),

$$
 \Delta_s(v)=\log\frac{S_s(v)}{L_s(v)}
              +2\log k+\log(s_a^2/5)+O(k^{-1}).                    \tag{8}
$$

If $P_v\ge0$, some $\rho_s\ge1$. For failure of at
least one strict sign the maximum of the two $\rho_s$
has lower limit at least $\sqrt2-1$ along the failing
subsequence, since each smaller fixed $r$ is excluded
eventually. This proves (3).

## 5. Propagating the diagonal ratio

Let $j=v-k\ge0$. Using the positive derivative density
at $k$ on $E>0$ and Jensen's inequality for the $j$th
power of $e^{-E}$ gives for $j\ge1$,

$$
 \frac{L_s^+(v)}{L_s^+(k)}
   \ge\left(\frac{L_s^+(k+1)}{L_s^+(k)}\right)^j
   \ge \exp[-j(a+4/k+C/k^2)].
$$

The estimate also holds at $j=0$. By the uniform
positive and negative part bounds of §2 we may replace
the left side by $L_s(v)/L_s(k)$ with relative error
$o(1)$ uniformly. For $S_s$ use the cut
$u_0=a-1/X-1/X^2>0$ eventually. Above the cut the ratio
$f_v/f_k$ is at most $e^{-ju_0}$. Below the cut discard
the negative part for the upper bound and use
$f_v/f_T\le e^{(T-v)u_0}$ on $0<E<u_0$. Thus, writing
$S_s^+$ for its positive part,

$$
  S_s(v)\le e^{-ju_0}S_s^+(k)
        +C\beta^3 e^{-T/X^2-vu_0}.
$$

Relative to $e^{-ju_0} S_s(k)$ the second term costs
at most $C\beta^3 k^6 e^{-T/X^2+k(1/X+1/X^2)}=o(1)$
by (1) and $k\le C\sqrt\beta$. Also
$S_s^+(k)/S_s(k)=1+o(1)$. Taking logarithms proves (4).
In (5) the right side of (4) is at most
$(2-\gamma+o(1))\log k$, excluding both failures by (3).
The same estimates give a fixed positive margin in
the two normalized expressions $-P_v/(2Z_N^2g^4 R_+R_-)$
and $\widehat\delta_v/(2Z_N^2g^4 F_+F_-)$ there, since
$\max_s\rho_s\to0$ by (8).

[Exact checks](check_wilson_polarized_energy_order_dec13.py)
test the radial coefficients, thermal tilts, Gram bounds,
normalized determinants, finite step sums and signs.
The physical cumulative energy difference at $t=N/3$ is
not yet controlled to the precision required in (3).
The finite prefix, admissible critical mass and compatible
trajectory remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
