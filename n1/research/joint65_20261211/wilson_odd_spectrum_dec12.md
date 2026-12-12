# Transfer spectra of spatial sums of odd Wilson operators

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **4e13758411b0e111875feb77b2c05c567aabdb09**.
[All periods](wilson_all_periods_dec12.md) **4d01fefe00c6e817c8ac07ce44c0dd16299f33eb**.
[Ordered slice](wilson_slice_limit_dec12.md) **9e455e2e567f9afe4a45af68665d32a9b0cc72b0**.
[Spacetime calculation](wilson_patch_limit_dec12.md) **871e55e5485584950c62382a0ef690c997978b81**.

## 1. The two thermal weights

Take [the original signed Wilson measure on every period](wilson_all_periods_dec12.md)
in the domain of (1)–(2) there, $\beta\to\infty$. Use
$L=K^{1/2}$ for the kinetic square root, $B=vF$ for spatial
weight times Fock density, $G=B^{1/2}L$, $T=G^\dagger G$ and
$T'=GG^\dagger$. Use the paired physical eigenbases of
[mixed moments §1](wilson_mixed_moments_dec12.md),
$v_i$ for $T$ and $Gv_i/\sqrt{\tau_i}$ for $T'$ at eigenvalue
$\tau_i>0$. Write $w_i=\tau_i^N/Z_1$ for the thermal weights.

Consider a gauge-invariant **odd** spatial differential
expression $W_x$ at each spatial site $x$. Use [mixed moments
§5](wilson_mixed_moments_dec12.md), including exponentially
summable walks. More precisely at length $h$ the total absolute
coefficient bound is $C e^{-\eta h}$ for some $\eta>0$,
the support is within periodic distance $C(1+h)$ of $x$,
and the number of derivatives, scaled faces, canonical rows,
path products and open matrix indices is bounded. Use
gauge-invariant length pieces (or average them by the site
gauge action before use). There is an odd number of canonical
rows in each term. For complex coefficients $f_x$ with
$\sum_{x\ \mathrm{sites}}|f_x|^2\le1$, write

$$
 W(f)=\sum_{x\ \mathrm{sites}} f_x W_x,\qquad
 R(f)= B^{1/2}W(f)B^{-1/2},\qquad
 M(f)=L B W(f)L=G^\dagger R(f)G .
$$

Use $R_{ij}$ for entries in the $T'$ basis, $M_{ij}$ in
the $T$ basis. Thus $M_{ij}=\sqrt{\tau_i\tau_j}R_{ij}$.
On $(0,\infty)$ form the positive measure

$$
 \mu_R=\sum_{i,j\ \mathrm{states}}(w_i+w_j)|R_{ij}|^2
                                    \delta_{\tau_j/\tau_i},           \tag{1}
$$

with $\delta_r$ the unit point mass at $r$. Write
$\|R\|_+^2$ for its total mass. Both orders of the adjoint
product occur. We will prove a uniform bound on this mass
and the following spectral comparison using only fixed
differential words.

Take $W^{(0)}=W$ and construct successively at each site

$$
       W^{(k+1)}=B^{-1}\mathcal P(W^{(k)})B,\qquad
       R^{(k)}=B^{1/2}W^{(k)}(f)B^{-1/2}.                             \tag{2}
$$

Here $\mathcal P$ is the polynomial in left and right
Casimirs of [kinetic transport (7)](wilson_kinetic_transport_dec12.md)
with a sufficiently high fixed order at each step as specified
in §3. No spatial sum enters the order choice. Each fixed $k$
has bounds independent of $f,N,\beta,m$.

**Spectral comparison.** Suppose positive reference measures
$\nu$ (allowed to depend on $f,N,\beta,m$) have bounded mass
and common compact support in $(0,\infty)$. If for every fixed
integer $k\ge0$,

$$
             \|R^{(k)}\|_+^2-\int r^{2k}\,d\nu(r)\longrightarrow0,   \tag{3}
$$

then for every continuous $b$ on $[0,1]$,

$$
 \boxed{\displaystyle
 \int b\left(\frac{r}{1+r}\right)d(\mu_R-\nu)(r)
                            \longrightarrow0 .}                      \tag{4}
$$

Uniformity in (3) implies the corresponding uniformity in
(4). We prove (3) for the clover–gluino currents in the
separate sheet calculation. The input in (3) is an **equal-time
anticommutator**, accessible by the ordered slice theorem.
It requires no time-moment bound uniform in $k$.

## 2. Summing before taking a limit

Use $\Phi$ and $W^\sharp=B^{-1}W^\dagger B$ from the ordered
slice. Completeness gives

$$
 \begin{aligned}
 \|R(f)\|_+^2
 &=\operatorname{Tr}\frac{(T')^N}{Z_1}
                  (R(f)R(f)^\dagger+R(f)^\dagger R(f))\\
 &=\sum_{x,y\ \mathrm{sites}} f_x\overline{f_y}\,
                          \Phi(\{W_x,W_y^\sharp\}) .
 \end{aligned}                                                       \tag{5}
$$

The braces mean the anticommutator $UV+VU$. The trace is
understood as squared norms of the two actions on the thermal
vectors. At fixed cutoff the vectors are smooth and all
pairings converge by [mixed moments (7)–(10)](wilson_mixed_moments_dec12.md).
The full expression and its weighted adjoint preserve invariants,
so completeness here really sums over physical intermediate
states. For expansions of the last line one uses the unrestricted
products, before any projection between individual terms.

The operation $\sharp$ preserves exponential summability and
the radius bound. Indeed differentiating a path costs a fixed
polynomial in its length; the log derivative of $v$ adds
incident faces. Derivatives of $F$ and conjugation of canonical
rows use the convergent inverse spatial Wilson walks of
[mixed moments (8)–(9)](wilson_mixed_moments_dec12.md), starting
at an existing site or the differentiated bond. The same holds
for (2): the polynomial only uses bonds touched by the term,
adding a bounded number of derivatives with polynomial length
cost. All operations preserve parity and gauge covariance.
The order in (2) is applied separately to each length piece,
using a common Casimir list across a contracted term.
Untouched bonds cancel identically in that polynomial.

Disjoint length pieces of $W_x,W_y^\sharp$ anticommute, since
their bosonic parts act on disjoint links and both canonical
words are odd. Consequently the nonzero terms have combined
length at least $c\,{\rm dist}(x,y)-C$. By the mixed moment
product bound and exponential summation,

$$
 |\Phi(\{W_x,W_y^\sharp\})|\le C'e^{-c'{\rm dist}(x,y)},\qquad
                 \|R(f)\|_+^2\le C'' .                               \tag{6}
$$

For the last inequality sum over displacements and use
$\sum_{x\ \mathrm{sites}}|f_x f_{x+z}|\le1$ for each $z$.
If only terms of original length $h>H$ are used, one can
reserve $e^{-c'H}$ from the same estimate, reducing the
other exponent. This also holds for their images under any
fixed number of operations (2). Thus one may pass to the
limit in (5) by truncating lengths and displacements at
fixed large values and using local convergence at each
remaining displacement. This argument is specific to odd
expressions.

## 3. A bounded spectral multiplier identity

Take any fixed step of (2), writing $W_x$ for its input.
Cut the incoming walks at $H=\log\beta$. For the moment use
only these retained terms. Define on kinetic variables

$$
        E_x=L^{-1} W_x L - L\mathcal P(W_x)L^{-1},\qquad
        \rho=T^N/Z_1 .
$$

Choose the order of $\mathcal P$ so that

$$
 \|\rho^{1/2}E_x\|_{\rm HS}+\|E_x\rho^{1/2}\|_{\rm HS}
                  \le C\beta^{-2} .                                  \tag{7}
$$

Here $\rm HS$ is the Hilbert–Schmidt norm. The first estimate
is [kinetic transport (1)](wilson_kinetic_transport_dec12.md)
with $a=N/2$. For clarity, the second uses the **same polynomial**
and the identical error blocks. In the block from labels $l$
to $l'$ the scalar multiplying $W_x$ is
$\sqrt{\lambda'/\lambda}(\lambda/\lambda'-p(t',t))$ as in
(5) there. For maximum **input** label
$u\le\sqrt\beta\log\beta$ all output labels are at most
$u+C(1+\log\beta)$. Both sets are in the range of the
Bessel expansion (6) there. The same block Schur estimate
gives $C\beta^{b+c-r-1}(1+\log\beta)^{C_r}$ at expansion
order $r$, with $b,c$ independent of $r$. Above this band
the input version of (8) there follows from the two-sided
ratio bound with the larger label at most $u+C(1+\log\beta)$.
Multiply on the right by the input shell times $\rho^{1/2}$.
Its squared Hilbert–Schmidt norm is at most
$C(1+\log\beta)e^{-c u\log(1+u/\beta)}$ by [all periods
(1)](wilson_all_periods_dec12.md), using a union over the
term's bonds. This absorbs every fixed polynomial and the
ratio cost $(1+u/\beta)^{C\log\beta}$ as in the cited proof.
Sum over shells and paths. This proves (7) after increasing
$r$. Any prescribed larger fixed order is allowed.

On finite harmonic sums $E_x$ acts only within distance
$C(1+\log\beta)$ of $x$, since untouched link factors of $L$
cancel against their inverses. It is odd. At fixed cutoff
its harmonic shifts are bounded and the multiplier ratios
have at most polynomial growth in the labels by the adjacent
Bessel bounds. Thus both actions and their products preserve
smooth vectors. In particular disjoint $E_x,E_y^\dagger$
anticommute there. By (7), Cauchy–Schwarz and the displacement
sum of §2,

$$
 \operatorname{Tr}\rho\{E(f),E(f)^\dagger\}
        \le C(1+\log\beta)^3\beta^{-4},\qquad
           E(f)=\sum_{x\ \mathrm{sites}} f_x E_x .                    \tag{8}
$$

Return to the physical bases. With $M_1$ the insertion for
the successor of the retained terms, direct multiplication
gives

$$
 \begin{aligned}
 T E(f) T&=L B W(f) K B L-L B K\mathcal P(W(f)) B L\\
         &=M(f)T-T M_1(f).
 \end{aligned}                                                       \tag{9}
$$

Here $\mathcal P$ is taken linearly with the same order on
all inputs. The inverses in this equality cancel on smooth
harmonic coefficients; equivalently verify first on finite
harmonic sums for the interior identity and use the polynomial
growth just proved. No inverse of $T$ is applied to a thermal
vector.

Set $s_{ij}=\tau_j/(\tau_i+\tau_j)$. The entries of (9)
therefore obey

$$
 s_{ij}R_{ij}-(1-s_{ij})(R_1)_{ij}
       =\frac{\sqrt{\tau_i\tau_j}}{\tau_i+\tau_j}E(f)_{ij}.
$$

The factor is at most $1/2$. Remove the incoming cutoff on
both the input and its successor by (6), using the bounded
multipliers $s_{ij},1-s_{ij}$. Equation (8) yields at every
fixed step

$$
 \boxed{\displaystyle
 \sum_{i,j\ \mathrm{states}}(w_i+w_j)
   |s_{ij} R^{(k)}_{ij}-(1-s_{ij})R^{(k+1)}_{ij}|^2
                   \longrightarrow0 .}                              \tag{10}
$$

The unrestricted successor is defined by the full series
in (2), with the polynomial order just chosen. No estimate
on $E_x$ for unbounded walk lengths is needed.

## 4. Identifying the measure, including the endpoints

Push all measures to $[0,1]$ by $s=r/(1+r)$. Along any test
sequence extract a common weakly convergent subsequence for
$\nu$ and each $\mu_{R^{(k)}}$ by bounded mass (6) and a
diagonal choice. Denote the limits by $\nu_*$ and $\mu_k$.
Cauchy–Schwarz on the difference of squared moduli in (10)
against any bounded continuous test gives

$$
                    s^2\mu_k=(1-s)^2\mu_{k+1}.
$$

Thus $\mu_k$ has no atom at one for **every** $k$, since the
next step exists. On $[0,1)$ it follows that
$\mu_k=(s/(1-s))^{2k}\mu_0$, with the zeroth power one.
In particular there is no unaccounted mass escaping to one
in identifying any fixed moment.

Return to $r=s/(1-s)$. By (3) the even moments of $\mu_0$
and $\nu_*$ agree, including their masses. If $D>0$ bounds
the reference support from above, then for $d>D$,

$$
                \mu_0(r\ge d)\le (D/d)^{2k}\nu_*([0,1])
$$

for every $k$, using the total reference mass on the compact
$s$ interval. Thus the limiting $r$ measure is supported on
$[0,D]$. Polynomials in $r^2$ are dense among continuous
functions there by the homeomorphism $r\mapsto r^2$.
This identifies even a possible atom at zero and proves
$\mu_0=\nu_*$. The subsequence argument proves (4).

[Finite checks](check_wilson_odd_spectrum_dec12.py) cover the
two centerings, arbitrary noncommuting replacements, disjoint
odd terms, the bounded ratio and both endpoints.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
