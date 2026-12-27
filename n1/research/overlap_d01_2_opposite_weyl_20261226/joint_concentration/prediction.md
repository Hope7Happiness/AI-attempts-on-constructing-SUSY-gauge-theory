# A frequency packing condition on simultaneous spatial coherence

Use the [same physical data, constants and input pins](README.md) and [estimates (1)–(6)](conditioning.md). Unless otherwise stated one may use **either** the two original arrays **or** both conditional means of (5) for the geometric test. The spectrum always belongs to the original $D$. In particular it is never recomputed on conditional mean links. No regularity of its eigenspaces as functions of the links is required.

## 1. Conditioning through a rank change

Let $r_0$ be the fixed dimension of vectorized output matrices. Use Cone's even weights $b_c=b_N(x_c)$, supported through $R=C_P\log\ell$ with plateau through $R/2$. All heights in the following block operators have $b_c\ne0$. In R4 notation use
$$
 L_c=I\otimes F E_c F^\dagger,\qquad
 R_c=(Z^\dagger E_c Z)^T\otimes I,\qquad
 D_c=(b_c^2/q)(L_c:R_c).
$$
The commuting positive parallel sum has eigenvalue $uv/(u+v)$ for $u+v>0$, zero otherwise. Write $S=\oplus S_c$ with $S_c=\sqrt{D_c}$ on the full output space, including null directions. Denote by $U,W,V(t)$ the sums with coefficients $1,w_c,\cos(t x_c)-1$ respectively and let $M=(U,\ell^P V(\cdot))$ with normalized time measure on $[-\tau_*,\tau_*]$. R4 (9) equals
$$
 \mathcal R(w)= W S\,(I+(MS)^\dagger MS)^{-1} S W^\dagger.         \tag{7}
$$
Indeed restricted to the support, conjugating the R4 normal matrix by $S$ gives precisely the middle matrix before inversion. Outside the support the displayed outer factors vanish. In particular $\sum_c\|S_c\|^2\le C W_N$ by the row bound. Use bars to denote the calculation with the conditional means. For $\Delta_S^2=\sum_c\|S_c-\bar S_c\|^2$,
$$
 \mathbb E_0\Delta_S^2\le C W_N (a R/q)^2\rho^2.                   \tag{8}
$$
To see this, write $\sqrt{L_c:R_c}$ on the tensor eigenbasis as $f(\sqrt{L_c},\sqrt{R_c})$ with $f(v,z)=vz/\sqrt{v^2+z^2}$, extended by zero. In either nonnegative argument the Lipschitz constant is one including the origin. Change one end at a time. In the fixed other eigenspaces use the Hilbert–Schmidt inequality for a scalar Lipschitz function on two Hermitian matrices, proved by expressing both differences in the left and right eigenbases. To pass from a rectangular array $B$ to $\sqrt{BB^\dagger}$ apply the same argument with scalar absolute value to the two Hermitian dilations with blocks $B,B^\dagger$. The squared cost is at most $2\|B-B'\|^2$. The result, with a constant for the output dimensions, is bounded after squaring by $C q^{-1}(\|\dot F E_c\|^2+\|E_c\dot Z\|^2)$. Apply (5) with $u=aR$. In particular no negative power of a small output eigenvalue enters.

One has the following full-law reduction, uniform even over adaptive phases,
$$
 \mathbb E_0\sup_{|w_c|\le1}
  \big|\operatorname{Tr}\mathcal R(w)-
             \operatorname{Tr}\overline{\mathcal R}(w)\big|
 \le C W_N(1+\ell^P\sqrt{W_N})(a R/q)\rho .                        \tag{9}
$$
For any choice of $w$ the trace in (7) is the minimum over linear maps $B$ from the observation space to the output of
$$
                \|(W-BM)S\|^2+\|B\|_{\rm HS}^2 .                 \tag{10}
$$
Use Hilbert–Schmidt maps, including the time part. Complete the square with minimizer $WS(MS)^\dagger(I+MS(MS)^\dagger)^{-1}$. Only a finite-dimensional observation span is involved. The zero candidate gives a root bound $C\sqrt{W_N}$ and the same bound on the minimizer norm. Evaluate the barred minimum at the unbarred minimizer. By the triangle inequality for the root cost, its increase is at most $C(1+\ell^P\sqrt{W_N})\Delta_S$, since the coefficients in $V$ have modulus at most two. Reverse the comparison, then multiply by the sum of the root bounds and apply (8). This proves (9). It does not justify exchanging conditional expectation with the nonlinear predictor. It proves the error estimate instead.

## 2. A test using only unsigned spectral projections and box rows

Write $F,Z$ temporarily for the choice of arrays being tested. Use (2)–(4) also for the means by (3). For each height in the list form the two ratios
$$
 r_c^F=\frac{\|F E_c\|^2}{\sum_Q\|F_Q E_c\|^2},\qquad
 r_c^Z=\frac{\|E_c Z\|^2}{\sum_Q\|E_c Z_Q\|^2}.
$$
A zero denominator gives ratio zero, as the numerator vanishes. The ratios compare a coherent sum with the sum of the squares of its actual pieces. They are at most the number of boxes. Fix $0<\sigma<2$. Call a height active if **both** ratios exceed $\rho^{-2+\sigma}$. All remaining heights satisfy
$$
  \mathbb E_0\sum_{c\ {\rm inactive}}\operatorname{Tr} D_c
           \le C W_N(aR/q)^2\rho^\sigma .                          \tag{11}
$$
Indeed $D_c$ is bounded above by each of $L_c/q,R_c/q$. Use the end with small ratio **on that draw and that height**, then sum (4). No product of two expectations occurs. The same estimate holds if the active test instead requires the geometric mean of the two ratios to exceed the threshold, by the geometric mean of the two trace bounds and Cauchy–Schwarz across heights and draws. These are two alternative tests with different active sets.

Here are explicit constants for a sufficient condition. Fix any integer $m\ge1$, set
$$
 M_0=2m+1,\quad s=b+3,\quad T=s(M_0-1)+2,\quad P=T+2,\quad B=T+b+3,\qquad
 A>4(T+b+5)\max(1,1/\sigma),\quad \rho=\ell^{-A}.
$$
Use this fixed $P$ in Cone and (7), and choose the constant in $R$ as there. Work after $a\ll \rho$ and with $C_L\rho<\Delta$. Take a sufficiently large fixed $H$ as in §3. We allow an additional increase for fixed $d$ as in §5. Define $\mathcal C_N$ to be the following **crowding** event. There exists an interval of length $H$ containing $m+1$ active values of $x_c$ with all mutual distances greater than $\ell^{-B}$. No count of multiplicities enters. This event is Borel by listing the finite heights. The only unpaid condition for this test is
$$
         \boxed{\quad W_N\,\mathbb P_0(\mathcal C_N)\le C
                           \quad\text{for all retained }N .\quad}  \tag{12}
$$
It involves no spectral phases or signed propagator. It is a joint ordinary probability of a finite test. If desired restrict (12) to $\mathcal B^c$ of R5 (1), using only the vacuum case of that bound and $W_N\le C\ell^b$. No statement about typicality of the other events follows from R5. With no R5 input use (12) on the full law.

**Conclusion.** For the original predictor, for the class $\mathcal W$ of R4 (20), one has
$$
 \boxed{\displaystyle
 \mathbb E_0\sup_{w\in\mathcal W}\operatorname{Tr}\mathcal R(w)
               \le C\big(1+W_N\,\mathbb P_0(\mathcal C_N)\big).}    \tag{13}
$$
Here $\mathcal W$ consists of deterministic smooth compactly supported profiles on $[0,\infty)$ constant near zero with $\sup(|w|+|xw'|)\le1$. In particular (12) suffices even with the supremum taken inside, which implies (20). Use a countable dense set in the uniform norm for measurability, or take the closure of the finite sampled tests. The bound is uniform for each fixed pair of output sets. Use the criterion on the finite sets needed for the separated pullback in R4 when drawing its convergence conclusion.

The probability uses the ordinary law before any insertion. A failure of (12) does not imply failure of (20). In particular different active directions might already be orthogonal in the output or be resolved by the time Gram. No assumption is made that (12) follows from generic simplicity of the spectrum.

## 3. Interpolation at close and repeated frequencies

The packing argument allows arbitrarily small gaps. Let $X\subset[-R,R]$ be finite, symmetric and include zero. Assume every interval of length $H$ contains at most $M_0$ points of $X$. Take an even smooth $g$ on the line with $\|g^{(r)}\|_\infty\le C_r\ell^{sr}$ through order $M_0-1$. Then there is an even function
$$
 p(x)=\int_{-\tau_*}^{\tau_*} h(t)\cos(tx)\,d\nu(t),
 \qquad p=g\ \text{on the set},\qquad
 \|h\|_{L^2(\nu)}+\sup_x(|p(x)|+|p'(x)|)\le C\ell^T,                \tag{14}
$$
where $\nu$ is normalized Lebesgue measure. For a bound stated only on the positive half we use twice that bound plus one to include the origin.

Here is a direct proof. Color it into at most $M_0$ lists of spacing at least $H$ by taking every $M_0$-th point in order. The total length of the list is $O_{M_0,H}(1+R)$. Form groups of consecutive points with adjacent gaps less than $\eta=1/(100M_0)$. Each group has at most $M_0$ members and diameter below $1/100$ for $H\ge1$. We construct a function for one group with leftmost point $z$, zero on the other groups.

Set $\lambda=\min(1,\tau_*)/(32M_0)$. For each color list of **far** points $|x-z|\ge H/3$, adjoin $z$ and interpolate the data one at $z$, zero at those far points, by translates of $k(x)=(\sin(\lambda x)/(\lambda x))^2$ extended at zero. The list has spacing at least $H/3$. Off-diagonal row sums are at most $2\sum_{j\ge1}(3/(\lambda H j))^2$. Take $H\ge100/\lambda$ so these are below $1/100$. Thus the coefficients differ in maximum norm from the data by less than $1/90$ by the geometric series. On the entire interval of the group the translate at $z$ is within $1/100$ of one, and the other kernels sum in modulus to less than $1/50$ by the same estimate with $H/4$. Each resulting factor is bounded away from zero there. Its global derivatives of every fixed order are bounded independently of list length: the corresponding derivatives of $k$ are $O_{\lambda,r}((1+|x|)^{-2})$ and the centers are separated. Its Fourier transform in the convention of (14) before symmetrization is a translated-phase sum of triangular densities supported in $[-2\lambda,2\lambda]$, of $L^1$ and $L^2$ norm at most $C(1+R)$ on Lebesgue measure. In fact the $L^1$ bound can be made constant by solving in column sum norm as well: the kernel matrix is symmetric, so the coefficient vector has $\ell^1$ norm at most $100/99$. This gives constant $L^1$ and $L^2$ bounds.

The remaining points outside this group with $|x-z|<H/3$ number at most $M_0$. For each such $u$ multiply by $\sin(\lambda'(x-u))$ with $\lambda'=\min(\lambda,1/(4H))$. These factors have absolute value bounded below on the group interval by a positive constant depending on the fixed parameters, since they are at least $\eta$ from their zero there in the argument $x$ and have no other nearby zero. Denote the resulting product by $G$. Take all $M_0$ far factors, using $k(x-z)$ on an empty color, so that there is always a Fourier density. By convolution, $G$ has a Fourier density of bounded $L^1,L^2$ norms supported through $3M_0\lambda$, and bounded derivatives of fixed orders. Its reciprocal has bounded derivatives on the group interval.

On that interval put $v=\sin(\lambda(x-z))$ and interpolate $g/G$ in $v$ by the polynomial of degree at most the group size minus one. The change of variable has uniformly bounded inverse derivatives there. The order-$r$ Newton coefficient is bounded by $C\ell^{sr}$ by the divided-difference formula (apply the repeated mean value theorem to the real and imaginary parts). No lower bound on a gap inside the group enters. One point needs only the value. Each Newton basis product in $v$ is the Fourier transform of a discrete measure of variation at most $2^{M_0}$ supported through $M_0\lambda$. Multiplying back by $G$ gives the interpolant on this group and zero on every other one. Sum over groups, symmetrize by $x\mapsto-x$ and convert Lebesgue measure to $\nu$. The Fourier support is contained in $[-4M_0\lambda,4M_0\lambda]$, and the $L^2$ cost is $C(1+R)\ell^{s(M_0-1)}\le C\ell^T$. The value and derivative bounds follow by Cauchy–Schwarz. This proves (14).

## 4. Paying for every profile on the complement

On $\mathcal C_N^c$ select a maximal $\ell^{-B}$-separated subset of the active heights in physical units, with the strict separation convention in §2. A greedy scan suffices. Every active point is within $\ell^{-B}$ of one selected point. The selected set has at most $m$ points in any interval of length $H$. Adjoin zero and reflect, so the bound is $M_0=2m+1$. We use (14) with this multiplicity and the constants of §2.

For $w\in\mathcal W$ first extend evenly and multiply by an even smooth cutoff zero for $|x|\le1/(4\ell)$ and one for $|x|\ge1/(2\ell)$, scaled from a fixed shape in $[0,1]$. The product has Lipschitz constant $C\ell$ by the logarithmic derivative bound. Smooth by a compactly supported even probability mollifier of radius $\ell^{-s}$. This gives an even $g$ with $g(0)=0$, $\sup|g|\le1$ and $\sup |g^{(r)}|\le C_r\ell^{sr}$. The error relative to $w$ on $x\ge1/\ell$ is at most $C\ell^{1-s}$. There is no uniform approximation statement below that threshold. On the selected set apply (14), including zero. At all active heights
$$
 |p(x_c)-g(x_c)|\le C\ell^{T-B}
$$
by the two derivative bounds. In particular $|p|$ is bounded by a fixed constant on the active set including its very low part. Its global cost on the inactive set may grow as $\ell^T$.

Take $B$ in (10) (the linear map, as distinct from the exponent in §2) to have zero total coefficient and time kernel $\ell^{-P}h(t)I$. Indeed $\int h\,d\nu=p(0)=0$, so $BM$ has coefficients $p(x_c)I$. Its squared fitting penalty is at most $C\ell^{2T-2P}$. The remaining cost of (10) is $\sum_c|w_c-p(x_c)|^2\operatorname{Tr}D_c$. In the three portions, the following bounds hold uniformly over $w$ before taking expectations.

1. Active and $x_c\ge1/\ell$ cost $C W_N(\ell^{2-2s}+\ell^{2T-2B})$.
2. All active heights below $1/\ell$ cost $C e$ on original arrays. Indeed $k_c^2\ge3\ell^2/(4a^2)$ so their total trace is at most $C(a/(q\ell))^2 e$. On the barred experiment use $\bar e$ defined with the two means and the same $K$. Its expectation is at most $\mathbb E_0 e$ by conditional Jensen since $E_c$ is frozen.
3. Inactive heights cost $C\ell^{2T}\sum_{\rm inactive}\operatorname{Tr}D_c$. Their integrated cost is $O(\ell^{2T+b+2-A\sigma}R^2)$ by (11).

The first and third prices tend to zero and the second is integrable uniformly. This accounts for every mask in (13), even on the transition between the lowest and the other heights. We used the near-zero mass estimate at the **response** scale only for the part of the trace explicitly identified in item 2. On the crowding event use $C W_N$ by (7). For the barred test pass back to the original experiment by (9), at extra cost at most $C\ell^{b+1-A}(1+\ell^{P+b/2})R=o(1)$. Finitely many earlier onsets cost a fixed constant by (7). This proves (13).

A sharp version is available if the active list itself, **without** clustering, has at most $m$ members per interval of length $H$ and has mutual distances at least $\ell^{-s}$ on that list augmented by zero. Let $\mathcal C'_N$ be failure of either condition. For arbitrary $|w_c|\le1$ put disjoint even pairs of smooth bumps of radius $\ell^{-s}/3$ at the active points and their reflections, with the specified values at their centers. Then $g(0)=0$ and the same derivative bounds hold. Repeat (14) and item 3 with zero active error. This proves
$$
 W_N\mathbb E_0 h_N
 \le C W_N\mathbb P_0(\mathcal C'_N)+
 C\big[\ell^{2T-2P}+\ell^{2T+b+2-A\sigma}R^2+
     \ell^{b+1-A}(1+\ell^{P+b/2})R\big] .                          \tag{15}
$$
The last price is needed only for conditioning. In particular a bound $O(1/W_N)$ on this probability gives R4 (14). The small remainder on the good set relies on the separation **from zero as well**. There is no inference that it holds with high probability. For example, a nonvanishing limiting unfiltered first absolute moment would force a non-negligible weighted bad probability by (15), R4 (13) and the R4 plateau comparison (6). Neither (13) nor (15) requires using (9) on adaptively chosen gauge restrictions beyond its absolute expectation bound.

## 5. Adversarial tests and scope

**Actual supports with many coherent heights.** Use the flat histories in R4 Axial §§1–2, under exactly the axial support and $\tau_*$ choices there. Take the two separated full planes in its formula (16), with all colors and spin entries. Write $m_{\rm plane}$ for Axial's retained side, distinct from the packing parameter $m$. At fixed $d$, choose $\epsilon>0$ as there outside the exceptional countable set. At every fixed axial integer $l$ the charged height is $c_l=|\sin((2\pi l-\epsilon)/(2n))|$, its multiplicity is fixed, and each full projection norm squared is at least $c(l)\,a Z_w$ with $c(l)>0$. Indeed Axial gives $Z_w r_M(k_l)^8/n$ per spin and the sine quotient tends in modulus to a nonzero number for fixed $l$. Use $l$ for an axial momentum label, distinct from the cutoff variable $\ell$. For the cell denominator, a normalized plane wave has site norm $n^{-2}$. By (3) of [conditioning](conditioning.md) each cell's output amplitude on it is at most
$C a^{5/2}\sqrt{Z_w}\,n^{-2}(\rho/a)^4\le C_d\sqrt{a Z_w}\rho^4$.
Summing the squared norms over cells and the fixed multiplicity costs at most $C a Z_w\rho^4$. Both ratios are therefore at least $c(l)\rho^{-4}$. This calculation uses the original rows, not the means.

Use $l=0,\ldots,m$ for the parameter $m$ in §2. All these heights are eventually in the plateau. Their physical values tend to the distinct numbers $|2\pi l-\epsilon|/(2d)$. We may and do take $H$ also larger than $2\pi(m+1)/d$. Hence they force crowding, despite the two fitted ends, their separation and the short Fourier measurements. The configurations themselves have $p_0>0$ at each fixed cutoff. Positive-probability neighborhoods for the **crowding** assertion require care if a multiple eigenvalue splits. In this example one can use the unsplit heights for the exact calculation above. A joint lower bound on both ends of a parent eigenspace does not in general pass to one child. We give the justification here.

At a fixed selected height the nonzero cross $F E_{c_l}K Z$ has norm bounded below by $c(l)\,a Z_w k_{c_l}$ from Axial (16), since the two charge terms are orthogonal and $\cot(k_l/2)$ has modulus $k_{c_l}$. Choose a small isolating interval and then sufficiently small open neighborhoods **at each cutoff** as in Axial §1, preserving a fixed fraction of this cross for the interval, with $k_c\le2 k_{c_l}$ there. The interval projection varies continuously and so does the full inverse where used. Actual tags are chosen on the unchanged weak branch. The number of distinct child heights is bounded by the parent rank. Some child thus has a product of its two projected norms at least $c'(l)a Z_w$. Since each norm squared is at most $C a Z_w$, both child norms squared have the required lower bounds. The localized denominator bound for the parent persists in a possibly smaller neighborhood by continuity, and each child's denominator is no larger by positivity. The isolating intervals can preserve the required mutual distances and interval length. Intersect the finitely many neighborhoods. The R4 support argument gives positive joint probability at each such cutoff. Thus deterministic noncrowding on the full support is false. These neighborhoods can be in R5's translated-copy event. This example supplies **no** bound below on their integrated weight as the spacing goes to zero and no counterexample on $\mathcal B^c$.

**Why the shortcut of averaging separately is inadequate.** At finite dimension the parallel sum of two scalar endpoint energies is zero for $(1,0)$ and $(0,1)$ and is $1/4$ for their mean $(1/2,1/2)$. A law supported equally on $(1,1)$ and $(0,0)$ has the same two marginals and gives mean parallel sum $1/4$ instead of zero. This is an algebra test only. In the physical reduction the ranks can rotate and changes in both projected arrays are estimated together by (5) and (8). A direct commutation of a predictor with conditional expectation, or the replacement of its shared history by independent copies, has no such justification. Reflection of one endpoint alone also does not give a positive measure of partial spectral matches. The use of positivity in (1) concerns completed lines, before dropping any rank contribution. No finite-regulator physical reflection inequality for the split propagator is assumed.

**What remains.** The conditional trace reduction (9), the inactive estimate (11), and the explicit prices on the noncrowded sector apply on the given law with the upstream hypotheses. The unproved ordinary probability (12) tests local packing after a particular spatial coherence threshold. It could fail even when the desired trace is bounded. The criterion is useful only if one can control that event or the trace on its part not already paid. No deterministic per-draw resolution of all aliases, positive-mass continuation, or change of physical window has been used.


## 6. A finite family without resolving a single eigenvalue

Here is a second sufficient test for (20), useful if individual multiplicities or near collisions are hard to access. It uses only rows, their spatial boxes and **positive polynomials of the half overlap**. It has no inverse or division by a random variable. In particular it ignores a height cluster with arbitrarily many weak but coherent rows when its whole signal at one end lies below the stated threshold. Neither formulation needs a bound on the number of microscopic modes per cluster.

With the constants of §2, put $h_*= \ell^{-B}$, $J=B+2T+4$, and choose an integer $S>J+b+A(2-\sigma)+2$. At the deterministic centers $z_i=i h_*$ for $i=0,\ldots,\lceil R/h_*\rceil$ let
$$
 \phi_i(x)=(1-|x-z_i|/h_*)_+,\quad
 Y=2D^\dagger D-I,\quad
 f_i(\theta)=\phi_i(|\cos(\theta/2)|/a).
$$
The nonnegative tents sum to one on $[0,R]$, to at most one elsewhere. The functions $f_i$ are even and $2\pi$-periodic, of Lipschitz constant at most $(2a h_*)^{-1}$. Let $n_*=\lceil a^{-1}\ell^{B+S}\rceil$. Convolve each $f_i$ on the circle with the same probability kernel proportional to
$$
               \left(\frac{\sin(n_* t/2)}{\sin(t/2)}\right)^4 .
$$
The result is a polynomial $P_i(\cos\theta)$ of degree at most $2n_*-2$ by the finite geometric sum and evenness. All these polynomials are nonnegative on $[-1,1]$ with sum at most one. The normalizing integral is bounded below by $c n_*^3$ by restricting to $|t|\le1/n_*$. The numerator of its first absolute angular moment is bounded by $C n_*^2$ by integrating $|t|\min(n_*^4,C|t|^{-4})$ through $\pi$. Thus
$$
       \|P_i(Y)-\phi_i(|D|/a)\|_{\rm op}\le C\ell^{-S}.            \tag{16}
$$
This exact construction has cutoff-dependent degree and no fixed physical range claim.

For the choice of arrays in §2 form, for example at the left end,
$$
 U_i^F=q^{-1}\operatorname{Tr} F P_i(Y) F^\dagger,\qquad
 V_i^F=q^{-1}\sum_Q\operatorname{Tr} F_Q P_i(Y) F_Q^\dagger ,
$$
and use $Z^\dagger$ in place of $F$ on the right. These are bounded by $C W_N$ and have no dependence on a trial mask. Call center $i$ selected when **both** ends satisfy
$$
                U_i>\rho^{-2+\sigma} V_i+\ell^{-J}.               \tag{17}
$$
Let $\mathcal D_N$ mean that some interval of length $H$ contains $m+1$ selected centers at pairwise distances greater than $2h_*$. A sufficient condition for (20) involving just $O(1+R\ell^B)$ polynomial tests per array is
$$
 \boxed{\quad W_N\mathbb P_0(\mathcal D_N)\le C.\quad}              \tag{18}
$$
In fact (13) holds with $\mathcal D_N$ in place of $\mathcal C_N$. Nothing here asserts logical equivalence of these two events. The simpler test dropping the term with $V_i$ on the right of (17) also suffices, since it only enlarges the event.

To prove this, temporarily replace the polynomials by the exact tents in the definitions of $U_i,V_i$, denoting the resulting numbers by $u_i,v_i$. Each change is at most $C W_N\ell^{-S}$ by (16), including the sum over spatial boxes by orthogonality on the input. On an unselected center, for at least one of the two ends
$$
        u_i\le \rho^{-2+\sigma}v_i+C\ell^{-J}.
$$
In the residual term of (10) split each $\operatorname{Tr}D_c$ into pieces $\phi_i(x_c)\operatorname{Tr}D_c$. For one center their sum is at most $C u_i$ at **either** end by domination. The sum of all $v_i$ has expectation at most $C W_N (a(R+2h_*)/q)^2\rho^2$ by (4) and the sum of the exact tents, after $a(R+2h_*)<1/2$. Thus the integrated price of the unselected pieces, even multiplied by the squared global interpolation cost, is bounded by
$$
 C\ell^{2T}\left[W_N(a(R+2h_*)/q)^2\rho^\sigma+
                    (1+R\ell^B)\ell^{-J}\right]=o(1).
$$
On $\mathcal D_N^c$ use a maximal subset of the selected centers of mutual distances greater than $2h_*$. Every height in a selected piece is within $3h_*$ of one of these representatives. Use §3 up to $R+h_*$, adjoining zero only once. The very same derivative estimates then give the two active prices of §4 with a fixed extra factor. All splits are of nonnegative costs **after** fitting the same function to both ends and every height. This proves the assertion by (9)–(10) and the zero trial on $\mathcal D_N$. In particular it works with the actual unaveraged rows and no wall hypothesis. With R5 its sole remaining probability can again be restricted to $\mathcal B^c$ as in §2.

The axial support warning also applies here. For each of the $m+1$ fixed heights in §5 choose the nearest deterministic center. Its tent is at least $1/2$ there. For fixed physical height bound on the flat array the number of plane waves in that bound is bounded uniformly in $N$. Indeed the free half-overlap symbol has its unique zero at effective momentum zero modulo $2\pi$ and is comparable to momentum length there. Consequently only a bounded set of the shifted integer labels can occur. Thus $u_i$ at both ends is at least $c(l)W_N$ and $v_i\le C(l)W_N\rho^4$ by the same site estimate. For this example choose $b$ also large enough for $W_N^{-1}\le C\ell^b$, possible by Cone (2). Then $J>b$. Equations (16)–(17) show strict selection on these arrays for large $N$, with the required separations. On the weak branches the polynomial readings at fixed cutoff are continuous, or one can use the unchanged-branch neighborhoods of §5. This test on the original rows fails deterministic noncrowding on positive-probability sets as well. Again it says nothing adverse about the **integrated** (18).

The new unpaid quantity can thus be taken as the probability in (18) for finitely many bounded positive marked traces at each cutoff, retaining the original auxiliary rows and the full common microscopic history. In particular it cannot be inferred from convergence of moments at any one fixed polynomial degree.

## 7. What is paid at polynomial precision

The spatial and wall reductions imply a quantitative stability statement for the **events themselves**. This also explains how strong the spatial test is. Write $\mathcal D_N(t)$ for §6 with threshold $t\ell^{-J}$ in (17), and $\mathcal U_N(t)$ for that test omitting $V_i$ altogether. A bar means using both conditional means. There is an event $\mathcal E_N$ with
$$
 W_N\mathbb P_0(\mathcal E_N)=o(1)
$$
outside which, for all sufficiently large $N$,
$$
 \mathcal U_N(2)\ \subset\ \overline{\mathcal D}_N(1)\
 \subset\ \overline{\mathcal U}_N(1)\ \subset\ \mathcal D_N(1/2)\
 \subset\ \mathcal U_N(1/2),                                      \tag{19}
$$
also with every bar interchanged. In fact the inclusions hold on the level of qualifying centers. No assertion about an exact threshold without slack is needed.

To see this, use the **exact** tents first. By (4), also for the conditional means,
$$
 \mathbb E_0\sum_{i,\ {\rm ends}}(v_i+\bar v_i)
                  \le C W_N \ell^2 (R+2h_*)^2\rho^2.
$$
For $u_i$ use the difference of the squared norms of $q^{-1/2} F \sqrt{\phi_i(|D|/a)}$ and its conditional mean, and likewise for the other end. The sum of squares over the indices is at most $C W_N$ on each draw. By (5) the expected sum of squares of the differences is at most $C W_N\ell^2 (R+2h_*)^2\rho^2$. Thus
$$
 \mathbb E_0\sum_{i,\ {\rm ends}}|u_i-\bar u_i|
                  \le C W_N \ell(R+2h_*)\rho .
$$
Take the event where either the first **random sum** times $\rho^{-2+\sigma}$ or the second random sum exceeds $\ell^{-J}/16$. Its probability times $W_N$ is bounded by
$$
 C\left[\ell^{2b+J+2-A\sigma}(R+2h_*)^2+
         \ell^{2b+J+1-A}(R+2h_*)\right]=o(1)
$$
by $J=3T+b+7$ and the choice of $A$. For all polynomial readings the additional error at **each** center in (17) is uniformly $o(\ell^{-J})$ by the choice of $S$. This proves (19). Without the wall hypotheses the same comparison between $\mathcal U_N(2),\mathcal D_N(1),\mathcal U_N(1)$ on original arrays follows from the first sum alone. In particular box screening cannot by itself pay the probability of many simultaneously visible bands away from the threshold. This is a limitation of the proposed test, even though it suffices to control the price of the discarded part.
