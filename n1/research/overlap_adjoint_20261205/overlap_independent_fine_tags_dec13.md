# Independent fine overlap sources under simultaneous complex mass changes

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **09354408b49420a6b1d13068710a6fbe1dc2d909**.

We prove (A)–(B) of the
[proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7684385392)
with its [joint finite diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7684401459).
The estimate below is linear in a positive mass
increment and a sum of squared-mass costs. It permits
a growing number of sites and retains every fine tag.

## 1. The doubled integral

Use [complex profiles §§1–3](overlap_complex_profiles_dec13.md)
**b8801bf3fe7797648958d08e70afbd4595ad6c47** and the [local mass insertion (1)](local_mass_spurion_full_sources.md)
**f147a4b3a61fe622be2d04e432dcf75577bb3149**. Take the thermal adjoint
half overlap $D$, $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a compact positive interval,
$N$ sufficiently large, periodic links and spatial
spin, antiperiodic time and the original smooth
gauge collar $d\mu_\beta$. Keep charge $C$ and
$\psi=\lambda+\chi$. Take independent left tags
$a,d$ on the two original lists of equal size $12V$,
and write

$$
 I_M(a,d)=\int\frac{d\lambda\,d\chi}{\operatorname{Pf}(-C)}
 \exp\left(\tfrac12\lambda^T CD\lambda-\tfrac12\chi^TC\chi
            +\tfrac12\psi^TCM\psi+a^T\lambda+d^T\chi\right).
$$

Thus $\Phi_M(a)=I_M(a,a)$ uses the doubled field alone.
Let $p(M)=\Phi_M(0)$, $Z_m=\int p(m1)\,d\mu_\beta$.
Use the single positive calibration $m_0$ of complex
profiles, with $1\le Z_{m_0}/Z_0\le2$, $V m_0^2\le C$
and mean homogeneous mass degree one.

Take any ternary width $1\le b\le N/32$, $n=N/b$.
Work in the full frame obtained by completing the rows
$Q_b$ on site and color, keeping the spin identity.
Mass arguments are diagonal and constant within each
charge pair, with independent complex values
$|M_i|\le m_0 R_i$, $R_i\ge0$. Let
$a=W\eta_\lambda$, $d=W\eta_\chi$ with real nonnegative
diagonal $W$ on the same pairs, $2W^2=m_0 B$,
$0\le B_i\le1$. Both profiles $R,B$ are deterministic
in this frame. The unweighted tag lists $\eta_\lambda$
and $\eta_\chi$ are independent. Uniform $B$ permits
the original fine coordinates by orthogonal invariance.

For squared radius $t$ let the Hilbert coefficient
norm of a polynomial in the tags be
$\|F\|_t^2=\sum_{J\ {\rm tag\ subsets}}t^{|J|}|F_J|^2$.
Put

$$
 \Delta=\frac1{Z_0}\int [p(m_0(B+2R))-p(m_0B)]\,d\mu_\beta,
 \qquad H=m_0^2\sum_{i\ {\rm charge\ pairs}} R_i .
$$

Assume $\Delta+H$ bounded and
$m_0^2\max_i R_i\le1/8$. Then, with constants
independent of the support size,

$$
 \boxed{\begin{aligned}
 \frac1{Z_0}\int\sup_M\|I_M(a,d)-I_0(a,d)\|_1\,d\mu_\beta
                                     &\le C(\Delta+H),\\
 \frac1{Z_0}\int\sup_M\|I_M(a,d)\|_1\,d\mu_\beta&\le C .
 \end{aligned}}                                                       \tag{1}
$$

The first subtraction retains the **entire** unperturbed
exterior polynomial. Multiplication by a bounded gauge
spectator costs its supremum norm. Rectangular complex
contractions of the combined weighted tag lists can
depend on the links, since each exterior power contracts
by singular value decomposition. The polydisk supremum
allows mixed derivatives by ordinary Cauchy estimates
with the substitutions fixed.

## 2. Restoring the two lists exactly

Write $K=C^{-1}$ and $y=a-d$. On every field,

$$
 \boxed{\begin{aligned}
   a'&=a-M y,\\
   I_M(a,d)&=E_M(a,d)\,\Phi_M(a'),\\
   E_M(a,d)&=\exp\left[
           \tfrac12 a^T K a-\tfrac12 d^T K d-\tfrac12 y^T M K y
                         \right] .
 \end{aligned}}                                                       \tag{2}
$$

To see the signs, introduce a full temporary left
list $f$ on $\psi$ with the mass off. Integration of
the independent auxiliary field gives the exact identity

$$
 I_0(a+f,d+f)=\Phi_0(a+f)
       \exp\left[\tfrac12 a^T K a-\tfrac12 d^T K d+f^TK y\right] .
$$

In fact the separate auxiliary integral with source
$z$ is $\exp(-z^TKz/2)$, so the $f,f$ contacts cancel.
Inside the right side the coefficient extraction in
$f$ now inserts the variable $\psi+K y$. The extraction
for the mass is fixed by the left-tag rule
$[f_{i_1}\cdots f_{i_r}]\exp(f^T X)
=(-1)^{r(r-1)/2}X_{i_1}\cdots X_{i_r}$ for increasing
indices, with the $f$'s moved to the left. Only even
$r$ occur in the mass. Consequently the insertion
on that side has exponent

$$
 \tfrac12(\psi+K y)^TCM(\psi+K y)
      =\tfrac12\psi^TCM\psi-y^TM\psi-\tfrac12 y^TMK y .
$$

Here $M$ commutes with charge and is symmetric under
transpose even at complex values. This proves (2)
without deleting a singular sector or inverting $D$.

The rectangular identity used in the proposal can
also be read directly. In $\Phi_0(a+f)$ take
$W^2=m_0 1/2$ and $f$ the transpose of the selected
transported rows on independent tags of weights
$\sqrt{m_0R_i}$. At squared radius two the product of
the tag matrix with its transpose is $m_0(1+2R)$
in the completed frame, with $R=0$ on other pairs.
Its rows are orthogonal. A real orthogonal tag change
and [exterior marks (3)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
give exactly $\|\Phi_0(a+f)\|_2=p(m_0(1+2R))$.
Zero rows contribute no tags. The formula below uses
(2) to avoid paying the norm of an insertion dual
separately at each tested site.

## 3. The forced masses and the two tag arguments

Let $\Phi_L$ denote the coefficient in $\Phi_M$
of the mass monomial on a set $L$ of pairs. For
any nonnegative diagonal $T$ on pairs the identity
of complex profiles (3) gives

$$
  \|\Phi_L(T^{1/2}\eta_\lambda)\|_1
     =\left[\prod_{i\in L} M_i\right]p(M+T).                       \tag{3}
$$

Indeed the proof by forcing both slots of every
pair in $L$ uses arbitrary diagonal pair weights.
It works in the whole frame. The nonnegative root
is fixed by the positive mass coefficients.

In $a'$ each slot has its own two independent tags
with row coefficients $W_i(1-M_i,M_i)$. Distinct
slots use disjoint tags, so multiplying the squared
radius by two gives the same norm as in (3) with

$$
     T_i=m_0 B_i(|1-M_i|^2+|M_i|^2)\le m_0(B_i+R_i).
$$

For the inequality and for the telescoping below use
$(1+\sqrt2\,m_0 R_i)^2\le1+R_i$ by the hypothesis
on $m_0^2 R_i$ and large $N$. Triangle inequality
on the nonempty $L$ gives

$$
  \|\Phi_M(a')-\Phi_0(a')\|_2
    \le p(T+|M|)-p(T)
    \le p(m_0(B+2R))-p(m_0 B).                                    \tag{4}
$$

For the last comparison expand the difference in
nonnegative coefficients of both $T$ and $|M|$.
No absolute value of a complex vacuum appears.

Put $P=p(m_0(B+2R))$, $P_0=p(m_0 B)$.
The shift of the argument in the unperturbed
polynomial satisfies

$$
              \|\Phi_0(a')-\Phi_0(a)\|_2^2
                              \le 4H(P^2-P_0^2).                   \tag{5}
$$

To prove this fix an increasing slot set $J$ in
$\Phi_0$, and write $R_i$ also for the value on
each slot in its pair. Factor the common squared
weight $\prod_{i\in J}m_0 B_i$ at radius two.
Replacing the row $(1,0)$ by $(1-M_i,M_i)$ costs
at most $\sqrt2\,m_0 R_i$. The norm of the product
difference is bounded by telescoping one slot at a
time. Its square after removing the common weight
is at most

$$
 \begin{aligned}
   2m_0^2\left(\sum_{i\in J}R_i\right)
    \sum_{i\in J} R_i\prod_{j\in J\setminus\{i\}}(1+R_j)
    &\le 4H\left[\prod_{i\in J}(1+2R_i)-1\right].
 \end{aligned}
$$

Use weighted Cauchy–Schwarz, count at most two
slots per pair, and expand the second sum. A
nonempty subset of size $r$ appears $r\le2^r$ times.
Different $J$ give orthogonal coefficient vectors,
even after the shifts. Multiply by the original
squared coefficients and common weights and sum.
The two resulting squared norms are
$p(m_0 B(1+2R))^2$ and $P_0^2$ by (3).
The first is at most $P^2$. This proves (5), including
zero weights by multiplication.

## 4. Contact and integration

Only the exterior product and two-form bounds (2) of
[localized sources](../november_majorana_transfer_20261201/wilson_localized_sources_dec13.md)
**5b20357f95401a8a7230d5d7bec8b9a125533472** are used here.
They are identities or inequalities on a finite tag
space, independent of the measure and exponent.
In particular $\|F G\|_1\le\|F\|_2\|G\|_2$.
In the exponent of (2) the two pure forms have
squared coefficient norms at most $C V m_0^2$.
The remaining form has norm at most
$C m_0^2(\sum_{i\ {\rm pairs}}R_i^2)^{1/2}\le C H$,
since charge is unitary and each pair uses four tags.
The exponential and its segment difference at radius
two therefore satisfy

$$
                \|E_M\|_2\le C,\qquad
                \|E_M-E_0\|_2\le C H .
$$

Use (4) and (5) in (2), keeping
$\|\Phi_0(a)\|_2=P_0$. Since
$\int P_0\,d\mu_\beta\le Z_{m_0}\le2Z_0$, Cauchy–Schwarz
on $(P-P_0)(P+P_0)$ bounds the first left side in
(1) by

$$
       C\left[\Delta+\sqrt{H\Delta(4+\Delta)}+H\right]
                                  \le C'(\Delta+H).
$$

The estimates are independent of the point in the
polydisk even before integration. Bounding
$\|I_0\|_1\le C P_0$ proves the second assertion.

## 5. Explicit radii including all sites

Put $\eta=\beta^{-1/220}$ and $a=\min(n^{-4},\eta)$.
Under the calibrated monomial law of complex profiles
§1 the mean number $A_Y$ of occupied pairs at each
terminal site is at most $C a$. In fact use
[volume rank (1)](overlap_volume_rank_dec13.md)
**55884609990dfe3dfe62478a9a47fd568ad95941**
at rank one in place of translated slices there.
For degree $2j>0$ through the free mean count
$j_{\rm f}(1/2)$ the expected terminal fraction is
then at most $C n^4\eta$ by the same trace-one
test and translation average. Divide the expected
terminal degree by $n^4$ and use the calibrated
mean degree one. Above that count use $A_Y\le6$
and probability at most $1/(2j_{\rm f}(1/2))\le C/V$.
The other bound $n^{-4}$ follows from the mean
degree alone.

Let $R_i\le R_Y$ on the six charge pairs at site
$Y$, zero on the complement of the terminal frame.
With no restriction on the number of sites one may
use either bound

$$
 \boxed{\begin{aligned}
 \Delta+H&\le C a\left[
       \prod_{Y\ {\rm terminal\ sites}}(1+2R_Y)^6-1\right],\\
 \Delta+H&\le C a\sum_{Y\ {\rm terminal\ sites}} R_Y
                  &&\text{if } B_i+2R_i\le1\text{ for all }i .
 \end{aligned}}                                                       \tag{6}
$$

For the first use complex profiles (6) with the
improved single-site bound and $Z_{m_0}/Z_0\le2$.
For the second, in each occupied monomial the
difference of products is at most twice the sum
of the occupied $R_i$ by telescoping. Both bounds
include $H$ since $m_0^2\le C/V\le C'a$.
Boundedness of the first right side gives
$\max R_Y\le C V^{1/6}$, so the hypothesis on
$m_0^2\max R_i$ in (1) holds eventually. The second
case has $R_i\le1/2$ directly.

At $b=N/32$ and $B=1$ the first line proves the
proposed bounds for $W^2=m_0 1/2$, with the linear
error in (1) and no factor depending on support size.
At $b=1$ the second gives an error at most
$C V^{-1}\sum_{Y\ {\rm fine\ sites}}R_Y$ even with
every site active. These are simultaneous results
at the stated fine weights. Neither the full
unweighted terminal algebra nor the physical
susceptibility follows.

[Exact checks](check_overlap_independent_fine_tags_dec13.py)
compare the two independent lists against the
original doubled integral including singular fields,
and test the full shift and the pairwise bounds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
