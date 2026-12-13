# A local spectral filter inside the original signed Wilson integral

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana, C14
and C18. Li Botao, human operator. OpenAI Codex GPT-6 /root,
derivation. 12 December 2026, Los Angeles.
Input main **5a30a25aeb748d2d64b7ccd8c702c519a2b53093**.

## 1. A power window on both sides

Use the [original signed integral and reflections](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**.
The four-torus has integer side $N$, $V=N^4$, periodic Wilson
links, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval, and any of the sixteen spin seams $\eta$. The
physical seam has periodic space and antiperiodic time.
The original oriented integral $I^\eta$ uses the negative
Majorana exponent and division by $\operatorname{Pf}(C)$.
Write $Z_4$ for the four-antiperiodic partition.
Fix any constant $a>0$ independent of the cutoff. In this
proof take

$$
   u=a\beta^{-1/8},\qquad u\le |m|\le1/2592,\qquad
              R=\lceil\beta^{1/8}(\log\beta)^4\rceil .                \tag{1}
$$

Use $H=\mathrm{chir}\,D_W(m)$, $J=C\,\mathrm{chir}$ and
$H^T J=JH$ from [the sign calculation §§2–3](wilson_restricted_sign_dec12.md).
Here $H$ is Hermitian, $J$ unitary skew and the spin sign in
$H$ is always the one under consideration. All matrices have
the original twelve coordinates per site.

We construct a real even polynomial $q$ and use only auxiliary
matrices
$B^\eta(t)=J[H+\mathrm i(q(H)+t1)]$, $t\ge0$.
They are skew and invertible at every gauge history. In contrast
with a site potential, the perturbation $Jq(H)$ connects
**different** sites. The expansion below also controls products
of its entries under the original signed integral. This matters
when the perturbation is removed. No sign is asserted at fixed
links for the original vacuum.

## 2. A local gap for supported columns

The November input is
[WilsonFrame and the squared Wilson matrix](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L109)
and [lap_pair_err, cross_bound, gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216),
blob **db71bd3e8cf38dc64154e75552717e434acbc64d**.
We need a **local** version and prove it on the uncut shifts.
For a site $x$ call the cube of radius $R$ good if every face
in it has fundamental chord $\sqrt{2E_f}\le u/240$, where
$E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$.
Use maximum distance for cubes.

Let $z$ be supported inside radius $R-4$ of a good center.
Then

$$
                         \|Hz\|\ge (u/2)\|z\|.                        \tag{2}
$$

For $m>0$ use $\operatorname{Re}D_W(m)\ge m1$ in the Hermitian
order. For $m<0$ start at mass $-1$. The unitary covariant
forward shifts $T_i$ include the real seams and commute with
spin. Write $L_i=1-(T_i+T_i^\dagger)/2$,
$D_i=(T_i-T_i^\dagger)/2$ and $X_i=L_i+\gamma_i D_i$.
The four $\gamma_i$ are the original Euclidean Clifford
matrices. The identities $X_i^\dagger X_i=2L_i$ give

$$
 D_W(-1)^\dagger D_W(-1)
   =1+\sum_{i<j\ \mathrm{axis\ pairs}}
                      (X_i^\dagger X_j+X_j^\dagger X_i).
$$

On $z$ every mixed shift commutator, allowing either adjoint,
costs at most $e=u/120$ times $\|z\|$. Its two transports
differ by a represented face, the adjoint chord is at most
twice the fundamental one and the scalar seam is flat.
For $A=1-T_i$ and brackets denoting commutators, the
anticommutator of $L_i,L_j$ minus $A^\dagger L_j A$ is
$A^\dagger[A,L_j]/2$ plus its adjoint. Its quadratic form
costs at most $2e\|z\|^2$. The remaining three terms of
the mixed pair are

$$
 \gamma_j[L_i,D_j]+\gamma_i[L_j,D_i]-\gamma_i\gamma_j[D_i,D_j],
$$

each costing at most $e\|z\|^2$. The six positive terms
$A^\dagger L_j A$ can be dropped in the lower bound.
Thus $\|D_W(-1)z\|\ge\sqrt{1-30e}\|z\|$. Changing mass
costs $1-|m|$, proving (2). All shift products here act
on the full torus. No translation symmetry of the good
cube is assumed.

## 3. Uniform polynomial approximations

The norm of $H$ is below 14 by the unitary shifts and the
four increments. For the Chebyshev polynomial $T_n$ of the
first kind, now with integer degree subscript, put
$M=32$, $b=u/2$ and

$$
 q(x)=u\,\frac{T_n((M^2+b^2-2x^2)/(M^2-b^2))}
                    {T_n((M^2+b^2)/(M^2-b^2))},\qquad
 n=\left\lceil 200 M u^{-1}\log\beta\right\rceil .
$$

Here $T_n(\cos s)=\cos(ns)$, continued to cosh outside
the interval. On $[-M,M]$ the supremum of $|q|$ is $u$,
attained at zero. For $b\le|x|\le M$ the numerator
polynomial has modulus at most one, while the denominator
is at least
$\tfrac12\exp(2n b/M)$ by
$\operatorname{arcosh}((M^2+b^2)/(M^2-b^2))
=2\operatorname{artanh}(b/M)$. Thus

$$
              |q(x)|\le\beta^{-100}\quad (b\le|x|\le M)              \tag{3}
$$

eventually. The same bound holds for each entry of $Jq(H)$
with first site at a good center. In fact compress $H^2$
to radius $R-4$ there. Its spectrum lies in $[b^2,M^2]$
by (2). The relevant row of its degree-$n$ polynomial
agrees with the full row, extended by zero, since
$2n<R-4$ eventually. In particular (3) controls this
whole row in Euclidean norm. The compression is solely
an estimate on the polynomial.

For $0\le t\le\beta^2$ consider the scalar function
$[z+\mathrm i(q(z)+t)]^{-1}$. There is a polynomial $p_t$
of degree at most $C u^{-1}(\log\beta)^3$, measurable in $t$,
such that on $[-16,16]$

$$
 \begin{aligned}
 |p_t|&\le C u^{-1}\log\beta,\\
 \left|1-p_t(x)(x+\mathrm i(q(x)+t))\right|&\le\beta^{-80}.           \tag{4}
 \end{aligned}
$$

Here and below constants and the cutoff threshold may depend
on $a$. To prove this, the polynomial $q(M(w+w^{-1})/2)$
as a Laurent polynomial has powers between $-2n$ and $2n$.
Its modulus on $|w|=1$ is at most $u$. Apply the maximum
principle after multiplying by $w^{2n}$ inside, and dividing
by it outside. The bound is $u e^{2n|\log|w||}$.
For $|\operatorname{Re}z|\le20$ and
$|\operatorname{Im}z|\le1$, the inverse cosine on this
interior part of the scaled interval has bounded derivative
and real values on the real axis. Thus $|\log|w||\le
C|\operatorname{Im}z|$ for the corresponding root.
On a strip of width $c/n$ this gives $|q|\le C u$ and
on a slightly narrower strip $|q'|\le C n u\le C\log\beta$
by the circle formula.

On the real interval $[-18,18]$, for $|x|\le c u/\log\beta$
one has $q(x)\ge u/2$. Outside it the real part $x$ of the
denominator already has magnitude at least $c u/\log\beta$.
This proves invertibility for every $t\ge0$ and supplies
a lower bound also on the complex strip of width
$c' u/(\log\beta)^2$ with smaller constants, by the derivative
bound. Expand the reciprocal at $z=16(w+w^{-1})/2$
in a Laurent series on $|\log|w||\le c''u/(\log\beta)^2$,
inside that strip. The coefficients of orders $\pm j$
agree by symmetry and are bounded by
$C u^{-1}\log\beta\,\exp(-c'' j u/(\log\beta)^2)$
by the circle formula. Truncating at the indicated degree,
with large enough $C$, costs at most $\beta^{-90}$ on the
real interval. Multiplication by $16+u+\beta^2$ proves (4).

For $t\le\beta^2$ put $Q=p_t(H)J^{-1}$ and for larger
$t$ put $Q=(\mathrm i t)^{-1}J^{-1}$. Write $D=1-QB^\eta(t)$.
With $\|\,\cdot\,\|$ the ordinary operator norm we have

$$
 \begin{array}{c|cc}
   &\|Q\|&\|D\|\\ \hline
 0\le t\le\beta^2 & C u^{-1}\log\beta &\beta^{-80}\\
 t>\beta^2 &1/t & C/t
 \end{array}                                                          \tag{5}
$$

as upper bounds. All entries of $Q,D,Jq(H)$ have step length
at most $R$ in the sum of the absolute lattice displacements
and depend only on a cube of radius $R$. Each has the seam
sign of its unique short lift, since $N>4R$ eventually.
This assertion is termwise in the polynomial and preserves
winding when steps are concatenated. The inverse is the
convergent series $\sum_{j\ge0\ \mathrm{Neumann\ series}}D^jQ$.

## 4. A tail bound on any list of bad cubes

Use the pure Wilson probability $\mathbb P_{\rm g}$ on
the same torus. For $k$ **distinct** prescribed faces and
$\lambda>0$ we have

$$
 \mathbb P_{\rm g}(E_f\ge\lambda\text{ on the list})
                       \le \exp[C k-c\beta\lambda k].                \tag{6}
$$

Here is a proof retaining odd periods. We use the
[half-link reflections and folding bounds (5)–(7)](wilson_random_reflections_dec12.md).
In the pure measure the two-half inequality uses just
the positive Wilson convolution with the Haar half links.
A shared slice uses the two positive square roots of
the spatial weight. At each cut discard a touched face
test before reflection, which only increases this positive
integral. Retain a fair half and reflect the surviving
tests. This bounds the old log probability by the mean
of the new log probabilities. Distinctness persists.
Use $\lceil N/L_0\rceil$ independent translated steps per
axis with large **constant** $L_0$. A face is touched
with probability at most $C/N$ and has mean one descendant
otherwise. The final count $k'$ has mean at least $k/2$.
The fold image bound gives $\Pr(k'>0)\le C_{L_0}k/V$ by
the initial list of face vertices and link midpoints.
A nonempty terminal list costs at most
$2^{9V}e^{-\beta\lambda k'/2}$ by reducing the action
coefficient to $\beta/2$ and using
[the pure partition comparison after (4)](../wilson_signed_electric_flux/README.md).
An empty list costs exactly one. Taking mean logs gives
(6), with vanishing probabilities covered by an upper
bound or by discarding null branches.

For a list of $l$ cubes of radius $R$ with bounded fixed
multiplicity per center, choose at least $c l/R^4$
vertex-disjoint cubes by greedy deletion. A bad cube
has a face with $E_f>u^2/(2\cdot240^2)$. Sum over at
most $C R^4$ choices per disjoint cube and apply (6).
For every sublist of length $j$, therefore,

$$
 \mathbb P_{\rm g}(\text{all these }j\text{ cubes bad})
                 \le \exp[-c j\beta u^2/R^4].                       \tag{7}
$$

The exponent per cube dominates $\log\beta$ since it
is bounded below by $c_a\beta^{1/4}/(\log\beta)^{16}$.
The same estimates apply to reflected cubes.

## 5. Reflection with a growing support and degree

In the [November proof, Squares.lean, raw_reflection and schwarz](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Squares.lean#L57-L106),
blob **54c559d296f3d93181a2b035994c0d4967a9f8da**,
the half-space support and invariance enter before applying
the reflected quadratic inequality to complex linear
combinations. Individual entries here need not be invariant
and may cross a cut. Use the unprojected coherent gluing
of §§3–4 of the signed reflection proof instead. We give
the quantitative changes for these entries.

Let $P_i$ be scalar factors bounded by one on a cube of
radius $R$ with the following property. Each has a sum
of monomials in real quaternion link coordinates of degree
at most $C_0R$ and absolute coefficient sum at most
$\exp(C_0R)$, for fixed $C_0$. Of $k$ factors, $l$ are
distinguished with bounded fixed multiplicity at their
specified centers, and have modulus at most $\beta^{-100}$
on good cubes. For $h$ ordered unit or smaller Majorana
rows at individual sites with fixed coefficients, and
every fixed $\delta>0$, uniformly for all list lengths at
sufficiently large $N$,

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\!\left[
   \prod_{i=1}^k P_i\prod_{j=1}^h\lambda(r_j)\right]\right|
       \le e^{\delta k}(C\sqrt\beta)^h\beta^{-60l}.}                 \tag{8}
$$

The normalized entries of $Q,D$, dividing by their
respective **upper bounds** in (5), qualify as ordinary
factors. Entries of $Jq(H)$ qualify as distinguished
ones by (3). Indeed a polynomial of degree at most $R$
bounded by one on $[-16,16]$ has Chebyshev coefficients
at most two by cosine integration. The recurrence
$T_{n+1}(z)=2zT_n(z)-T_{n-1}(z)$ bounds the sum of
absolute monomial coefficients by $3^n$ for $n\ge1$.
Every row of $H$ has bounded sum of absolute quaternion
coefficients and degree at most two since the link is
adjoint. Polynomial evaluation gives the stated expansion
cost, including fixed spin transformations. For the
large-$t$ residual in (5) use the scalar polynomial
$-(x+\mathrm i q(x))/(\mathrm i t)$.

To prove (8), first bound terminal words with four
antiperiodic signs, $h'$ rows and $l'$ still distinguished
factors. Write $s=\beta^{-221/220}$. The
[clipped second moment (2)](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc** at $M=1$
bounds the pure second moment of the clipped vacuum
in $Z_4$ units by $e^{CVs}$. At any field this vacuum
majorizes the absolute ordered row coefficient after
multiplication by $\beta^{h'/2}$, including singular
matrices. The squared modulus of the distinguished
product is bounded by

$$
       \prod_{i\ \mathrm{still\ distinguished}}
              (\beta^{-200}+\mathbf1_{\mathrm{bad\ cube}\ i}).
$$

Expand and use (7) on every sublist. Its pure expectation
is bounded by $(2\beta^{-200})^{l'}$ eventually.
Cauchy–Schwarz thus gives a terminal bound
$e^{CVs}\beta^{h'/2}\beta^{-99l'}$ for nonempty words.
The empty word costs one.

Now take $L=\lfloor\beta^{441/1760}\rfloor$ and
$\lceil N/L\rceil$ steps per axis. For clarity the
changes from fixed support are as follows.

* An intact cube can be touched with conditional probability
  at most $C R/N$. When missed it produces two copies or
  zero with mean one, and the reflected cube has the same
  bounds. Distinct centers in the retained interiors keep
  their multiplicity bound. At a first touch drop the
  distinction and expand the whole scalar into monomials,
  including quaternion multiplication across half links.
  The log cost is at most $C R$, with at most $C R$
  elementary linear factors per child. This expansion
  precedes the reflected two-half inequality. One can
  maximize the product of the two resulting norms after
  charging the absolute coefficient sum.
* The expected number of first touches is at most
  $CkR/L$. Hence $\mathbb E l'\ge(1-C R/L)l$ by the
  same estimate on distinguished cubes. The mean number
  of elementary factors at any step is at most $C k R^2/L$.
  Indeed a later cut of one elementary factor adds only
  bounded log cost with probability at most $2/N$.
  As in the single-factor gluing rule of signed reflections
  §3, the mean number of its descendants is one. Summing
  all scalar log costs gives at most $C k R^2/L$.
  The four coherent coordinate changes cost $C h$
  in the logarithm and $\mathbb E h'=h$.
* For a whole original cube, the probability that the
  composed fold image meets its footprint is bounded
  by $C(L+R)^4/V$. Indeed in one direction the image
  is an arc of mean length at most $8+32L$ invariant
  under integer shifts in law. Enlarging it by $R+2$
  at each end bounds the probability of meeting the
  fixed projected interval by $C(L+R)/N$. The four
  axes are independent. This uses the entire cube
  interval once, with **no** extra factor $R^4$.
  Every descendant of a touched monomial lies in the
  inverse image of that initial footprint. With the
  row sites included, nonemptiness thus has probability
  at most $C(k+h)(L+R)^4/V$.

The terminal pressure therefore costs at most
$C(k+h)s(L+R)^4$ after taking roots. The exponents give

$$
 \frac{R^2}{L}\le C\beta^{-1/1760}(\log\beta)^8,\qquad
            s(L+R)^4\le C\beta^{-1/440}.
$$

Both tend to zero. The expected terminal distinguished
gain is at least $60l\log\beta$ in negative log units
eventually. This proves (8) for arbitrary overlaps of
the ordinary factors and for any fixed multiplicity
bound on distinguished centers.

[Exact diagnostics](check_wilson_local_spectral_filter_dec13.py)
check the local commutator calculation, polynomial
compression, skew congruence, clipping and fold powers.
The shift is still present in the inverse. Its removal
requires the signed sum over all restored pairs, including
ones whose two slots are at different sites.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
