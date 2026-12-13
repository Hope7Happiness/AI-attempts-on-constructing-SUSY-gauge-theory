# Product Haar on a complete spatial slice in the signed Wilson thermal law

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18. Li Botao, human operator. OpenAI Codex GPT-6, /root,
derivation. 12 December 2026. Input main **75505b985dff51c164909d695e35051282bc64b1**.
[Signed many-line estimate](wilson_many_line_dec12.md)
**1c3c04887a561cae7a6aac684468a886ec187fbb**.

## 1. Signed integration followed by restriction to a slice

Keep the original thermal Wilson integral $Z_1$ of the
many-line estimate, $V=N^4$, $N$ any sufficiently large
integer, real $m\in J\Subset(-1,\infty)$, $\beta=4/g^2$
with $\beta/\log N$ in a compact positive interval.
Use periodic gauge and space and antiperiodic spin in
time. More generally let $\eta$ have at least one
antiperiodic direction and choose such a direction as
time. Use the original signed integral divided by
$Z_\eta$, with the negative exponent and division by
$\operatorname{Pf}(C)$. Its restriction to the spatial
gauge links on one time slice is a probability, written
$\rho$. This follows from the transfer below.

For an integer $b\ge C\beta$ dividing $N$ and $n=N/b\ge2$,
take any nonempty list of $a$ distinct positive edges
in one spatial direction $\mu$ on the period-$n$ grid.
Let $W$ consist of their ordered fundamental products
of length $b$ starting at any fixed fine origin of the
slice. Let $dW$ be independent normalized Haar and
$U_{\perp}$ the **entire** fine array in the two other
spatial directions on that slice. Put $d=\min(a^2,n^3)$.
With $d_{\rm TV}$ defined by the supremum over events,

$$
 \boxed{\displaystyle
 \mathbb E_\rho\,d_{\rm TV}
      \bigl(\mathcal L_\rho(W\mid U_{\perp}),dW\bigr)
       \le C\left(\sqrt d\,\beta^{-1/440}
                         +\sqrt a\,e^{-c b/\beta}\right).}           \tag{1}
$$

In particular the joint distribution of **all** $3n^3$
straight spatial links, including winding circles,
has product-Haar error at most

$$
             C n^{3/2}(\beta^{-1/440}+ e^{-c b/\beta}).              \tag{2}
$$

This includes the negative Ward endpoint $m=-1/2592$,
$\beta=4\log N$, every sufficiently large period divisible
by three, for example at $b=N/3$. The result also holds
uniformly through $m=0$. The main step below controls a
single-slice expectation by many insertions **on different
slices** without using a positive joint spacetime law.

## 2. Packing a time-independent spatial potential

Take an arbitrary Borel test $0\le f(W,U_{\perp})\le1$ and
$G=f-\int f\,dW$. Translate the entire function of the
spatial links by a fine vector $x$ within the slice, writing
$G_x$ for the result. Use the same functions on every time
slice. Pack origins $\mathcal P$ in the spatial torus
so that their tested segments share neither links nor
plaquettes. As in [the packing in §2](../overlap_adjoint_20261205/full_terminal_haar_dec12.md),
a forbidden difference is a difference of coarse origins
of two edges times $b$, plus a shift of modulus less than
$b$ along $\mu$ and possibly a single signed transverse step.
There are at most $10bd$ possibilities. Thus
$p=|\mathcal P|\ge N^3/(10 b d)$.

In the high-order estimate we must also separate successive
time slices. Identical positive spatial links on adjacent
slices share a temporal face. Take the $h=\lfloor N/2\rfloor$
times $0,2,\ldots,2h-2$. The last gap is $2+r$,
$r=N-2h\in\{0,1\}$.

For complex $z$ use the spatial multiplication
$M(z)=\prod_{x\in\mathcal P\ \mathrm{origins}}(1+zG_x)$.
Let $D=ph$ be the number of insertions in the resulting
polynomial in the spacetime integral,

$$
  Q(z)=\frac1{Z_\eta}\int P_m^\eta
        \prod_{\substack{0\le j<h\\\mathrm{selected\ times}}}
                       M(z;2j)\,d\mu_\beta ,                        \tag{3}
$$

where $P_m^\eta$ includes the charge division and $M(z;2j)$
uses the spatial links at time $2j$. Put $s=\beta^{-221/220}$.
For any $1\le k\le D$,

$$
  |[z^k]Q(z)|\le \binom Dk a^k e^{C_1 V s-c_1 k b/\beta}.           \tag{4}
$$

Indeed, on each list of $a$ products telescope the
subtraction of the Haar integral one edge at a time.
Each term has modulus at most one and vanishes on Haar
integration in one specific word, holding the rest fixed.
For each choice of $k$ distinct spacetime copies and one
term in each, select all $b$ positive links of the designated
word in that copy. These $kb$ links are distinct and no
two share a plaquette. Each copy uses its own selected links
only in that word. The use of all transverse spatial links in
$f$ is harmless since none of them is selected. Apply
[(1) of the signed estimate](wilson_many_line_dec12.md)
with denominator $Z_\eta$.

## 3. The two transfer inequalities

On the full spatial gauge and Fock Hilbert space write
$B$ for the full spatial Wilson and canonical Fock
multiplication, $K$ for the kinetic convolution and
$\mathcal P_{\rm G}$ for the orthogonal Gauss projection.
Keep the [gauge factors on every transition](wilson_random_reflections_dec12.md)
and take the [positive transfer](wilson_signed_pressure_dec12.md)
in the potential-centered form
$T'=B^{1/2}K\mathcal P_{\rm G} B^{1/2}$.
All occupations are retained. The gauge projection
commutes with both $K$ and $B$, and $T'$ is positive
trace class. The exact slice law and (3) read

$$
 \begin{aligned}
 \mathbb E_\rho F&=\operatorname{Tr}[(T')^N F]/Z_\eta,\qquad
                         Z_\eta=\operatorname{Tr}[(T')^N],\\
 Q(z)&=\operatorname{Tr}\!\left[
                  (T')^r(T' M(z) T')^h\right]/Z_\eta .
 \end{aligned}                                                       \tag{5}
$$

Here $F$ is any bounded spatial gauge multiplier. Such
multipliers commute with $B^{1/2}$, and temporal Haar
integration places exactly one Gauss projection on
each transition. The full-space formula does not need
the multipliers to preserve the physical subspace.
This proves positivity of the spatial marginal even
if the original Pfaffian takes both signs.
All positions have the same expectation by translation
of the original integral, moving spin seams by site signs.

For every real $y$, Schatten Hölder applied to the $N$
transfer factors in (5), keeping all other factors
in operator norm, gives

$$
       |Q(iy)|\le\|M(iy)\|^h\le(1+y^2)^{D/2}
                                     \le e^{D y^2/2}.                \tag{6}
$$

For real $|z|\le1/2$ the multiplication $M(z)$ is positive.
Write $\lambda_i>0,\psi_i$ for the positive eigenvalues
and corresponding orthonormal eigenvectors of $T'$.
For $r=0$ also, the kernel of $T'$ contributes zero.
Jensen for each vector state of the positive operator
$T'M(z)T'$ gives

$$
 \begin{aligned}
 Q(z)&\ge \sum_{i\ \mathrm{states}}\frac{\lambda_i^N}{Z_\eta}
                               \langle\psi_i,M(z)\psi_i\rangle^h\\
 &\ge \exp\{h\,\mathbb E_\rho[\log M(z)]\}
  \ge \exp\{D(z\mathbb E_\rho G-z^2)\}.                              \tag{7}
 \end{aligned}
$$

The middle step uses the logarithm separately inside
each vector expectation and for the mixture. The last
step uses $\log(1+t)\ge t-t^2$ on $[-1/2,1/2]$ and
the exact translation equality. The two trace estimates
apply to the same polynomial, including the odd-period
factor in (5).

## 4. Interpolation of the truncated polynomial

Choose the integer degree

$$
 l=\left\lceil\max\left(1,\frac{2C_1Vs\beta}{c_1 b},
                        e D a e^{-c_1 b/(4\beta)}\right)\right\rceil .
$$

Since $D\ge V/(30bd)$ and $V\beta^{-1/220}/b\ge1$
for large $N$,

$$
      \frac lD\le C(d\beta^{-1/220}+a e^{-c_1 b/(4\beta)}).           \tag{8}
$$

If $l\ge D/4$ the conclusion follows from
$|\mathbb E_\rho G|\le1$ with a sufficiently large
constant. Otherwise, for $l<k\le D$, (4) and
$\binom Dk\le(eD/k)^k$ give

$$
 \log|[z^k]Q(z)|
 \le k\log(eDa/k)+C_1Vs-c_1kb/\beta\le -c_1kb/(4\beta).
$$

For $b/\beta$ larger than a fixed constant the
degree-$l$ truncation $Q_l$ therefore satisfies
$|Q-Q_l|\le1$ on $|z|\le1$. Set
$\epsilon=\sqrt{l/D}<1/2$. By (6),

$$
       \sup_{-1\le x\le1}|Q_l(i\epsilon x)|\le e^{l/2}+1 .
$$

Expand this polynomial in $T_j(x)$, the Chebyshev
polynomials $T_j(\cos\theta)=\cos(j\theta)$.
Its $j$th coefficient is the integral against
$(2-\mathbf1_{j=0})\cos(j\theta)d\theta/\pi$
on $[0,\pi]$ after $x=\cos\theta$, hence bounded by
$2(e^{l/2}+1)$. The initial values $1,x$ and recurrence
$T_{j+1}=2xT_j-T_{j-1}$ give $|T_j(\pm i)|\le3^j$.
Thus $|Q(\pm\epsilon)|\le e^{Cl}$, and (7) gives

$$
       D(\epsilon|\mathbb E_\rho G|-\epsilon^2)\le Cl,
           \qquad |\mathbb E_\rho G|\le C'\sqrt{l/D}.                 \tag{9}
$$

The supremum over the tests is the variation distance
of the joint law from $dW$ times the original marginal
of $U_{\perp}$. It equals the mean conditional distance
in (1). Indeed, a countable generating algebra on the
compact product group attains the conditional supremum
as a limit by regularity, and the first near-maximizing
set can be chosen measurably from the enumeration.
This proves (1) by (8). Project to the requested
transverse products, then replace each successive
direction by independent Haar. At each step marginalize
the already replaced directions in (1). Variation
contracts under these projections and is unchanged
by adjoining independent variables. The sum of three
bounds with $a=n^3$ proves (2).

## 5. Original thermal spin with a periodic normal

Take the original thermal law and
$0<b_0\le |m|\le1/2592$. A coordinate hyperplane
with periodic spin in its normal direction may include
the full time circle. For its gauge links denote the
signed marginal by $\nu$. Change just the normal
spin to antiperiodic, giving the ordinary slice law
$\rho'$ with partition $Z_{\eta'}$.
For each $|F|\le1$ in the hyperplane the canonical
trace with parity $\Pi$ gives

$$
 \begin{aligned}
 \nu F&=\operatorname{Tr}[\Pi(T')^N F]/Z_1,\qquad
 \rho' F=\operatorname{Tr}[(T')^N F]/Z_{\eta'},\\
 |\nu F-\rho' F|
 &\le \frac{\operatorname{Tr}[(1-\Pi)(T')^N]}{Z_1}
         +\frac{Z_{\eta'}-Z_1}{Z_1}
   =2\left(\frac{Z_{\eta'}}{Z_1}-1\right)\\
 &\le C V e^{-N(|\log(1+m)|-\delta)} .                              \tag{10}
 \end{aligned}
$$

Here $T'$ uses the common tangential spin and commutes
with parity, so $(1-\Pi)(T')^N$ is positive. The
[spin estimate (1)](wilson_spin_winding_dec12.md)
applies with $0<\delta<\min_m|\log(1+m)|$ on that
mass range and $Z_{\eta'}\le Z_4$. Hence (1) in the
form $|\nu G|$ and (2) in the form of event differences
hold also for this signed restriction, with (10) added
to the respective bounds. This covers spatial and
temporal winding products in the same hyperplane at
the negative endpoint. The comparison (10) does not
extend by this proof to vanishing mass.

[Finite checks](check_wilson_slice_haar_dec12.py)
cover the packing, odd and even projected traces,
interpolation and parity comparison. These are
straight-product estimates. They give neither a
four-dimensional positive law at negative mass
nor a replacement rule for the exact blocked action.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
