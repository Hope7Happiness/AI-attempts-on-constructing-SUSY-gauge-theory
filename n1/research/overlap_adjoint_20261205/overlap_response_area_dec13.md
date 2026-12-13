# The area swept out by the terminal fraction and the mass pressure

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. Coordinates of the full law at two positive masses

Keep $N=32b$, $b=3^j\ge3$, $\beta/\log N$ in a compact
positive interval, periodic links and space, antiperiodic
time spin. Use the original thermal adjoint half overlap,
smooth gauge collar, positive Majorana exponent, transported
projection $Q_b^TQ_b$ and complementary projection.
Use the [joint polynomial (1)–(8)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
At terminal and complementary masses $x_b s,x_b t$,
$x_b=2/(b+1)$, the two respective monomial counts are
$0\le A\le R=6\cdot32^4$ and $B\ge0$, with $A+B$ even.
The full polynomial $H_b(s,t)$ has nonnegative coefficients
and vacuum $Z_0=H_b(0,0)>0$.

Use logarithmic mass arguments $x=\log s$, $y=\log t$ on
$0<s,t<1$. Write $f=\log(H_b(s,t)/Z_0)$, and put

$$
      a=\mathbb E_{s,t} A=f_x,\qquad
      c=\mathbb E_{s,t} B=f_y,\qquad z=\frac{a}{a+c}.
$$

Here $z$ is a fraction of means. Both means are strictly
positive and the Hessian of $f$ is positive definite by
the three support points in [fixed complement §3](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**
for sufficiently large $N$. No upper bound on $c$
independent of the cutoff is needed.

The map $(x,y)\mapsto(f,z)$ is injective, with absolute
Jacobian

$$
 \boxed{\displaystyle
   J=\operatorname{Var}_{s,t}((1-z)A-zB)
      =\frac{c^2 f_{xx}-2ac f_{xy}+a^2 f_{yy}}{(a+c)^2}.}          \tag{1}
$$

Differentiate $z$ to obtain $c z_x-a z_y=J>0$. At
fixed $f$ the admissible $x$ form an interval. In fact
$H_b(s,0)<Z_0 e^f<H_b(s,1)$ is an interval condition
by monotonicity and there is exactly one $t$ there.
On that level $dy/dx=-a/c$ and $dz/dx=J/c>0$.
This proves injectivity. Thus for **every** measurable
part of the mass square with $u<f<v$,

$$
               \iint J\,\frac{ds}{s}\frac{dt}{t}\le v-u .           \tag{2}
$$

Indeed its image lies in $(u,v)\times(0,1)$.
Only the image area is needed, so one may impose any
further restriction on $z$ at each $f$. The boundary
and unbounded logarithmic intervals are handled by
positive integration on increasing compact subsets.

## 2. Absolute contributions in the original chiral decomposition

At fixed links take $w_{ij}$ from mass-mark (6),
the squared complex Hilbert–Schmidt norm of the tilted
occupation projection block divided by two.
Let $T$ be the terminal quaternionic lines. Use the
signs $e_i=1$ on negative chirality and $e_i=-1$ on
positive chirality. Write

$$
 W_{\pm}=\mathbb E_{s,t}
     \sum_{\substack{i\in T,\ j\notin T,\ e_i e_j=\pm1\\
                     {\rm line\ pairs}}}w_{ij}.
$$

In particular $W_+$ contributes with **negative** sign.
Use $a_U,b_U$ for the means at fixed links and $G$ for
their covariance in the gauge law tilted by $H_U(s,t)$.
Let $C=\operatorname{Cov}_{s,t}(A,B)$. For real $h$
use $h_-=\max(-h,0)$ and $h_+=\max(h,0)$ when $h$
is a signed covariance. Then

$$
       C=G+W_--W_+ .
$$

The following estimate is independent of the number
of complementary lines,

$$
 \boxed{\begin{aligned}
 J&\ge W_++(1-2z)^2 W_-+4z(1-z)G_-,\\
 W_+ + G_-&\le J+(1-2z)^2 C_-\le J+C_- .
 \end{aligned}}                                                       \tag{3}
$$

For the first line use total variance in (1). The two
conditional line coefficients on a cross pair are
$(1-z)e_i$ and $-z e_j$. Their squared difference is
one for matching chirality and $(1-2z)^2$ otherwise.
Every other pair gives a nonnegative term. The
remaining gauge variance is
$\operatorname{Var}_{\rm g}((1-z)a_U-z b_U)$.
For $G<0$ it is
$\operatorname{Var}_{\rm g}((1-z)a_U+z b_U)-4z(1-z)G$.
For $G\ge0$ use nonnegativity. This proves the first line.
For the second use $G_--W_-\le C_-$, directly from the
decomposition for $G<0$ and immediate for $G\ge0$.

In particular for any such region the cost of separating
the negative contributions from the full negative part is

$$
          0\le\iint(W_++G_--C_-)\,\frac{ds}{s}\frac{dt}{t}
                     \le v-u .                                      \tag{4}
$$

The left integrand equals $\min(W_++G_-,W_-+G_+)$.
All line pairs have been split by sign **before**
the gauge expectation. Hence replacing $W_++G_-$ by
$\mathbb E_{s,t}[(\operatorname{Cov}_U(A,B))_-]+G_-$
also satisfies (4), using total covariance for its lower
bound. The analogous cost for separating absolute values
is at most $2(v-u)$, since $|h|=h+2h_-$.

## 3. The part close to equal mean counts

For $0<\epsilon<1$, (1)–(3) give

$$
 \begin{aligned}
 \iint_{u<f<v} W_+\,\frac{ds}{s}\frac{dt}{t}&\le v-u,\\
 \iint_{\substack{u<f<v\\ |1-2z|\ge\epsilon}}
                W_-\,\frac{ds}{s}\frac{dt}{t}
       &\le(v-u)(\epsilon^{-1}-1),\\
 \iint_{\substack{u<f<v\\ |1-2z|<\epsilon}}
                G_-\,\frac{ds}{s}\frac{dt}{t}
       &\le (v-u)\frac{\epsilon}{1-\epsilon^2}.
 \end{aligned}                                                       \tag{5}
$$

For the second line integrate $(1-2z)^{-2}$ over the
two indicated $z$ intervals. For the third use
$4z(1-z)>1-\epsilon^2$ on an interval of width
$\epsilon$. Equality of the two mean counts need
not occur at equal masses.

One cannot remove the exceptional interval in the
second line using occupation algebra alone. Consider
a positive terminal and a negative complementary line
with one occupied quaternionic direction of components
$(1,\sqrt{K})/\sqrt{1+K}$. Complete by deterministic
reference lines so both groups have both chiralities.
The two outcomes are matched or mismatched on both
lines. Absorb $x_b^2$ in the odds by taking
$K=L/x_b^2$ for $L>2$. The vacuum-relative polynomial
is $1+L s t$ and

$$
       z=1/2,\qquad W_-=\frac{L s t}{(1+L s t)^2}.
$$

Inside $0<f<\log 2$ integrate first in $dt/t$ from
zero to $1/(Ls)$ for $1/L<s<1$. This gives $1/2$
for each $s$, so the integral is at least
$(\log L)/2$. It is a **positive** response.
To ensure strict covariance definiteness as in §1
one can also add two deterministic occupation laws
giving just the terms $\eta s^2,\eta t^2$ for
$\eta>0$. They flip the two reference statuses in
one group. The weights before tilt can be chosen
by rescaling the three nonnegative coefficients
and normalizing. On compact subsets of the strict
region for fixed $L$ the weighted $W_-$ tends to
the displayed value as $\eta$ tends to zero. Exhaust
the region first to retain any strict lower bound
below $(\log L)/2$. These algebraic laws are not
claims about the distribution of physical Wilson
projections.

The estimates on the original law allow arbitrary
intermediate masses. They cost the range of the log
normalization, so (2) alone on the entire square
does not bound the terminal top in vacuum units.

[Exact checks](check_overlap_response_area_dec13.py)
test the Jacobian, channel decomposition, signs, and
the role of the two mean counts.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
