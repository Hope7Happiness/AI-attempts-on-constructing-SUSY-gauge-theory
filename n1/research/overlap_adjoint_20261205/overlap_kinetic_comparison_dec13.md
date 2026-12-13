# Scale cancellation in the full Wilson kernel of the thermal overlap

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. Kinetic comparison

Use the [rectangle event (1)–(3)](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8** for the actual thermal adjoint overlap.
Keep its $N,V,\beta$, original gauge collar, periodic
links and space spin, antiperiodic time, positive
Majorana exponent and all laws there. Thus
$u_0=\sqrt{\log\beta/\beta}$ and $H$ is the largest
power of two at most $\sqrt\beta/\log\beta$.
Keep the Wilson shifts $T_i$ including the seam and
the four Hermitian Clifford matrices $\gamma_i$ of
[the full plaquette comparison (2)–(3)](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**.
At integer $h\ge1$ write

$$
 Z_i(h)=T_i^h-1,\quad
 W_i(h)=1-\frac{T_i^h+T_i^{-h}}2=\tfrac12 Z_i(h)^\dagger Z_i(h),
 \qquad
 \delta_i(h)=\frac{T_i^h-T_i^{-h}}{2h}.
$$

At $h=1$ these last two are $\mathrm{lap}_i,\mathrm{diff}_i$.
The original kinetic operator, Wilson kernel and half overlap are

$$
 L=\sum_{i\ {\rm axes}}W_i(1),\qquad
 H_0=L-1+\sum_{i\ {\rm axes}}\gamma_i\delta_i(1),\qquad
 D=\tfrac12(1+H_0|H_0|^{-1}).
$$

The whole $12V$-dimensional space is used. There exists
a nonnegative scalar multiplication $W$ on sites with
cutoff-independent $C$ such that on the stated event

$$
 \boxed{\displaystyle L\le C D^\dagger D+W,\qquad
                     \langle W^2\rangle\le C u_0^4.}                 \tag{1}
$$

Angle brackets on scalar functions denote the site mean.
The plaquette bound by itself has only $C/\beta$ on the
right of the second inequality. To reach (1), we keep
the spin commutator signed while changing the shift length.

## 2. A quadratic bound on each pair of directions

Denote $\langle v,Lv\rangle$ by $E(v)$ in the lattice
Hilbert space. One has

$$
 \|Z_i(h)v\|\le h\sqrt{2E(v)},\quad
 \|\delta_i(h)v\|\le\sqrt{2E(v)},\qquad
 \sum_{\substack{1\le h\le H\\{\rm dyadic\ lengths}}}
    h^{-2}\|W_i(h)v\|^2\le C E(v).                                   \tag{2}
$$

The first two follow by telescoping. For the third apply
the spectral theorem to $T_i$. At phase $|\theta|\le\pi$
sum $C\min(h^2\theta^4,h^{-2})$ by splitting at
$h=1/|\theta|$. The sum is at most
$C\theta^2\le C'(1-\cos\theta)$ and vanishes at zero.

Use $R_h$ from rectangle moments §2, with the finitely many oriented $h$ by $h$ and $h$ by $2h$ rectangles
needed below, including the translations bringing either
end of a path difference to the argument of $R_h$.
More explicitly we may take every base offset with
coordinates in $\{-6h,-5h,\ldots,6h\}$ in steps of $h$.
For $k=h$ or $2h$ and $i\ne j$, each commutator
$[T_i^{\pm h},T_j^{\pm k}]$ is a difference of two
paths with the same displacement. Its block norms are the
corresponding chords, with the same seam sign in both paths.
Thus after stripping off scalar coefficients, on either the
left or the right the norm on a vector $v$ costs at most
$\|R_h v\|$. In sesquilinear estimates this is the pointwise
bound on the block times the product of the norms of its
two arguments, at sites differing by the fixed displacement.

Put $J=1+\log_2 H$ and denote the function in rectangle
moments (3) by $B$, namely

$$
 B=\frac{R_H}{H^2}+
 \sum_{\substack{1\le h\le H\\{\rm dyadic\ lengths}}}
       \frac{R_h^2+J(R_h^{\rm bad})^2}{h^2},
                  \qquad \langle B^2\rangle\le C u_0^4 .             \tag{3}
$$

For every fixed $\epsilon>0$ and sufficiently large $N$
we claim

$$
 |\langle v,\gamma_i\gamma_j
                 [\delta_i(1),\delta_j(1)]v\rangle|
       \le \epsilon E(v)+ C_\epsilon\langle v,Bv\rangle.             \tag{4}
$$

In passing from $h$ to $2h$ first double one direction,
then the other. Antisymmetry allows either one to be
called $i$ when doubled, with the other at $k=h$ or $2h$.
Omit those arguments temporarily. Since
$\delta_i(2h)=(1-W_i)\delta_i$, each difference uses

$$
 [W_i\delta_i,\delta_j]
 =W_i[\delta_i,\delta_j]
  +\tfrac12 Z_i^\dagger[Z_i,\delta_j]\delta_i
  +\tfrac12[Z_i^\dagger,\delta_j]Z_i\delta_i .                        \tag{5}
$$

The spin factor commutes with every shift and is unitary.
The first term has absolute form at most
$C\|W_i v/h\|\|R_h v/h\|$. The last has the same
bound since $\|Z_i\delta_i v\|\le2\|W_i v\|/h$
by the single-shift symbol. By (2), (3) and
Cauchy–Schwarz their sum over the levels costs
$\epsilon E(v)/3+C_\epsilon\langle v,Bv\rangle$.

In the middle term pair $Z_i v$ with
$[Z_i,\delta_j]\delta_i v$. On blocks at which the
chord is at most $C_0 h u_0$, the commutator has norm
at most $C u_0$, since $k\ge h$. This part costs
$C h u_0 E(v)$ per level and sums to at most
$\epsilon E(v)/3$ eventually because $H u_0\to0$.
On the other blocks expand $\delta_i$ on the right
as two shifts divided by $2h$. The chord then appears
at one of the listed offsets from the final site and
is bounded there by $R_h^{\rm bad}$. The cost per level is

$$
 C\|Z_i v\|\frac{\|R_h^{\rm bad}v\|}{h^2}
 \le \frac{\epsilon}{3J} E(v)
       + C_\epsilon J\frac{\|R_h^{\rm bad}v\|^2}{h^2}.
$$

The constants may include both replacements. At $H$,
the unexpanded commutator has form at most
$C\langle v,R_H v\rangle/H^2$ by the two endpoint
bounds and $2ab\le a^2+b^2$. This proves (4).

## 3. Through the polar factor

For $h=1$ use the expansion of the plaquette comparison
preceding its (3). In $H_0^\dagger H_0-1$ the same-axis
terms cancel. From each cross term with $i<j$ retain
the positive $Z_i^\dagger W_j Z_i$. Apart from the spin
commutator of (4), the remaining terms are

$$
 \tfrac12 Z_i^\dagger[Z_i,W_j]+\text{adjoint},
       \qquad \gamma_j[W_i,\delta_j]+\gamma_i[W_j,\delta_i].
$$

For the first use $\|Z_i v\|\le\sqrt{2E(v)}$
and $\|[Z_i,W_j]v\|\le C\|R_1 v\|$.
For the others expand
$2[W_i,\delta_j]=Z_i^\dagger[Z_i,\delta_j]+
[Z_i^\dagger,\delta_j]Z_i$ and use the same inequalities
on opposite sides of the form. Thus, choosing the separate
tolerances small enough, for every fixed $\epsilon>0$,

$$
            H_0^\dagger H_0-1\ge -\epsilon L-C_\epsilon B.           \tag{6}
$$

This holds for $H_0H_0^\dagger-1$ also by conjugation
with chirality, which commutes with $L,B$.

Write $S=|H_0|$ and $X=|H_0^\dagger|$. To transfer (6)
put $w=(S+1)^{-1/2}v$. For either kernel the gap bound
of the plaquette comparison and its norm estimate give
$1/2\le S^2,X^2\le49$. We have

$$
 \langle v,(S-1)v\rangle=\langle w,(S^2-1)w\rangle,\qquad
              E(w)\le C E(v).
$$

Indeed $\|(H_0+1)v\|,\|(H_0^\dagger+1)v\|\le C\sqrt{E(v)}$
by (2) and $L\le8$. The difference
$S^2-1=H_0^\dagger(H_0+1)-(H_0^\dagger+1)$
therefore has norm on $v$ at most $C\sqrt{E(v)}$.
The scalar Lipschitz estimate about one applied by
spectral calculus gives
$\|w-v/\sqrt2\|\le C\sqrt{E(v)}$, proving the claim.

Furthermore $(S+1)^{-1/2}$ has block norms bounded by
$C e^{-c d(x,y)}$ in periodic graph distance. In fact
$(1+\sqrt z)^{-1/2}$ is analytic on a disk centered at
$25$ of radius strictly between $24.5$ and $25$. The
Taylor series on $[1/2,49]$ then has exponentially small
tails by the circle coefficient bound. Its degree-$n$
polynomial in $S^2$ has range $2n$. This proves the
block estimate, also for $X$.

Cauchy–Schwarz now bounds $\langle w,Bw\rangle$ by
$C\langle v,\widetilde Bv\rangle$ with
$\widetilde B(y)=\sum_{x\ {\rm sites}}e^{-c d(x,y)}B(x)$.
This sum has root mean square at most $C u_0^2$ by
(3) and the bounded sum of the exponential on the torus.
The same proof applies to $X$. Inserting (6) into
the two square-root forms gives

$$
 1-\tfrac12(S+X)\le C\epsilon L+C_\epsilon\widetilde B .
$$

Finally $L=2DSD^\dagger+1-(S+X)/2$ by the exact polar
identity, with $2DSD^\dagger\le14D^\dagger D$ since $D$
is normal. Choose $\epsilon$ so $C\epsilon\le1/2$
and absorb that term. This proves (1).

## 4. A count and the kinetic energy on the low space

Let $\Pi_t=\mathbf1_{\{|D|\le t\}}$ on every spin-color
slot including all exact kernels. Uniformly in $t\ge0$,

$$
 \boxed{\begin{aligned}
 \operatorname{rank}\Pi_t&\le C V(t^4+u_0^4),\\
 &\text{there exists }P\le\Pi_t\text{ an orthogonal projection with}\\
 \operatorname{rank}(\Pi_t-P)&\le C V u_0^4,\qquad
                        P L P\le C t^2 P .
 \end{aligned}}                                                     \tag{7}
$$

Indeed the heat argument following (3) of the plaquette
comparison bounds the number of nonpositive eigenvalues
of $L-F$ by $3072\sum_{x\ {\rm sites}}(F(x)+N^{-2})^2$
for any nonnegative scalar multiplication $F$. Its split
at heat time $1/[4(F(x)+N^{-2})]$ only requires positivity
after that shift. Use (1) with $F=W+Ct^2$ and min–max.
For the second assertion take the intersection of the
range of $\Pi_t$ with the strictly positive spectral
subspace of $L-2W$. Its codimension inside the first
space is bounded by the same count with $F=2W$.
On the intersection $W\le L/2$ as forms, so (1) gives
the asserted kinetic estimate. No invariance of this
intersection under $D$ is used.

For all original masses $0\le m\le1$ the count in
(7) also bounds the count of $D_m$ through $t$ since
$D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$.
All statements hold on the rectangle event. For the
expected count, multiply the exceptional probability
by $12V$ and absorb it. In particular no mode in the
discarded codimension was removed in that count.
The estimate does not bound a massless inverse moment.

[Exact checks](check_overlap_kinetic_comparison_dec13.py)
cover the noncommuting identities, the square sum,
the polar reduction and the codimension bookkeeping.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
