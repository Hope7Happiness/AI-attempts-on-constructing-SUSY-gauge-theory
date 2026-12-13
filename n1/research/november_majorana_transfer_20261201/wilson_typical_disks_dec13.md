# Wilson mass disks outside a small set of centers and growing derivative orders

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**35acdbb7e3b8adbaa034f16573adc366e185650c**.

## 1. The exceptional set

Keep the [centered disk (1)–(6)](wilson_centered_disk_dec13.md)
**8e130a0c9e65474c33d31d15c5fa66745ce104d8**,
the real band $|m|\le1/2592$, $m+c g^2>0$ with
$0<c<c'<1/320$, $a=\log(1+m+c g^2)$,
$D=1/[(c'-c)g^2]$, $V=N^4$ and $\beta=4/g^2$ comparable
to $\log N$. Use the original signed Wilson–Majorana law
with periodic links and every real spin seam. The
pressure test uses the physical thermal seam, periodic
space and antiperiodic time.

Use $\tau=\log(1+m)$. Let $I$ be **any** interval of
length $w>0$ in this coordinate inside the band. Put

$$
 m_*=\inf_{\tau\in I}\max(0,e^\tau-1),\qquad
 L_I=1+\log(1/(g^2+m_*)).
$$

For each $0<\alpha<1$ define

$$
 \boxed{\displaystyle
 d_I=\frac{\kappa}{\sqrt V}
 \min\left\{L_I^{-1/2},
              \sqrt{\frac{\alpha w}{w+\beta^{-2/3}}}\right\}.}       \tag{1}
$$

There exists a fixed $\kappa>0$ such that outside a
measurable subset of $I$ of length at most $\alpha w$,
the disk of radius $d_I$ in **additive mass** centered
at $m=e^\tau-1$ has no zero of any original partition
$Z_\eta$. Throughout the closed disk and for every
integer $j\ge0$ at its center,

$$
 \boxed{\begin{aligned}
 \int\sup_{\rm lists}\left|\frac{J_{2h}^\eta(z)}{Z_\eta(z)}\right|
             d\mu_{\rm g}&\le4H(2D)^h,\\
 \int\sup_{\rm lists}\left|
    \partial_m^j\frac{J_{2h}^\eta(m)}{Z_\eta(m)}\right|
             d\mu_{\rm g}&\le4j!d_I^{-j}H(2D)^h .
 \end{aligned}}                                                       \tag{2}
$$

The undivided original coefficient has $2h$ ordered unit
rows through saturation $h\le6V$, allowed to depend
measurably on the links and fixed in mass. Here $H=1$,
or $H=l(2h-l)e^{-as}$ for two odd lists of lengths
$l,2h-l$ at cyclic separation at least $s$ along one
axis. The **same** exceptional set works for all
these statements. Even on the exceptional set one
retains the uniform radius from the centered disk.
At fixed $\alpha$ and $w$ bounded below by a positive
constant times $g^2$, (1) gives at least
$c_\alpha V^{-1/2}\beta^{-1/6}$, where the constant
can also depend on that lower bound.

## 2. Heat estimate for the fieldwise curvature

On the same good event $G$, the [covariant Laplacian
(1)](wilson_covariant_edge_dec13.md)
**be16e92015dd5c80f91023adca936f9ce0fb6647**
satisfies $K=\operatorname{Re}D_W^\eta(0)\ge c'g^2$
for all seams, with

$$
                 K=4\,1-\frac12
                    \sum_{i\ {\rm axes}}(T_i+T_i^\dagger)
$$

for unitary covariant shifts $T_i$. For $u\ge0$ one has

$$
      \operatorname{Tr} e^{-uK}
               \le C\left[1+\frac{V}{(1+u)^2}\right].               \tag{3}
$$

Indeed expand after extracting $e^{-4u}$. Each returning
walk carries unitary color and seam factors with trace of
modulus at most 12 including spin. Nonreturning walks have
zero trace. Dominate by 12 times the scalar periodic heat
trace. The single-axis trace is

$$
  \sum_{0\le i<N\ {\rm Fourier\ modes}}
            e^{-u(1-\cos(2\pi i/N))}
        \le 1+C N(1+u)^{-1/2}.
$$

Use $\min(i,N-i)$ and $1-\cos(2\pi i/N)\ge
8\min(i,N-i)^2/N^2$, then the decreasing Gaussian
integral for $u\ge1$ and the trivial $N$ otherwise.
Taking the fourth power proves (3).

For $|z-m|\le1/(2D)$,

$$
 \operatorname{Re}D_W^\eta(z)
   \ge K-\tfrac12(c+c')g^2\,1+\max(0,m)1
   \ge c_1[K+(g^2+m_*)1]
$$

with a fixed $c_1>0$. For the last inequality use
$K\ge c'g^2$ to absorb the subtraction, then use
half the remaining kinetic term for the constant.
For any unit vector, the norm of the Dirac output
dominates its real quadratic form. The maximum over
subspaces of a fixed dimension of the minimum over
their unit spheres therefore gives singular values
at least the corresponding eigenvalues of the last
positive matrix, both in decreasing order.

The squared Hilbert–Schmidt norm is the sum of squared
singular values. Apply (3) to obtain for the full inverse

$$
 \begin{aligned}
 \|D_W^\eta(z)^{-1}\|_{\rm HS}^2
 &\le C\operatorname{Tr}[K+(g^2+m_*)1]^{-2}\\
 &\le C\int_0^\infty u e^{-(g^2+m_*)u}
                   \left(1+\frac{V}{(1+u)^2}\right)du
 \le C V L_I .
 \end{aligned}                                                       \tag{4}
$$

The first term of the integral is $(g^2+m_*)^{-2}\le
\beta^2/16$. For the second split at one and at
$1/(g^2+m_*)$. The middle range costs a logarithm,
and the last costs at most $V\int_1^\infty e^{-v}dv$.
This is uniform on $G$ and requires no assumption on
individual transfer transitions.

Thus the quadratic remainder (4) of the centered proof
is at most $CV L_I |z-m|^2$ by trace Cauchy–Schwarz.
In the two-sided test (3) of that proof we may replace
$2nD^2r^2\le1$ by $CV L_I r^2\le1$. All the other
steps there are unchanged.

## 3. Averaging two real displacements

Take $r=2048d_I$. For small fixed $\kappa$, uniformly
for all $I,\alpha$, the new quadratic condition holds
and $2Dr\le1$ eventually. In particular $r\le
\beta^{-2/3}$ eventually. Use
$p(\tau)=\log Z_1(e^\tau-1)$ of the [thermal cap
slope (1)–(2)](wilson_cap_slopes_dec13.md)
**9f092de01a8e055852fca9d999021e825214418d**.
For the interval $I'$ enlarged by $2r$ on each side,

$$
    |p'|\le C V,\qquad p''\ge0,\qquad
           \int_{I'}p''(\tau)d\tau\le C V(w+\beta^{-2/3}).
$$

The slope bound uses the free first derivative there.
For an end just outside the cap use its stated larger
cap for the first slope estimate, then integrate the
free curvature between the two ends and use the two
slope errors. The thermal transfer remains positive in
this enlarged domain.

With $\gamma=p'(\tau)/(1+m)$ the displacements
$u_\pm=\log(1\pm r/(1+m))$ have $|u_\pm|\le2r$ and
$|u_\pm\mp r/(1+m)|\le C r^2$. Hence

$$
 p(\tau+u_\pm)-p(\tau)\mp\gamma r
      \le CVr^2+2r\int_{\tau-2r}^{\tau+2r}p''(y)\,dy .              \tag{5}
$$

The integral over $I$ of the **whole** right side is at
most $C V r^2(w+\beta^{-2/3})$ by Fubini. By (1) this
is at most $\alpha w$ after choosing $\kappa$ small
enough. Take as the exceptional set the points where
the right side exceeds one. Both real tests hold
elsewhere, proving (1)–(2) with a single common set.
We have used convexity only for the physical partition.

## 4. How many derivatives still give suppression

Take now $g^2=1/\log N$, real masses with $m/g^2\to\mu$
finite and $\mu>-1/320$, and $s/N\to\xi>0$. Choose
$c,c'$ as above with $\mu+c>0$. Let the numbers of mass
derivatives $j$ and pairs $h$ depend on $N$ and write

$$
 U=\limsup\frac{j(\log N)^2}{N},\qquad
 Y=\limsup\frac{h\log N\log\log N}{N}.
$$

For finite $U,Y$ the logarithm of the second bound in
(2) for separated odd lists, multiplied by $\log N/N$,
has upper limit at most

$$
            (p_0+1)U+Y-\xi(\mu+c),                                  \tag{6}
$$

where $p_0=4$ using the centered proof for **all**
centers and $p_0=2$ when the centers obey (2) for
$w\ge c_2g^2$, $\alpha\ge\beta^{-C_2}$ with fixed
$c_2,C_2>0$. Indeed the respective inverse radii cost
at most $p_0\log N+O(\log\log N)$ in the log. Also
$\log(j!)\le j\log N$ eventually,
$\log(2D)=\log\log N+O(1)$,
$l(2h-l)\le(12V)^2$, and $a\log N\to\mu+c$.
The same statement holds with any fixed polynomial
engineering factor in $N$.

Thus if $(p_0+1)U+Y<\xi(\mu+1/320)$, first fix $c$
sufficiently close to $1/320$ and then $c'$ between
them. In the second case take the exceptional sets
for this choice. The normalized derivative norms then
decay at least as fast as $e^{-c_3 N/\log N}$ for
some $c_3>0$. No varying choice of the kinetic constant
or claim at equality is needed.

[Exact checks](check_wilson_typical_disks_dec13.py)
cover returning walks, mass comparison, interval
curvature, common exceptions and growing-order budgets.
An exceptional center can coincide with a designated
mass. These bounds give no improved radius at every
such center and no conclusion on the missing side
of the physical mass search.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
