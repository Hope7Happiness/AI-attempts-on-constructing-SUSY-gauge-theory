# A kinetic comparison for growing Wilson polynomials

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8f76a235da8bde4c8f3b8ff063ad57cd7026c0c**.

## 1. A changed convolution with a controlled return to the physical norm

Use the signed thermal law, $K,B,G=B^{1/2}K^{1/2}$, $p_e=hD_e$,
the two cuts and the static cap of [the walk estimate (1)–(2)](wilson_gauss_walk_dec20.md)
at **33d4d62f0446fbdee556fe6c9bfdb8dfbbc7bb2b**.
The site spin action, the coherent multiplication and the
Haar constraints will be unchanged throughout. Let $L$ be a
positive integer tending to infinity with $h\le L^{-24000}$.
Use a set $I$ of at most $L^{300}$ spatial bonds. Suppose the
input $R$ satisfies
$$
        \sum_{e\in I\ {\rm bonds}}
             \langle h^2(1+l_e)^2\rangle_{R,k}
                          \le C h L^{1200},                          \tag{1}
$$
where $l_e$ is the doubled electric spin. The cut $k$ in (1)
uses the **original** kinetic eigenvectors and probabilities.

For this comparison only choose a large fixed $A>2$, above
twice the constant in [the half-step tail (2)](wilson_static_multiplicity_dec14.md)
at **ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7** for all the
fixed caps in use. That proof places every static index on
the exterior side, as in static transport §2. Define in the
commuting label resolution
$$
 \begin{aligned}
   \rho_e&=h(1+l_e),\qquad
   u_e=\min(\rho_e,A)h^{-7/30},\\
   Q&=\sum_{e\in I\ {\rm bonds}}(u_e^2+u_e^4),&
   K_t&=K e^{-tQ},\qquad G_t=G e^{-tQ/2}\quad(0\le t\le1).
 \end{aligned}
$$
For any static sector $U$ use $\tau_{U,t}=\|G_{U,t}\|_{2N}^2$
with restriction to its singlets. A subscript $t$ on a cut
uses this auxiliary transfer. We have
$$
 \boxed{\begin{aligned}
 0\le\log(\tau_R/\tau_{R,1})&\le C h^{8/15} L^{1200},\\
 \sum_{e\in I\ {\rm bonds}}\langle\rho_e^2\rangle_{R,k,1}
                                  &\le C h L^{1200},\\
 \sum_{e\in I\ {\rm bonds}}\langle\rho_e^4\rangle_{R,k,1}
                                  &\le C h^{22/15} L^{1200}.
 \end{aligned}}                                                      \tag{2}
$$

Indeed Hölder on the trace of
$(GG^\dagger)^{N-1}G e^{-Q}G^\dagger$ in $R$ gives
$$
 1\ge\tau_{R,1}/\tau_R\ge \langle e^{-Q}\rangle_{R,k}
              \ge 1-2 h^{-7/15}\sum_{e\in I\ {\rm bonds}}
                                          \langle\rho_e^2\rangle_{R,k}.
$$
Use $1-e^{-u^2-u^4}\le 2u^2$ separately on each bond. This
bound only needs the original second moment.
The function $\log\tau_{R,t}$ is convex by the Schatten
three-lines inequality with unitary imaginary translations
on the right. Its derivative at $1$ is
$-\langle Q\rangle_{R,k,1}$ by differentiating the spatial
trace with its $N$ identical factors. Thus
$\langle Q\rangle_{R,k,1}\le\log(\tau_R/\tau_{R,1})$.

Here is a useful version of the tail, also on any output $U$
of the fixed cap with $\tau_U>0$. For a joint label projection
$P$ write the positive kinetic trace before normalizing as
$\operatorname{Tr}_U(G_1^\dagger G_1)^N P$. Then
$$
 \begin{aligned}
 \frac{\operatorname{Tr}_U(G_1^\dagger G_1)^N P}{\tau_U^N}
 &\le \left(\frac{\tau_{U,1}}{\tau_U}\right)^{N-1}
                         \frac{\|G_{U,1}P\|_{2N}^2}{\tau_U}\\
 &\le e^{-\inf_P Q}\frac{\|G_U P\|_{2N}^2}{\tau_U}.
 \end{aligned}                                                       \tag{3}
$$
The infimum is over the selected labels. Cycle one factor
and apply Hölder on the spatial cut, then commute the damping
through $P$. For the input, normalization by $\tau_{R,1}^N$
instead of $\tau_R^N$ in the **first** line costs at most
$\tau_R/\tau_{R,1}$ in the second line by retaining the
$N-1$ powers. For a single label above $A/h-1$ the original
half-step tail makes the last quotient at most $C e^{-c l_e}$
on each such label. Summing the higher moments there completes
(2). The exponent on the last line of (2) is $8/15+14/15$.

## 2. Changing kinetic centering

For the remainder let $W,V$ denote the two conjugations of
the walk proof using $K_1$ in place of $K$ on both sides.
Keep $K$ itself on bonds outside $I$ as in §1. Take a matrix
multiplication $f$ acting on static indices and supported on
$I$, polynomial of **total** degree at most $D$ in the real
fundamental link coordinates, $1\le D\le L^{100}$.
Let $\|f\|_\infty$ be its supremum operator norm.
No bound on its sum of monomial coefficients is required.
The following estimates hold in input kinetic norm with
the modified convolution at $t=1$. Use $i$ to run over the
three invariant directions on each bond of $I$ and write
$p_i=h D_i$ for that derivative. For derivatives of coefficients
$D_i$ acts only on the coefficient.
$$
 \boxed{\begin{aligned}
  \|W(f)-f\|+\|V(f)-f\|
                &\le C D h^{2/9}\|f\|_\infty,\\
  \|(W(f)-f)p_i\|+\|(V(f)-f)p_i\|
                &\le C D h^{2/9}\|f\|_\infty\sqrt h L^{600},\\
  \left\|W(f)-V(f)-4\sum_{i\ {\rm bond\ directions}}
                                      (D_i f)p_i\right\|
                &\le C D^3 h^{2/3}\|f\|_\infty .
 \end{aligned}}                                                       \tag{4}
$$
For the last line the term with two derivatives of the
coefficient is included in the error.

On the label blocks of $I$ the sum of absolute changes of
doubled spins in any nonzero block of $f$ is at most $D$,
by the fundamental product rule. Let $A_1$ in this paragraph
be the logarithm of $K_1^{1/2}$ on these bonds alone, and let
$\mathcal C=-\sum_{i\ {\rm bond\ directions}}D_i^2$
be their positive Casimir sum. On incoming labels with
$\max_{e\in I}\rho_e\le h^{2/9}$ the differences of $A_1$
and $A_1+h\mathcal C$, respectively, between linked blocks
have absolute values at most
$$
                   C D h^{2/9},\qquad C D h^{2/3}.                  \tag{5}
$$
Indeed each intermediate label has $\rho_e\le 2h^{2/9}$
for large $L$. From [kinetic (2)](wilson_forest_kinetic_dec19.md)
at **86e5396aae6502d04d61d794ef939fd1f0fce400**, a unit
increase of $l$ changes the unmodified half log multiplier by
$-h(2l+3)/4+O(h+\rho_e^3)$, using
$\operatorname{arsinh}(v)=v+O(v^3)$ at zero.
The leading term is minus $h$ times the Casimir change.
The change of $Q$ costs at most
$C(h^{1-7/15+2/9}+h^{1-14/15+6/9})\le C h^{2/3}$
at each step. The cap in $u_e$ is inactive here.

We record the norm argument for (5). Suppose a diagonal
self-adjoint operator has differences at most $b>0$ on
the blocks of a bounded rectangular matrix $X$. Bin the
two spectra in intervals $[jb,(j+1)b)$ with integer $j$.
Only the three block diagonals of offsets $-1,0,1$ occur.
On each diagonal the blocks have disjoint domains and
ranges, so the norm is their supremum. On an individual
block subtract the same midpoint from both generators.
Each resulting norm is at most $2b$, giving an iterated
commutator of order $k$ bounded by $(4b)^k\|X\|$ on the
block. This proves the corresponding whole bound with factor
three for $k\ge1$. Exponentiating the commutator gives the
two conjugations, with convergent series on this band.
In their difference the quadratic term cancels. Use (5)
on $X=f$ times the low input projection, which commutes
with the diagonal operators. The result on this projection is
$$
       W(f)-V(f)=-2h[\mathcal C,f]+O(D^3 h^{2/3}\|f\|_\infty).
$$
The commutator is
$-2\sum_i(D_i f)D_i-\sum_i(D_i^2 f)$ over bond directions.
For each $D_i^2 f$ the norm is at most $C D^2\|f\|_\infty$
by the same bin argument on the one-parameter rotation,
whose frequencies in $f$ are at most $D/2$. Equivalently
apply the scalar trigonometric Bernstein inequality at
period $4\pi$ to each pair of unit vectors. Since
$h L^{300}\le h^{2/3}$ this proves the last line of (4)
on the projection. The first two follow by the first
difference bound, (2), and preservation of labels by $p_i$.

## 3. Uniform control of the omitted blocks

On the block with maximum input label $a$ on $I$ the
differences of $A_1$ are bounded by
$$
             C D[1+\log(1+h(a+D+2))].
$$
Indeed a unit step of $Q$ anywhere costs at most $C_A h^{1/15}$
by the cap. The kinetic increments satisfy the adjacent bound
on the whole line. The same bin argument now bounds each
transformed multiplication on this input block by
$$
              \|f\|_\infty[C(1+h(a+D+2))]^{C D}.
$$
Taking adjoints interchanges $V$ and $W$ and takes the
pointwise adjoint of $f$. A fixed number of $p_i$ factors
on either side costs a fixed power of $1+h(a+D+2)$.
Coefficient derivatives cost the powers of $D$ above.

For $h^{2/9}<h(1+a)\le A$ the projection onto this maximum
has $Q\ge h^{-2/45}$, since $4(7/30-2/9)=2/45$.
By (3) take the square root of the probability and sum the
norm bounds over at most $A/h$ choices of $a$.
Every fixed power of $h$ dominates the resulting error,
since $D\le h^{-1/240}$. Above this range, (3) and the
original half-step tail after a union over the bonds give
square-root weight at most $CL^{150}e^{-ca}$.
This dominates the displayed conjugation growth uniformly
there since $D=o(1/h)$ and $\log(1+v)\le v$.
The estimates hold with a fixed power of $1/h$ in front
and for polynomially many terms in $L$. This finishes (4).
For the adjoint bound in an output $U$ use (3) with
$\tau_U^N$ as written, so a lower bound on the new output
norm is unnecessary.

Specifically suppose $\tau_U\le e^{-1/L}\tau_R$. In entries
between the two sectors for $K_1$ let $r$ be the final to
initial eigenvalue ratio, $w_j$ the modified input weights
and $s=\exp(-1/(2L))$. For a column $X$ given by any of the
kinetic polynomials above, with supremum bounds and counts
at most fixed powers of $1/h$, or for a bounded spatial
multiplication with the same growth bound, we have
for any fixed $d\ge0$ and fixed $k>0$
$$
 \boxed{\displaystyle
   \sum_{\substack{i,j\ {\rm states}\\ r>s}}
      w_j r^d |X_{ij}|^2 \le C_{d,k}h^k.}                            \tag{6}
$$
Indeed the upper bound before the last estimate is
$s^{d-N}(\tau_U/\tau_{R,1})^N$ times the adjoint square
sum in the original $\tau_U^N$ units of (3), using
$w_j r^N=\lambda_i^N/\tau_{R,1}^N$ in the modified bases.
On small labels the same bin estimates give polynomial
bounds, and the remaining labels have just been estimated.
By (2), $C h^{8/15} L^{1200}\le1/(4L)$ for large $L$,
leaving $\exp[-N/(4L)]$ times a polynomial. The identical
proof gives an arbitrarily small power bound for $r>2C_0$
when $\tau_U\le C_0\tau_R$ with fixed $C_0\ge1$.

## 4. Forces and Haar variation

For each bond $e$ whose plaquette neighborhood is in $I$,
on the two modified cuts we have
$$
 \boxed{\begin{aligned}
  \|p_e\|_{R,k,1}+\|b_e\|_{R,k,1}+\|b_e\|_{R,s,1}
      &\le C\sqrt h L^{600},\\
  \int |D_i w| &\le C h^{-1/2} L^{600}
                         \qquad(i\text{ on }e),\\
  \|b_e p_j\|_{R,k,1} &\le C h^{2/9}\sqrt h L^{600}\quad(j\text{ in }I).
 \end{aligned}}                                                       \tag{7}
$$
Here $w$ is the normalized spatial density relative to
product Haar. For fixed local degrees on bounded sets,
the error $W(f)-f$ or $V(f)-f$ in kinetic norm is bounded
by $C_f\sqrt h L^{600}$. Indeed on each of the finitely
many shifts on the low projection its multiplier error is
bounded by $C_f(h^{2/3}+\sum_e\rho_e)$, summed only on that
support by (5). Distinct input label tuples for that shift
have orthogonal outputs. Use (2) and §3.

For one component $b_i$ of $b_e$ take the spatial integration
by parts in [transport (2)–(5)](wilson_static_transport_dec19.md).
It uses $[p_i,K_1]=0$ and the same relative derivatives of
$B$. In detail the term
$-2\operatorname{Re}\langle V(b_i)p_i\rangle_{R,k,1}$
equals $h\langle D_i b_i\rangle_{R,k,1}$
up to $C\|(W(b_i)-b_i)\|\|p_i\|_{R,k,1}$ by skew adjunction.
This gives $\|b_i\|_{R,s,1}^2\le ChL^{1200}$ by
$h B^{-1/2}(D_i B)B^{-1/2}=b_i1+O(h)$, bounded $D_i b_i$
and (2). The kinetic double commutator in transport §2
then gives the same squared bound on the family
$B^{1/2}p_i K_1^{1/2}\psi_j/\sqrt{\lambda_j}$,
using the modified eigenvectors. Differentiating $w$ as
there gives the second line. To estimate $W(b_e)$ append
an adjoint at the start of the bond. The original norm
ratio is bounded by [static bound (1)](wilson_static_bound_dec19.md)
with the enlarged fixed cap. Use the last sentence of §3
and $W(b_e)=\sqrt r\,b_{e,\mathrm{spatial}}$ on this output,
then the fixed local estimate above. This gives the
kinetic $b_e$ bound. Finally commute $p_j$ through $b_e$
at cost $O(h)$. On the small input labels of (5) the output
of $b_e$ still has $\rho_j\le2h^{2/9}$ by fixed degree,
and the omitted labels are negligible by §3.
This proves (7).

The [finite checks](check_wilson_gauss_window_dec20.py) include
the noncommuting norm comparison, the sign of the derivative,
the two input and output denominators, spectral bins and powers.
The new convolution will only be used in a variational
comparison with the original Wilson traces.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
