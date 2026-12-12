# A four-dimensional small-ball bound at the scale of the joint link variations

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap, C14 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **7cd04130c4fd087b984ac7ce257df1064d7c31ed**.
[Selection and cofactor estimate](overlap_joint_opening_dec12.md)
**8fd794c10f6d744f8e3f2ab701c40142143b191a**.
[Hard and low compression](overlap_many_links_dec12.md)
**ca6581287974d3e017ae0b2141836a29511f4ca9**.

## 1. Integrated neutral poles

Use precisely [the field class $\mathcal A$ in (1)](overlap_joint_opening_dec12.md),
including the full positive gauge weight and all possible
fermion zeros. Put $L=\lfloor V^{1/8}\rfloor$ and
$h=\beta^{-1/2}$ as there. Let
$s_*=\sqrt L\,h^2/V$. Uniformly for $0<s\le s_*$,

$$
 \boxed{\begin{aligned}
 \frac{s_*^2}{Z_0}\int_{\mathcal A\cap\{\sigma\le s\}}
                       p_h\,d\mu_\beta &\le C(s/s_*)^4,\\
 \mathbb P_0(\mathcal A,\ \sigma\le s)&\le C(s/s_*)^6 .
 \end{aligned}}                                                       \tag{1}
$$

The first line is the cofactor with the four lowest slots
removed even at an exact zero. The second restores the two
missing powers. In particular the earlier
[single-shape small-pole bound](../overlap_adjoint_20261205/neutral_ultrasmall_quartet_source.md)
now gains $L^3$ in the vacuum tail, with no hypothesis
on the physical-row compression in (1). The normalized
vacuum integral of $\mathbf1_{\mathcal A}(s_*/\sigma)^p$
is bounded by $1+Cp/(6-p)$ for $0<p<6$ by integrating
the second tail. We prove (1) by controlling errors between
the different links even below the size of those errors.

## 2. Fourier variables for the Schur matrix

In §2 of the selection proof use the full translated
shape of 72 links and require the stronger opening supplied
there by [the Hessian pencil, (3)–(6)](../overlap_adjoint_20261205/rough_quartet_hessian_pencil.md).
More precisely, in paired frames let $\mathcal L$ take the
four real components of the negative-from-positive block
of a quaternionic matrix on $P$. For **every** unit output
covector $\omega$, the real Hessian at the reference of
$\omega\mathcal L(V S_i)$ has at least nine singular values
bounded below by $c$. One may require this at the same
positive fraction of translates as in that argument.
Indeed its nine-by-nine mixed test is taken between
distinct links. Each entry uses the exact mixed Schur
derivative of §2 of the selection proof. That proof passes
each of these finitely many entries to its free limit for
$\sigma\le V^{-3/4}$. The diagonal lower and off-diagonal
upper bounds in the cited (4)–(5) apply directly to $S_i$
before its Cayley transform. Uniformity in the real unit
covector follows by compactness. The corresponding Hessian
of the full scalar function dominates this compression in
its ninth singular value. Choose the good translates with
both the single mixed test and this property. All counting,
selection and bounds (4)–(6) in the selection proof still
apply, reducing the fixed fraction if needed.

Fix a successful reference, centers and exterior as there.
Use Lie coordinates $h x_i$ from the ball centers, with
$x_i$ in a product of fixed unit balls. In the product
probability of §5 there the variables $x_i$ are independent.
Each density is bounded above and below by fixed positive
constants on its domain. We will bound the density of

$$
 F=\frac{V}{h^2}\mathcal L(S)
   = F_0+\sum_{i\ \mathrm{chosen}}F_i+\mathcal R,
 \quad F_0=\frac{V}{h^2}\mathcal L(S_0),\quad
 F_i=\frac{V}{h^2}\mathcal L(S_i-S_0).
$$

Here $S_i$ uses just that variable, leaving other links
at the original reference. The use of $\mathcal L$ avoids
a nonlinear change of output. All real component maps extend
complex linearly on the complexification, by the paired
matrix representation. The resulting functions are
holomorphic in the raw chart variables.

At a good shape and any unit $\omega$, the Hessian of
$\omega F_i$ in $x_i$ differs by $O(h)$ throughout any
fixed enlarged ball from the raw Hessian of the indicated
$V S_i$ at the reference. Indeed the scaled displacements
are $O(h)$ in raw units and all positive-order derivatives
of $V S_i$ of fixed order are bounded by the holomorphic
estimate of the selection proof. For changing exponential
coordinates between centers at distance $O(h)$, the
derivative at the origin in raw units is $1+O(h)$ and
the second derivative is $O(h)$, since the transition is
the identity at coincident centers. Thus all derivatives
of orders two and higher, at any fixed order, are bounded
independently of $h$. No bound independent of $h$ on
the first derivative is needed.

## 3. A sum of functions involving few shapes

The following information on $\mathcal R$ is stronger
than a uniform bound on its size. On the real product,
up to a term bounded by $C V^{-26}$,

$$
 \mathcal R=\sum_{q\ge1\ \mathrm{off\!-\!diagonal\ factors}}
      \sum_{i_0,\ldots,i_q\ \mathrm{chosen\ shapes}}
                     \mathcal R_{i_0\cdots i_q},\qquad
 \sum_{i_0,\ldots,i_q\ \mathrm{chosen\ shapes}}
           \|\mathcal R_{i_0\cdots i_q}\|_\infty
                                      \le (C/L)^q .                  \tag{2}
$$

Each term only involves the listed variables. These
bounds also hold for complex $x_i$ on any fixed enlarged
polydisc for all sufficiently large $N$, allowing the
constants to depend on the enlargement.

In [the exact inverse (7)](overlap_many_links_dec12.md)
write $T_o=T-T_d$. Then $J=(1+J_d T_o)^{-1}J_d$.
The diagonal entries of $J_d$ depend on their single
shape and have norm at most $Ch$. The $q=0$ contribution
is exactly the sum of single-shape increments. For $q\ge1$
expand the product with $q$ occurrences of $T_o$.
The two external factors $P K_{i_0}, K_{i_q}P$ have
norm at most $C/\sqrt V$ each. Including $V/h^2$, the
absolute sum over all paths is bounded by

$$
 C^{q+1} h^{q-1}
     \left(\sum_{i\ne j\ \mathrm{chosen,\ ordered}}
                    \|K_i R K_j\|_{\rm HS}\right)^q
 \le C^{q+1} h^{q-1}(L V^{-1/4})^q .
$$

The first bound permits even disconnected choices of
the $q$ edges when summing the nonnegative majorant.
The second uses the collective Hilbert–Schmidt bound
(3) there. Since $L^2\le V^{1/4}$ this proves (2).
The error follows from (6)–(7) there, also for complex
coordinates by the same contour estimate at $O(h)$
displacements. Cauchy's formula thus bounds derivatives
of $\mathcal R$ in any fixed number of the scaled variables
through every fixed order by $C/L$ on smaller fixed boxes.

## 4. A single good factor and the high frequencies

Choose two good shapes. Dominate each of their marginal
probabilities by a constant times a smooth probability
in the scaled coordinates, supported in a fixed ball,
with a smooth density positive throughout the original
product of unit balls. Make this replacement only on
these two shapes. The product law before replacement is
dominated by a constant times the new one. All functions
can be evaluated on the enlarged support by the preceding
bounds. Write $\xi=t\omega$ in the output Fourier space,
$t\ge0$. At every other good shape its characteristic
function satisfies

$$
        |\mathbb E e^{it\omega F_i}|
                           \le e^{-c\min(t^2,1)}.                    \tag{3}
$$

For a proof first use a smooth probability in a small ball
inside the original domain. Its density may be taken
strictly positive on a smaller ball. For $t\ge1$ the
nine directions of the scalar Hessian give the bound
$C(1+t)^{-9/2}$ from [the squared oscillatory integral](../overlap_adjoint_20261205/schur_hessian_source_density.md).
We detail the estimate also for the two selected shapes.
For a smooth amplitude in fixed scaled coordinates and
a real phase whose Hessian on a $k$-plane differs from
a fixed symmetric invertible matrix $H_0$ by at most
half its smallest singular value, split off the
$k$ variables $v$. Hold all other variables fixed.
In the squared integral shift one copy of $v$ by $z$.
The phase difference has derivative in direction
$H_0 z/|H_0 z|$ bounded below by $c|z|$ by integrating
along the segment. Every derivative of positive order
of the difference needed below is bounded by $C|z|$,
using derivatives of the original phase of order at
least two. Integrating by parts $k+1$ times gives
$C(1+t|z|)^{-k-1}$ for the inner integral, combining
with the trivial bound. The $z$ integral on the fixed
support is at most $C(1+t)^{-k}$, proving the assertion
after a square root and integration of the held variables.
The Hessian comparison holds on the entire larger convex
ball by §§2–3.

This gives modulus at most $1/2$ on the smooth single
shape for $t\ge T$ with fixed large $T$. For $0<t\le T$
choose two raw link directions with a mixed scalar
derivative of fixed sign and magnitude between $c,C$
on a small inner cube. They exist from the mixed test
for this $\omega$ in §2. Rotate the coordinates inside
the ball to use those axes. Take four corners with the
two low and high intervals separated by a fixed distance
$d$ and all side lengths between $d$ and $2d$.
Choose $d>0$ small enough that $4CTd^2<1$. The alternating
phase difference after multiplying by $t$ has absolute
value between $ctd^2$ and $1$. Its exponential thus
differs from one by at least $c' t$. The four unit phases
at the corners have alternating product equal to that
exponential. Their distances from any common unit complex
number sum to at least $c't$ by telescoping. Average
the squared distances over the two pairs of intervals
and the other common coordinates in the inner cube.
The resulting four distributions have bounded density
relative to the smooth probability. Hence
$2(1-|\mathbb E e^{it\omega F_i}|)\ge c''t^2$
for that probability by optimizing the common unit
number. The actual marginal dominates a fixed positive
multiple of this smooth probability. Splitting off
that multiple proves (3) by the triangle inequality.

For the two replaced shapes condition on every other
variable and use the full phase $\omega F$. The two
nine-dimensional Hessian restrictions form an invertible
block diagonal matrix with smallest singular value
at least $c$. The error on this 18-plane is $O(h+1/L)$
by (2). The preceding integration with $k=18$ therefore
gives for the modified product probability

$$
              |\mathbb E e^{i\xi\cdot F}|\le C(1+t)^{-9}.            \tag{4}
$$

Only the two smooth amplitudes were differentiated.
The estimate is uniform in all held shapes.

## 5. Frequencies below $\sqrt L$

Use (2) through $q=19$ and drop the residual, of norm
at most $C L^{-20}+C V^{-26}$. For $t\le\sqrt L$ this
costs at most $C L^{-19/2}$ in the characteristic
function. Expand the exponential of the retained
correction through degree 19. Its argument is bounded
by $C t/L$, so the remainder is at most $C L^{-10}$.
The absolute sum of the suprema of all expanded
coefficients is at most $\exp(Ct/L)\le C$, including
their powers of $t$. Each product uses at most
$19\cdot20$ different shapes. Every other good shape
except the two replaced ones gives (3) independently
against that product. There are at least $c L$ such
shapes for all sufficiently large $L$. Thus

$$
 |\mathbb E e^{i\xi\cdot F}|
        \le C e^{-c L\min(t^2,1)}+C L^{-19/2}
                    \qquad(0\le t\le\sqrt L).                       \tag{5}
$$

Integrating (5) in four dimensions costs at most
$C(L^{-2}+L^2 e^{-cL}+L^{2-19/2})$. Integrating (4)
from $\sqrt L$ to infinity costs $C L^{-5/2}$.
By Fourier inversion the density under the modified
product law is bounded by $C L^{-2}$. Domination returns
the same bound to the original product law and then to
the conditional probability proportional to $w_\beta b$
in §5 of the selection proof.

## 6. Restoring the original normalization

If the smallest moving singular value is at most
$s\le s_*$, then $\|S\|\le Cs$. Indeed block elimination
uses two uniformly bounded triangular factors with
bounded inverses. The hard block has gap at least
$c V^{-1/2}$ and the four Schur singular values are
equal. Hence $|F|\le C V s/h^2$.
The conditional probability just obtained gives

$$
 \frac{\int_{\{\sigma'\le s\}} b w_\beta\,d\lambda}
      {\int b w_\beta\,d\lambda}
      \le C L^{-2}(V s/h^2)^4=C(s/s_*)^4 .
$$

Here the primed singular value uses the varying filling.
In §6 of the selection proof include the indicator
$\sigma'\le s$ on the cofactor side, use the last estimate
after taking the supremum of the selection weight, and
then apply (6) there. The comparison weight on the
vacuum side is still normalized on the entire field space.
Since $s_*^2=L h^4/V^2$, this proves (1).

[Finite checks](check_overlap_joint_density_dec12.py)
test the expansion by individual shape variables, the
mixed phase differences and the four-dimensional powers.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
