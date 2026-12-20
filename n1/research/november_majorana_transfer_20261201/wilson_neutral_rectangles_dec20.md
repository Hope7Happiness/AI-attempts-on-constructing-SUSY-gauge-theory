# Wilson rectangles with the endpoint term in the original signed law

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4008e2068201d30fe33081231cfbe5103265a7d8**.

## 1. The original observable

Use [singlet insertion §§1,3,4](wilson_neutral_coulomb_dec20.md)
at **55c7b0a72ef51b854e292009211c8fd292659461**, with $N^4$,
$h=1/\beta$, $\beta/\log N$ in a compact positive interval,
$m\in J\Subset(-1,\infty)$ real, periodic spatial spin and
gauge links, antiperiodic time spin, original negative Majorana
exponent and charge divisor. Thus $v$ is a unit singlet of fixed
new slots at fixed displacements, $H$ their Coulomb operator,
$P$ the fixed path isometry and $R$ the sector with just these slots.
For integer $0\le d\le N$ keep
$$
 W_P(d)=\frac{\operatorname{Tr}((T'_1)^{N-d}P^\dagger(T'_R)^d P)}{Z_1}.
$$
For a pair of equal spins this is the original normalized Wilson
rectangle, with spatial ends given by the chosen paths. Put
$u=\sum_{i\ {\rm spatial\ axes}}|e^{{\rm i}q_i}-1|^2$,
$D=\sqrt{u(u+4)}$, $\rho=(2+u-D)/2$. For the fixed signed flows
$a_x$ from each slot to the root use their Fourier transforms
and the spatial curl $C(q)$ of [transported faces §3](wilson_neutral_faces_dec20.md)
at **da9010acfa29933c3dbe82d66562ce342112cb4d**. For $u>0$ put
$$
 \begin{aligned}
 P_{\rm T}(q)&=C(q)^\dagger C(q)/u,\\
 B_P(q)&=\sum_{i\ {\rm generator\ frame}}
      \left\|\sum_{x\ {\rm slots}}
       (P_{\rm T}(q)\widehat a_x(q))\otimes J_x^i v\right\|^2 .
 \end{aligned}
$$
The projector is transverse in the bond metric. Use zero at $u=0$.
The endpoint integral below is finite since $B_P$ is bounded
and $D^{-1}\le C_1/|q|$ off zero.

For **every** integer sequence $0\le d=o(\beta^{1/24000}\log\beta)$
we have the additive estimate
$$
 \boxed{\displaystyle
     \beta(1-W_P(d))
      =d\langle v,Hv\rangle
       +4\int_{[-\pi,\pi]^3}
            \frac{1-\rho^d}{D} B_P(q)\,\frac{d^3q}{(2\pi)^3}
       +o(1).}                                                       \tag{1}
$$
For $m\ge0$ the same statement holds for $d=o(\beta^{3/1000})$.
The error in (1) tends to zero even before division by $d$.
For $d\to\infty$ in these ranges it follows that
$$
       \lim\frac{\beta}{d}\log W_P(d)=-\langle v,Hv\rangle .           \tag{2}
$$
The endpoint integral then tends to the one with numerator one
by dominated convergence. In passing to the log the error after
multiplication by $\beta$ is $O(h(1+d)^2)=o(1)$.
Beyond these ranges the lower bound in singlet insertion (4)
still applies through $N$.

## 2. Separating the one-step energy

Begin with real $v$. Take $A$ of [the trial (1)–(4)](wilson_neutral_trial_dec20.md)
and write $L=P-A$. All sums below are in the spatial entries with
weights $w_j$ and ratio $r$ of singlet insertion §3.
For either range use a threshold $t_N$ such that the part
$r>t_N$ in any power from zero through $2d+2$ is negligible
faster than any fixed inverse power of $\beta$ for $P,A,L$.
In the signed case use $t_N=\exp(C_0 h^{1/24000})$ by singlet
insertion (6). In the nonnegative-mass case take $t_N=e^{h^2}$.
Indeed the fixed-field Wilson operator has real part at least $m$
by the positive Wilson Laplacian, so for $m>0$ the real normalized
Pfaffian has the positive large-mass sign on every field.
Take continuity to $m=0$. The static character formula
[static color (1)](wilson_twist_charge_dec20.md) therefore gives
$Z_R/Z_1\le\dim R$ where the dimension counts only the new slots.
Use the same adjoint-square summation as in singlet insertion (6).
In both cases $t_N^d=h^{-o(1)}$, with $t_N^d$ bounded in the second case.

On $r\le t_N$ the geometric sum and its derivative give
$$
 \begin{aligned}
 |r^d-1|&\le d t_N^d |r-1|,\\
 |r^d-1-d(r-1)|&\le d^2 t_N^d |r-1|^2 .
 \end{aligned}
$$
The trial estimate has exponent $\delta=3/500$.
Use $r\le t_N\le2$ on this part to convert its variance to a
second moment of $r-1$. After division by $h$ the Taylor error
for $A$ costs $O(d^2t_N^d h^\delta)$, and the two cross terms
between $A,L$ in the difference of powers cost
$O(d t_N^d h^{\delta/2})$ by Cauchy–Schwarz and $\|L\|_{1,s}^2=O(h)$.
Both are $o(1)$ in their stated ranges. Thus
$$
 \beta(1-W_P(d))=d\langle v,Hv\rangle+
    \sum_{i,j\ {\rm states}} w_j(1-r^d)|L_{ij}/\sqrt h|^2+o(1).      \tag{3}
$$
Here $W_P(0)=1$ exactly. No normalization of the trial is needed.

## 3. The endpoint

With $n=\lfloor\beta^{1/250}\rfloor$, use the trial coefficients
$c=(c_x)$ and the spatial column $Z(c)$ of transported faces §1.
In the orientation of trial (4) we have
$$
           \|L/\sqrt h-2Z(c)\|\le C_1\sqrt h n^{3/2}.               \tag{4}
$$
In fact the outgoing leg is the adjoint of the modified return
transport. The forward boundary on the return path transports
by the inverse of the positive ordered plaquette, so on the
outgoing leg the extra matrix at the root is the transported
plaquette itself. Its linear term is
$-2{\rm i}\sqrt h\,(O_f x_f)\cdot J_x$. Keep all other
transports unchanged. The remainder per term costs $O(h)$ in
spatial norm by the single-face second moment of trial §2.
Sum with $\|c\|_1\le C_1 n^{3/2}$. Thus one can substitute (4)
in (3), using $1+t_N^d$ on the restricted entries and the same
tail estimate for $Z(c)$ by its polynomial supremum. The part
$1<r\le t_N$ after this substitution is at most
$$
 C_1(1+t_N^d)((\log t_N)^2+n^{-1})=o(1)
$$
by transported faces (5). We may replace $r^d$ by $\min(r,1)^d$.

For fixed $d$ use transported faces (3) with multiplier $1-r^d$
on $[0,1]$. To justify the growing list, replace $n$ first by
a fixed integer $k$ in trial (2) with the same coordinate paths.
The squared norm of the difference of columns has upper limit
bounded by $C_1$ times the squared bond-face list norm of the
difference in the limit $n\to\infty$, by transported faces (4)
and $h^{1/50}n^3\to0$. In Fourier space the actual face coefficients are
$$
 \widehat c_x(q)=[1-(1-u/12)^n]\,C(q)\widehat a_x(q)/u .
$$
They converge in squared norm by domination by $C_1/u$ for their
squares. Hence the replacement error tends to zero as $k\to\infty$.
The limit in transported faces (3) uses
$C(q)^\dagger\widehat c_x(q)\to P_{\rm T}(q)\widehat a_x(q)$.
This gives the integral in (1), with the factor four from (4).

For $d\to\infty$ the same calculation with multiplier one gives
the limit of $\|Z(c)\|^2$. The part weighted by $\min(r,1)^d$
tends to zero. For $r\le e^{-s}$ bound it by
$e^{-sd}\|Z(c)\|^2$ for fixed $0<s<1$, and for
$e^{-s}<r\le t_N$ use transported faces (5) with this $s$
eventually. Send $s$ to zero after the upper limit. Thus (1)
holds on constant and diverging duration subsequences, which
suffice by extraction. For complex $v$ use the real splitting
of singlet insertion §3. On the right the integrated quadratic
form is real in the same frame since $q\mapsto-q$ conjugates
the Fourier coefficients and the products $J_x\cdot J_y$ are
real. This proves (1) on every singlet.

## 4. One spatial bond

For adjacent doubled spins $s$ in their unit singlet take one
bond on the first leg and the empty path on the second. With
$C_s=s(s+2)/4$ the Casimir, the energy is $2C_s/3$ and the
transverse weight has average $2C_s/3$ under permutations of
the three momentum axes. For $d=1$ use
$$
 \frac{1-\rho}{D}=\frac12(1-u/D),\qquad
 \int_{[-\pi,\pi]^3}\frac uD\,\frac{d^3q}{(2\pi)^3}=\frac34.
$$
Indeed $1/D$ is the integral of $(u+2-2\cos t)^{-1}$ against
$dt/(2\pi)$ by the tangent half-angle substitution, and the
four squared differences have equal shares by permutation.
Thus the one-plaquette coefficient is
$2C_s/3+4(2C_s/3)/8=C_s$, while the coefficient per duration
in (2) is $2C_s/3$. For the fundamental these are $3/4$ and $1/2$.

[Exact checks](check_wilson_neutral_rectangles_dec20.py) test the
power remainders, endpoint contraction, ordered two-leg calculation,
four-axis share and distinct duration exponents. This result does
not give the upper bound at a positive fraction of the physical
period, nor a renormalization of a loop of fixed physical size.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
