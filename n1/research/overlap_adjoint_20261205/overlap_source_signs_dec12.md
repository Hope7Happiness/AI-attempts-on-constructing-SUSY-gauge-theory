# Positive signs for arbitrary exterior source rows of the physical overlap

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **a12e81edfbcd431d654f358c5e98c66e9dcae058**.
[Many-line cancellation (1)](many_line_cancellation_dec12.md)
**f8d7cad1a1cfa1ddaaa8a312294217384e2eb933**.
[Imaginary majorant (3)–(4)](imaginary_link_shifts_dec12.md)
**a821f23a1d702de4a7e9fd03715a6c04b8192f41**.

## 1. The physical law and the new signs

Take the original [thermal Majorana law](measure_and_chiral.md),
$N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a compact
positive interval, periodic gauge links with the
[plaquette collar](gauge_weight.md), periodic spatial spin
and antiperiodic time. Write

$$
   D_m=m+(1-m)D,\quad A=CD_m,\quad p_m=\operatorname{Pf}(A),
   \qquad d\mathbb P_m=p_m\,d\mu_\beta/Z_m,\qquad 0<m\le1 ,
$$

where $D$ is the [November half-overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63),
$d\mu_\beta$ contains product Haar and all original gauge
factors, and $Z_m=\int p_m\,d\mu_\beta$. On the support
$p_m>0$. At fixed gauge field $U$ denote the normalized
Berezin reading by

$$
       \langle F\rangle_{m,U}
       = p_m^{-1}\int d\lambda\ e^{+\lambda^T A\lambda/2} F.
$$

The contraction of the original variables is $-A^{-1}$.
For a fine row $v$ write $\lambda(v)=v\lambda$.
The factor $m$ below is an explicit estimate weight.
No change of physical field or Berezin normalization
is used.

Use $p$ fundamental products $W_x$, $1\le x\le p$,
with $L$ selected positive fine links in each word.
These $pL$ links are all distinct.
They satisfy [all the hypotheses in §1](many_line_cancellation_dec12.md)
including the no-shared-plaquette condition. Let
$\mathcal F$ record the unselected links. For each $x$
let $G_x(W_x,\mathcal F)$ be real in $[-1,1]$, Borel,
with zero Haar integral in $W_x$. Take $2l$ original
rows $h_{xj}$ of Euclidean norm at most one per copy,
Borel functions of $\mathcal F$, with $l$ fixed including
possibly zero. Assume the frame bound

$$
        \sum_{\substack{1\le x\le p,\ 1\le j\le2l\\
                         \mathrm{copies\ and\ row\ slots}}}
                   h_{xj}^\dagger h_{xj}\le B 1,\qquad B\ge1 .        \tag{1}
$$

It is a bound on the stacked row operator, allowing
overlap among the supports, repeated rows and linear
dependence. Define the ordered, generally complex reading

$$
   J_x=m^l\left\langle\prod_{j=1}^{2l}\lambda(h_{xj})
                                           \right\rangle_{m,U}.
$$

There is an extension of the same probability by signs
$\xi_x\in\{-1,1\}$ with

$$
  \boxed{\displaystyle
      \mathbb E[\xi_x\mid U]=t^l G_x\operatorname{Re}J_x,\qquad
                             t=(16B)^{-1}.}                         \tag{2}
$$

One may prescribe the imaginary part instead at any
fixed subset of the origins. For any nonempty subset $S$
of $k$ copies, any $|\varphi(\mathcal F)|\le1$ and
$L\ge C\beta$ the joint signs satisfy

$$
 \boxed{\displaystyle
 \left|\mathbb E\left[\varphi(\mathcal F)
                 \prod_{x\in S}\xi_x\right]\right|
      \le (4\beta)^{lk}\exp(C_1 V\beta^{-221/220}-c_1 kL/\beta).}    \tag{3}
$$

All constants in (3) are independent of $m$.
The test in (2) carries the displayed $m^l$ in $J_x$. A bound for
unweighted massless readings cannot be obtained by
division at zero.

## 2. A real rank-two perturbation

Let $\Theta v=\bar v\,\mathrm{spinJ}^{-1}$ on rows,
so $\Theta^2 v=-v$. Apply it antilinearly to source
products preserving order. With
$\overline{A}=\mathrm{spinJ}^T A\,\mathrm{spinJ}$ and
$\det\mathrm{spinJ}=1$ from [the reality proof §2](measure_and_chiral.md),
one has

$$
            \overline{\langle F\rangle_{m,U}}
                         =\langle\Theta F\rangle_{m,U}.
$$

Indeed in the conjugate integral substitute
$\lambda=\mathrm{spinJ}^{-1}\lambda'$.
Set $P(v)=\lambda(v)\lambda(\Theta v)$. It is
fixed by $\Theta$ by the two minus signs from
$\Theta^2=-1$ and the interchange. It squares to
zero. For two arbitrary rows $h,h'$ the exact
polarization, using the four fourth roots of unity, is

$$
 \lambda(h)\lambda(h')
 =\frac14\sum_{\substack{\zeta^4=1\\\mathrm{phases}}}
           \zeta P(h-\zeta\Theta h').                               \tag{4}
$$

In fact the second row in $P$ is $\Theta h+\bar\zeta h'$,
and only the term of phase $\zeta\bar\zeta$ survives.
Use (4) on consecutive pairs in each word. Choose its
phases $\zeta_{xj}$ uniformly and independently.
For a pair $j$ put

$$
 v_{xj}=h_{x,2j-1}-\zeta_{xj}\Theta h_{x,2j},\qquad
 B_{xj}=v_{xj}^T\Theta v_{xj}-(\Theta v_{xj})^T v_{xj}.
$$

Thus $\lambda^T B_{xj}\lambda/2=P(v_{xj})$ and
$\|v_{xj}\|\le2$.
Stack the $v_{xj}$ as a matrix and do likewise for
$\Theta v_{xj}$. Both matrices have norm at most
$2\sqrt B$ by (1), since applying $\Theta$ to a
whole list preserves the norm. For arbitrary signs
$\epsilon_{xj}$,

$$
 \left\|\sum_{x,j\ \mathrm{pairs}}\epsilon_{xj}B_{xj}\right\|
                  \le 8B .                                          \tag{5}
$$

Indeed the two sums are products of the transposed
stack, diagonal signs and the other stack. By the
[physical mass identity](spectral_mass.md),
$D_m^\dagger D_m=m^2 1+(1-m^2)D^\dagger D$.
Hence $\|A^{-1}\|\le1/m$. Every matrix
$A+smt\sum_{x,j\ \mathrm{pairs}}\epsilon_{xj} B_{xj}$ for $0\le s\le1$
is invertible by (5), with the inverse-series
parameter at most $1/2$. Its Pfaffian is real by
the preceding conjugate substitution applied to
the exponential of the perturbation. At $s=0$ it
is positive, so it stays positive at $s=1$.

## 3. Exact conditional distribution

Given $U$ and the phases, assign the pair signs the
following probability on all $lp$ slots at once,

$$
  2^{-lp}\frac{\operatorname{Pf}\!\left(
            A+mt\sum_{x,j\ \mathrm{pairs}}\epsilon_{xj}B_{xj}\right)}
                  {p_m}
   = 2^{-lp}\left\langle\prod_{x,j\ \mathrm{pairs}}
               \left(1+mt\epsilon_{xj}P(v_{xj})\right)
                                               \right\rangle_{m,U}. \tag{6}
$$

The product follows from commuting even nilpotents.
Summing over the signs retains just the constant term
and gives one. Likewise the conditional mean of **any**
product of distinct pair signs is the reading of
the product of the corresponding $mtP$ factors,
with their full interactions.

Independently given $U$ and the phases take independent
signs $\sigma_x$ of mean $G_x$ and independent signs
$\tau_x$ of mean the real part of
$\prod_{j=1}^l\zeta_{xj}$ or its imaginary part as
requested. Set $\xi_x=\sigma_x\tau_x\prod_{j=1}^l\epsilon_{xj}$.
Since all the products of $P$ have real readings,
(4) and (6) give (2). Empty products give the scalar
case, with imaginary-part mean zero. The signs can
be dependent after removing their auxiliary variables.

For (3) fix the phases and use (6) for the $lk$
pairs in the indicated copies. It cancels the sole
division by $p_m$ in the original probability, leaving
the undivided coefficient of $2lk$ rows of norm at
most two times $(mt)^{lk}$, the $k$ centered functions
and the exterior bounded factors. All rows stay
fixed on that fiber, including on its complex
deformations. By [the imaginary estimate (3)–(4)](imaginary_link_shifts_dec12.md)
the majorant in (2) of [the circle proof](many_line_cancellation_dec12.md)
for this coefficient divided by $(4\beta)^{lk}$
has second moment at most $\exp(C V\beta^{-221/220})$.
The remaining test has zero Haar mean separately
in each of the $k$ words. Apply the circle proof,
conditioning also on all unused words' links.
The same uniform majorant covers this enlarged
exterior. Removing the phases proves (3), since
$mt\le1$. No independent copy of the gauge law
or extra physical gluino determinant enters (6).

## 4. Comparison with independent signs for tests of the whole list

Write $k_0$ for an integer from 1 to $p/2$. Assume

$$
     c_1 L/(2\beta)\ge l\log(4\beta),\qquad
     c_1 k_0 L/(2\beta)\ge C_1 V\beta^{-221/220}+3p.                 \tag{7}
$$

Let $F(\epsilon,\mathcal F)$ be Borel on the $p$
signs and the exterior, $0\le F\le1$. Use
$\mathbb E_0$ for averaging independent fair signs
at fixed exterior. Then

$$
 \boxed{\displaystyle
 \mathbb E F(\xi,\mathcal F)
 \le \exp\!\big(k_0\log(ep/k_0)\big)
                 \mathbb E\,\mathbb E_0 F(\epsilon,\mathcal F)
                                      +e^{-2p}.}                     \tag{8}
$$

Indeed expand $F$ in functions
$\prod_{x\in S}\epsilon_x$ by averaging against each
product, the orthonormal basis for independent signs.
Every coefficient has modulus at most $\mathbb E_0 F$
by positivity. There are at most $(ep/k_0)^{k_0}$
subsets of size below $k_0$, by evaluating the binomial
polynomial at $k_0/p$. In all higher terms use (3)
on the coefficient function of the exterior.
By (7) the contribution is at most $2^p e^{-3p}$.
This proves (8).

In particular suppose $f(\epsilon,\mathcal F)$
takes values in $[0,C]$ and changing one sign costs
at most $C/p$, uniformly. Suppose
$\mathbb E_0 f\le R$ at every exterior.
Revealing fair signs successively gives conditional
expectation increments with values $\pm a$,
$|a|\le C/(2p)$, by independence. Their conditional
exponential moment at argument $y$ is
$\cosh(ay)\le e^{a^2y^2/2}$ by the series.
Exponential Markov and optimization therefore give

$$
       \Pr_0(f>R+u)\le e^{-2pu^2/C^2}.
$$

Use (8) on this event. Integrating first up to
$C\sqrt{k_0\log(ep/k_0)/p}$ and then using the
Gaussian tail to $C$ gives

$$
       \mathbb E f(\xi,\mathcal F)
        \le R+C'\sqrt{\frac{k_0}p\log\frac{ep}{k_0}} .              \tag{9}
$$

This estimate permits maximization over a whole
compact class depending on the exterior, provided
its supremum has the stated independent-sign mean
and one-sign variation.

[Finite checks](check_overlap_source_signs_dec12.py)
test the order, phase expansion, Pfaffian probabilities
and simultaneous products. The source bound here
is weighted by $m^l$ and has a frame cost through $t$.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
