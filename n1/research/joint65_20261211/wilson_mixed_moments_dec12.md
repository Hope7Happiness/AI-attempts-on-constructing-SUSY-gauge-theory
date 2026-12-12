# Mixed angular and magnetic moments in the physical Wilson trace

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **b9c82d1090e4070ee938f74c128929838f6ef85e**.

## 1. One slice with unprojected intermediate colors

Use [the original Wilson thermal family](wilson_thermal_tails_dec12.md)
on $N^4$, $8\mid N$, $4\le\beta=4/g^2\le B_0\log N$ and real
$m$ in a fixed compact interval $J\subset(-1,\infty)$. Space
and gauge links are periodic, fermion time antiperiodic, the
Majorana exponent negative with division by $\operatorname{Pf}(C)$.
Let $B$ denote multiplication by the spatial Wilson weight times
the [entire Fock density](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
and $K$ the positive convolution of the fundamental crossing
weights. Write $G=B^{1/2}K^{1/2}$, $T=G^\dagger G$ and
$T'=GG^\dagger$. Their two thermal densities on the gauge
invariants are $\rho=T^N/Z_1$ and $\rho'=(T')^N/Z_1$, with the
actual partition $Z_1$. Use physical orthonormal eigenvectors
$v_i$ of $T$ of eigenvalues $\tau_i$, and put $Y_i=K^{1/2}v_i$.
Both factors of $G$ are injective with dense range at fixed
cutoff. The spatial-centered eigenvectors are
$B^{1/2}Y_i/\sqrt{\tau_i}$. For a differential expression $W$
on the full gauge and Fock space define the quadratic reading

$$
 \mathcal I(W)=Z_1^{-1}\sum_{i\ \mathrm{states}}\tau_i^{N-1}
                        \|B^{1/2} W Y_i\|_2^2 .                       \tag{1}
$$

Here the norm integrates spatial product Haar and sums Fock
coordinates. The vectors $WY_i$ may have color. No Gauss
projector intervenes among the factors of $W$.

Take real left or right skew derivatives $D$ on individual
spatial links with generators $-i\sigma_j/2$, where $\sigma_j$
are the Pauli matrices. Let $d=D/\sqrt\beta$. Use any finite
list of spatial faces, with deficits $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$
and

$$
              M=\left(1+\beta\sum_{f\ \mathrm{listed\ faces}}E_f
                         \right)^{1/2}.
$$

For arbitrary positions, repetitions, and fixed nonnegative
integers $p,a$, our first bound is

$$
      \boxed{\mathcal I(M^p d_1\cdots d_a)\le C_{p,a}.}               \tag{2}
$$

The constants also depend on the fixed list size and $J,B_0$.
The mixed moments here involve the spatial density on a vector
**after** differentiation. The two separate thermal moment
bounds on $\rho$ and $\rho'$ do not give (2) by scalar Hölder.

## 2. Derivatives of the spatial weight

First let $D$ be any real combination of a bounded number of
the derivatives with coefficients of modulus at most one.
Enlarge the face list to include the faces incident to its
links. At each gauge field and for every fixed $j\ge1$,

$$
 |dM|\le C,\qquad
           \|B^{-1/2}(d^jB) B^{-1/2}\|\le C_j M^j .                   \tag{3}
$$

The first derivative of a deficit is bounded by $C\sqrt{E_f}$
since a differentiated half trace reads an imaginary quaternion
coordinate in a rotated frame. All positive-order derivatives
are bounded. This gives the first inequality and bounds the
first scaled derivative of the log of the scalar Wilson
weight by $C M$, the higher ones by $C_j$. The ordinary
derivatives of the exponential satisfy the resulting power
bound by Leibniz' rule.

For the Fock part differentiate the [original coherent integral
(4), (8)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md).
Each hit on its quadratic spatial action inserts a sum of a
bounded number of pairs of bounded site rows on the marked
bonds. Further derivatives hit those same hops or insert
further pairs. All simultaneous products stay inside the
one coherent integral. The [canonical metric (4)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
bounds each joint relative matrix by a constant for the fixed
order, uniformly on $J$. Together these facts give (3), also
with mixed derivatives and the union of the incident faces.
At fixed cutoff every eigenvector used here is smooth because
$K^{1/2}$ has factorially decaying harmonic multipliers on each
bond. For every fixed number of derivatives the differentiated
$K^{1/2}$ is trace class there. Thus the manipulations below
can be done first on finite eigenvector sums and then passed
to absolutely convergent sums.

## 3. A closed interpolation estimate

Fix $n\ge1$ and write $I_a=\mathcal I(M^{n-a}d^a)$,
$0\le a\le n$. By [the thermal exponential tails
(2)](wilson_thermal_tails_dec12.md),

$$
 \begin{aligned}
 I_0&=\operatorname{Tr}\rho' M^{2n}\le C_n,\\
 Z_1^{-1}\sum_{i\ \mathrm{states}}\tau_i^N\|d^n v_i\|_2^2&\le C_n.
 \end{aligned}                                                       \tag{4}
$$

For the second line the generator preserves each tuple of
electric labels $l_e$ (twice the spin). Its scaled norm there
is bounded by $C\sum_{e\ \mathrm{marked\ links}}(l_e+1)/\sqrt\beta$.
Every fixed moment is bounded by the exponential tail for
$l_e\log(1+l_e/\beta)$, splitting at $\beta$.

For $0<a<n$ integrate by parts on one copy of $d^aY_i$
in $I_a$. The term differentiating the other vector is
bounded by $\sqrt{I_{a-1}I_{a+1}}$. With $p=n-a$ the term
differentiating the coefficient satisfies

$$
 \|B^{-1/2}d(M^{2p}B)B^{-1/2}\|\le C_n M^{2p+1}
$$

by (3). Summing with the positive weights of (1) gives

$$
 I_a\le\sqrt{I_{a-1}I_{a+1}}+C_n\sqrt{I_{a-1} I_a}.
$$

Consequently for every $\epsilon>0$

$$
        I_a\le\epsilon I_n+C_{n,\epsilon} I_0,\qquad 0<a<n.           \tag{5}
$$

Indeed Young's inequality first gives
$I_a\le\delta I_{a+1}+C_{n,\delta} I_{a-1}$ for arbitrary
$\delta>0$. Inductively replace $I_{a-1}$ by an arbitrarily
small multiple of $I_a$ plus a multiple of $I_0$, and absorb.
This proves the one-step estimate with $I_0$ in place of
$I_{a-1}$ and arbitrary first coefficient. Iterate to $n$.

## 4. Closing the top derivative

For commuting variables $x,y$ we have real coefficients $c_{na}$
depending only on $n$ with

$$
 x^n y^n=\tfrac12(x^{2n}+y^{2n})
       +\sum_{\substack{0\le a<n\\\mathrm{polynomial\ powers}}}
          c_{na}(xy)^a (x-y)^{2(n-a)} .                              \tag{6}
$$

Indeed $p_n=x^{2n}+y^{2n}$ has $p_0=2$,
$p_1=(x-y)^2+2xy$ and $p_n=p_1 p_{n-1}-(xy)^2p_{n-2}$.
At $x=y$ the pure $(xy)^n$ coefficient is two.

On the **unrestricted** transfer apply (6) to left and right
multiplication by $d$. Since $d$ commutes with $K^{1/2}$, for
the iterated commutator $\operatorname{ad}_d A=dA-Ad$ we have

$$
        \operatorname{ad}_d^j T=K^{1/2}(d^j B)K^{1/2}.
$$

Take the diagonal on $v_i$ times $(-1)^n\tau_i^{N-1}/Z_1$ and
sum. The left side is $I_n$, because $d^\dagger=-d$. The first
term on the right gives exactly the second line of (4), by
using the eigenvalue on the left or the right. For $a<n$,

$$
 \begin{aligned}
 \big|\langle v_i,d^a\operatorname{ad}_d^{2(n-a)}T\,d^a v_i\rangle\big|
 &=\big|\langle d^aY_i,(d^{2(n-a)}B)d^aY_i\rangle\big|\\
 &\le C_n\|B^{1/2}M^{n-a} d^aY_i\|_2^2 .
 \end{aligned}
$$

Thus (3)–(5) give

$$
 I_n\le C_n+C_n\sum_{\substack{0\le a<n\\\mathrm{derivative\ orders}}} I_a
          \le C'_n+\tfrac12 I_n .
$$

This includes $n=1$ directly. For $n=0$ the reading of the
identity is one. With $n=p+a$ this proves (2) for powers of
one linear combination. Polarizing in the coefficients bounds
the sum over orderings of a list of $a$ derivatives, with any
repetitions. Interchanging two adjacent derivatives costs their
commutator, either zero or a signed $\beta^{-1/2}$ times one
scaled derivative on the same link. Induction on $a$ therefore
gives the ordered estimate by division by $a!$. Enlarging the
list for each linear combination to the same union of incident
faces is legitimate by positivity and $M\ge1$.

## 5. Differential products and the spatial slice

We specify the class of products used below. The number of
factors of the following kinds, and the number of open matrix
indices, are bounded independently of $N,\beta$.

* Use scaled derivatives as above, canonical $c,c^\dagger$ at
  specified sites, and components of $\sqrt\beta(U_f-1)$ on
  spatial faces, including their adjoints and imaginary
  quaternion parts. These components are bounded by
  $\sqrt{2\beta E_f}$.
* Allow unitary fundamental or adjoint transports on spatial
  paths, fixed spin and color matrices of bounded norm, and
  ordered contractions. A path may have marked generator
  insertions at a bounded number of steps. Keep intermediate
  path products as matrices. All positions can depend on the
  path. The total length $h$ counts all path hops including
  repetitions and all unscaled elementary link entries.
* Allow sums of these terms with absolute scalar coefficient
  sum at each $h$ at most $C e^{-\eta h}$ for fixed $\eta>0$.
  A fixed polynomial in $1+h$ can be absorbed by reducing
  $\eta$. Matrix products along a path use the supplied
  unitary metric. Their entries are bounded by the product
  of the marked matrix norms, independently of $h$.

For any such product or sum $W$,

$$
     \mathcal I(W)\le C_W,\qquad
     \mathcal I(W_{h>H})^{1/2}\le C_W e^{-\eta' H}
          \quad(0<\eta'<\eta).                                       \tag{7}
$$

Indeed move all derivatives to the right. Each positive-order
hit on a scaled face is uniformly bounded. For $r$ hits on
paths there are at most $C_r(1+h)^r$ choices of marked steps.
Every scaled hit gives a factor $\beta^{-1/2}$ there. For the
remaining multiplication move $B^{1/2}$ through each canonical
operator by the [bounded half similarities](wilson_clifford_static_dec12.md)
in §1 there. A term with $p$ undifferentiated scaled faces and
$a$ derivatives on the right is now bounded in the norm of (1)
by $C(1+h)^r \mathcal I(M^p d_1\cdots d_a)^{1/2}$ with at most
$p$ faces needed in $M$. Apply (2) and the triangle inequality.
These arguments also apply with a bounded number of output
color components. All sums are smooth termwise at each fixed
cutoff.

The class is closed under fixed products, adjoints and
$W\mapsto B^{-1} W B$. For the last assertion write $B=vF$
with $v$ the spatial Wilson weight and $F$ the canonical
density. Then

$$
             B^{-1}d B=d+(d\log v)+F^{-1}(d F).                     \tag{8}
$$

Here the parentheses mean coefficient differentiation.
The second term is a sum of transported scaled imaginary
spatial face coordinates on the incident faces, by differentiating
$-\beta E_f$. For the last term the [joint coherent rule
(4), (8)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md)
expresses $d F$ as a bounded sum of canonical pairs distributed
on the two sides of $F$. Multiplying on the left by $F^{-1}$
conjugates the left canonical factors. The action of $F^{-1}$
by conjugation on every linear factor uses [the one-particle
matrices (1), (3), (6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md).
Besides bounded on-site and one-hop matrices, the only needed
inverse is that of the spatial Wilson matrix
$H=(m+4)1-\tfrac12\sum_{i\ \mathrm{spatial\ axes}}(T_i+T_i^\dagger)$
with $T_i$ the adjoint spatial shifts. Its series is

$$
 H^{-1}=\frac1{m+4}
       \sum_{\substack{j\ge0\\\mathrm{walk\ lengths}}}
       \left(1-\frac{H}{m+4}\right)^j .                               \tag{9}
$$

For a specified row, each length $j$ has six choices per hop,
each with scalar coefficient $1/[2(m+4)]$ per step. The color
rotations along the walk remain intact. Thus the total
coefficient at that length is bounded by a constant times
$[3/(m+4)]^j$, uniformly geometric on $J$. The transpose
has the same bound. This proves closure, including for the
constant term arising from the coherent integral. No inverse
of a spacetime Majorana matrix is used.

Finally for $\mathcal X=B^{1/2} W B^{-1/2}$ the adjoint on
smooth vectors is $B^{1/2}(B^{-1}W^\dagger B)B^{-1/2}$. In the
physical eigenbasis of $T'$ the mean square norm of $\mathcal X$
is (1). Hence both

$$
     \operatorname{Tr}\rho'\mathcal X^\dagger\mathcal X,\qquad
     \operatorname{Tr}\rho'\mathcal X\mathcal X^\dagger
                 \quad\text{are bounded by }C_W .                     \tag{10}
$$

These are quadratic readings with unrestricted intermediate
states. They hold also for every fixed ordered product of the
similarities and their adjoints by closure. In particular
$K^{1/2}B W K^{1/2}=G^\dagger\mathcal X G$ has bounded
normalized trace against $T^{N-1}$, by (1) and Cauchy–Schwarz.
All constants refer to fixed numbers of marks and derivative
orders. No estimate uniform in a growing number of derivatives
or for a continuum-rescaled current is asserted.
