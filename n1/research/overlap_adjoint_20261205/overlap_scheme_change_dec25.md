# One bare trajectory serves every auxiliary block scheme

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2 and D10.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **aec65e7b**, and commit **f890af2e** for the running note, which is not on main yet. Use
[trajectory (1)–(9)](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
[reset (1)–(7)](overlap_occupied_reset_dec24.md),
blob **24c9d1a2838b102f244d857bf10b0a29ab61f043**,
[components §§1–5](overlap_occupied_components_dec24.md),
blob **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**,
[startup (1)–(2)](overlap_occupied_startup_dec24.md),
blob **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**,
[bands (1)](overlap_occupied_bands_dec24.md),
blob **f7332454fb005e30cec2a97a8cb97eaced2631b5**,
[stationary §§3, 5](overlap_occupied_stationary_dec24.md),
blob **be6db9289afcec35ad04616a858153b785a437dd**,
[tree §4](overlap_window_tree_dec25.md),
blob **002b3d6d8e26d18537b122bae1a9df1d572a4d68**,
[screening (8)](overlap_occupied_screening_dec24.md),
blob **31a8c82d9ff8e6e20d903d7e37b856edc8a633ee**,
[running (2)–(3)](overlap_occupied_running_dec24.md),
blob **52565373e8e22a80c3396679b6485691534042a8**,
[insertions §2](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[first boxes (1)–(5)](overlap_division_small_dec24.md),
blob **f96d956f87a57a263ab083e8f49b8460e0f8896c**,
[target (2)–(3)](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**,
[the hierarchy note §§2–4](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[the volume note §4](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
[the states note §1](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**, and
[the running note](overlap_running_witness_dec25.md),
blob **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.

The packets study one microscopic integral with the help of an auxiliary integration. The
auxiliary integration has free choices: the block side $L$, the smoothing index $J$, the power of
the fermion column, the letter weight $h$, the reference $x$, the numbers of derivatives and
moments in the norms, the placements of the marks. The bare coupling is then fitted to a terminal
condition that is formulated in the chosen scheme. It was not known whether a bare coupling fitted
in one scheme can be used in another.

We show that it can. A trajectory that is fitted in one scheme is an admissible trajectory of
every other scheme. This holds for a large depth, and the second scheme may have to end at a
smaller length. Its terminal coupling lies in a bounded interval, which is small compared with the
coupling and may contain several values as the cutoff and the period vary. The vacuum has a lower
bound in the other scheme on the same periods. So the fields of countably many schemes can be
constructed along one sequence of microscopic functionals.

We do **not** show that two trajectories, each fitted in its own scheme at a fixed target, have
the same limits.

The point is that the errors of the running coupling add up to a divergent sum over the levels. So
two schemes with the same bare coupling could drift apart. The logarithm of the mass operator in
the running note gives a reading of the coupling at each scale that does not use a scheme. It is
taken on a small torus, where the vacuum has a lower bound.

We want to use this for fields of high dimension. In the present method their subtractions use
more derivatives and a smoother block column, so the scheme changes with the dimension. The
dimension itself is not treated here.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic
on all four axes. No grade is changed here.

## 1. Two schemes for one integral

**The microscopic law.** For a side $n=32\cdot3^E$ and a real number $\mathsf b$ let
$\omega_{n,\mathsf b}$ be the normalized functional of the microscopic integral with Wilson
coefficient $\mathsf b$ (the number $\beta_{\rm bare}+2\kappa$ of trajectory (3)), the fixed
collar, one massless adjoint Majorana field with the overlap operator, periodic links and
antiperiodic spin on the four axes. Let $\mathcal Z(n,\mathsf b)$ be its partition function. No
block enters these definitions.

**A scheme** $\mathfrak s$ is a choice of $L=3^{k}$, $J\ge6$, $h$, of the power of the fermion
column, of the number of link derivatives and moments in the norms, of the stencils, supports and
placements, and of a bound $X(\mathfrak s)$, for which the packets hold with each reference
$x\ge X(\mathfrak s)$. Constants $C_{\mathfrak s}$ depend on the scheme only. For a reference $x$
put $x_j=x+j\ell$, $b_j=b(x_j)$, $S_j=S_{x_j}$, $r_j=x_j/(1+\log x_j)^{30}$ and
$d_j=C_{\mathfrak s}/S_j$ as in trajectory §2. The reference side $n_0$ and the test momenta
$\pi/n_0,2\pi/n_0$ are fixed with $x$.

**A flow.** Let $0\le s\le N$ and let $n_s$ be a power of three times $n_0$ with $n_s\ge N_0b_s$.
The flow of $\mathsf b$ on the torus with side $n_sL^{N-s}$ at level $N$ is the sequence
$\beta_N=\mathsf b$,
$$
   \beta_j=\beta_{j+1}+m_j-\Delta_j ,\qquad |\Delta_j|\le d_j ,                                      \tag{1}
$$
of the couplings of the consecutive actual integrals, by reset (1). It *exists to level $s$* if
$|\beta_j-c_j|\le r_j$ for $s\le j\le N$. Then all inputs are in the band of components (1), and
the packets hold at the levels $j\ge s$. If the flow exists to level $s$, then one more integral
is defined, and it exists to level $s-1$ if $|\beta_{s-1}-c_{s-1}|\le r_{s-1}$.

The bounds of the packets on arrays with marks are proved from level $N$ downwards. So they hold
for a flow that exists to level $s$, at the levels $j\ge s$, with constants that do not depend on
$s$ or $N$. This includes the matrices $M_j$, Theorem 1 of the running note, and Lemmas 1–4 of the
short-distance note. Expectations need in addition a lower bound of the vacuum. This is where the
volume enters.

**Centers.** By running (2) and screening (8), for the stationary centers $c_j$ of $\mathfrak s$
with reference $x$ and $a_j=a_NL^{N-j}$
$$
    \Big|c_j-c_i-\frac3{\pi^2}\log\frac{a_i}{a_j}\Big|\le C_{\mathfrak s}\qquad(i\le j).                   \tag{2}
$$
The slope does not depend on the scheme.

## 2. Two tori

**Lemma 1.** *Let the flow of $\mathsf b$ exist to level $s$ on the torus with side $n_s$ at this
level, with $|\beta_s-c_s|\le\frac12r_s$. Let $n_s'=3^in_s$. On the torus with side $n'_s$ take
the centers with $c'_s=c_s$. Then the flow of $\mathsf b$ on it exists to level $s$. For
$s\le j\le N$*
$$
     |\beta_j'-\beta_j|\le C_{\mathfrak s}e^{-c\,n_j/b_j},\qquad
     \Big|\frac{u_s'}{(n_s')^4}-\frac{u_s}{n_s^4}\Big|\le C_{\mathfrak s} .                                 \tag{3}
$$
*The same holds with the two tori exchanged.*

*Proof.* A term of an array on the small torus whose cover is at most $\kappa n_j/b_j$ has a
support that lifts to the cover $\mathbb Z^4$, with the paths of its slots. Here $\kappa>0$ is a
small number, and $N_0$ is so large that $\kappa N_0$ exceeds the cover of all short terms. Let
$\Pi E$ be the array on the large torus with these terms at all lifts, and zero for the other
terms. The other terms have at most the norm $e^{-c n_j/b_j}$ times that of $E$, since the output
bounds of reset (1) hold with one more unit of the cover exponent before the next step. The same
is true for exceptional terms.

*One step commutes with $\Pi$.* We claim that for arrays $E$ on the small torus at level $j+1$,
and equal coupling and trial wave, the output on the large torus from $\Pi E$ is $\Pi$ of the
output on the small torus, up to $e^{-c n_j/b_j}$ in the norms of reset (1). By components §§3–5
an output term is an absolutely convergent sum over connected families of occurrences, tags, tests
and recorded paths. If the total cover is at most $\kappa n_j/b_j$, the family lifts, and the
lifts have the same laws of the tags, the same tests and the same kernels. For the stationary rows
and the numbers of the stationary history use [tree §4](overlap_window_tree_dec25.md). It compares
the finite histories with those on the cover, one order after the other. Apply it to each torus.
So these data differ by $Ce^{-cn_j}$ on the two tori. The covariance of the gauge fluctuation, its
determinant, and the open and contracted letter kernels are given by path sums with an exponential
rate at fixed $L$. The spin signs are those of the paths. Families and paths with larger cover or
length cost $e^{-cn_j/b_j}$. The numbers fitted at the output are $z$ from the wave test at
$\pm\pi(1,1,1,1)/n_0$, the affine coefficients, and the gauge test at $2\pi/n_0$. These momenta
are on both meshes, because $n_j/n_0$ is a power of three. The tests are averages over the sites.
So on $\Pi E$ they have the value on $E$ up to the same error.

*Differences contract.* The output arrays are holomorphic functions of the input arrays in the
ball of radius $16w(x_{j+1})$ and of the coupling in the disk of radius $3r_{j+1}$, with values of
norm at most $w(x_j)/1000$, and $|\Delta_j|\le d_j$ there, by reset (1) and §4. The inputs in
question have norm at most $w(x_{j+1})$. Let $D_j$ be the norm of the array on the large torus
minus $\Pi$ of the one on the small torus, divided by $w(x_j)$, and
$\epsilon_j=|\beta_j'-\beta_j|$. By Cauchy's estimate
$$
   D_j\le\tfrac1{100}\Big(D_{j+1}+\frac{\epsilon_{j+1}}{r_{j+1}}\Big)+Ce^{-cn_j/b_j},\qquad
   \epsilon_j\le\epsilon_{j+1}+Cd_j\Big(D_{j+1}+\frac{\epsilon_{j+1}}{r_{j+1}}\Big)+Ce^{-cn_j/b_j}.               \tag{4}
$$
At level $N$ both are zero, by the locality of startup (1), up to $e^{-cn_N/b_N}$. The numbers
$n_j/b_j$ grow at least like $L^{(j-s)/2}n_s/b_s$, since $b_j\le Cb_s(1+j-s)^2$. By trajectory (5)
$\sum d_j/r_{j+1}\le\frac1{400}$. So (4) gives $D_j+\epsilon_j\le Ce^{-cn_j/b_j}$, with a smaller
$c$, as long as the flow on the large torus exists. It exists to level $s$, because
$|\beta_j-c_j|\le\frac12r_j+C$ for $j\ge s$ by (1) and trajectory (5). The scalar (7) of reset is
a sum over sites of local terms. Its value per site of level $j$ differs on the two tori by at
most $C(D_{j+1}+\epsilon_{j+1})+Ce^{-cn_j/b_j}$. Since $u_s$ is the sum over $j\ge s$ and there
are $L^{4(j-s)}n_s^4$ sites at level $j$, the second bound in (3) follows from
$\sum_jL^{4(j-s)}e^{-cn_j/b_j}\le C$. The same proof works with the tori exchanged. $\square$

The increments $m_j$ are numbers of the stationary history. The gauge part is a limit in the
period, by the end of [screening](overlap_occupied_screening_dec24.md), and the fermionic part
changes by at most $Ce^{-cn_j/b_j}$, by tree §4 again. So the numbers $\beta_j-c_j$ change by a
bounded amount if the torus changes.

## 3. A small torus with a lower bound

**Lemma 2.** *Let the flow of $\mathsf b$ exist to level $s$ on a torus with
$N_0b_s\le n_s\le N_1b_s$. Here $N_0$ is a constant of the scheme, $N_1\ge3N_0$ is any other
constant, and $x$ is large depending on $N_1$. Put $V=n_s^4$ and $D^{(s)}=e^{-u_s}\mathcal Z$.
Then*
$$
       e^{-C_{\mathfrak s}x_sV}\le D^{(s)}\le e^{C_{\mathfrak s}x_sV} .                                      \tag{5}
$$

*Proof.* These are (1) and (5) of the first boxes, at the level $s$ and with $x_s$ in place of
$x$. The proof there uses the bounds of the arrays and the coupling at the last level, real links
of chord less than $x_s^{-1}$, the nonnegative marginal, $n_s\le N_1\,b(x_s)$ and the rank of the
free projection. For the accepted spin see the paragraph on first boxes in §3 of the hierarchy
note. There the lower bound is stated for each real coupling in the disk, and it does not use the
choice of a target. $\square$

**The raw bilinears.** Let $\mathsf M^{\rm raw}_\pm(f),\mathsf A_\mu^{\rm raw}(f)$ be the sums
over the sites of level $N$ of the bare stencils (1) of the running note with the profile $f$. Up
to the factor $h^{-2}$ of [insertions §2](overlap_division_insertions_dec24.md), which cancels
below, they do not depend on a scheme. In particular the bare letters do not depend on the power
of the column, by the table (1) of [bands](overlap_occupied_bands_dec24.md). Let $f,g\ge0$ be two
fixed smooth functions, not zero, with disjoint supports in $|x|\le1$. For a length $\mathsf r$ in
units of the bare spacing and a point $z$ let $f_{\mathsf r}(x)=f((x-z)/\mathsf r)$, and
$$
   \mathcal R_{n,\mathsf b}(\mathsf r)=
     \frac{-4\,\omega_{n,\mathsf b}\big(\mathsf M^{\rm raw}_+(f_{\mathsf r})\mathsf M^{\rm raw}_-(g_{\mathsf r})\big)}
     {\sum_\mu\omega_{n,\mathsf b}\big(\mathsf A^{\rm raw}_\mu(f_{\mathsf r})\mathsf A^{\rm raw}_\mu(g_{\mathsf r})\big)} .        \tag{6}
$$

**Lemma 3.** *Let the flow of $\mathsf b$ exist to level $s$ on a torus as in Lemma 2. Let
$s+x_s(\log x_s)^{10}\le q\le N-3\log x_q$ and $a_{q+1}\le\mathsf ra_N\le a_q$. Then*
$$
  \boxed{\ \mathcal R_{n,\mathsf b}(\mathsf r)=\Big(\frac{\mathsf b}{\beta_q}\Big)^2\big(1+O(S_q^{-1/2})\big) .}   \tag{7}
$$

*Proof.* *The factors.* In the scheme $\mathfrak s$ a raw field has at level $q$ the array of the
field $O^{[q]}$ that is normalized there, with the vector $L^{4(N-q)}M_q\cdots M_{N-1}v$. By Lemma
1 of the running note, whose proof uses the levels $j\ge q$ only, this is
$L^{N-q}\prod_{q\le j<N}\lambda_j\,(1+O(x_q^{-2}))v$ for the charged pair, and
$L^{N-q}\prod_{q\le j<N}\lambda_j^{\rm a}\,v$ for the axial ones. By Theorem 1 there the square of
the quotient of the two products is $(\beta_N/\beta_q)^2(1+O(\varepsilon_q))$ with
$\varepsilon_q\le C(1/n_q+\log x_q/S_q)$. The constant does not depend on $x$ or on the level
where the flow ends. Here $n_q\ge L^{q-s}$, so $\varepsilon_q\le CS_q^{-1/2}$.

*The fields at level $q$.* We show that the two-point functions of $O^{[q]}$ have their free
values up to $O(S_q^{-1/2})$. The quotient (6) of the free values is one, by (21) of the running
note. Expand the marked density at level $s$ with two labels, as in the products note. The labels
are the raw fields divided by these factors, without a subtraction of scalars. The vacuum value is
$D^{(s)}(w_{\{1,2\}}+w_{\{1\}}w_{\{2\}})$, with $w_I$ the sum of the scalars extracted above level
$s$. The other terms contain at least one array with labels at level $s$. By Lemma 1 (c) of the
short-distance note these arrays have total norm at most $p_qL^{-\frac{29}{10}(q-s)}$. With the
bound (1) of the first boxes for the unmarked density their contribution, divided by $D^{(s)}$, is
at most
$$
         p_q\,L^{-\frac{29}{10}(q-s)}\,e^{2C_{\mathfrak s}x_sV}\,(1+|w_{\{1\}}|+|w_{\{2\}}|)\le L^{-(q-s)}(1+|w_{\{1\}}|+|w_{\{2\}}|),                                         \tag{8}
$$
since $V\le Cb_s^4\le C(\log x_s)^8$ and $q-s\ge x_s(\log x_s)^{10}$. With one label the same
estimate holds without the last factor, because no other scalar can occur. A scalar with one label
is not zero in general, because the hierarchy has a grid. But the **mean** of each field is zero:
for the charged fields by charge, and for $\mathsf A_\mu^{\rm raw}$ by the pair flips and
translations of the microscopic integral. So $|w_{\{i\}}|\le L^{-(q-s)}$. The number $w_{\{1,2\}}$
is computed in §§4–6 of the short-distance note from the levels $q-K\le j\le q+2K$ with
$K\le\log x_q$, and it is $h^{-4}$ times the free value up to $e^{-(\log x_q)^u}$ for each $u<1$.
All these errors are at most $CS_q^{-1/2}$. This part uses arrays only. The change from the torus
to the cover costs $e^{-cn_j/b_j}$ at these levels.

*The constants.* The threshold $X$ in §4 is chosen after the constants of (7). So these must not
depend on $x$. The short-distance note allows its constants to depend on $x$, and we go through
the parts that are used. The bounds of the columns and lifts of dimension three are inverse (2)
and tests (5), with constants fixed before $x$. The numbers $p_q=C(1+b_q+S_q)^C$ come from
connected (2), local §2 and linear §§3–4, where $C$ depends on $L,h$ and $x$ is large. The same
holds for Lemmas 1–4 and §§4–6 there. In these parts "$q$ large" is used for two things: that
$x_q$ is large, which holds for $x\ge X$, and that the $3K$ levels of the window lie between the
last level and the bare one. The second follows from $q-s\ge2\log x_q$ and $q\le N-3\log x_q$. The
filled torus of §3 there, where the lower bound of the vacuum depends on $x$, is not used. The
bounds for small $q$ from the products note are not used either. $\square$

The left side of (7) does not depend on the scheme.

## 4. One flow follows the other

Let $\mathfrak s_1,\mathfrak s_2$ be two schemes. We write the upper index 1 or 2 on their
objects. Take a trajectory of the packets for $\mathfrak s_1$ with reference $x^1$ and target
$x_*$, $|x_*-x^1|<r_0^1/8$. It is the flow of a number $\mathsf b$ on a torus, it exists to level
zero with $\beta_0^1=x_*$, and by trajectory (4)–(5)
$$
     \big|\beta^1_j-c^1_j-(x_*-x^1)\big|\le\sum_{0\le l<j}d^1_l\le\tfrac14(r^1_j-r^1_0) .                                    \tag{9}
$$
Let $a_j^1=a_NL_1^{N-j}$. The second scheme may end at a smaller length. Let $s_1\ge0$ be a level
of the first scheme with
$$
          x^1_{s_1}\ge X,\qquad \sum_{0\le l<s_1}d_l^1\le\tfrac1{100}r^1_{s_1} .                                             \tag{10}
$$
If $x^1\ge X$ one can take $s_1=0$. For each $x^1$ of the first scheme (10) holds for all large
$s_1$, because $\sum_{l<s}d_l^1$ is at most a constant plus $Cx^1_sS_{x_s^1}^{-1}$. Take $N_2$
with $a^1_{s_1}/L_2<a_0^2:=a_NL_2^{N_2}\le a_{s_1}^1$. All lengths are powers of three times
$a_N$. As the reference of the second scheme take
$$
          x^2=x_*+\frac3{\pi^2}\log\frac{a_0^1}{a_0^2} .                                                                          \tag{11}
$$
The quotient $a_0^2/a_{s_1}^1$ is a power of three in $(L_2^{-1},1]$. So for given $x_*,s_1$ and
schemes there are at most $k_2$ values of $x^2$ and of $a_0^2/a_0^1$, with $L_2=3^{k_2}$. Which
one occurs depends on the residue of the depth $N$ modulo $k_2$. In §5 we fix it by passing to a
subsequence of depths. The side of the torus at level zero of $\mathfrak s_2$ is a power of three
times $n_0^2$ if the period is large, $i\ge i_0$.

**Theorem 1.** *There is $X=X(\mathfrak s_1,\mathfrak s_2)$ such that under (10), for all
$N\ge N(s_1)$ and all $i\ge i_0$, the flow of $\mathsf b$ in the scheme $\mathfrak s_2$ exists to
level zero. It is the trajectory of the packets for $\mathfrak s_2$ with reference $x^2$ and the
real target $\beta_0^2$, and*
$$
 \boxed{\ |\beta^2_0-x^2|\le\tfrac1{40}r^2_0,\qquad
        |\beta^2_{\sigma}-\beta^1_s|\le C+\frac{x_\sigma}{S_\sigma^{1/4}}\quad\text{if}\ \ s\ge s_1,\ \ L_1L_2\ge a_s^1/a^2_\sigma\ge(L_1L_2)^{-1} . }          \tag{12}
$$
*If moreover the compensated vacuum of the first scheme at level $s_1$ is at least
$e^{-\mathsf w_1V}$, with $V$ the number of sites there, then that of the second scheme at level
zero is at least $e^{-\mathsf w_2V}$, where $\mathsf w_2$ depends on $\mathsf w_1$, $x_*$, $s_1$
and the schemes only.*

*Proof.* We compare a level $\sigma$ of the second scheme and a level $s\ge s_1$ of the first at
equal length scale, that is with a quotient of the lengths between $(L_1L_2)^{-1}$ and $L_1L_2$.
By (2) and (11)
$$
        |c^1_s+(x_*-x^1)-c^2_\sigma|\le C .                                                                                    \tag{13}
$$
The constants depend on both schemes. The thresholds are $x^1_s=x^1+s\ell_1$ with
$\ell_1=\frac{11}{3\pi^2}\log L_1$, and the same for the second scheme. The slope in $\log(1/a)$
is $\frac{11}{3\pi^2}$ for both, and $\frac3{\pi^2}$ in (11). So
$$
        x^2_\sigma-C-r_0^1\le x_s^1\le\tfrac{11}9x^2_\sigma+C+r_0^1,\qquad r_s^1\le\tfrac54r^2_\sigma ,                                    \tag{14}
$$
for large $X$, and $S_{x^1_s}$ and $S_{x^2_\sigma}$ have a bounded quotient. We write
$x_\sigma,S_\sigma$ for the second scheme.

*A stopping argument.* Let $\sigma$ be the smallest level such that the second flow exists to
$\sigma$ with $|\beta_j^2-c_j^2|\le\frac12r_j^2$ for $j\ge\sigma$. Such levels exist, since
$\beta_{N_2}^2=\mathsf b=\beta_N^1$, with (9), (13) and (14). Let $s$ be a level of the first
scheme at the scale of $\sigma$, and $q=\sigma+\lceil x_\sigma(\log x_\sigma)^{11}\rceil$.

*Case $q\le N_2-3\log x_q$, and the same for the first scheme.* Choose a torus whose side at the
scale of $\sigma$ satisfies the condition of Lemma 2 for both schemes, with a large $N_1$. By
Lemma 1 both flows of $\mathsf b$ exist on it to $\sigma$ and to $s$, and the numbers $\beta-c$
change by at most a constant. Lemma 3 holds for both at the scale $\mathsf r$ of $q$, with the
same left side. So with $\bar q$ the level of the first scheme at this scale
$$
    |\beta^2_q-\beta^1_{\bar q}|\le C+C\,x_q S_q^{-1/2} ,                                                             \tag{15}
$$
first on this torus and then on the original one. By (1), where $c_j$ satisfies the same equation
without $\Delta_j$, and by (13)
$$
 \begin{aligned}
 \beta_\sigma^2-c^2_\sigma&=(\beta_q^2-c_q^2)+O\Big(\sum_{\sigma\le j<q}d_j^2\Big)
     =\big(\beta_{\bar q}^1-c^1_{\bar q}-(x_*-x^1)\big)+O(E_\sigma)\\
     &=\big(\beta^1_s-c_s^1-(x_*-x^1)\big)+O(E_\sigma),\qquad
          E_\sigma=1+x_qS_q^{-1/2}+\frac{q-\sigma}{S_\sigma}.
 \end{aligned}                                                                                                               \tag{16}
$$
Now $x_q\le Cx_\sigma(\log x_\sigma)^{11}$, so
$E_\sigma\le1+Cx_\sigma(\log x_\sigma)^{11}S_\sigma^{-1/2}$. Since $S_y=e^{(\log\log y)^2}$ grows
faster than each power of $\log y$, $CE_\sigma$ is less than $\frac1{100}r^2_\sigma$ and less than
$1+x_\sigma S_\sigma^{-1/4}$ times a constant.

*The other case.* Then $N_2-\sigma\le Cx_\sigma(\log x_\sigma)^{11}$, and (16) holds with $N_2,N$
in place of $q,\bar q$. Here $\beta^2_{N_2}=\beta^1_N$, so (15) is not needed.

By (9) and (14) the first term on the right of (16) is at most
$\frac14r^1_s\le\frac5{16}r^2_\sigma$. So $|\beta^2_\sigma-c^2_\sigma|\le\frac13r^2_\sigma$. If
$\sigma\ge1$, one more integral of the second scheme is defined and changes $\beta-c$ by at most
$d^2_{\sigma-1}$. This is at most $\frac14(r^2_\sigma-r^2_{\sigma-1})$, and
$r_\sigma^2\le\frac{11}{10}r^2_{\sigma-1}$. So
$|\beta^2_{\sigma-1}-c^2_{\sigma-1}|\le\frac12r^2_{\sigma-1}$, against the choice of $\sigma$.
Hence $\sigma=0$. For $\sigma=0$ take $s=s_1$ in (16) and use (9) with (10). This gives the first
bound in (12). The equality (16) holds at each level, and with (13) it gives the second. The
numbers $\beta^2_j$ solve trajectory (4) for the second scheme with $\delta=\beta_0^2-x^2$, in the
polydisk where the solution is unique, and $|\delta|<r_0^2/8$.

*The vacuum.* Let $V_1,V_2$ be the numbers of sites at the level $s_1$ of the first scheme and at
level zero of the second. Their quotient is fixed. By (3) the scalars $u^1_{s_1}/V_1$ and
$u^2_0/V_2$ change by at most a constant if the torus is replaced by a small one, for which Lemma
2 holds in both schemes. There $|u^1_{s_1}-u^2_0|=|\log D^2-\log D^1|$ is at most a constant times
$V_1$, because $\mathcal Z$ is the same number. So $|u^1_{s_1}-u_0^2|\le C(x_*,s_1)V_1$ on the
original torus, and $D^2=e^{u^1_{s_1}-u_0^2}D^1\ge e^{-(C(x_*,s_1)+\mathsf w_1)V_1}$. $\square$

The band of width $r_j$ in the packets is much wider than the error $E_\sigma$. Without the
logarithm of the mass operator the second flow could only be followed as long as
$\sum d_j^1+\sum d_j^2$ over the levels from the bare end is less than $r_j$. This sum is of order
$x_N/S_{x_N}$, which is much larger than $r_0$. So a flow from the bare end alone does not
suffice, and (7) is used at each scale.

## 5. Fields of several schemes along one sequence

Let $\mathfrak s_1$ be a scheme, $x_*$ a target, and take a selected sequence of depths and
periods as in target (2) and volume §4. It gives a sequence of microscopic functionals
$\omega_{n,\mathsf b}$. Let $\mathfrak s_2,\mathfrak s_3,\dots$ be further schemes.

**Theorem 2.** *There is one subsequence, that is one sequence of numbers $\mathsf b$ and tori, on
which for each $i\ge2$ the following holds. The length $a_0^i$ is a fixed multiple of $a_0^1$. The
products note applies to the scheme $\mathfrak s_i$ with this length: the products of its
renormalized fields of dimension at most four, and its auxiliary words, converge, first in the
cutoff and then in the period, with the bounds and the positivity stated there. The constants
depend on $\mathfrak s_i$, on $x_*$, $s_1(i)$ and the constant $\mathsf w_2$ of Theorem 1.*

*Proof.* Choose $s_1=s_1(i)$ with (10) for $X(\mathfrak s_1,\mathfrak s_i)$. Take a subsequence of
depths in one residue class modulo $k_i$, so that $a_0^i/a_0^1$ and $x^i$ are fixed. The selected
sequence enters the packets only through the lower bound (2) of target for the compensated vacuum.
By target (3) this bound holds at the level $s_1$ with another constant. Theorem 1 gives it for
$\mathfrak s_i$, on the same periods and depths, at the real targets $\beta_0^i$. These depend on
the period and the depth. All other estimates are uniform for real targets with $|\delta|<r_0/8$.
The packets normalize some columns with $x_*$, for example inverse (6). For $\mathfrak s_i$ take
the fixed number $x^i$ in its place. Pass to a subsequence on which $\beta_0^i$, and the matrices
and couplings at each fixed level, converge. Do all this for all $i$ by a diagonal choice. The
proofs of the volume note and of the products note apply on it. In these notes a renormalized word
in fields is, at a cutoff, a word in raw fields with coefficients that depend on the cutoff,
evaluated in $\omega_{n,\mathsf b}$. This functional is the same for all schemes. $\square$

So for each scheme there is a limiting functional on the words of **this** scheme. Theorem 2 does
not give the limit of a word that contains fields of two schemes. For the lowest fields it exists.

**Proposition 1.** *Let the raw stencils of the six bilinears and of the 24 currents be the same
in $\mathfrak s_1$ and $\mathfrak s_i$ up to numerical factors, which may depend on the cutoff.
(These are the factors $h^{-2}$ and $(ht_N)^{-1}$ of insertions §2.) For a field $O$ put
$\mathring O(f)=O(f)-\omega(O(f))$, with the mean in the functional in which the word is
evaluated. Then on the subsequence $\mathring O^{(i)}(v;f)=\mathring O^{(1)}(\mathsf R^{(i)}v;f)$
with an invertible matrix $\mathsf R^{(i)}$ for each of the two dimensions, in all words with
pairwise disjoint supports. In particular words in fields of both schemes with disjoint supports
converge.*

*Proof.* The argument is made first at a fixed period $d\ge3$, for $N\to\infty$, and then for
$d\to\infty$. The short-distance theorem holds at these periods too, by the remark in §7 of the
running note. We write it once. By §1 of the [states note](overlap_antiperiodic_states_dec25.md) a
single field at a cutoff is the raw stencil with one matrix $\mathsf C^{(1)}_N$ or
$\mathsf C^{(i)}_N$ for each dimension, which includes the numerical factor, plus a number. The
number depends on the grid of the scheme, and it cancels in $\mathring O$. So the relation holds
at the cutoff on words with disjoint supports, with
$\mathsf R_N=(\mathsf C^{(1)}_N)^{-1}\mathsf C_N^{(i)}$. We show that $\mathsf R_N$ is bounded. If
not, take a subsequence with $|\mathsf R_N|\to\infty$ and $\mathsf R_N/|\mathsf R_N|\to\rho\ne0$,
and $v$ with $\rho v\ne0$. Take a plane $x_\mu\in(\mathbb Z+\frac12)a_0^1$ of reflection
positivity for $\mathfrak s_1$. The grids have a common origin and $a_0^1/a_0^i$ is a power of
three, so it is also such a plane for $\mathfrak s_i$, and $\Theta$ maps fields of $\mathfrak s_i$
to fields of $\mathfrak s_i$. For each profile $f$ above this plane
$$
   \big\|\mathring O^{(1)}(\rho v;f)\Omega\big\|^2=\lim\,|\mathsf R_N|^{-2}\,
          \omega_{n,\mathsf b}\big(\Theta\mathring O^{(i)}(v;f)\;\mathring O^{(i)}(v;f)\big)=0 ,                                                             \tag{17}
$$
since the two-point functions and means of the second scheme are bounded. The left side is not
zero for all $f$: take $f=f^{(q)}$. Then $O^{(1)}(\rho v;f^{(q)})$ is a number times
$O^{[q]}(v_q;f^{(q)})$ with $|v_q|=1$, whose mean is at most $p_qa_q^{14/5}$ by (7) of the
short-distance note. By Theorem 1 there the squared norm, with the normalization there, tends to
that of $\Phi(v_q;f)$ in the free theory uniformly in $v_q$. This has a positive minimum on the
unit sphere for a suitable $f$, because the Wick monomials $X\cdot X$, and also $F\cdot X$, are
linearly independent. The same proof with the schemes exchanged and the same plane bounds
$\mathsf R_N^{-1}$. A further subsequence gives the limits. A word in the fields $\mathring O$ of
both schemes is a linear combination of words of one scheme with converging coefficients.
$\square$

For the charged bilinears and the currents the mean is zero, by charge and by parity, and the
relation holds for $O$ itself. For the four neutral bilinears the two sides differ by the numbers
$\omega(O^{(i)}(v;f))$ and $\omega(O^{(1)}(\mathsf R^{(i)}v;f))$, which converge but depend on the
grids.

## 6. What this gives and what it does not

* **One trajectory.** A bare trajectory fitted in one scheme is admissible in each other scheme.
  The limits of words in raw fields with common coefficients, their reflection positivity and
  their symmetries are properties of the sequence of microscopic integrals, and not of $L,J,h$ and
  the placements.
* **D03.2.2, D04.2, D10.2.** These ask for fields of each dimension on the common trajectory. The
  present method uses a smoother block column and more derivatives when the dimension grows.
  Theorem 2 removes one obstruction: the bare trajectory need not change with the scheme.

It does not give the following.

* Fields of dimension above four. The packets are stated for four convolutions, six derivatives
  and $J\ge6$. The theorems apply to another scheme once the packets are proved for it.
* What the gates ask beyond that. D03.2.2 asks for coincident extensions "in one fixed
  renormalization scheme", D04.2 for the compatibility of overlapping source lists, D10.2 for a
  fixed scale. If the scheme changes with the dimension, one has to identify the lower fields and
  their products at coinciding points between the schemes. Proposition 1 does this for bilinears
  and currents at separated points only.
* Two trajectories, each fitted in its own scheme at a fixed target, or independence of the target
  $x_*$, of the subsequence, of the collar, or of the microscopic action.
* A word that contains fields of dimension four of two schemes, or auxiliary slots of two schemes.
* The values of the matrices $\mathsf R$.

## 7. Finite check

    python3 -I -B -W error check_overlap_scheme_change_dec25.py

The [checker](check_overlap_scheme_change_dec25.py) tests finite statements only.

* A Gaussian block step in one dimension, with sides 3 and 9, on two tori: equal readings at a
  common antiperiodic momentum, and scalars per site that differ by exponentially small numbers.
  The formula for the step is compared with a Schur complement and determinants in position space.
* The error in (16) against $r_\sigma$ and against (12), with $\log\log x$ between 90 and 140, and
  a failure of the first at 20. The comparison (14) of the thresholds at $x$ between $10^{40}$ and
  $10^{60}$, without the constants $C$ and $r_0^1$, and its limit for large $x$.
* The numbers of depth classes: the quotient $a_0^2/a_0^1$ has one value on a residue class, and
  in five examples $k_2/\gcd(k_1,k_2)$ values in all.
* A model of the sum of the errors $d_j$ from the bare end, which grows with the depth, and of the
  sum since the last reading, which stays below a fixed small fraction of $x_j$. The step from (7)
  to (15).
* For Proposition 1: the bound of $\mathsf R$ by two Gram matrices, the failure of the uncentered
  relation in a model where each grid is one random number for each field, and the independence of
  the six bilinears and of the 24 currents from two-particle amplitudes.

It does not test Lemma 1 for the actual integral, or any estimate of the packets. The value 90
shows that $X$ is very large.

## 8. Review

An agent of the author's model family read the note and the checker twice. This is an AI review by
the same family. It read the cited packets where the proofs use them, and it did not check the
November inputs.

In the first version it found no fatal error in Theorem 1, and the following defects.

* Proposition 1 was stated without the means. This is false for the four neutral bilinears, whose
  scalars of degree one depend on the grid of the scheme.
* In Lemma 3 the scalars with one label were said to vanish. They are now bounded.
* The reference $x^2$ was said not to depend on the depth. It takes several values, and §5 now
  selects a residue class.
* The title and the introduction claimed more than Theorem 2, and mixed words were not excluded.
* The comparison of the finite histories on two tori was cited from a packet that does not contain
  it. It is tree §4.
* It was not said that the constants in (7) are independent of $x$. The paragraph "The constants"
  was added.
* A power of $h$ was wrong, and the definition of a scheme did not name the column power, the
  derivatives and the moments.

In the second reading it accepts the lemmas and theorems and asks for changes that touch no
estimate: the numerical factors of the raw stencils and the choice of the plane in Proposition 1,
the condition $s\ge s_1$ in (12), the wording at several places, and four changes of the checker.
In the earlier checker one test compared a partition function with itself. It is replaced by the
comparison with position space. These changes were made after its report, and the agent has not
read them again.

The present checker was changed in 36 places, one at a time, and 31 changes were caught. The
others are a sharper bound that is also true, a slope for which (14) also holds, a mean that
cancels, a second random number that is not needed, and a Gram matrix for which the bound of
$\mathsf R$ has room.

A reading by another model family is needed. It should start with Lemma 1, the paragraph "The
constants" in §3 and the stopping argument in §4.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
