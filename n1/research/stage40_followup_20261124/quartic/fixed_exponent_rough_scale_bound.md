# Fixed-exponent rough activities and an explicit inverse-coupling sum

24 November 2026. GPT-6 Astra Pro, response-pair research agent.
Human operator: Li Botao. Task 27. **Reviewed bounded scale-interface theorem.**
Separately attributed checks cover the
[exact compensators, supports and parameter choices](../compact/fixed_exponent_rough_scale_independent_review.md)
and the [marked logarithm and scale sum](../extraction/fixed_exponent_scale_independent_review.md).

This proves a fixed positive spatial support exponent for the complete
rough contribution of the first actual Wilson block, uniformly at each
real coarse background in the proved family. The retained radius stays
two; all original-source radii can stay fixed and positive. The numerical
coupling sequence below is declared explicitly. No actual interacting
renormalization trajectory or connected coarse-background coefficient
representation is asserted.

## 1. Fixed constants and support budget

Use [the finite whitening proof](finite_range_whitening_and_actual_law.md),
[the elementary bad-block theorem](one_copy_bad_block_bound.md), and
[the compact composition lemma](fixed_exponent_compact_composition.md).
In particular,
\[
 \alpha=\frac1{981504\pi^2},\quad \rho=\frac1{1920},\quad
 R_0=20,\quad C_{\rm comp}=81v_0+1 .
\]
The constants \(N_0,\beta_0,K_0,v_0,a,s\) are fixed there before the
varying degree. Choose the final exponent
\[
 b=\min\{\beta_0/3,\ a/(24v_0),\ 1/192\}>0.                 \tag{1}
\]
Elementary norms use \(e^{3b|X|}\); the final logarithm uses \(e^{b|X|}\).
Thus the compact composition lemma applies at exponent \(3b\).

Use the complete scalar bound \(J\) and, at retained radius two,
\[
 J_\chi=288\,\operatorname{root}(D_{\rm out}),\qquad
 J_\eta=288\sqrt3\,e^{3s}\operatorname{root}(GQ^\dagger)
                  +72e^{6s}\operatorname{root}(G).          \tag{2}
\]
Here \(J_\eta\) bounds all canonical original-source terms when their
common radius is at most one. Every actual orbit endpoint is included.

## 2. Bounded references with exact compensators

For an entire-cell good radius \(r\), use the function \(\xi_r\) in
equation (3) of the compact composition lemma. It equals the original
732-vector on its good ball and has norm at most \(2r\) everywhere.
Every physical coordinate remains integrated.

For each original finite-range short non-Haar potential, set
\[
 \Phi_X^0(\phi)=\Phi_X(\xi_r(\phi)),\qquad
 \Delta\Phi_X=\Phi_X(\phi)-\Phi_X^0(\phi).                    \tag{3}
\]
The gauge and Pfaffian arguments are explicitly \(v+gT_N\phi\) and
\(v+gT_N\xi_r(\phi)\). The residual quadratic and full linear force
use the corresponding complete fluctuation arguments. All zero-field
constants have been retained outside. Thus both potentials vanish at
zero. The exact compensator vanishes whenever its whole original
finite support is good; otherwise keep it in the entire bad collar.
No bound on a large compensator is presumed.

For every actual Haar and principal-domain factor keep the exact ratio
\[
\begin{split}
 h_e(\phi)&=\frac{J(v_e+g(T_N\phi)_e)}{J(v_e)}
                    \mathbf1_{|v_e+g(T_N\phi)_e|\le2\pi},\\
 h_e^0(\phi)&=\frac{J(v_e+g(T_N\xi_r(\phi))_e)}{J(v_e)},\\
 h_e(\phi)&=h_e^0(\phi)\,[h_e(\phi)/h_e^0(\phi)] .
\end{split}                                                \tag{4}
\]
Require \(2gB_Tr\le\rho\). The reference argument then has norm less
than one; its Haar density is strictly positive on every real
configuration. On the support of its numerator,
\[
 h_e/h_e^0\le J(v_e+g(T_N\xi_r(\phi))_e)^{-1}
                                      \le\pi^2/4<e.         \tag{5}
\]
This ratio is one on all-good supports. Every original hard zero is
retained; the compact domain has not been replaced by a product domain.

A short retained-quadratic compensator is its value at the actual field
minus its value at the bounded reference. Both are real compact fields,
so its complete norm is at most twice the original atom norm. The same
radius-two bad decoration bound is therefore
\[
                     K_N=162v_NJ_\chi,\qquad
                     v_N=(2NR_0+5)^4.                      \tag{6}
\]
The value at \(v\) is the exact external \(\chi\)-only Gaussian.
All orbit-dependent original-source terms remain weak factors inside
the joint product integral.

Long Pfaffian and retained-quadratic differences with original labels
\(|Y|>L\) use the bounded compact extension proved in the companion.
It agrees with the original function on the complete hard domain.
Every long scalar value at \(v\) has been subtracted and retained
outside. The same extension treats the full original-source polynomial
and a stipulated small complete compact interaction.

The exact one-copy identity is the elementary theorem's identity,
with each strong short factor replaced by (3), each strong Haar
factor by (4), and the weak product containing all bounded references
and all long/source factors. Its scalar constants, \(p_r^{V_c}\),
\(g^{3N_f}\det T_N\), Haar constants, kernel constants, and fine
Pfaffian at \(v\) are unchanged. Outside the actual hard domain the
chosen compact extension only changes factors multiplying a hard zero.

## 3. Uniform path-supported weak bounds

Expand the bounded references in their full convergent Taylor series
about the real mean \(v\). Each matrix entry of \(T_N\) used in an
insertion receives an actual shortest fine-link path. The union of
the original support and all these paths is connected. A strong
compensator still has its whole original finite support; narrowing
a weak atom's declared support does not narrow its bad collar.

For an original family with Taylor coefficient rooted norm
\(J_\sigma\) at coordinate radius \(\sigma\), with degree at least
\(k\ge1\), include its original support weight \(e^{3b|Y|}\) in
\(J_\sigma\), and put
\[
 t_\sigma=\frac{2e^{\beta_0}B_T}{\sigma}gr\le\tfrac14 .
\]
Its entire transformed weak rooted norm is bounded by
\[
                 (81+3kK_0)J_\sigma t_\sigma^k.             \tag{7}
\]
Indeed a root in the original support costs 81. For a root on an
inserted path, the companion's rooted path estimate is \(K_0B_T\).
Tag one Taylor occurrence, with three coordinate choices at its
original link. For every \(n\ge k\),
\[
 n t_\sigma^{n-1}\le k t_\sigma^{k-1},
 \qquad ((n+1)/n)t_\sigma\le\tfrac12 .
\]
Multiply by \(2gr/\sigma\), and sum the original complete coefficients.
This proves (7). At a fixed real coarse field those coefficients at
\(v\) are fixed: the proof sums them before taking their uniform upper
bound. It does not assert a coefficient-by-coefficient analytic
coarse-background norm.

Here are sufficient explicit local input bounds. A Wilson plaquette
has coefficient norm at radius \(\rho\) about the real \(v\) at most
12, since \(4+4e^{6\rho}<12\); at most 24 plaquettes meet a fine site.
One actual normalized kernel has norm at most one at this radius,
by its proved radius-\(4\rho\) estimate and \(|v|_\infty\le\rho\).
At most eight such supports meet a fine site. Every such support
has at most 162 fine sites. Hence take
\[
                         J_G=296e^{162\beta_0}.             \tag{8}
\]
Apply (7) to its degree-at-least-three part, then divide by \(g^2\).

For the Haar logarithm, at \(|v_a|+\rho\le2\rho\) the absolute series
of the sine quotient differs from one by at most
\[
                   (3\rho)^2e^{3\rho}/6<1/10.
\]
Twice its logarithm series has norm less than one. At most eight
incident oriented links meet a fine root, so the degree-at-least-one
Haar difference has sufficient input bound
\[
                          J_H=8e^{2\beta_0}.               \tag{9}
\]
Define fixed finite constants
\[
\begin{split}
 C_3={}&(81+9K_0)J_G(2e^{\beta_0}B_T/\rho)^3,\\
 C_1={}&(81+3K_0)
       [J_H(2e^{\beta_0}B_T/\rho)
                +(J+J_\chi)(2e^{\beta_0}B_T/s)]\\
      &+488\cdot124416\,e^{\beta_0}B_T,\\
 C_R={}&4K_0B_HB_T,\qquad
 C_L=2C_{\rm comp}(J+J_\chi).
\end{split}                                                \tag{10}
\]
The linear term uses exact stationarity
\(\mathcal S'(v)=g^2(\log\mathcal W_f)'(v)\) and its full single-link
directional bound 124416. Regroup by fluctuation endpoint to get
singleton cell terms and the factor \(244\cdot2\).

For the complete residual quadratic, including every diagonal entry,
the path-root count applied to \(T_NHT_N-\mathbf1\) uses its bound
\(2B_HB_T\epsilon_N\). The quadratic factor \(1/2\) and two vectors
of norm at most \(2r\) give \(C_R\epsilon_Nr^2\).
The compact composition lemma supplies the long term in
\[
 \boxed{\quad
 \|\text{all scalar and retained weak potentials}\|_{3b,\mathrm{root}}
 \le C_3gr^3+C_1gr+C_R\epsilon_Nr^2+C_Le^{-aL/2}.\quad}      \tag{11}
\]
Every scalar weak atom vanishes at zero. All Taylor, source, and
matrix degrees have been summed; none has been truncated.


## 4. Complete compensator block bound

Use the unchanged full-collar geometry
\[
\begin{split}
 R_N&=NR_0,\quad v_N=(2R_N+5)^4,\quad
 D_N=2R_N+2L+R_0+4,\\
 n_N&=(2D_N+1)^4,\quad
 \Delta_N=(4D_N+1)^4,\quad H_N=244v_N .
\end{split}                                                \tag{12}
\]
Every strong factor touching a bad center keeps its entire support
inside that center's collar. Narrow weak paths do not alter this fact.

For a single block, extend actual fluctuations by zero outside the
full collar. Every hard factor touching a bad center was kept.
Every other hard factor has only good arguments and is one. The
zero-extended field therefore belongs to the actual compact domain.

At that field the difference between the full relative action and
the kept strong action consists of the globally bounded reference
potentials and globally bounded long differences. Every nonzero
such atom meets the collar, because it vanishes at zero. If their
scalar rooted potential bound is at most one, their total cost is
at most the collar volume. Actual global stability, (5), (6), and
the unchanged Gaussian integral give
\[
 \|\nu_B^{\mathrm{decorated}}\|
 \le\exp\left\{
 (H_N+K_N)|B|
 +n_N[\log2+1+366\log(1/\alpha)]|B|
                         -\alpha r^2|B|/2\right\}.         \tag{13}
\]
This is the full radius-two coefficient variation of the decorated
measure. Globally weak original-source and complete input factors
need not enter the positive scalar comparison.

Put \(c_0=\log2+1+366\log(1/\alpha)\). The connected bad-center count
at elementary exponent \(3b\) gives
\[
 \varepsilon_{\rm bad}\le\frac{n_Np}{1-\Delta_N^2p},\qquad
 p=e^{-\alpha r^2/2+H_N+K_N+n_N(c_0+3b)}.                   \tag{14}
\]
Consequently the sufficient inequality
\[
 H_N+K_N+n_N(c_0+3b)+\log(2\Delta_N^2)\le\alpha r^2/4        \tag{15}
\]
implies
\[
                    \varepsilon_{\rm bad}
                              \le e^{-\alpha r^2/4}.       \tag{16}
\]
Indeed \(\Delta_N^2p\le e^{-\alpha r^2/4}/2\), and replacing the
denominator in (14) by \(1/2\) gives
\((n_N/\Delta_N^2)e^{-\alpha r^2/4}\le e^{-\alpha r^2/4}\).
The entire collar-volume cost is paid.

## 5. Explicit coupling-dependent parameters

Set
\[
 \lambda=-\tfrac12\log q>0,\qquad E=384B_T/\lambda^4.
\]
For every \(N\ge0\), the elementary exponential series gives
\[
 \epsilon_N=B_T(N+2)^4e^{-\lambda(N+1)}
                                \le E e^{-\lambda N/2}.    \tag{17}
\]
One direct verification uses
\((N+2)^4\le24(2/\lambda)^4e^{\lambda(N+2)/2}\).

For \(0<g<1\), write \(u=\log(1/g)\) in this numerical calculation
and choose
\[
\begin{split}
 N(g)&=N_0+\left\lceil
       \frac2\lambda[2u+\log\max\{1,E\}]\right\rceil,\\
 L(g)&=162+\left\lceil(4/a)u\right\rceil,\qquad
 r(g)=g^{-1/8}.
\end{split}                                                \tag{18}
\]
These choices imply exactly
\[
 \epsilon_{N(g)}\le g^2,\qquad e^{-aL(g)/2}\le g^2.
\]
Thus, with \(C_W=C_3+C_1+C_R+C_L\), equation (11) is at most
\[
 C_3g^{5/8}+C_1g^{7/8}+C_Rg^{7/4}+C_Lg^2
                                      \le C_Wg^{5/8}.      \tag{19}
\]

Here is an explicit sufficient threshold ensuring (15). Define the
fixed real upper-bound constants
\[
\begin{split}
 N_c&=N_0+1+(2/\lambda)\log\max\{1,E\},&
 N_1&=4/\lambda,\\
 D_c&=2R_0N_c+R_0+330,& D_1&=2R_0N_1+8/a,\\
 V_*&=[2R_0(N_c+N_1)+5]^4,&
 n_*&=[2(D_c+D_1)+1]^4,\\
 \Delta_*&=[4(D_c+D_1)+1]^4 .
\end{split}                                                \tag{20}
\]
Then
\[
 v_N\le V_*(1+u)^4,\quad n_N\le n_*(1+u)^4,\quad
 \Delta_N\le\Delta_*(1+u)^4.
\]
Set
\[
 P_*=(244+162J_\chi)V_*+(c_0+3b)n_*
                              +\log2+2\log\Delta_*+8.      \tag{21}
\]
The left side of (15) is at most \(P_*(1+u)^4\). For \(u\ge1\),
\[
 (1+u)^4\le16u^4\le1572864e^{u/8}.
\]
Hence (15) holds for every
\[
 u\ge\max\{1,\ 8\log\max\{1,6291456P_*/\alpha\}\}.          \tag{22}
\]
This threshold contains only constants selected before the coupling
and volume, and proves the bound for every smaller positive coupling.

Retain the full prior actual curvature/mass/coupling rectangle and
\(g^2A_2\le c\). Impose (22) and additionally
\[
\begin{split}
 g&\le2928^{-4},\\
 g^{7/8}&\le\frac{\min\{\rho,s\}}{8e^{\beta_0}B_T},\\
 C_Wg^{5/8}&\le b/256,\qquad
 e^{-\alpha g^{-1/4}/4}\le b/16 .
\end{split}                                                \tag{23}
\]
These explicit monotone scalar inequalities give a nonempty
interval \(0<g\le g_0\). They ensure the Gaussian-ball probability
\(p_r\ge3/4\), the full strict compact reference margin, and
\(t_\rho,t_s\le1/4\).

Choose once the common original-source radius and the full compact
input norm by
\[
 0<r_\eta\le\min\{1,b/[512C_{\rm comp}(J_\eta+1)]\},\qquad
 \varepsilon_{\rm in}\le b/(512C_{\rm comp}).                \tag{24}
\]
Their entire compact-composed potential norms are at most \(b/512\)
each. The potentials in (19) contribute at most \(b/256\).
Each individual potential has norm less than one, so its complete
Mayer factor has norm at most twice that potential. Hence
\[
 \varepsilon_{\rm weak}
 \le2(b/256+b/512+b/512)=b/64\le b/16.                       \tag{25}
\]
The scalar omitted-potential bound in section 4 follows directly from
(19); it is not inferred from a Mayer estimate.

The support exponent \(b\), retained radius two, source radius (24),
and complete input radius stay fixed throughout \(0<g\le g_0\).
Only the exact whitening, good region, compensators, label cutoff,
and their fully paid collars vary.


## 6. Complete connected rough logarithm

Apply [the all-order Banach theorem](../extraction/one_copy_connected_logarithm.md)
to the exact expansion in section 2. Denote its complete integral after
the retained scalar prefactors by \(\Xi\). Set every bad-block measure
to zero to obtain \(\Xi_{\rm GOOD}\). This is the actual all-good
integral: on that region \(\xi_r(\phi)=\phi\), compensators are one,
and all original hard indicators are inactive. The entire original
source polynomial remains present.

The difference of the connected logarithms consists precisely of
terms with at least one bad-block measure. For an exact bound, introduce
one commuting bookkeeping mark \(t\), multiplying each bad-block
measure, and give it the complete absolute coefficient norm at radius
\[
                      t_*=\frac{b}{16\varepsilon_{\rm bad}}\ge1.
\]
This is a coefficient norm, not only a supremum on a complex disc.
At this radius the total elementary norm is at most
\(b/16+b/16=b/8\). The all-degree theorem therefore bounds the
complete sum, with each coefficient of \(t^k\) weighted by \(t_*^k\),
by \(b/8\). Every term in the rough difference has \(k\ge1\).
Setting the mark equal to one gives
\[
 \boxed{\quad
 \|\log\Xi-\log\Xi_{\rm GOOD}\|_{b,\mathrm{root};\,2,r_\eta}
 \le\frac{b/8}{t_*}
 =2\varepsilon_{\rm bad}
 \le2e^{-\alpha g^{-1/4}/4}.\quad}                          \tag{26}
\]
If the bad family is empty the difference is zero. This is an
absolute coefficient argument in the convergent connected series;
there is no additional geometric-series or Cauchy-disc factor.

All source contacts and every higher retained degree occur in (26).
Every nonroot Haar variable belongs to the same product integral as
its source factors. The exact scalar prefactors and the external
\(\chi\)-only Gaussian are common to the two integrals and cancel
only in the displayed logarithmic difference. No physical retained
Pfaffian is replaced by a lifted scalar law.

## 7. Explicit summable inverse-coupling sequence

Choose any real \(G\ge g_0^{-2}\), and declare
\[
               g_j=(G+j)^{-1/2},\qquad j=0,1,2,\ldots .     \tag{27}
\]
Thus \(g_j^{-2}=G+j\) is the chosen inverse-coupling sequence.
Equation (26), monotonicity, and an elementary integral give
\[
\begin{split}
 \sum_{j=0}^{\infty}
 \|\log\Xi_j-\log(\Xi_{\rm GOOD})_j\|_{b,\mathrm{root};\,2,r_\eta}
 &\le2\sum_{j=0}^{\infty}
           e^{-\alpha(G+j)^{1/8}/4}\\
 &\le2e^{-\alpha G^{1/8}/4}
       +2\int_0^\infty e^{-\alpha(G+t)^{1/8}/4}\,dt\\
 &=\boxed{\
 2e^{-\alpha G^{1/8}/4}
 \left[1+
 8\sum_{k=0}^{7}\frac{7!}{k!}
          \left(\frac4\alpha\right)^{8-k}G^{k/8}\right].
 \ }                                                       \tag{28}
\end{split}
\]
For the equality, substitute \(z=(G+t)^{1/8}\), so
\(dt=8z^7dz\), and integrate by parts seven times. Every coefficient
and lower-limit term is displayed. Each summand uses exactly the
same fixed positive support and source exponents.

The good-field remainder powers in (19) have not been declared
summable along (27). For example \(g_j^{5/8}\) is the power
\((G+j)^{-5/16}\), whose series diverges. Equation (28) is specifically
the complete rough contribution separated by (26).

## 8. Scope of the numerical scale statement

All atoms proved here have genuine connected supports in the integrated
fine variables and all retained/source endpoints, uniformly at each
fixed real coarse field. Their coefficients still depend on the actual
mean \(v(\bar U)\) and the finite polynomial \(T_N(\bar U)\). This note
does not replace that dependence by a local coarse-background function,
and does not infer background coefficients from off-diagonal decay.

Likewise (27) lists independently admissible first-block input problems.
It does not prove that one complete interacting output is the next
input, that an actual running coupling follows (27), or that compact
accretivity and stability persist along the physical trajectory.
The fixed-exponent support estimate and exact numerical sum (26)–(28)
are bounded results within the stated family. They do not alter any
frozen milestone acceptance clause.
