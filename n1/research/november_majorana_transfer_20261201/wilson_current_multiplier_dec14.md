# Moving the complete Wilson current through one thermal step with polynomial error

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14–15 December 2026, Los Angeles. Input main
**587d1052ba508fb9ea28f99c89eb09eb8854f7e2**.

## 1. The two action matrices

Use [slice covariance (1)–(7)](wilson_slice_covariance_dec14.md)
**25d5dcbd3ef3dcc45028428460e7c6e2d30a2498** at
**dd6d729366a144db0b3e2f7a97617d2c1dd47f10**.
The negative-exponent Wilson–Majorana integral keeps the
original charge divisor, signed thermal partition $Z_N$,
periodic gauge and spatial spin, antiperiodic time spin,
$|m|\le1/2592$, $\beta=4/g^2$ and $\beta/\log N$
in a compact positive interval. Write $B=vF$ for the
spatial Wilson weight times the canonical Fock density and
$K$ for the kinetic convolution. Keep the actual Gauss
space and the positive eigenvalues $\lambda_i$ of
$T'=B^{1/2}K B^{1/2}$. For $\sigma=\pm1$ use the parity
column $\Psi$ of slice covariance §1, including the right
index, and its normalized reading $\Phi_\Psi$.

For a spatial differential expression $W$ write
$R=B^{1/2}W B^{-1/2}$. In the paired bases of
[second current §§1,3](wilson_charged_spectrum_dec13.md)
**2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9** use

$$
 {\cal J}(W)=
     \frac{(R\Psi,\overline{R^\dagger\Psi})}{\|\Psi\|_2}.
$$

Complex conjugation makes this map linear. The pair
norm is the square root of the sum of the two squared
Hilbert–Schmidt norms. Write $r$ for the multiplier
$\lambda_j/\lambda_i$ on entry $ij$ in the first slot
and $\lambda_i/\lambda_j$ in the second slot. Write
$s=r/(1+r)$, a positive contraction. In particular
$\|{\cal J}(W)\|^2=\Phi_\Psi(\{W^\sharp,W\})$, where
$W^\sharp=B^{-1}W^\dagger B$ and the braces add the
two products in opposite orders.

The spatial profile is $V_s^{-1/2}$ at every site,
$V_s=N^3$. Keep the full unit coefficient list of the
eight clover–gluino fields at zero total spatial momentum
in [the current sheet (1)–(3)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**.
Write $W_{\rm phys}$ for its actual uncentered sum,
including $1/g$ and both temporal placements.

We will also use rows with relative displacement.
Take one of the six spatial rows $Z=(x,p)^T$ of slice
covariance §1, the three oriented face coordinates and
the three corrected derivatives in one color. At site
$y+z$ transport its color to $y$ by the adjoint path in
coordinate order for $z\in\mathbb Z^3$. Put the transport
on the left and contract with the color of one component
of the canonical column $\xi=(c,(c^\dagger)^T)^T$ at $y$
in annihilator then creator order. The derivative acts to
the right. Sum in $y$ with the same constant profile.
For a smooth row symbol $q$ in the two lists, write

$$
 q(k)=\sum_{z\in\mathbb Z^3\ {\rm displacements}}
                       q_z e^{ik\cdot z},\qquad
 L_j(q)=\sum_{z\in\mathbb Z^3\ {\rm displacements}}
                       (1+|z|_1)^j\|q_z\| .
$$

The momentum $k$ is on the continuous spatial torus,
with spatial fermion momentum $-k$. We use the actual
paths for the indicated integer lifts, also on the
finite lattice. Use $W(q)$ for the sum with coefficients
$q_z$ in this basis, $J(q)={\cal J}(W(q))$. In particular
there is no intermediate projection of colored factors.

### 1.1. Free symbols

Let $C=C(k)$ be the symbol of the spatial curl and
$X=C^\dagger C$. For $F_0=F(1)$ let $S_0$ represent
$F_0\xi F_0^{-1}$ as in
[the Fock proof (4)–(6)](../joint65_20261211/wilson_fock_limit_dec12.md)
**f16b0bda11775e81fbec2a49f78dcd4f758888c7**.
Use the matrix

$$
 \begin{aligned}
 M_{\rm g}(k)&=
 \begin{pmatrix}
     1+CC^\dagger/2&-2C\\
     -(1+X/4)C^\dagger/2&1+X/2
 \end{pmatrix},\\
 M(k)&=M_{\rm g}(k)\otimes S_0(-k)^{-1}.
 \end{aligned}                                                       \tag{1}
$$

Let $q_{\rm phys}(k)$ denote the **symbol** of the following flat
input for $W_{\rm phys}$.
Use the four-leaf magnetic averages of $x$, with all
orientation signs and Fourier phases. For an electric
plane $0i$ take $(1+e^{-ik_i})p_i$. For its gluino
and that of the magnetic field, use the annihilation
rows of $S_0(-k)^{-1}\xi$ or the creation rows of
$\xi$, with the original antisymmetric spin matrix
and Clifford coefficients. The use of the full inverse
in the first case is **before** centering. Centering
multiplies the two kinds of rows on the right by
$S_0(-k)^{1/2}$, giving the half powers of the sheet
formula, with no rescaling. The symbol has bounded
$L_j$ for every fixed $j$ uniformly in the mass.

Write $J_{\rm f}(q)$ for the two free vacuum amplitudes
of these rows, over the continuous $k$ torus with measure
$d^3 k/(2\pi)^3$ and Euclidean spin, color and polarization
metric. Explicitly, the second is the vacuum bra amplitude
of the centered row and the first the conjugate vacuum bra
amplitude of its centered adjoint. Use face rows $C/\sqrt h$
and derivative rows $\sqrt h\,\Pi/4$ in the bra amplitude,
where $a$ is the squared length of $(e^{ik_i}-1)_i$,
$h=\sqrt{a(a+4)}$ and $\Pi$ projects on the transverse
bonds at nonzero momentum. Set those rows zero at zero.
For the canonical column use $S_0(-k)^{1/2}$ followed
by the empty-state annihilation projection in the sheet
proof. Adjoint the centered field before taking its
bra amplitude in the other slot, including reversal
of the derivative sign and conjugation of the Fourier
coefficients in position space. The free ratio $r$
in the first slot is $e^{\omega(k)+E_m(-k)}$, and in
the second its reciprocal, where $2\cosh\omega=2+a$
and $e^{\pm E_m}$ are the eigenvalues of $S_0$.
Thus the squared amplitudes for $q_{\rm phys}$ give exactly
the reference in sheet (3). We have

$$
           J_{\rm f}(qM)=r J_{\rm f}(q),\qquad
           \|J_{\rm f}(q)\|\le C_1\sup_k\|q(k)\| .                   \tag{2}
$$

Indeed the boson bra column is an eigenvector of (1)
with eigenvalue $1+a/2-h/2=e^{-\omega}$ by multiplication.
Changing the derivative sign gives the reciprocal.
The Fock rows have the matching factors by the spectral
projection and its adjoint. These computed amplitudes
are bounded uniformly, including in the massless limit.

### 1.2. Estimates

For both parity columns the following constants are
independent of the period, the mass and the unit list.

$$
 \begin{aligned}
 \|J(q)\|&\le C_1 L_3(q),\\
 \|{\cal J}(W_{\rm phys})-J(q_{\rm phys})\|&\le C_1\beta^{-1/2},\\
 \|sJ(q)-(1-s)J(qM)\|&\le C_1\beta^{-1/4}L_6(q).
 \end{aligned}                                                       \tag{3}
$$

In the scalar product linear in the second argument,

$$
 \boxed{\begin{aligned}
 &|\langle J(q_{\rm phys}),J(q)\rangle
                -\langle J_{\rm f}(q_{\rm phys}),J_{\rm f}(q)\rangle|\\
 &\quad\le C_1[\beta^{-1/50}\sup_k\|q(k)\|
            +\beta^{-3/32}L_0(q)+\beta^{-1/4}L_6(q)] .
 \end{aligned}}                                                      \tag{4}
$$

The supremum in the first term matters for a family
of functions with increasing derivatives.

## 2. From paths to spatial sums

Use [charged slice §2](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**
with [mixed moments (2), (7)–(10)](../joint65_20261211/wilson_mixed_moments_dec12.md)
**aba50ca419663d79fbac18cbc42ea8bcfc620948**.
For radius at most $C_1 n$, $n\ge1$, a single odd
expression and its $\sharp$ of local norm at most $b$
cost at most $C_2 n^{3/2} b$ in the pair norm after the
spatial sum. Here local norm is $\Phi_\Psi(W^\sharp W)^{1/2}$.
Indeed disjoint supports anticommute before projection.
Each surviving displacement costs at most $2b^2$ by
Cauchy–Schwarz and the profile square sum and there
are at most $C_2 n^3$ such displacements. If $\sharp$
adds walks of length $l$, use this argument separately
on each displacement with $n+l$ and the exponential
coefficient sum at that length. Equivalently in the
anticommutator expand the $\sharp$ factor first and
use both local norms of each piece, as in
[charged contacts §2](wilson_charged_contacts_dec13.md)
**bee2ba1c24735add79de90f99d7d72edadd5c864**.

We detail the bounds for such expansions. The canonical
conjugations $F^{\pm1}\xi F^{\mp1}$ are given by the two
triangular factorizations of
[the row metric (1)–(6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
**91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9**.
The inverse scalar spatial Wilson matrix has walk ratio
$3/(4+m)<1$ uniformly. Multiplication by the finite
pairing stencils preserves exponential sums. The terms
$F^{-1}(dF)$ are bounded sums of scalar and quadratic
canonical rows with the same type of walks and a
factor $\beta^{-1/2}$ by mixed moments §5. In $\sharp$
a corrected derivative is $-p-F^{-1}(dF)$.
A single scaled derivative hitting an unscaled path
of length $n$ costs $C_1 n/\sqrt\beta$ by the product
rule. Thus a basis row with $n=1+|z|_1$ costs locally
at most $C_1(1+n/\sqrt\beta)$ in either norm. In fact
after expanding $\sharp$ the non-scalar factors are
unitary path products with at most one marked generator,
a bounded number of canonical factors, and at most one
$x$ or $p$. The same estimate holds upon taking
$\sharp$ of each expanded piece, with a polynomial
in the extra walk length absorbed in its exponential.
This proves the first line of (3).

When two paths of total length $n$ with the same endpoints
lie in a lifted box and have the same displacement, their
difference costs at most $C_1 n^2/\sqrt\beta$ in a local
norm beside such a row, for $n\le\sqrt\beta$. Sort their
steps and telescope at most $C_1 n^2$ swaps, charging
one scaled adjacent face divided by $\sqrt\beta$ per swap.
Use mixed moments with this one extra face. A derivative
hitting the swapped face costs at most $C_1/\sqrt\beta$,
and one hitting the other path factors costs at most
$C_1 n/\sqrt\beta$ multiplying the face difference.
This also gives the bound for $\sharp$. All colors are
kept in the contractions so that no exponential count of
individual matrix entries occurs. The same cost works
for longer paths by the two separate local bounds,
including wraps.

For the second line of (3), use exactly sheet (1).
For a temporal row let $d_i^j$ sum the outgoing left and
incoming right scaled derivatives. Converting the latter
to a left derivative rotates its three components by
the original incoming bond. The annihilator insertion is

$$
 (F^{-1}c F)
  [d_i^j+(d_i^j\log v)/2+F^{-1}(d_i^j F)/2].
$$

For a creator the bracket precedes the creator. The last
term costs $C_1/\sqrt\beta$ after the spatial sum. Passing
the corrected derivative to the left costs just the hits
on walk coefficients and canonical similarities, again
$C_1/\sqrt\beta$ after the exponential length sum.
Straighten the walks to the coordinate paths of the
basis by the preceding swap estimate, including the
connectors from all clover bases. This gives the phases
and the annihilation and creation choices defining $q_{\rm phys}$.
For each unstraightened length $n$ the extra factor
$C_1 n^{3/2}$ from displacements and the polynomial cost
of the comparison are summable. No thermal inverse of a
zero mode is used.

## 3. The kinetic operation on paths of increasing length

First take a single basis term $W_y$ with $n=1+|z|_1\le
\beta^{1/8}$. Include all the touched links in a set $S$,
including those in $(d\log v)/2$. With $L=K^{1/2}$ and
the kinetic column $\Xi=U^\dagger\Psi$ from the polar
decomposition $B^{1/2}L=U(LBL)^{1/2}$, put

$$
 \begin{aligned}
 J_S&=-2\sum_{\substack{e\in S\ {\rm bonds}\\
                            j\ {\rm color\ generators}}} d_{e,j}^2,\\
 {\cal P}(W_y)&=W_y+[J_S,W_y],\\
 E_y&=L^{-1}W_y L-L{\cal P}(W_y)L^{-1}.
 \end{aligned}
$$

The inverse powers cancel on the untouched links. Work
first on finite harmonic sums. The difference from
[kinetic transport (3)–(8)](../joint65_20261211/wilson_kinetic_transport_dec12.md)
**638320f46db1e1318213e67d8cd290322bcb3a58**
is that the approximation is now only linear and the
number of links can exceed any fixed multiple of
$\log\beta$. We prove

$$
 \frac{\|E_y\Xi\|_2+\|E_y^\dagger\Xi\|_2}{\|\Psi\|_2}
                   \le C_1 n^2 \beta^{-1/2}(1+\log\beta)^6 .         \tag{5}
$$

At doubled spins $l_e$ the eigenvalue of $J_S$ is
$\sum_{e\in S\ {\rm bonds}}l_e(l_e+2)/(2\beta)$.
Write $\Lambda$ for the product on $S$ of the scalar
kinetic multipliers $2e^{-\beta} I_{l_e+1}(\beta)/\beta$,
where $I_j$ is the modified Bessel function.
Every nonzero block of $W_y$ has

$$
          \sum_{e\in S\ {\rm bonds}} |l'_e-l_e|\le C_1 n
$$

between input and output. This follows by tensoring
each adjoint step and the bounded number of fundamental
faces, with no change of labels at a derivative.
For $u=\max_{e\in S} l_e$ on the input, the norm of
$W_y$ on that shell is at most
$C_1[\sqrt\beta+1+(u+C_1 n)/\sqrt\beta]$. The same
bound holds for its adjoint. This uses only the
unitarity of the path and the derivative norm on a
fixed label, including the shifted label if the path
acts first.

Restrict both sides first to maximum at most
$2\sqrt\beta\log\beta$. For the diagonal matrix
$D_S=\log\Lambda+J_S$ subtract a common scalar.
The Bessel expansion (6) there, through its first
correction, gives
$\|D_S\|\le C_1 n(1+\log\beta)^4/\beta$ on this range.
Across a nonzero block the two values of $J_S$ differ
by at most $w=C_1 n(1+\log\beta)/\sqrt\beta$.
Group the **total** $J_S$ into consecutive intervals
of length $w$. Only a bounded number of intervals
on each side can meet a given one. On a pair of such
meeting intervals, subtract one common endpoint from
both restrictions of $J_S$. For the map
$\operatorname{ad}_J X=J_{\rm out}X-XJ_{\rm in}$
this gives $\|\operatorname{ad}_{J_S}\|\le C_1 w$
in operator norm on the rectangular block space.
Put $\mathcal D=\operatorname{ad}_{J_S-D_S}$.
On that space the map taking $W_y$ to $E_y$ is exactly

$$
     e^{\mathcal D/2}-e^{-\mathcal D/2}(1+\operatorname{ad}_{J_S}).
$$

The terms through first degree sum to
$-\operatorname{ad}_{D_S}$. The exponential series
therefore bounds its norm by $C_1(w^2+\|D_S\|)$.
Multiplying by $C_1\sqrt\beta$ and summing by the
bounded number of neighboring intervals on either
side gives (5) on this band. This use of a rectangular
operator norm avoids any count of tuples of spins.

For input maximum $u>\sqrt\beta\log\beta$ use instead
the diagonal $-\log\Lambda$. By the
[adjacent ratio bound](../wilson_physical_flux_current/screening.md)
**b94a1c81f6fa372c762f1f9b66c21eb205e77c36**,
$1\le I_j(\beta)/I_{j+1}(\beta)\le1+2(j+1)/\beta$.
The new interval width can be taken to be

$$
          1+C_1 n\log(1+C_1(u+n+1)/\beta).
$$

Use the two exponentials separately after subtracting
a common endpoint. The two restrictions of $J_S$ cost
at most $C_1 n(u+C_1 n+1)^2/\beta$. The same grouping
thus gives for $E_y$ or $E_y^\dagger$ on that input shell
an operator bound

$$
       C_1(\beta+u+1)^{C_1}
                 \exp[C_1 n\log(1+C_1(u+n+1)/\beta)] .
$$

The norm of the input shell of $\Xi$, divided by
$\|\Psi\|_2$, is bounded by $C_1\sqrt n\,
e^{-c\min(u^2/\beta,u)}$ by
[charged tails (1)](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**.
Up to $\beta$ the exponent loss is at most
$C_1 n u/\beta$, absorbed since $n/u\to0$ uniformly
here. Above $\beta$ it is absorbed since $n/\beta\to0$.
Summing in $u$ costs less than every fixed inverse
power of $\beta$. Indeed the starting Gaussian exponent
has size $(\log\beta)^2$. Apply this estimate to the
part outside the first two-sided band. Its input
maximum necessarily exceeds $\sqrt\beta\log\beta$
by the shift bound, also after taking adjoints.
Restrictions on either maximum commute with the interval
decomposition. This proves (5) and convergence on the
claimed vectors.

On disjoint supports these errors with their untouched
links canceled anticommute with one another's adjoints.
At fixed cutoff they preserve smooth vectors since label
shifts are bounded and the multiplier ratios grow at most
polynomially. Thus (5) costs just $C_1 n^{3/2}$ extra
after the spatial sum, by the same displacement proof on
$\Xi$. For $W_1=B^{-1}{\cal P}(W)B$, the transfer identity
[odd spectrum (9)](../joint65_20261211/wilson_odd_spectrum_dec12.md)
**1636635cdf20454b26a61d527e62a8ed91c01581**
is algebraic for this choice of $\mathcal P$ as well.
Explicitly $T E T=L B W K B L-L B K{\cal P}(W)B L$,
where $T=LBL$, $E$ and $W$ include the spatial sums.
Between paired eigenvectors,

$$
 \lambda_j R_{ij}-\lambda_i(R_1)_{ij}
        =\sqrt{\lambda_i\lambda_j}\,(U E U^\dagger)_{ij},
 \qquad R_1=B^{1/2} W_1 B^{-1/2}.
$$

Divide by $\lambda_i+\lambda_j$, use that $\Psi$ is
diagonal in the joint parity basis and take also the
adjoint identity. The right multiplier is at most $1/2$.
This bounds $s{\cal J}(W)-(1-s){\cal J}(W_1)$ in norm
by $C_1 n^{7/2}\beta^{-1/2}(1+\log\beta)^6$.

## 4. Identifying the successor

We record the algebra before replacing paths by the
specified ordered ones. The leading rules in a common
transported color, with the incidence signs of $C$,
are

$$
 \begin{array}{c|cc}
         & x & d\\ \hline
 {\cal P} & x-2Cd & d\\
 B^{-1}(\,\cdot\,)B & x & d-C^\dagger x/2 .
 \end{array}                                                         \tag{6}
$$

In fact the Casimir commutes with $d$. On multiplication
by $x_f$ its commutator is
$-2\sum_{\substack{e\ {\rm incident\ bonds}\\ j\ {\rm color\ generators}}}[(d_{e,j}^2 x_f)+2(d_{e,j}x_f)d_{e,j}]$,
where the sum is over incident bonds and color generators.
The second derivative in parentheses is bounded by
$C_1/\sqrt\beta$. The first derivative in parentheses
is the transported incidence times $1/2$ with an error
bounded by the chord of that face times a constant.
This follows by inserting the generator at the hit
and bringing it to the face base. The transported rule
for $d\log v$ is the exact signed incidence sum on the
incident faces times $-1/2$, by the same computation on
the scalar quaternion coordinate. The similarity on $d$
also has $F^{-1}(d F)$ as in §2.

For a path coefficient preceding $x$ or $d$, the terms
differentiating it in $[J_S,W_y]$ have one hit at cost
$C_1 n/\sqrt\beta$ or two at cost $C_1 n^2/\beta$.
This includes a derivative on the coefficient and
one on a scaled face. More explicitly the extra terms
for a multiplication $O$ before $W$ are
$-2\sum_{\substack{e\ {\rm touched\ bonds}\\ j\ {\rm color\ generators}}}[(d_{e,j}^2O)W+2(d_{e,j}O)d_{e,j}W]$,
summing the touched links and three generators.
Corrected $p$ includes a fixed number of transported
faces in addition to $d$, so these rules cover all
terms. The local norm of the error, also after
$\sharp$ and the final similarity, costs at most
$C_1 n^2/\sqrt\beta$ for $n\le\beta^{1/8}$, allowing
exponentially summable additional walks. To verify
the count, each summand after the indicated hits has
at most two derivatives still to act, with a bounded
number of scaled faces and canonical factors. Moving
these derivatives to the right costs a fixed multiple
of $(1+(n+l)/\sqrt\beta)^2$ at added walk length $l$
by mixed moments (2),(7)–(9). A hit on a face chord
error preserves its $1/\sqrt\beta$ factor because
the derivative is scaled. Hits on the bounded number
of incident faces have bounded multiplicity. All fixed
powers of $1+l$ sum against the walk bound. The local
bounds also hold for the expanded adjoint terms as
in §2, hence sum with the displacement cost there.

At leading order $p=d-C^\dagger x/4$. Apply (6) in
order, first the kinetic operation and then similarity.
This gives

$$
 \begin{aligned}
 x'&=x-2C(d-C^\dagger x/2)
            =(1+CC^\dagger/2)x-2Cp,\\
 p'&=d-C^\dagger x/2-C^\dagger x'/4
            =(1+X/2)p-(1+X/4)C^\dagger x/2 .
 \end{aligned}
$$

The uncentered canonical column goes to $F^{-1}\xi F$.
The convolution stencil thus has free symbol $S_0(-k)^{-1}$
because the two spatial momenta add to zero. To see this
directly, move the fermion anchor by the displacement
of each walk, leaving the constant spatial profile
unchanged. Subtract the same displacement in the
boson Fourier phase. Differentiating a walk if needed
to order the product and connecting its endpoints
by the basis paths cost at most $C_1(n+l)^2/\sqrt\beta$
locally, by §2. Therefore $W_1$ for a single input
basis row agrees in the pair norm with $W(qM)$ to
$C_1 n^{7/2}/\sqrt\beta$ for its single phase $q$.
For $n>\beta^{1/8}$ apply the first bound of (3)
to both $q$ and $qM$, since $n^3\le\beta^{-1/4}n^6$
and $M$ has uniformly exponentially summable coefficients.
Together with (5) and summation over $z$ this proves
the last bound of (3).

## 5. The two contacts in the scalar product

Polarization with the conjugated second slot gives

$$
 \langle J(q_{\rm phys}),J(q)\rangle
    =\Phi_\Psi\big(\{W(q_{\rm phys})^\sharp,W(q)\}\big).
$$

Use displacements $z_0,z$ in the two symbols and relative
anchor $w$, with the second anchor at $y+w$ and the first
at $y$. The normalization amounts to averaging over $y$
and summing over $w$. Let $n=1+|z_0|_1+|z|_1$ and let $l$
be the total extra walk length from $\sharp$. For each
fixed pair of elementary input rows the sum of the absolute
walk bounds at $l$ is at most $C_1 e^{-c l}$ after absorbing
any fixed number of length factors by decreasing $c$.

First take $n+l\le\beta^{1/8}$. On disjoint supports the
odd anticommutator vanishes exactly. On the remaining
$C_1(n+l)^3$ possible relative anchors, order the paths
and canonical factors to the left of the corresponding
differentiations, retaining the order between the two
boson operators. In the first row replace $p^\sharp$ by
$-p$. Keep the full expansion of $\xi^\sharp=F^{-1}\xi^\dagger F$
component by component. Each hit on a path or similarity,
and each discarded $F^{-1}(dF)$, costs in expectation at
most $C_1(n+l)^2/\sqrt\beta$ times the walk bound by §2.
This includes a second hit when two derivatives occur.

With the paths in their indicated colors, let $U,V$
be the first and second boson factors (including the
first derivative sign), and $X_1,Y_1$ the canonical odd
factors. The retained terms, with the commuting path
coefficients in front, are exactly

$$
  U V\{X_1,Y_1\}+[V,U]Y_1 X_1 .                                     \tag{7}
$$

In fact the coefficient of $Y_1 X_1$ is $UV+VU-UV=VU$.
Boson derivatives on the other boson in $UV$ are retained.

### 5.1. The commutator contribution

Two faces commute. The commutator of two corrected
derivatives vanishes on distinct bonds and is the scaled
Lie bracket on one bond, at cost $C_1/\sqrt\beta$. Indeed
$p=v^{-1/2}d v^{1/2}$ as a differential operator. For
one face and one derivative, $[p_{e,j},x_f]$ is the
transported incidence divided by two up to the chord
error of §4. Reverse the sign for the opposite order.
With $z_0,z$ fixed this restricts $w$ to a bounded number
of values even if the paths are long. The paired color
indices are contracted by the transported incidence.
The remaining fermions are an ordered multiplication
product.

In the other term of (7) the canonical anticommutator is
a scalar. It requires the second fermion anchor to be the
endpoint of the first walk. The remaining factor is the
ordered boson product with the two colors joined along
the indicated paths. In this term move a first derivative
to the outer vector by $\sharp$ before comparing the
paths. For a first face use ordinary multiplication.
If the second row is a derivative it therefore acts only
on the other outer vector. The product-rule costs are
as above. In particular one never differentiates an
estimate for the difference of two frames.

For both contacts use the translated tree of slice
covariance §1 with $R=\lfloor\beta^{1/4}\rfloor$.
A fraction at most $C_1(n+l)/R$ of the translations meets
a box boundary on a connecting path. Use the uniform
local moment bounds for these terms. On the others each
bond of the path requires at most $C_1 R$ face swaps to
use the tree, at total expectation cost at most
$C_1(n+l)R/\sqrt\beta$ by the single-face mixed estimate
of slice covariance §4. This replaces the connecting paths
by identity between rotated rows. The two-vector argument
just given produces the Gram matrix in (1) of that proof,
with its first argument adjointed, hence with precisely
the first derivative sign already included. For the
commutator term it produces a flat incidence and the
ordered canonical factors in the frame.

Apply [charged fermions (1)](wilson_charged_fermions_dec13.md)
**a4fcdda233a77c6d923fda73f188f38baf9b7250** to those
canonical factors with their centering powers from
$\Phi_\Psi$. After expanding the first walk, each raw
canonical row is conjugated by $F^{1/2}$. Thus replacing
their reading by the corresponding centered flat thermal
reading costs $C_1\beta^{-3/32}$ times the walk bound,
only at the bounded number of incident positions. The
tree translations have already been averaged, including
the exceptional cuts with the preceding error. Restoring
the complete flat first walk gives the prescribed flat
$\sharp$ on that row. The thermal reading differs from
the empty-state reading by at most

$$
   \frac{C_1}{V_s}
      \sum_{k\ {\rm grid\ momenta}} e^{-N E_m(k)}\le C_2 N^{-3}.
$$

Here the column powers have bounded norm and
$E_m(k)\ge c |k|$ on the principal cube by the Fock
proof (5). The bound includes a possible zero block.

The total error for these operations, including the
initial overlap count, is bounded for each pair of
displacements by

$$
   C_1\left(\beta^{-3/32}+\beta^{-1/4}n^6\right).                     \tag{8}
$$

For clarity, if $n\le\beta^{1/8}/2$, walks outside the
short range have $l>\beta^{1/8}/2$ and the exponential
tail pays all polynomial costs of the two local bounds
and the displacement count, even on the torus. If
$n>\beta^{1/8}/2$, the product of the two basis-row
norms in §2 is bounded by $C_1 n^3(1+n/\sqrt\beta)^2$,
at most $C_2\beta^{-1/4}n^6$. The retained flat contacts
and the individual rotated two-vector entries are
bounded uniformly by their diagonal estimates. One can
therefore restore all displacements and all walks in
the leading contacts with (8). This includes lifts
winding around the spatial circles.

### 5.2. The full Gram contribution

Keep the first term of (7) summed before estimating it.
For fixed internal indices write $A(w)$ for the scalar
flat canonical anticommutator of the first adjointed
canonical row with the second canonical row. Its spatial
kernel is periodized from an exponentially summable
sequence by §2. Write $G(u)$ for the entry of the
translation-averaged rotated Gram matrix between sites
$0,u$. The complete contraction is a fixed finite sum
over internal components of expressions

$$
 \sum_{\substack{z_0,z\in\mathbb Z^3\ {\rm displacements}\\
                         w\ {\rm torus\ sites}}}
 \overline{(q_{\rm phys})_{z_0}}\,q_z A(w)\,G(w+z-z_0).
$$

With $G(u)=V_s^{-1}\sum_{k\ {\rm grid\ momenta}}
e^{ik\cdot u}\widehat G(k)$ this is

$$
 \frac1{V_s}\sum_{k\ {\rm grid\ momenta}}
   \overline{q_{\rm phys}(k)}q(k)
   \left(\sum_{w\ {\rm torus\ sites}} A(w)e^{ik\cdot w}\right)
   \widehat G(k).                                                     \tag{9}
$$

This choice of sign reads the spatial matrix symbol at
$-k$ if the symbol acts by the forward shift. Equivalently
(9) is a trace pairing divided by $V_s$ with a multiplier
of norm at most $C_1\sup_k\|q(k)\|$. The sign choice
only permutes the grid. By trace duality, replacing the
**whole** Gram matrix by its flat value in slice covariance
(1) costs $C_1\beta^{-1/50}\sup_k\|q(k)\|$. Applying a
separate error estimate for each pair of positions would
lose this supremum.

The remaining two flat terms are (7) for the free vacuum.
For each pair of displacements their finite sums converge
to the continuous-torus integrals with cost $C_1 n/N$.
Indeed the incidence has finite support, the canonical
walk symbols are smooth, and the bounded Gram symbols
and the fermion projection have first derivatives bounded
away from zero momentum by $C_1(1+|k|^{-1})$. For the
last assertion differentiate
$(S_0-e^{-E_m})/(2\sinh E_m)$ using Fock (4)–(5),
$\|\partial S_0\|\le C_1$, $|\partial E_m|\le C_1$
and the numerator norm at most $2\sinh E_m$. The energy
derivative bound follows from (4) since the derivative
of $\cosh E_m$ is $O(|k|)$. The oscillator bound follows
from $h=\sqrt{a(a+4)}$. The phases add at most $C_1 n$.
Sum the mesh times this derivative bound over cubes
off the origin as in slice covariance §2, treating
the cubes meeting zero by boundedness.

To identify the integral, for the ordered boson factors
the flat commutator is the difference of the two ordered
flat entries. This follows from the two off-diagonal
blocks of the Gram matrix and the derivative sign.
Thus (7) recombines into the two products of a boson
and a canonical contraction, in the two respective
orders. The centered flat row and its centered adjoint
give precisely the vacuum bra amplitudes of §1.1,
as in charged contacts (1) with both orders zero and
total momentum zero. In particular a displacement
in a row gives its own Fourier phase before the
adjoint is taken. The result is
$\langle J_{\rm f}(q_{\rm phys}),J_{\rm f}(q)\rangle$.
Only the comparison integrals use these free contractions.
Finally sum (8) and the mesh cost with the two lists
of coefficients. The fixed input has uniformly bounded
$L_6$. This proves (4).

[Exact diagnostics](check_wilson_current_multiplier_dec14.py)
test the two actions, kinetic shifts, signs, both contacts
and the Fourier pairing. Equations (3)–(4) are estimates
for smooth row symbols. A discontinuous spectral cut
requires additional control of the free measure.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
