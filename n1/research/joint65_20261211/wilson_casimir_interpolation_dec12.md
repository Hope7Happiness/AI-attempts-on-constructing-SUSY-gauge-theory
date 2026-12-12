# Exact kinetic transport on every Wilson spin band

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **f05edd12652ce05f09b14cd6e60ed7b399e4714e**.
The [thermal transport](wilson_kinetic_transport_dec12.md)
at blob `638320f46db1e1318213e67d8cd290322bcb3a58`
uses a small-spin expansion against a positive fraction of a
neutral thermal period. Here the multiplier on the **output**
can depend on its electric labels. This gives an exact identity
without such a thermal fraction, including in charged sectors.

## 1. One link

Use the original temporal Wilson convolution at $\beta=4/g^2\ge4$.
At doubled spin $l$ its eigenvalue is
$\lambda_l=2e^{-\beta}I_{l+1}(\beta)/\beta$, with $I_n$
the modified Bessel function. Write $y=l_{\rm out}+1$,
$n=l_{\rm in}+1$. For an integer band width $d\ge1$ put

$$
  x_n=(n^2-y^2)/\beta,\qquad
  n\in\{\max(1,y-d),\ldots,y+d\}.
$$

There are real coefficients depending only on $y,d,\beta$ such that

$$
 \boxed{\begin{aligned}
 \frac{I_n(\beta)}{I_y(\beta)}
   &=\sum_{\substack{0\le j\le 2d\\\mathrm{polynomial\ powers}}}
                      h_j(y)x_n^j ,\\
 \sum_{\substack{0\le j\le 2d\\\mathrm{polynomial\ powers}}}
                 |h_j(y)| &\le
           [C(1+d)]^{C d}(1+y/\beta)^d .
 \end{aligned}}                                                       \tag{1}
$$

For $d=0$ take the constant one. In (1) use the unique interpolant
of degree less than the number of nodes, padding with zeros.
The important case is a fixed small spin while $\beta$ grows,
when the nodes can be only $3/\beta$ apart.

For $y+d>\beta/8$, distinct nodes have distance at least
$c(1+y/\beta)/(1+d)$. Indeed if $y>2d$ use
$n+n'\ge y$ and $y>\beta/12$. Otherwise $\beta<24d$,
$y\le2d$, and use $n+n'\ge2$. Every node has modulus at most
$C(1+d)^2(1+y/\beta)$. The [adjacent ratio
bounds](../wilson_physical_flux_current/screening.md)
$1\le I_a/I_{a+1}\le1+2(a+1)/\beta$ for integers $a\ge1$
give $I_n/I_y\le [C(1+d)(1+y/\beta)]^d$.
Each linear factor of the Lagrange cardinal polynomial has
sum of absolute coefficients at most $C(1+d)^3$ by the two
node bounds. Multiply and sum to obtain (1).

For $y+d\le\beta/8$ use the entire function of $z$

$$
 F(z)=\frac1{2\pi}\int_{-\pi}^{\pi}
        e^{\beta\cos\phi-i\sqrt{\beta z}\,\phi}\,d\phi .
$$

The integral of the odd part is zero, and the cosine series is
locally uniformly convergent. Thus the square root introduces
no branch ambiguity. At a node $F(y^2/\beta+x_n)=I_n(\beta)$.

For real $a$ between the least and largest allowed $n$, set
$u=\operatorname{arsinh}(a/\beta)$ and $R=\sqrt{\beta^2+a^2}$.
We claim

$$
 \sup_{|z-a^2/\beta|\le1}|F(z)|\le C\beta^{-1/2}e^{R-au},
 \qquad I_y(\beta)\ge c\beta^{-1/2}
    \exp\!\left(\sqrt{\beta^2+y^2}-y\operatorname{arsinh}(y/\beta)\right).
                                                                         \tag{2}
$$

Choose $\mu=\sqrt{\beta z}$ with nonnegative real part. Then
$|\mu-a|\,|\mu+a|\le\beta$, so
$|\mu-a|\le\min(\sqrt\beta,\beta/a)$ and $u|\mu-a|\le1$.
Move the segment to $\phi=t-iu$. Its integrand has modulus
bounded by

$$
 e^{R-au}\exp\!\left(1-2R t^2/\pi^2+\sqrt\beta\,|t|\right).
$$

This integrates to at most the first bound in (2) by scaling
$t$ by $\sqrt\beta$. Both vertical sides must be included for
nonintegral $\mu$. At $\phi=\pm\pi-is$, $0\le s\le u$, the
real part of the exponent is at most $-\beta+\pi\sqrt\beta$.
Their lengths are bounded, and $R-au\ge\beta-\beta/64$.
This proves the upper bound.

For the lower bound take $a=y$ and $\mu=y$. Now the two sides
cancel, and after removing $e^{R-yu}$ one integrates

$$
      e^{-R(1-\cos t)}\cos\!\big(y(\sin t-t)\big)
$$

against $dt/(2\pi)$. The integral with cosine factor one is at
least $c R^{-1/2}$ by restriction to $|t|\le R^{-1/2}$.
The absolute error is at most
$C y^2\int_{\mathbb R}|t|^6 e^{-2Rt^2/\pi^2}\,dt
\le C R^{-3/2}$. This proves the second inequality for large
$R$. On the remaining compact interval use the positive series
of $I_y$ and the finitely many possible $y$.

The derivative of $R-au$ in $a$ is $-u$, of modulus at most one.
Hence the two exponentials in (2) differ by a factor at most
$e^d$ in either direction. The Cauchy estimate on each unit disk
bounds the $j$th derivative of $F(y^2/\beta+x)/I_y$ divided by
$j!$ by $C e^d$ throughout the real node interval. The same
bound holds for its divided differences by the real interpolation
remainder formula, or by applying Rolle's theorem $j$ times
to the difference from the interpolant at $j+1$ nodes.
Each Newton factor $x-x_n$ has coefficient sum at most $1+C d$.
Summing the products through degree $2d$ proves (1).

## 2. Moving an insertion through a full kinetic factor

On the periodic spatial lattice take the product $K$ of the
one-link convolutions, extended by identity on Fock space and
any finite static indices. A subscript on $K$ indicates restriction
to the invariant space with the corresponding static indices.
For a link $e$, let $D_{e,i}$ be its left derivatives with the
three generators $-i\sigma_i/2$ in the Pauli basis, using $i$
also as a generator label when subscripted. By the spin Casimir
the operator

$$
 t_e=\frac1\beta-\frac4\beta
               \sum_{i\ \mathrm{generators}}D_{e,i}^2
$$

has eigenvalue $(l_e+1)^2/\beta$. Write
$\delta_e X=Xt_e-t_e X$, with the input and output actions
understood. Distinct $\delta_e$ commute. For a gauge-equivariant
map $X$ between static spaces assume its changes in doubled
labels have bounds $d_e$ on a finite list $S$, and vanish off it.
The tuple $j$ has one integer $0\le j_e\le 2d_e$ per listed link.
Use the notation

$$
 X_j=\left(\prod_{e\in S}\delta_e^{j_e}\right)X,\qquad
 H_j=\prod_{e\in S} h_{j_e}(l_e+1)
$$

where $H_j$ acts on the **output**, using (1) with $d_e$.
On finite harmonic sums we have

$$
 \boxed{\displaystyle X K_{\rm in}
       =\sum_{j\ \mathrm{power\ tuples}}
                             K_{\rm out}^{1/2} H_j K_{\rm out}^{1/2} X_j .}
                                                                         \tag{3}
$$

Indeed in any block the multiplier on the right is the output
eigenvalue times the product of the polynomials in (1) at
$t_{e,\rm in}-t_{e,\rm out}$. This equals the input eigenvalue,
including when a link is unchanged. All spectral multipliers
and Casimirs commute with the site actions. This fixes both
the order in (3) and the sign for odd powers. In particular
no inverse acts on the input. If $X$ is a differential
polynomial with smooth polynomial coefficients, both sides
extend boundedly at fixed volume. One can take adjoints on the
right and differentiate the smoothing convolution. The weights
in (1) grow at most polynomially in the labels.

## 3. Degree and coefficient bounds

We record bounds for the iteration of (3). Consider a sum of
ordered words in fundamental entries, their conjugates and
$D_{e,i}/\beta$. The last scale describes the cost of the
differential factors in the proof. All operators in (3) and the
underlying Wilson action keep the normalization above.
Constant matrices between static fibers can be included.
Count one for each entry or derivative. Suppose length is at
most $b\ge1$ and the sum of the norms of the scalar or matrix
coefficients is at most $L$. For the band widths assume
$\sum_{e\in S} d_e\le b$. A single word admits these widths
by counting its entries link by link. For a sum with differing
lists one may first use (3) on the individual words on the
full space and project each output to invariants.

For each generator the commutator of its square with multiplication
by $f$ is multiplication by $D_{e,i}^2 f$ plus
$2(D_{e,i} f)D_{e,i}$. Derivatives of a single entry are linear
combinations of entries of bounded coefficient sum, and the
Casimir commutes with every left derivative. By the product
rule for commutators, applying $\delta_e$ therefore raises
length by at most one and multiplies the coefficient bound by
at most $C$ times the current length. The normalization by
$\beta$ in $t_e$ supplies the new scaled derivative. We conclude

$$
 \begin{aligned}
 \mathrm{length}(X_j)&\le 3b,\\
 \sum_{j\ \mathrm{power\ tuples}}\mathrm{coefficient\ bound}(X_j)
       &\le [C(1+b)]^{C b} L,\\
 \sum_{j\ \mathrm{power\ tuples}}|H_j|
       &\le [C(1+b)]^{C b}
               \left(1+\max_{e\in S}(l_e+1)/\beta\right)^b .
 \end{aligned}                                                        \tag{4}
$$

The middle inequality uses at most $2b$ commutators and
$\prod_e(2d_e+1)\le3^b$. The last follows by multiplication
of (1), with the maximum taken as zero for an empty list.
If individual words are used on a noninvariant space, the
restriction in (3) is made by the physical projections on the
two ends only. In particular, each word can be sandwiched between the two
physical projections before transport, since those projections
commute with all the Casimirs and convolutions.

[Exact finite checks](check_wilson_casimir_interpolation_dec12.py)
test the coefficient and operator identities. The estimates
at colliding nodes use (2).

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
