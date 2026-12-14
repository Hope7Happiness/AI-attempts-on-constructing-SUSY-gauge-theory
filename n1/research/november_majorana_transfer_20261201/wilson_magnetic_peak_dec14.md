# Differentiated Wilson magnetic profile and a unique maximum

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. The entire profile including its derivatives

Use precisely the balanced **potential** columns $X$,
the four outputs $A=\widehat\chi_f/g$, $\|f\|_2=1$,
$V_s=N^3$, $Q^s=e^{-sH_K}$, $\tau$ and $S_m(f)$ of
[magnetic speed (1)–(5)](wilson_magnetic_speed_dec13.md)
**9852fca9c60d62d4f34d0434139a4347bc4702d7**.
Thus $|m|\le1/2592$, $\beta=4/g^2$ with $\beta/\log N$
in a fixed compact positive interval, periodic gauge
and spatial spin and antiperiodic time spin, full signed
Wilson law. Include the allowed bounded shifts and the
two original arcs. The profiles are real and deterministic.
The following calculation supplies the covariance and
walk sums requested in the review by /root/scope.

For every fixed integer $p\ge0$ and all $u\ge0$ put
$s=u/V_s$. With $C_j=\operatorname{ad}_{H_K}^j A$ as in
[magnetic generator (1)–(5)](wilson_magnetic_generator_dec13.md)
**7f7f715d36921086cab865a35b4e9a3a9ba06564**,
where $C_0=A$, we have

$$
 \boxed{\displaystyle
 \sup_{u\ge0}
  \frac{\left\|\partial_u^p\left(
     V_s[Q^{u/V_s},A]X+u e^{-\tau u} C_1X\right)\right\|_2}
       {\|X\|_2}\ \longrightarrow0 .}                               \tag{1}
$$

Use right derivatives at zero and Hilbert–Schmidt norms.
Consequently for all sufficiently large $N$ the norm
has a **unique global maximizer** in fractional time,
uniformly over these columns and profiles.

## 2. An explicit variance sum for the balanced column

Use $d_{e,j}$ for each left derivative divided by
$\sqrt\beta$ as in magnetic speed §2. Write

$$
 D_y=-2\sum_{\substack{e\ {\rm outgoing\ at}\ y,\ j\\
                     {\rm spatial\ links,\ generators}}} d_{e,j}^2,
 \qquad H_{\rm C}=\sum_{y\ {\rm sites}}D_y,\qquad
       \omega_X(B)=\langle X,BX\rangle_2/\|X\|_2^2 .
$$

Each $D_y$ is a sum of full link Casimirs, so they
commute, including on the measured subspace. Set
$\delta_N(L)$ equal to the supremum of
$|\omega_X((D_y-\tau)(D_z-\tau))|$ over the allowed
parameters and columns and all sites with periodic
maximum distance greater than $L$. An empty supremum
is set to zero. Then for $1\le L\le N/2$,

$$
 \boxed{\displaystyle
 \frac{\|(H_K/V_s-\tau)X\|_2^2}{\|X\|_2^2}
   \le C/\beta+C(2L+1)^3/V_s+2\delta_N(L) .}                         \tag{2}
$$

Indeed the single-link moment bound in magnetic
generator (3) gives $\omega_X((D_y-\tau)^2)\le C$.
In the double sum of the centered second moment
of $H_{\rm C}/V_s$, at most $V_s(2L+1)^3$ terms cost
this constant by Cauchy. The other terms cost
$\delta_N(L)$ each. For the difference of generators
use magnetic speed (3), summed over each link's labels,
giving per link

$$
 \left|u_l-\frac{l(l+2)}{2\beta}\right|
   \le C\beta^{-1/2}(1+l/\sqrt\beta)^4 ,
$$

where $u_l$ is the one-link logarithmic multiplier
at doubled spin $l$. The eighth moment and triangle
inequality give (2).

In particular $\delta_N(\lfloor\sqrt N\rfloor)\to0$.
If a subsequence stays above a positive constant,
choose two sites and a column on each such lattice
retaining half that constant. Apply [charged slice
(1)–(4)](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**
on the two patches. Here is the passage to that result.
With $X=L_{\rm can}^\dagger\sqrt v\,Y$ use the balanced
factor called $L$ in magnetic generator §2, denoted
$L_{\rm can}$ here to distinguish the distance cutoff.
In commuting a derivative through the left factor,
the derivative on $\sqrt v$ combines with the right
derivative to give $d+(d\log v)/2$ on $Y$.
All other hits use
$(d L_{\rm can}^\dagger)L_{\rm can}^{-\dagger}$
and its fixed scaled derivatives, of norm
$O(\beta^{-1/2})$ by that same section.
The remaining at most four derivatives have bounded
measured norms by charged slice §2. Cauchy therefore
costs $O(\beta^{-1/2})$ uniformly for these remainders.
Within each $D_y$ the generator sum contracts the two
colors at its own root. Thus the one-patch value is
$2\cdot3\int_k 2h(k)/16=\tau$ by the derivative
pairing of charged slice, and the two-patch value
is $\tau^2$ by separation. The centered limit is zero,
a contradiction. No rate of convergence for a fixed
local word is required. Neither $f$ nor a truncated
mass frame occurs in this covariance sum.

## 3. The infinite series at fixed differentiation order

Put $D=H_K/V_s$. Every fixed positive moment of $D$
on $X$ is uniformly bounded by convexity applied to
the average of the $3V_s$ one-link multipliers and
magnetic generator (3). The same is true with any
one additional fixed spin power by Cauchy. For
each fixed integer $a\ge0$ and $Y=D^a X$, all
local powers in that proof are thus bounded in units
of $\|X\|_2$.

For fixed $j\ge1$ the contribution of length $n$ to
$C_jY$, divided by $\|X\|_2$, is at most

$$
 C_j'\,\beta^{(1-j)/2}
 (1+n)^{2j}(n+16)^j(4n+9)^j(4n+17)^{3/2}
                     \left(\frac{3}{4+m}\right)^n .                \tag{3}
$$

The constant may depend on $a$. In order, use $j$
one-link differences costing $(1+n)^2/\sqrt\beta$
times a local spin factor each, then the choices of
hit links, then their permitted fixed displacements,
then the square root of the number of overlapping
spatial supports after the odd anticommutator. These
are exactly the bounds of magnetic generator §3.
Products of local spin factors are bounded by the
mean of their $j$th powers. Summing the six steps at
each hop gives $3/(4+m)$ since
$\binom{2n}n/4^n\le1$. The remaining factor
$g^{-1}=\sqrt\beta/2$ has already been included.

Set $\rho=3/(4-1/2592)<1$. For integer $b=4j+2$
and length cutoff $M\ge0$ the tail is bounded by

$$
 C_{j,a}\beta^{(1-j)/2}\rho^{M/2}
         \sum_{\substack{n\ge0\\{\rm lengths}}}(1+n)^b\rho^{n/2}
 \le C_{j,a}\beta^{(1-j)/2}\rho^{M/2}
                        \frac{b!}{(1-\sqrt\rho)^{b+1}} .
$$

Use $(1+n)^b\le b!\binom{n+b}b$ and the geometric
series. This also applies at $j=1$ to the replacement
by $[H_{\rm C},A]$ by the same first-difference bound.
For the difference of these two commutators the
per-hit bound of magnetic speed §3 replaces
$(1+n)^2/\sqrt\beta$ by $(1+n)^4/\beta$ with local
spin power three. Thus the same tail estimate holds
with $b=8$ and prefactor $\beta^{-1/2}$.
This justifies the uniform removal of the cutoff
in the squared calculation of magnetic speed §§3–4
by Cauchy and the bounded full norms.

## 4. Damping on both sides and the maximum

For $j\ge1$, $a\ge0$ fixed and $r,t\ge0$ the same
estimates imply

$$
 \|Q^r C_j Q^t D^a X\|_2
     \le C_{j,a}\beta^{(1-j)/2}
          e^{-cV_s\min(r+t,1)}\|X\|_2 .                             \tag{4}
$$

The preliminary proof used the cut in magnetic
generator (5) on the wrong column. That estimate is
on the kinetic column. For the required **balanced
potential** column we prove the following replacement
by an argument suggested by OpenAI Codex GPT-6
/root/overlap_review during review. Put
$J=\lceil\sqrt\beta\log\beta\rceil$ and
$H_{\rm tr}=\sum_{e\ {\rm spatial\ links}}u_{\min(l_e,J)}$.
For some fixed $\alpha>0$,

$$
 \|\mathbf1_{\{H_{\rm tr}<\alpha V_s\}}X\|_2
                       \le Ce^{-cV_s}\|X\|_2 .                        \tag{5}
$$

To see this, let $S$ be any specified set of at most
$V_s/64$ links. Use $Q_{S^c}$ equal to the product
of the normalized one-step convolutions on its
complement, with identity on $S$. For the sum of
scaled plaquette deficits of one fixed orientation
take the event $C$ that this sum is at most $4V_s/5$.
By [fractional decay (2)–(3)](wilson_fractional_decay_dec13.md)
**b12525e151e760ae543009a5db7e5d9aacee4606**
and magnetic generator §2 the relative norm of $X$
off $C$ is at most $C_0e^{-c_0V_s}$. Its pointwise
unitary change of frame preserves this cut.
At least $V_s-2|S|$ faces in this orientation have
no links in $S$. The one-face bound in fractional
decay §2 applies to every such face and their
intersection graph still has degree at most four.
Keeping only these nonnegative costs in the exponential
test and using Hölder on five colors gives

$$
 \sup_U Q_{S^c}(U,C)\le
       \exp[-(1-2/64-4/5)V_s/5] .
$$

Cauchy in this kernel and Haar invariance, with
contractivity on the input complement, give
$\|Q_{S^c}X\|_2\le C_1 e^{-c_1V_s}\|X\|_2$ uniformly
in $S$. Choose $0<\alpha<\min(c_1/2,1)$.
In a spin tuple below the cutoff in (5) take
$S=\{e:l_e\ge J\}$. By kinetic cut §3,
$u_J\ge J\log(1+J/\beta)/4\to\infty$.
Thus $|S|\le d=\lfloor\alpha V_s/u_J\rfloor=o(V_s)$.
The number of possible sets is at most
$(d+1)(3eV_s/d)^d=\exp(o(V_s))$ for $d\ge1$,
by the factorial bound, and one at $d=0$.
On each such event the energy on the complement
is at most $\alpha V_s$, so its projected norm
is at most $e^{\alpha V_s}\|Q_{S^c} X\|_2$.
Summing proves (5) without conditioning the gauge
convolution on a randomly selected link set.

Now split the input by the commuting projection
$H_{\rm tr}\ge\alpha V_s$.
On its complement the weighted spin moments in
the norm estimate are exponentially small by (5)
and Cauchy with twice the powers. On the retained
input the right damping costs $e^{-t\alpha V_s}$.
For $n\le\alpha V_s/8$ the shifts are the same as for
$A$, since commutation only multiplies existing blocks.
Each individual leaf and path changes $H_{\rm tr}$
by at most $2n+4$, since adjacent increments through
$J$ are at most $(J+2)/\beta\le1$ eventually.
The output has $H_K\ge\alpha V_s/2$, giving
$e^{-r\alpha V_s/2}$ after summing the short terms.
The longer terms cost
$C_{j,a}\beta^{(1-j)/2}\rho^{\alpha V_s/16}$ by §3.
At $j=0$ this argument still works with an additional
polynomial in $V_s,\beta$ by absolute spatial summation
and the coefficient norm bound on each walk.

For $0\le s\le1$ use
$[Q^s,A]Y=-\int_0^s Q^{s-t}C_1 Q^t Y\,dt$.
For $s\ge1$ bound the two terms separately by the
$j=0$ estimate. The exact differentiated expression is

$$
 \begin{aligned}
 (-1)^p\partial_u^p(V_s[Q^s,A]X)
  &=V_s[Q^s,A] D^p X\\
  &\quad+\sum_{\substack{1\le j\le p\\{\rm commutator\ orders}}}
       \binom pj V_s^{1-j} Q^s C_j D^{p-j}X .
 \end{aligned}
$$

The identities hold first on finite harmonic sums
with finite walk cutoff. Passage to the columns for
each fixed $N$ uses (3) with $a$ through $p+1$
and spectral truncation on the input, or the closedness
of the fixed powers of $H_K$. By (4) the part $u\ge U$
has vanishing upper limit in relative norm as first
$N$ then $U$ tend to infinity. The bound through
$u=V_s$ is $C_p(1+u)e^{-cu}$. Above that point an
exponential in $V_s$ absorbs the polynomial loss.

On bounded $u$, replacing $Q^{s-t} C_1$ by $C_1 Q^{s-t}$
in the integral costs $O(s^2/\sqrt\beta)$ in relative
norm by (4) at $j=2$ and the same integral identity.
In the $j=1$ summand the corresponding error is
$O(s/\sqrt\beta)$. Finally for fixed $a$,

$$
      C_1 Q^s D^a X
       =e^{-\tau u}\tau^a C_1 X+o(\|X\|_2) .
$$

Indeed (2) and the higher moments give convergence of
$(e^{-uD}D^a-e^{-u\tau}\tau^a)X$ to zero in relative
norm, uniformly on bounded $u$, by truncating the
spectrum of $D$ and then increasing the truncation.
It remains true after any one fixed local spin power
by Cauchy with higher moments. Apply the summable
$j=1$ bound (3) to this difference. The leading coefficient
on the right of the differentiated expression is
$e^{-\tau u}(p\tau^{p-1}-u\tau^p)$, proving (1).

By magnetic speed (2), with §§2–3 above, the squared
norm of $C_1 X$ divided by $\|X\|_2^2$ is
$S_m(f)+o(1)$, with $9/32\le S_m(f)\le21$.
Thus the squared norm of the scaled commutator divided
by $\|X\|_2^2 S_m(f)$ converges together with two
derivatives to $u^2e^{-2\tau u}$. Its second derivative
at $1/\tau$ tends to $-2e^{-2}$. Choose a fixed closed
neighborhood inside $(0,\infty)$ with strictly negative
limiting second derivative. Outside that neighborhood
the limiting values are separated from the maximum.
Uniform convergence gives attainment in the interior
and strict concavity there, proving uniqueness.
This maximum concerns the gauge convolution alone.

[Exact checks](check_wilson_magnetic_peak_dec14.py)
test the variance count, polynomial majorant, all
differentiated terms and strict concavity near the peak.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
