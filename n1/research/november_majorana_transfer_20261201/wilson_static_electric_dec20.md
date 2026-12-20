# Electric moments on any set of bonds with the original thermal divisor

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Base **33293204296a2de9f60cb67970ce7beef149f742**.

Use [static distance (1)](wilson_static_distance_dec20.md) at
**74aef13fac0e5561bfcacad70484a7b9f594fea2**. Keep $M=N$,
$m\in J\Subset(-1,\infty)$, $\beta/\log N$ in a compact positive
interval, periodic gauge and spatial spin, antiperiodic time,
negative exponent and the Majorana charge divisor. Write
$G=B^{1/2}K^{1/2}$ on spatial links and Fock space, $G_l$ for
its restriction after adjoining the static irreducible list $l$
and taking singlets. Thus $\|G_l\|_{2N}^2=\tau_l$ in Schatten norm
and $\tau_0^N=Z_1$. Use $d(k)=k\log(1+k/\beta)$ and
$D(l)=\sum_{x\ {\rm sites}}d(l_x)$. Increase the vanishing
$\epsilon_N$ in static distance to at least $1/N+1/\beta$.

Let $E$ be any set of distinct spatial bonds. Denote by $j_e$
the doubled electric spin on bond $e$, a joint diagonal observable
on the kinetic side. There are uniform positive $a,c,C$ such that
for all sufficiently large $N$, with $L(\pi(l))$ the minimum
length pairing the odd sites,
$$
 \boxed{\displaystyle
 \frac{\left\|G_l\exp\!\left(a\sum_{e\in E\ {\rm bonds}}d(j_e)\right)
          \right\|_{2N}^2}{\tau_0}
 \le \exp\!\left[
 C L(\pi(l))/\beta+C\epsilon_N|l|-cD(l)
               +C|E|(1+\beta\epsilon_N^2)\right].}                 \tag{1}
$$
An odd number of odd sites gives the zero operator throughout.
There is no cap on a static or electric label.

## 1. A positive comparison on each bond

Let $\lambda_j=2e^{-\beta}I_{j+1}(\beta)/\beta$ be the kinetic
multiplier, with $I_{j+1}$ the modified Bessel function. For doubled
spin $s$ the [pair insertion (1)](wilson_static_pairs_dec19.md)
multiplies this eigenvalue by
$$
 M_{e,s}(j)=
 \sum_{\substack{j'=|j-s|,\,|j-s|+2,\ldots,j+s\\
                     {\rm spin\ product}}}
      \frac{j'+1}{(j+1)(s+1)}\frac{\lambda_{j'}}{\lambda_j}.
$$
For each $e\in E$ append the full spin-$s_e/2$ matrix of $U_e$
divided by $\sqrt{s_e+1}$, with separate slots at its ends.
Call the product isometry $A$, and $R$ the static space after
these additions to $l$. Each slot is kept even at shared sites.
Since $A$ takes singlets to singlets and commutes across $B$,
the kernel calculation in pair insertion gives
$$
 A^\dagger (B^{1/2}KB^{1/2})_R A
        =G_l\left(\prod_{e\in E\ {\rm bonds}}M_{e,s_e}(j_e)\right)G_l^\dagger .
                                                                         \tag{2}
$$
Indeed every link kernel is multiplied by its normalized character
of the relative link independently. The right side has Schatten
$N$-norm at most $\tau_R$ by compression.

Here is a positive sum that does not pay a logarithm of $\beta$
per bond. Put $r=\lceil\sqrt\beta\rceil$. By the [adjacent
bounds (2)](wilson_forest_kinetic_dec19.md), for $\beta\ge4$,
$$
 \log(\lambda_0/\lambda_j)\ge d(j)/4,\qquad
 \log(\lambda_0/\lambda_{j'})\le C\quad(0\le j'\le 2r).
$$
For the first inequality retain the last $\lceil j/2\rceil$
ratios, use $\operatorname{arsinh}t\ge\log(1+t)$ and log concavity.
For the second sum the bounds $(i+2)/\beta$ over $0\le i<j'$.
If $j\ge r$, take $s=r\lfloor j/r\rfloor$. The first
$\lfloor r/2\rfloor+1$ terms have $j'\le 2r$ and sum of dimensions
at least $r^2/4$. Hence
$$
        M_{e,s}(j)\ge c(1+s/r)^{-2}e^{d(j)/4}.
$$
If $j<r$, $M_{e,0}=1$ and $d(j)\le r^2/\beta$.
Consequently, for $a=1/32$ and a fixed $C$,
$$
 e^{2a d(j)}
   \le\sum_{\substack{s=0,r,2r,\ldots\\{\rm doubled\ spins}}}
         C(1+s/r)^2 e^{-d(s)/8} M_{e,s}(j).                          \tag{3}
$$
This follows termwise from $s\le j$ for the chosen term.

## 2. Summing the outgoing charges

For each irreducible $l'$ in $R$, repeated spin products give
$$
 \begin{aligned}
 |l'_x-l_x|&\le\sum_{e\ni x\ {\rm selected\ bonds}}s_e,\qquad
 |l'|\le |l|+2\sum_{e\in E\ {\rm bonds}}s_e,\\
 L(\pi(l'))&\le L(\pi(l))+|E|,\qquad
 D(l)\le7\left(D(l')+2\sum_{e\in E\ {\rm bonds}}d(s_e)\right).
 \end{aligned}                                                       \tag{4}
$$
Add the odd-$s_e$ bonds modulo two to a minimizing system of
paths, remove cycles and pair the remaining odd endpoints.
For the last bound use convexity of $d$ and $d(ht)\le h^2d(t)$
for $h\ge1$ by concavity of the logarithm. Each site has at
most six incident bonds. The total number of terms with
multiplicities is at most $\prod_{e\in E}(s_e+1)^2$ since a
tensor product with label $s_e$ has at most $s_e+1$ outputs
at each end.

Take the $N$th root of the sum of $\tau_{l'}^N$. Static
distance (1) and (4) give, for $0<c_0\le1/6912$,
$$
 \begin{aligned}
 \tau_R/\tau_0
 &\le e^{C(L(\pi(l))+|E|)/\beta+C\epsilon_N|l|-c_0D(l)/7}\\
 &\quad{}\times
 \prod_{e\in E\ {\rm bonds}}
    (1+s_e)^{2/N} \exp(C\epsilon_N s_e+2c_0d(s_e)).
 \end{aligned}                                                       \tag{5}
$$
The dimension term is at most $e^{2\epsilon_N s_e}$.
For any fixed $A,\gamma>0$,
$$
 \sum_{\substack{s=0,r,2r,\ldots\\{\rm doubled\ spins}}}
   (1+s/r)^2 e^{A\epsilon_N s-\gamma d(s)}
                \le \exp[C_{A,\gamma}(1+\beta\epsilon_N^2)] .         \tag{6}
$$
For $s\le\beta$ use $d(s)\ge s^2/(2\beta)$, complete the
square with half the decay and sum the remaining Gaussian
in $s/r$. For $s>\beta$ use $d(s)\ge s\log 2$.

Multiply (3) over $E$, take the congruence by $G_l$, and
use monotonicity on positive operators and the triangle
inequality for the Schatten $N$-norm. Equations (2),(5),(6)
prove (1). One may first restrict the incoming kinetic harmonics
to a finite box, which commutes with the multipliers, $K$ and
Gauss. The resulting positive forms in (2) are bounded above by
the full forms. The limit follows by monotone convergence on
the diagonal kinetic variables and the summable norm majorant.
Equivalently $K^{1/2}\exp(a\sum_e d(j_e))$ is trace class at
fixed cutoff by the adjacent bounds and polynomial degeneracies.
In particular no power monotonicity for noncommuting matrices
is used.

## 3. A spatial translation at the kinetic half

At each selected bond choose a fixed left or right translation
by $\exp(iu_e X_e)$ with $X_e$ anti-Hermitian traceless of
fundamental norm one, $u_e$ real. Let $\mathcal C$ be the
pullback on finite harmonic sums, extended after multiplication
by $K^{1/2}$. It commutes with $K$ but need not preserve singlets.
Write $P_{{\rm G},l}$ for the singlet projection including the static
space. With the same $G$ tensored with the static identity we have
$$
 \boxed{\begin{aligned}
 &\frac{\|B^{1/2}\mathcal C K^{1/2}P_{{\rm G},l}\|_{2N}^2}{\tau_0}\\
 &\le\exp\!\left[
 C L(\pi(l))/\beta+C\epsilon_N|l|-cD(l)+C|E|(1+\beta\epsilon_N^2)
      + C\beta\sum_{e\in E\ {\rm bonds}}u_e^2 e^{C|u_e|}\right].
 \end{aligned}}                                                       \tag{7}
$$
Here and below $c$ may decrease. The estimate allows unbounded
real shifts.

Before adjoining any static space let $P_l$ project to the
isotypic component of the site action with list $l$. These
projections commute with $G$ and with every electric label.
Since the representations are self-dual, $P_{{\rm G},l}\le
P_l\otimes1$, and for a gauge invariant diagonal electric
multiplier $F_*$,
$$
 \|G F_*P_l\|_{2N}^2
             =d_l^{1/N}\|G_l F_*\|_{2N}^2,\qquad
 d_l=\prod_{x\ {\rm sites}}(1+l_x).
$$
The multiplicity space is the Gauss space after adjoining $l$.
Passing from the tensor bound to the factor without the static
identity costs one more $d_l^{1/N}\le e^{\epsilon_N|l|}$.

Condition on the selected electric labels. The squared norm of
$\mathcal C$ is bounded by $\exp(2\sum_e |u_e|j_e)$. On one
bond the translated end transforms under conjugation in the
endomorphisms of spin $j_e/2$, whose doubled spins are
$0,2,\ldots,2j_e$. The opposite end is unchanged. Thus
$\mathcal C P_l$ takes values in lists $l'$ with the same
site parities and with
$$
 \Delta_x=|l'_x-l_x|\le
       2\sum_{e:\,{\rm translated\ end}\ x}j_e,\qquad
 D(\Delta)\le24\sum_{e\in E\ {\rm bonds}}d(j_e) .
$$
Use convexity as in (4), now counting each bond once. Let
$Y$ be the translated ends and keep all $l'$ equal to $l$
off $Y$ with the same parities. Put $\gamma=a/24$. Since
$$
       2|u|j\le a d(j)+C\beta u^2 e^{C|u|},
$$
we have the following form comparison before the static tensor:
$$
 \mathcal C P_l\mathcal C^\dagger
  \le
  e^{C\beta\sum_{e\in E}u_e^2 e^{C|u_e|}}
  \exp\!\left(2a\sum_{e\in E}d(j_e)\right)
  \sum_{l'\ {\rm retained\ lists}} e^{-\gamma D(\Delta)} P_{l'} .
                                                                         \tag{8}
$$
Indeed when the scalar inequality needs a positive remainder,
$j\le\beta(e^{2|u|/a}-1)$ suffices to bound it. On the range of
the translated projection the right side of (8) dominates the
squared norm times the orthogonal range projection in the fixed
electric block. This step allows off-diagonal entries between
different charges.

Take the congruence by $G$. Different $l'$ on the right
remain orthogonal blocks, so their Schatten $N$-norms add in
$N$th power. Apply (1) with $l'$, using
$$
 |l'|\le |l|+\sum_{x\in Y\ {\rm sites}}\Delta_x,\qquad
 D(l)\le 2D(l')+2D(\Delta).
$$
Absorb the $d_{l'}^{1/N}$ as above. Reserve a fixed positive
fraction of $D(l')+D(\Delta)$ for $D(l)$ and another of
$D(\Delta)$ for summation. The remaining linear change
$C\epsilon_N\Delta_x$ costs at most $C'\beta\epsilon_N^2$
per site by the two ranges of (6). At each site
$$
       1+2\sum_{k\ge1\ {\rm differences}} e^{-cN d(k)}
       \le 1+2\sum_{k\ge1\ {\rm differences}} e^{-cNk/(2\beta)}
       \le 3
$$
eventually. This gives at most $3^{|Y|/N}$ after the root.
Since $|Y|\le |E|$, this proves (7). All translations multiplied
by $K^{1/2}$ converge in trace norm locally uniformly in the
complex translation parameters by the same factorial decay as
in §2. This also justifies (8) by finite electric truncations.

For a reducible static space take the $N$th root of the sum of
the $N$th powers of (7), with every multiplicity. In (1),(7)
the cost $1+\beta\epsilon_N^2$ is $o(\beta)$. Neither inequality
bounds the absolute value of the fine Pfaffian divided by $Z_1$.

[Finite replay](check_wilson_static_electric_dec20.py) tests the
positive comparison, tensor multiplicities, parity distances and
the noncommuting range and projection steps.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
