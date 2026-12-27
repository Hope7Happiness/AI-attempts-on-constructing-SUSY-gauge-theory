# Eliminating null source terms before they multiply the unresolved coefficients

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E13.2, E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Stencils](overlap_dimension_four_stencils_dec27.md)
  **8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**.
* [Planes](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Equations](overlap_dimension_four_equations_dec27.md)
  **e274999cd9f2af8bd57680f3514074f4d4e91ee5**.
* [Null operators (1)–(22) and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders (1)–(5) and §§1–4](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.

## 1. A finite transformation in source degree

Use Stencils (1) at $d,N$ on the two microscopic
starts. Put $K^i_N=\log Z^i_N$ in the ordered
square-zero variables, so the exact starting relation is
$$
        K^1_N = D_N+ K^2_N[\Phi_N].                                 \tag{1}
$$
Extend the notation $\xi_{v,f}$ and $X_{v,f;N},b_{v,f;N}$
of Equations (1) by linearity to profile coefficients
with further square-zero source variables. Everything
is on the actual finite physical columns. A derivative
on the output test at any point in a calculation is
expanded by the product rule before projection or
restriction. On a block $B$ use the coordinates and
weight $w_B$ of Planes (3). We first keep **all**
coefficients, however large.

Start with the pair of substitutions $(\Phi_N,D_N)$.
The first member is a vector of local source
polynomials, the second a sum of local numbers.
Replace only the mesh numbers by integrals as in
Stencils §4. This introduces an additive error in
(1) smaller than $C_{d,j}M^{-j}$ for every fixed
$j>0$, where $M=M_{0,N}$. We never feed a numerical
exponent back into a vector. At degree $k=1,2,\ldots$
do the following. Refer to the current pair during
this step as $(\Psi(t),D(t))$, $0\le t\le1$,
starting from the previous endpoint at $t=0$.
The parameter $t$ affects only these polynomials.

For each set $B$ of $k$ positions with $w_B=4$,
write its vector coefficient at $t=0$ as in
Planes (3) before projection. Its part at
normal order zero is $v_B\in\mathcal V$.
Set $n_B=\pi_{d,N}v_B$. For all other sets
of this size set $n_B=0$. Every nonzero $n_B$
uses only dimension-four inputs. Write $f_B$
for the product of the source profiles on $B$
with their variables, at one common point.
The coefficient $n_B$ includes all the input
column indices. Use the following equations
in the source algebra:
$$
 \begin{aligned}
 \dot\Psi(t)
   &=\sum_{\substack{|B|=k\\\mathrm{source\ sets}}}
       \left(-\xi_{n_B,f_B}+X_{n_B,f_B;N}[\Psi(t)]\right),\\
 \dot D(t)
   &=\sum_{\substack{|B|=k\\\mathrm{source\ sets}}}
                          b_{n_B,f_B;N}[\Psi(t)] .
 \end{aligned}                                                       \tag{2}
$$
The vectors $n_B$ remain fixed for this step.
For repeated inputs the formula means
polarization with distinct positions, followed by
the stated graded symmetry. In an ordinary power
series one would divide by the multiplicity
factorials. There are no such factors in the
coefficient of the ordered product of distinct
variables. Write $(\Psi_N,D'_N)$ for the pair
after all steps through the degree under study.

**Lemma.** The solution exists as a polynomial in
$t$ at every fixed degree. No later step changes
a finished degree. At every block the final
vector lies in the complements of Planes (3).
The weight bound of Stencils holds throughout.
At each fixed degree every coefficient of the
dimension-four output, and all the $n_B$, are
bounded uniformly over the steps and $0\le t\le1$
by $C_\epsilon M^\epsilon$ for each $\epsilon>0$.
The constants here and below may depend on the
fixed list and period.

**Proof.** There is no constant term of $\Psi$.
The term $X$ starts in degree one in its ordinary
argument, and $f_B$ carries degree $k$. Thus the
right sides at degree $l$ involve only ordinary
coefficients of degrees at most $l-k$, aside
from the fixed $n_B$. This solves (2) by integrating
polynomials degree by degree. Below $k$ nothing
changes and at $k$ the first line subtracts just
$\xi_{n_B,f_B}$ at the endpoint. This includes the
tangential derivative in $n_B$, with its derivative
on the **whole** product $f_B$. By Planes (3) this
removes exactly the null coordinate. Weight follows
by Equations (2) and Stencils (5), since $f_B$
here has total source weight zero, each input to
it having dimension four. These statements also
give locality, preservation of the sublist rule
and parity. Every distinguished source in (2)
is even.

For the last bound, Stencils (2) gives the
starting assertion. By Planes (2),
$|n_B|\le C |(v_B)_4|$, with only the independent
weight-four output on the right. To create that
output in $X$ requires **every** ordinary argument
to have dimension four and no profile derivative
to occur, by Equations (2). Consequently only
the previously bounded fourth-dimensional entries
of $\Psi$ enter this part of (2). The finite
coefficients of $X$ on unit null vectors are
bounded. Induction on the steps and on $l$ gives
the result by distributing the desired exponent
over the finitely many factors. No bound on
the current lower entries is required. $\square$

## 2. The needed estimate on intermediate arguments

Take a subset $A$ of active positions of size
$l\ge1$. Allow any additional fixed number of
**test** positions, each a single low column,
mutually separated and at positive distance
from every active support. Write $U_{d,N}$ for
the singleton map of Matching, as in Stencils.
No local vector or scalar with two or more
positions involving a test position can occur
on these supports. For the numerical terms
this is true since they use common-point
derivatives. For field terms the same holds
in (2), with derivatives of any order on the
profiles. Thus on the union the vector is
the active vector plus the individual images
$U_{d,N}$ of the tests. Their scalar difference
is zero by Stencils §3 and Matching §1. These
statements do not factor the logarithm across
separated regions.

Assume for now that for each nonempty proper
subset of $A$ the **finished** vector coefficients
are bounded by a constant, including their
tangential and normal coordinates. There is
no condition for $l=1$. Then at every step
through $l$, all intermediate vector coefficients
on those proper subsets, including the initial
ones, obey
$$
             |\Psi(t)_I|\le C_{\epsilon,I,d}M^\epsilon
          \quad (\varnothing\ne I\subsetneq A,\ \epsilon>0) .       \tag{3}
$$
Here and below a norm on a finite list of local
coefficients controls all required test seminorms
on each fixed smooth input.

To prove this, increase $|I|$ from one. At size
one, the change is just a vector $\xi_{n_I,f_I}$
under step one. Its size has already been bounded.
At size $m<l$, each increment in (2) uses $n_B$
and entries on sets of size at most $m-1$, for
which the estimate holds throughout, or just
the distinguished vector itself. The weights
bound all derivative orders at this step and
the product rule costs a fixed constant. Thus
each increment, including a partial integral
up to any $t$, is bounded by $C_\epsilon M^\epsilon$.
Subtract the full increments from the bounded
final coefficient, and add back any partial
sequence of them. This proves (3). This
argument does not use a bound for the initial
change on $A$.

## 3. Error of the transformed relation

Retain the assumption of §2. For the coefficient
on all $l$ active positions, **as a polynomial
in the test positions**, one has
$$
 \boxed{\displaystyle
 \left[K^1_N-D'_N-K^2_N[\Psi_N]\right]_A
          =O_{d,\epsilon}\big(M^{-1/20+\epsilon}\big)
                \qquad(\epsilon>0).}                              \tag{4}
$$
The bound is on smooth profiles, including
joint active tests with the fixed support
margins. In this notation the test entries
on the right-hand functional are their
images as in §2. The constant can depend
on the profiles. A finite number of their
seminorms suffices.

In fact at every step the ordinary chain rule
in the even parameter $t$ gives
$$
 \frac{d}{dt}\left(D(t)+K^2_N[\Psi(t)]\right)
   =-\sum_{\substack{|B|=k\\\mathrm{source\ sets}}}
                   \mathcal E_{n_B,f_B;N}[\Psi(t)]                 \tag{5}
$$
by Equations (1). The sign of $\dot D$ in (2)
is essential. The term on $B$ already consumes
the $k$ active positions of $B$. For the
coefficient in (4) the ordinary arguments
in its error therefore use at most $l-k$
active positions, and may involve the test
positions. By (3) and the bounded singleton
test maps all these inputs meet Equations (4).
The unknown coefficient on $A$ cannot occur
in the error. Integrate (5) from zero to one
and sum over the $l$ steps, including the
mesh error in (1). This proves (4) on product
profiles. Every operation uses derivatives,
diagonal restrictions, integration or
composition with a distribution bounded in
a fixed test seminorm, as in Equations §2.
With support boxes preserving the exterior
margins the ordinary Fourier expansion of
a compact joint test on slightly larger
boxes converges in all these finitely many
orders. This proves the joint version.

The use of the logarithm permits a large
numerical term on **any** set until it is
determined. In particular (5) never contains
the numerical coefficients of $D(t)$. A
direct estimate of the transformed exponential
with an error multiplied by $e^{D(t)}$ would
not establish (4) by this proof.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
