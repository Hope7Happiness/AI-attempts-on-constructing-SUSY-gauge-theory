# Absolute summation of the restored raw contacts

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, C14.2, C18 and D02.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **411f76c9f565edcd5b5be6108fd5ab6c88b3adf4**.
Use [measured (1)–(3)](overlap_ap_measured_dec25.md)
with the same $t,y,a,\varepsilon,d\mu,\mathcal Z,T$
and the actual $12V_t$ output slots $\zeta$.
The estimate here strengthens [raw (2)](overlap_mixed_raw_dec25.md),
blob **1472d13a89cda7dab7835c9006bd6b5e504d0ebb**,
to arbitrary finite label lists at fixed total radii.
For $\widetilde{\mathcal Y}$ in raw (1),
$$
 \boxed{\displaystyle
 \frac{e^{C' V_t}}{\mathcal Z}\int
       \|\widetilde{\mathcal Y}-\mathcal Y_t\|_r\,d\mu
                 \le C_R a^{\varepsilon/4}.}                      \tag{1}
$$
Use any fixed $R,C'>0$ after the period and test
class delay. This also holds when only the
prescribed equation contact with the output is
restored, or a subset of those equations is used.
All coefficients use the same shared history.

## 1. One restored equation

Use [equation (1)–(4)](overlap_mixed_equation_dec25.md),
blob **4a83a8df65cebcd6310bcd956844edea0a6ed042**.
For an equation row $F_p=a^{-1/2}v_p^T$ let
$e_p=F_p C^{-1} B_t^T$. We use
$$
   \frac1{\mathcal Z}\int\|(e_p\zeta)T\|\,d\mu
                                  \le C_d a^{4/5}.                 \tag{2}
$$
Here and in the proof $C_d$ may depend on the
fixed data, uniformly in the tags in their stated
balls. For the local columns use
[local (1)–(4)](overlap_mixed_local_dec25.md),
blob **ee580bd14008d212d859b2cb245fc6e5402b19e1**.
The complete-line calculation in equation (3)
uses a single chirality and its quaternionic
partner. The two real endpoint signs on the
paired line cancel. Acting on the original ket
reverses the two right multiplications. Both
letters have the same charge, their product has
charge two modulo four, and no nonempty sublist
has a scalar extraction. The local first-step
envelope and the two estimates of local (2)
are unchanged by measured §2. At $N-t$ steps
the two powers are $a^{9/10},a^{9/5}$ times
fixed polynomials in $1+y$. The complete-line
test and Cauchy–Schwarz give (2) with its
volume factors as in local §3.

For the paths use [paths (1)–(2)](overlap_mixed_paths_dec25.md),
blob **45a79a6b430eff2569d2182a52bee70a07ece9bd**.
The endpoint power $a^{12/5}$ costs the same
by absolute column sums. At distance through
$100\lceil a^{-1/20}\rceil$ the power in the
second moment is at least $-1+24/5-1/5=18/5$
before volume constants. Farther out the
exposed adjoint segment gets the $a^8$ gain
of paths §1 with the actual signed paths.
Distinct roots at one width still integrate
to zero by gauge rotation, including when
an output root coincides with a measured one.
The width count is logarithmic. The final
$a^{3/2}$ bound implies (2). In particular
(2) is on the product with the entire $T$,
prior to any output coefficient extraction.

## 2. The cost of all the other rows

For a bound uniform in the degree the fixed
$\delta$ estimate in equation (2) would lose
$a^{-b\delta}$ at degree $b$. Instead keep
both the wave bound and the exterior dimension.
With $S_y=\exp((\log\log y)^2)$, use
[trajectory §4](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**.
The sum of the absolute wave logarithms through
$N$ is bounded by $C S_y(1+\log y)$. Thus
$$
 \begin{aligned}
 \|B_t\|
    &\le L^{-(N-t)/2}
            \exp\!\left(\tfrac12
               \sum_{\substack{t\le j<N\\\mathrm{levels}}}|z_j|\right)
      \le\sqrt a\,\exp(C S_y(1+\log y)),\\
 \max_p\|v_p\|&\le C_d\sqrt y .
 \end{aligned}                                                       \tag{3}
$$
For the last inequality use the square budget
and $1+J\le C_d y$ for the tree. Each fixed
additional path type has bounded counting norm.
For each local type on the box use bounded
orthonormal frame and polar columns, or the
uniform $C\sqrt\beta$ clover and scaled face
bounds, with physical factor $a^2$. Fixed
sums use the stated sum of costs. For the
birth columns use joint (4), uniformly.
In particular the skew Gram representation
of measured (1) gives
$$
                     \|Z_{\rm c}\|_r\le e^{C_{d,R}\sqrt y}.         \tag{4}
$$
Indeed on $b$ labels the coefficient is a
Pfaffian of pairings on a direct sum with
forms of bounded norm. Its absolute square is
the determinant, bounded by the product of
the squared column norms times a fixed power
per label. Use $(2R)^b/b!$ and (3).

The three source terms in the restoration are
$$
 \begin{aligned}
    &\xi^T F C^{-1} B_t^T\zeta,\qquad
      \sqrt a\,\eta^T V C^{-1} B_t^T\zeta,\qquad
      \tfrac12\zeta^T B_t C^{-1}B_t^T\zeta ,
 \end{aligned}                                                       \tag{5}
$$
where $V$ in (5) has the ordinary rows $v_q^T$.
Use multiplication norms on the exterior Hilbert
space and the absolute coefficient sums on
$\xi,\eta$. Multiplication by a row has norm
at most its Euclidean norm. Put $m=12V_t$.
For $P=C_{d,R}(1+m)^2 \exp(C S_y(1+\log y))\ge1$,
with sufficiently large fixed constants, (3)
bounds the first sum in (5) by $P$, and the sum
of the other two by $aP$. For the two-form one
may sum the absolute entries. Every term in (5)
uses at least one output coordinate. Hence
the entire exponential is a sum through power
$m$, and its norm is at most
$$
            (1+2P)^{m+1}.
$$
Terms using at least one of the last two types
cost at most $a(1+2P)^{m+1}$ by the same binomial
majorant. The order signs of moving external
sources past output components are unitary on
each homogeneous summand.

For each fixed $d$, $m\le 12(n_0d)^4\sqrt{\log y}$.
For all fixed $R,C'$,
$$
 \lim_{N\to\infty}
 \frac{\log\big[(1+2P)^{m+1}e^{C'V_t+C_{d,R}\sqrt y}
                       (1+C_d)(1+K_t')\big]}{\log(1/a)}=0 .         \tag{6}
$$
In fact the logarithm of the first factor costs
$C_{d,R}(1+\log y)^{3/2}\exp((\log\log y)^2)$.
Its ratio to $y$ tends to zero because
$(\log\log y)^2+\tfrac32\log(1+\log y)-\log y$
tends to minus infinity. The remaining logarithms
cost at most $C_{d,R,C'}(\sqrt y+(1+\log\log y)
\sqrt{\log y})$. Here $y=x+N\ell$ and
$\log(1/a)=N\log L+\log n_0$. This is a
bound in the full output dimension, with no
dependence on the external list length.

## 3. Product estimate

Multiply the difference from $Z_{\rm c}T$
in the first line of measured (3) by the
exponential in (5) less the identity. Its
integrated norm after $e^{C' V_t}$ is bounded
by $C_R a^{\varepsilon/2}(1+2P)^{m+1}$.
On $Z_{\rm c}T$, terms containing one of
the last two forms cost at most
$$
       a e^{C'V_t+C_{d,R}\sqrt y}(1+2P)^{m+1} K_t'.
$$
For the remaining terms anticommute the last
equation row to $T$ before taking any norms.
It costs at most $R C_d a^{4/5}$ after
integration by (2) and the total equation
radius. Bound the other factors by (3)–(5).
The cost is at most
$$
       R C_d a^{4/5}e^{C'V_t+C_{d,R}\sqrt y}(1+2P)^{m+1}.
$$
Each power $l\ge1$ of the equation form
has coefficient $1/l!\le1/(l-1)!$. Selecting
this last row therefore requires no count
depending on the external list. Impose the
product in (6) at most $a^{-\varepsilon/4}$.
All three estimates give (1).

Use (1) on the entire output exponential at $t$.
The marks of [radius §3](overlap_ap_radius_dec25.md)
act on it with summed operator cost $e^{C V_t}$.
An individual later substitution is a contraction.
For simultaneous observations at several levels
use $B_{l,t}B_t=B_l$ and bound each selected
alternating evaluation by the product of the
row norms. The fixed total auxiliary radius
then gives the exponential bound of radius §1.
This uses no contractivity assertion for a map
duplicating all coordinates.
Both ends of each pair are substituted.
The prescription includes joint raw products
with these marks and the two-label and scalar
subtractions. The estimate is for this whole
operation. It does not discard a single selected
contraction inside an otherwise fixed word.

Signed by OpenAI Codex GPT-6 /root under Li Botao,
25 December 2026 UTC.
