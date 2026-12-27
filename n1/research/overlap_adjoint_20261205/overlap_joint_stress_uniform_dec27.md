# Individual local supercharges on completed Euclidean inputs, with all fixed products

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2, E12.2 and E13.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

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

* [Filter (1)–(5)](overlap_joint_stress_filter_dec27.md)
  **aa3664da5e10754451ca3e77d5b57a7651e5b7f6**.
* [Surface (1)–(6)](overlap_joint_stress_surface_dec27.md)
  **017fbb06adc8c1a9036107fe507a005e3f1ee0c5**.
* [Strip (1)–(5)](overlap_joint_stress_strip_dec27.md)
  **40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**.
* [Ends (1)–(8)](overlap_joint_stress_ends_dec27.md)
  **70b2c09524ae103d6f4f09968730a8ff6917d5c0**.
* [Prepared (1)–(6)](overlap_joint_stress_prepared_dec27.md)
  **9968e811981bda7224672023d0c50c130cc34489**.
* [Real (4)–(6)](overlap_joint_stress_real_dec27.md)
  **2963efb39779780601048ba6d19fcc145df15187**.
* [Tempered (1)–(3)](overlap_diagonal_density_tempered_dec26.md)
  **d86d12b4a6a882aa7330ddf524ee465583071b7c**.
* [Charges (1)–(4)](overlap_diagonal_density_charges_dec26.md)
  **f0725bfdee9839073c1b6a4699f8b62d2b297e58**.
* [Space (1)–(7)](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
* [Norm charges (1)–(3), (11)–(15)](overlap_norm_charges_dec26.md)
  **1e98715c10fbfb5ad50f63ccba0405e9e37b9994**.
* [Operators Theorems 1–4, (5)–(10) and §7](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.

## 1. One cutoff for all the currents

Use exactly the hierarchy, selection and physical
identification of Prepared §1 with energy density
zero. Write $\mathcal M$ for measured evaluation,
$\mathbf O$ for the slab operator and $\Omega$
for the vacuum. For a positive compact joint word
$E$ in $0<x_4<\tau$ write
$$
             [E]_{\rm joint}=[\mathcal M E]=A\Omega,\qquad
                     A=\mathbf O(\mathcal M E,\tau).
$$
The times in $E$ can coincide. Take any fixed
integer $p\ge1$, $0<\theta<1/4$ and the complex
profile $\eta_R$ of Filter (1) supported at
$|t|\le\theta R$. Keep the real spatial cutoff
$\chi_R$ of Surface. Denote one of the currents
of Surface (1) by $Y_\mu$, its global generator
by $G$, its parity by $|Y|$ and the energy by $H$.
In particular $G$ is $-H,-\mathrm iP_j$, zero
or one chiral charge component in that table.

**Theorem.** For every fixed nonnegative integer $k$,
every such word and all sufficiently large $R$
depending on the word,
$$
      \boxed{\displaystyle
         \|(1+H)^k(Y_4(\eta_R\otimes\chi_R)-G)
                        [E]_{\rm joint}\|\le C_{E,k,p}R^{-p}.}     \tag{1}
$$
The same profile works for both chiralities,
the four translation densities and each
improvement. The exponent $p$ can be prescribed
before the profile is chosen. This extends
the type of approximation in Norm charges to
completed positive Euclidean words. Here the
time support grows with $R$.

## 2. Uniform remainder at the ends

Apply Surface (5) to $\mathcal M E$, using the
positive polynomial coordinates in Space.
Use the Taylor order $n$ of Filter and its
(5) in the two gaps of Ends (3). Denote
the resulting lower and upper profiles in
the original time variable by $b_-,b_+$.
Their supports lie in fixed compact subsets
of $(0,\delta)$ and $(\tau,\tau+1)$ where
$\delta$ is below the earliest time in the
input. With a fixed $B>\tau+1$ put
$$
            b(s)=\int_{-\infty}^{s}(b_-(r)-b_+(r))\,dr .
$$
The supports of all $b$ lie in one compact
subset of $(0,B)$. Each fixed derivative
norm is bounded by $C_k^n$ by Filter (5).
In particular $b$ equals one near the input.
The vector identity of Surface (5) holds
for each $n$ in exactly the same complex
rectangle, by those supports. Integrate it
against $\eta_R(t)$ at $w=-\mathrm i t$.
The right side remains $G[E]_{\rm joint}$.

We give the constants in the endpoint
calculation since a fixed-order estimate
cannot be applied with a variable order.
Use $L,U$ in Ends (1) at $g_R=\chi_R$,
with the two integrated vectors in its §2.
Their $n$th derivatives in the real position
$s$ use $(-\mathrm i)^n\eta_R^{(n)}$ in place
of $\eta_R$. In the lower case $e^{sH}$
on the input is bounded in all fixed graph
norms by the fixed remaining gap from
$\delta$. In the upper case $e^{-(s-\tau)H}$
contracts and $(1+H)^k A$ is bounded.
Thus Operators (5) bounds the norms after
$(1+H)^k$ in both cases, up to the endpoints
as in Ends §2, by
$$
        C_k R^3 \max_{0\le j\le r_k}\|\eta_R^{(n+j)}\|_1
$$
for a **fixed** integer $r_k$. All $n$
derivatives have been moved to the time
test. Taylor's formula through order $n-1$
at $0$ and $\tau$, respectively, followed
by the two exact moment evaluations, costs
at most
$$
        R^3\frac{C_k^n}{n!}
                   \max_{0\le j\le r_k}\|\eta_R^{(n+j)}\|_1
                       \le R^{-n/4}.                               \tag{2}
$$
This includes both $L^1$ norms of the
signed end profiles and both fixed Taylor
lengths. The last step is Filter (4).
The lower constant term is precisely
$Y_4(\eta_R\otimes\chi_R)[E]_{\rm joint}$.
The upper one is
$(-1)^{|Y||E|}A Y_4(\eta_R\otimes\chi_R)\Omega$
for homogeneous $E$. Its norm with the graph
weight is at most $C_{E,k,p}R^{-p}$ by
Filter (3) and the two heat margins.

## 3. Uniform estimate on the side

For a spatial index $i$ let $V_R$ be the
time average of Ends §3 with the profile
$b$, field $Y_i$ and $g_R=\partial_i\chi_R$.
Let $L_0>\tau$ be a fixed shift, large
enough as specified below. Use an interval
in Strip containing $[0,L_0]$ with positive
lower time margin for all these profiles.
Strip (2) bounds the shifted vector before
averaging in the $k$th graph norm by
$C_k^n R^2$. In fact that proof uses just
a fixed number of time derivatives of $b$.
To see this use Tempered (2) on the four
copies in the squared norm in Strip §3,
with fixed support boxes, then take the
roots there. The $k$ common time derivatives
only add $k$ to this finite order. There
is no derivative loss depending on $n$.
The continuation bound follows from the
exact norm identity used in Strip.
After $n$ integrations by parts in the
real time test, the Taylor remainder from
$L_0$ to zero in the averaged vector is
therefore at most
$$
        R^2\frac{C_k^n}{n!}\|\eta_R^{(n)}\|_1
                    \le R^{-n/4}.                                  \tag{3}
$$

For its low coefficients it is essential
to avoid the absolute integral of $b$.
Integration by parts and Filter (5) give
$$
 \int b(s)s^j\,ds
        =\frac{\tau^{j+1}}{j+1}
        =\int_0^\tau s^j\,ds,\qquad 0\le j\le n-2 .
$$
Take a constant $C_0\ge1$ with
$\|b\|_1+\tau\le C_0^n$ and choose
$L_0-\tau>2 B C_0$ once and for all.
For every spectral value $\lambda\ge0$
subtract the integral on $[0,\tau]$ before
expanding $e^{-s\lambda}$ at zero. Its
Taylor error through degree $n-2$ is bounded
by $(B\lambda)^{n-1}/(n-1)!$ for $0\le s\le B$.
Consequently
$$
 \begin{aligned}
 &\left|\int(b(s)-\mathbf 1_{[0,\tau]}(s))
                e^{-(s+L_0-\tau)\lambda}\,ds\right|\\
 &\qquad\le C_0^n e^{-(L_0-\tau)\lambda}
                         \frac{(B\lambda)^{n-1}}{(n-1)!}
       \le C_0^n\left(\frac B{L_0-\tau}\right)^{n-1}.
 \end{aligned}                                                       \tag{4}
$$
The last inequality uses $e^{-x}x^j/j!\le1$.
Thus the heat multiplier with $b$ in Ends (7)
has norm at most $\tau+C_0$ for every $n$.
The constants in (3) can depend on this
fixed $L_0$.

By Ends (7), Filter (3) with $l=1$, and (4),
the $j$th derivative of $V_R$ at $L_0$ has
graph norm at most
$C_k^{j+1}(j!)^\sigma R^{-p-1-j}$, with
$\sigma$ of Filter. Sum its Taylor terms.
Equations (3) and Filter (4) yield
$$
           \|(1+H)^k V_R(0)\|
                  \le C_k R^{-p-1}+R^{-n/4}.                       \tag{5}
$$
Combining all three sides with the two
endpoints in Surface (5) proves (1).
No estimate of the adjoint with conjugated
time test entered (2)–(5).

## 4. Products in either order

Let $\mathcal P_{\rm loc}$ be the compact
real-time local field algebra of Operators.
The span of $D[E]_{\rm joint}$ with
$D\in\mathcal P_{\rm loc}$ and the inputs
of §1 is dense in every fixed energy graph
norm by Prepared and its sources. It is
invariant under each global row of Surface
(1). Indeed the graded commutator of a row
with $D$ is in $\mathcal P_{\rm loc}$ on
the same supports, by Operators (8) and
translation covariance. On $[E]_{\rm joint}$
use Charges (2), (4) on $\mathcal M E$, with
the enclosing tests within positive time.
These polynomial words are themselves joint
inputs. All actions use $\mathcal D_\infty$
of Operators, the intersection of the energy
power domains.

Choose increasing radii
$$
        R_1\ge3,\qquad
        R_{m+1}\ge\exp\big(R_m^{2(p+1)}\big).
$$
For $r\ge1$ take any ordered product $W$
of fixed compact real-time fields, global
rows and $r$ designated occurrences of global
rows $G$. For those occurrences substitute
their corresponding local smearings in (1),
at pairwise distinct indices $m_1,\ldots,m_r$,
to give $W_{m_1\ldots m_r}$. The rule includes
zero generators for the improvements. Then,
for all sufficiently large minimum index,
$$
 \|(1+H)^k(W_{m_1\ldots m_r}-W)[E]_{\rm joint}\|
      \le C_{W,E,k,p}
               \left(\min_{1\le i\le r}R_{m_i}\right)^{-p}.        \tag{6}
$$

To verify (6) first observe that for each
current the local smearing minus its global
row graded commutes with every compact local
word in the cone of radius $\varrho$ when
$(1-\theta)R>2\varrho$. For the odd charges
use Operators (9) and Norm charges (2).
For the even currents use the proof of Real
(5), which uses the integral and support of
the time test, with no reality requirement.
Equivalently split off a real test of integral
one and use differences of real tests of the
same integral to handle an imaginary part of
integral zero. Derivatives of the improvements
on the spatial boundary commute separately.

Replace the largest index $m$ by its global
row, estimating the difference first. To its
right move any global generators through the
local factors by the graded Leibniz rule.
They end on $[E]_{\rm joint}$ as above.
The resulting terms are compact local words
on a finite list of new prepared inputs
independent of the radii. The supports of
these words are in a cone of radius at most
$C(1+R_{m-1})$ for $m>1$. Thus the difference
at $m$ moves to those inputs with only the
graded sign. There it costs $C R_m^{-p}$ in
every required fixed graph norm by (1).

For each smaller local smearing at radius $R$,
Operators (5) and Filter (2) give a bound
between two fixed graph norms of the form
$$
      C R^3\exp\big(C ((p+2)^2(\log R)^2 R^{p+1})^{1/(2-\sigma)}\big).
$$
Any fixed iterated graded commutator with
global generators satisfies the same bound
by expanding it into products, with further
fixed graph powers for global generators
by Charges and the cone inequality. There
are a fixed number of factors. If a smaller
index is present, the resulting logarithmic
cost divided by $R_{m-1}^{2(p+1)}$ tends
to zero by Filter §2. Thus after multiplication
by $R_m^{-p}$ the error is at most
$C R_{m-1}^{-p}$. Without smaller indices
it is at most $C R_m^{-p}$. The remaining
product has one less substitution, so
induction gives (6). This does not impose
any order on the distinct radii.

In particular both ordered products in a
chiral bracket converge separately on these
vectors and the brackets have the global
values of Charges (3) and Prepared (4),
with same-chirality anticommutators zero.
Taking finite linear combinations includes
the four real global supersymmetries.
The reflected charge is approximated by
the reflected **field with the same complex
test** and the fixed spin matrix. The
adjoint of a finite smearing uses the
conjugate test. Norm charges (14) precludes
simultaneous vacuum convergence of that
pair if the zero-mass atom is present.
Equal radii, arbitrary alternating slab and
real-time insertions between the cutoffs,
and uniformity in the Hilbert unit ball
are outside (6).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
