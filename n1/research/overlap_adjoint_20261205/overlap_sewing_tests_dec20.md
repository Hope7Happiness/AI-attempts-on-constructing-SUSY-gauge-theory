# Uniform estimates for translated thermal cuts under a change of probability

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **27eaaa111faf7d41896b3a1829f6a954f4b942ba**.

Use the original thermal adjoint law
$d\mathbb P_m=p_m\,d\mu_\beta/Z_m$ of
[reflected intervals §§1–4](overlap_sewing_bands_dec20.md)
at **a3cee61544f702b9dea73aaba31f8ab2b84550cf**.
Here $p_m=|\det D_m|^{1/2}$ for the positive Majorana
orientation, $D_m=m+(1-m)D$, $D$ the November half overlap,
$0\le m\le1$. Keep $N=32\cdot3^i$, $A=N^3$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval,
periodic gauge and spatial spin and antiperiodic time.
For large $N$ put
$$
          \tau=(\log\beta/\beta)^{1/4},\quad u_0=\tau^2,\quad
          d=\lceil\tau^{-5}\rceil,\quad H=A\tau^3,\quad
          T=1+\log(A/H).
$$
In particular $2d+2\le N/2$ and $H\ge1$.

## 1. The class of probabilities

For a probability $\rho$ absolutely continuous with
respect to the thermal law write its relative entropy as
$$
     D(\rho\mid\mathbb P_m)
        =\int\log(d\rho/d\mathbb P_m)\,d\rho .
$$
Assume for now that $\rho$ is invariant under lattice
translations and time reflection and
$D(\rho\mid\mathbb P_m)\le A$. We will remove the invariance
by averaging the locations and orientations of the cuts.
For any measurable $B$ with finite right side we use
$$
    \mathbb E_\rho B\le D(\rho\mid\mathbb P_m)
                                      +\log\mathbb E_m e^B .        \tag{1}
$$
Indeed apply Jensen to $e^B/(d\rho/d\mathbb P_m)$ on
the positive-density set, first with bounded $B$.
For nonnegative $B$ truncate from above. For general
$B$ use the same bound on its positive part with
$e^{B_+}\le1+e^B$, then pass to the limit.

Use [frequency offsets (1)–(3)](overlap_frequency_offsets_dec20.md)
at **0d7684ceb0c5843385ce1dd1e10bf20cc196adc0**,
writing $E_f=1-\operatorname{Tr}U_f/2$ for a face
deficit, $S_X$ for the sum of the positive logarithms
of inverse least spatial adjoint Laplacian eigenvalues
on the interval $X$. For $2\le |X|\le N/2$ the same
expected bounds hold under $\rho$,
$$
 \begin{aligned}
 \mathbb E_\rho[\log(1/p_m)+\tfrac12\beta
                     \sum_{f\ {\rm faces}}E_f]&\le C V,\\
 \mathbb E_\rho S_X&\le C |X|(1+\log N),&
 \mathbb E_\rho\|W_{X,m}\|_1&\le C A .                              \tag{2}
 \end{aligned}
$$
The first line uses (1) with the combined exponent on
its left. Indeed cancellation of $p_m$ on its positive
set, offsets (2) and the shifted lower bound immediately
before it give
$$
 \log\mathbb E_m \exp\!\left[\log(1/p_m)+\tfrac12\beta
                     \sum_{f\ {\rm faces}}E_f\right]
 \le C V+\tfrac32(2N^2+2)\log(1+\beta)\le C' V .
$$
The two powers of $1+\beta$ in the upper numerator and
lower denominator bounds are $-3(3V-2N^2-1)/2$ and
$-3(3V+1)/2$, respectively. The separate bound in
offsets §1 for the log moment of $c A S_{\rm full}$
under Haar, the bound one on the shifted density before
normalizing and the vacuum lower bound there give
$C V(1+\log N)$ for that log moment under $\mathbb P_m$.
Apply (1) and time translation. For the last inequality
use the deterministic sum over all starts in offsets (3)
and divide the first line here by the time length for
that estimate. At $m=0$ the conditions $p_0>0$ and
finite slice costs hold $\rho$-almost surely by absolute
continuity. The same bounds apply in the reversed orientation.

For the color rows use the rectangle failure probability
$\exp(-V\beta^{-1-1/440})$ of reflected intervals §1.
For this event $B_{\rm fail}$ apply (1) with
$B=V\beta^{-1-1/440}\mathbf1_{B_{\rm fail}}$ to get
$$
 \rho(B_{\rm fail})\le\frac{(A+\log 2)\beta^{1+1/440}}V
                                                    \le C u_0^4 .
$$
The last inequality uses $\beta/\log N$ in the prescribed
interval. Rows have bounded error even on this event.
Thus the fourth bond bound of reflected intervals (1)
holds under $\rho$ using the same random translation.
Every remaining step through (5) there and through
[end frames (1)–(7)](overlap_sewing_frames_dec20.md)
at **a3aedf8d58a22f69620e7bc8cae7fe83f3dfd6cd** uses
only this bound and the deterministic gauge support.
In particular both expected tests in end frames §4
hold under $\rho$.

## 2. The weighted trace and the joins

Use the **pressure** Fourier weight
$\Lambda(v)=(1+|v|)^{1/8}$, the scaled rows at $m$,
$h_{X,m}=\|\Lambda W_{X,m}\|_1$ and the join loss
$L(X,l)$ of [frequency trim (1)–(5)](overlap_frequency_trim_dec20.md)
at **54eb24a634723895a4a538b2627bd74d5a8ca714**.
For any interval as in (2) and $l\ge2$ integer we claim
$$
          \mathbb E_\rho[h_{X,m}+L(X,l)]\le C A .                  \tag{3}
$$
At fixed cutoff $h_{X,m}$ has finite expectation even
at zero mass. In fact $\|b_{X,m}^{-1}\|\le e^{C(N+S_X)}$
by the imaginary part for $m\le1/2$ and the positive
mass estimate otherwise. Above frequency $J=C_1(N+S_X)$
the exponentially decreasing Fourier rows in trim §3 give
weighted trace cost at most $C A$ for $C_1$ large,
by taking the two Hilbert–Schmidt norms in
$W_{X,m}=T_{X,m}^\dagger b_{X,m}^{-1}T_{X,m}$.
Below $J$ use rank at most $12V$, contractivity and
$(1+J)^{1/8}$. This proves finiteness by (2).
Write $H_1$ for the maximum of $\mathbb E_\rho h_{X,m}/A$
over these intervals and both orientations.

For a partition into $r$ such intervals use
[frequency pressure (1)–(2)](overlap_frequency_pressure_dec20.md)
at **1fc35a33be5f7e5fa747255df7fae65f76a94219**.
With $a_I$ the end spatial deficits times $\beta$ there
and $\eta$ its fixed damping, put
$$
           R=\log\frac{\prod_{I\ {\rm intervals}}\sqrt{p_{II,m}}}
                                  {p_m}.
$$
The log moment under $\mathbb P_m$ of
$R-\eta\sum_{I\ {\rm intervals}}(h_{I,m}+a_I)$
is at most $C r A$. Indeed the first inequality of
pressure (2) contains $\sum_I \log J_{|I|,m}-\log\widehat Z_{N,m}$
and the extensive pressures cancel by pressure (1).
At $m=0$ cancellation of the vacuum in the integral
is on its positive set and extension by the omitted
nonnegative terms gives the same upper bound.
The opposite pointwise estimate there,
$R\ge-C\sum_I\|W_{I,m}\|_1$, also follows at $m=0$
by continuity at $p_0>0$. From (1)–(2) and temporal
translation of the end deficits we obtain
$$
            -C r A\le\mathbb E_\rho R\le C r A(1+H_1).
$$
Use the same complement before and after cutting the
ends of $X$ at depth $l$ as in pressure §3. At most
five intervals occur. The identity there for $L(X,l)$
as twice the difference of these $R$'s plus the specified
trace sum gives $\mathbb E_\rho L(X,l)\le C A(1+H_1)$.

Apply the proof of trim (1) with this expectation.
For $l\le N$ the discarded short ranks there are
bounded pointwise by $C A/l$. For $l>N$ the only
piece is $X$ and $\mathbb E_\rho S_X\le C l^2$ by (2).
Markov at $l^4$ and the whole rank $12A|X|$ cost
at most $C A/l$ in expectation. These and the trace
estimate in (2) supply all probability inputs to trim.
Thus
$$
 \frac1A\mathbb E_\rho\|(1-P_{\lceil C_1 l^4\rceil})W_{X,m}\|_1
                    \le C\min(1,(1+H_1)/l).
$$
The multiplier on the shell through the next dyadic
cutoff is at most $C\sqrt l$. Summing shells below
and above $1+H_1$ as in pressure §3 gives
$H_1\le C\sqrt{1+H_1}$. This proves (3).

## 3. One measurable test on a half

Use the [exact split (2)–(3)](overlap_frequency_mixture_dec20.md)
at **0d2c5b89adaf78a1555d00d82bd4487c86ea3dd4** at two
diametrically opposite cuts. Under any input law leave
the links unchanged up to the specified gauge rotations
and sample the common auxiliary variables $\xi$ by the
conditional probabilities of that split given the links.
For a half $X$ of length $N/2$ split into its two
end intervals of length $d$ and the middle. Let $L_X$
be the least real $L\ge1$ with the following properties
on the half and its auxiliary variables, using finite
slice costs on the positive support.

* Require
$$
 h_{X,m}+L(X,d)+
         \sum_{I\ {\rm pieces}}\|W_{I,m}\|_1+
      \beta\sum_{e\ {\rm outer\ spatial\ links}}\|U_e-y_e\|^2\le L A .
$$
Here $y_e$ is the shared Gaussian coordinate of the split.
At a change of endpoint gauges by $g,h$ use the joint
action $q\mapsto g q h^{-1}$ on the two fundamental links,
the shared group variable and $y_e$ as a real quaternion.
This orthogonal action preserves the Gaussian distances
and Lebesgue measure, and the bump factors are central.
The two sides have the same endpoint gauges in frames
with identity crossings.
* For each end interval $I$ require
$$
 \beta\sum_{\substack{0\le j\le d-2\\{\rm depths}}}
               e^{-c j}e_j(I)\le L A ,
$$
where $e_j(I)$ sums the temporal deficits from depth
$j$ to $j+1$ measured from the outer end. Take $c>0$
as small as needed for [two ends §4](overlap_terminal_ends_dec20.md)
at **2a3551dab8fedf7b498fdadf14bc790f44def3c8**.
* On each such $I$ require that the count of
$|\lambda(\mathcal B)|\le u_0$ in reflected intervals
(2), the rank plus trace cost there in (5) and the weighted
minimum of end frames §4 are each at most $L H$.

All tests are measurable by the cited constructions.
On null exceptional slices take $L_X=+\infty$.
For the two halves $X,Y$ we have
$$
                  \mathbb E_{\rho,\xi}(L_X+L_Y)\le C .              \tag{4}
$$
Indeed (2)–(3) and §1 cover all but the depth and
Gaussian tests. Expected deficits per time layer are
at most $C A/\beta$ by (2), so the depth test follows
by summing a geometric series. Conditionally on the links,
the mean of $\|U_e-y_e\|^2$ is
$1/\beta+\|U_e-V_e\|^2/4$ with $V_e$ the opposite link.
The second term is half of that crossing deficit.
This gives (4) by summing the finitely many nonnegative
tests. The inputs other than the Gaussian test are
gauge invariant, including the minimum over color rows.

## 4. Deterministic consequences on each common fiber

For any positive pair with the **same** $\xi$ and
$L_X,L_Y\le L$ all crossings are admitted by the bump
factors of the split. At $J=\lceil C_2 T\rceil$ we have
$$
 \boxed{\begin{aligned}
   \|\Lambda W_{X,m}\|_1 &\le L A,&
      \|(1-P_J)W_{X,m}\|_1 &\le C L H,\\
   \|W_{X,m}-W_{Y,m}\|_{\rm HS}^2&\le C L H,&
   \sup_\theta\|P_X(\theta)-P_Y(\theta)\|_{\rm HS}^2
                                      &\le C L A/\beta .
 \end{aligned}}                                                       \tag{5}
$$
Use the outer selector $U$ and direct sum $\mathcal W$
of responses on the pieces as in two ends §3. Its proof
of the trace comparison uses the short singular count at
$\tau^2$, the trace sums and the join loss. Here
$\tau^2=u_0$, the bound on the short count is $L H$,
the trace sums and loss are bounded by $L A$, and
$\tau^2(d-1)\ge c'/\tau^3$. Explicitly conjugate each
short $b_{I,m}$ by the depth weight with rate $c_3\tau^2$.
Its change is at most $\tau^2/2$, so outside the stated
rank the inverse has norm at most $2/\tau^2$. Between
the two ends this costs $C e^{-c_4/\tau^3}$ outside
that rank. The inverse join of trim §1 costs at most
$e^{c_4/(2\tau^3)}$ outside additional rank
$2\tau^3 L(X,d)/c_4\le C L H$. The factorization of
two ends §3 has the interior projection on both sides
of its middle factor. Its first product has trace error
$C e^{-c'd} L A$ and the remaining retained product costs
$C e^{-c_4/(2\tau^3)}L A$. The full difference has
operator norm at most two. Hence
$$
           \|W_{X,m}-U\mathcal W U^\dagger\|_1\le C L H .           \tag{6}
$$
For each short $b_{I,m}^{-1}$ at the original mass remove
the same number of low slots to keep norm at most $1/u_0$.
By the Fourier end estimate of trim §3,
$$
 \|(1-P_J)W_{I,m}\|_1\le L H+C A e^{-c'J}/u_0\le C L H .
$$
Here rank interlacing uses the contraction of the projected
full response, and $C_2$ is large enough that
$e^{-c'J}\le\tau^5$. The selector acts on end labels,
commuting with the cutoff. This and (6) give the tail in (5).

Both outer arrays have total squared fundamental chord
difference at most $4 L A/\beta$ by their distances to $y_e$.
The adjoint map is Lipschitz on $SU(2)$, so the outer
link test of end frames §4 holds with a fixed multiplier
of $L$ since $1/\beta\le u_0^2$. Use its (7) on both
outer compressions. They form the two diagonal blocks
of $U\mathcal W U^\dagger$ since the outer ends lie on
different pieces. The squared cost of (6) is at most twice
its trace cost. This proves the response difference.
For the last bound use two ends §4 at depth weight
$s=1$ alone. The depth test and outer chords give its
squared stencil cost $C L A/\beta$. The exponentially
small long-to-short symbol remainder costs
$C A e^{-2c'd}\le C A/\beta$. This proves (5).
Every occurrence of $L$ in (5) is linear.

For arbitrary $\rho$ with the same entropy bound, average
the scalar test (4) over all time translates of the two
cuts. The two halves are both tested, so reversing time
interchanges the roles, with the same outer orientations
after reflection. Spatial translations preserve the tests,
and the Gaussian test has conditional mean given above.
More explicitly, for the sum of tests one can first bound
the maximum defining $L_X$ by one plus the sum of the
nonnegative normalized costs, and integrate the Gaussian
term. The remaining gauge-invariant interval costs are
translated or exchanged when the two halves are relabeled.
Thus it suffices to symmetrize $\rho$ over translations and time
reflection, which cannot increase its entropy by convexity
and invariance of $\mathbb P_m$. This proves (4) after
averaging without any invariance assumption on $\rho$.

The [finite checks](check_overlap_sewing_tests_dec20.py)
test entropy weights, spatial and time symmetrization,
the inverse-join ranks, dyadic summation and both end
cutoffs.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
