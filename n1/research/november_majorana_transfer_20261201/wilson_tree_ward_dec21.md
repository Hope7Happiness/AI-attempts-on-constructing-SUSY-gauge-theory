# A physical Wilson breaking against macroscopic spatial averages

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana E07,
C14, D02, E12. Operator Li Botao. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **035f63a16d01120ddf89b6474b41fbacd49fc285**.

## 1. Orders and test space

Take [the spatial-root reading §§1–2](wilson_root_breaking_dec21.md)
at **64917a51f5b26d19bb1e499e35c89e2d8212cbaf**. Keep the signed
negative exponent, original charge division, unrestricted thermal
law with partition $Z_1$, spin signs, the whole mass interval
$|m|\le1/2592$, spacings $a=(36\cdot3^j)^{-1}$, side $L=3^s$,
$N=L/a$, $\beta=4/g^2=4\log N$ and $L\ge4R+4$. Use either $s=j$
or a fixed sufficiently large $L$ followed by $L\to\infty$.
At each time partition space into translated ternary cubes of
side $b=3^i$ dividing $N$, $1\le b\le C_0/a$. Use the corner
root and paths of [the forest §2](wilson_forest_graph_dec19.md)
at **02b1bd9b71a12aade84bdeedd0ce704d6fb3ffd2**, in the three
spatial axes in order. The root-to-site path reads the three
base-three digits at each place from highest to lowest and moves
along the indicated axes by the digits times that place. Use the
adjoint transport back to the root. Only the bounded deterministic
spin and color covectors at each field are used here. Omit
additional scalar insertions and link-dependent scalar factors.

Take the part $\mathcal B_0$ where every equation is assigned
to an ordinary row, leaving $p=l-k$ ordinary rows. In particular
this is **the entire original breaking for $k=0$**. For the compact
smooth test let $\mathcal T(\Phi)$ be the largest sup norm after
applying $(1-\Delta)^4$ in any subset of its original spacetime
arguments, where $\Delta$ is the four-dimensional Laplacian.
Include the empty subset. Then uniformly in the above data at
fixed orders and bounds,
$$
       \boxed{\displaystyle |\mathcal B_0(\Phi)|
                              \le o(1)\,\mathcal T(\Phi).}          \tag{1}
$$
The same bound holds for the current difference and the two
parts of the variation in (3) below **separately**. The estimate
allows $b$ of order $1/a$ without shrinking its physical side.
No convergence of a rescaled field with a further curvature
power is asserted.

Indeed the ordered contact
[physical product (3)](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e** removes all
$k$ pairs here. The contact signs are common to every term
of $B$, since the number of slots has constant parity. The two
orthogonal transports of each pair cancel, leaving a deterministic
coefficient with a bounded $a^4$ sum. We may fix these positions.
Even $p$ gives zero by parity, $p=1$ by a singleton rotation.
More generally omit every tuple with a singleton among the
ordinary **times** by rotation at its root before applying the
Ward identity. The same omission holds separately for the
variations, since the variation commutes with site gauge rotations.

Expand the test in spacetime Fourier modes on side $2R+4$ by
zero extension, cutting each mode back with the same fixed smooth
function equal to one on the support cube, supported within a
margin of one. Use the box counts with this extra margin or
a smaller fixed one. By integration by parts in the original
variables the sum of absolute coefficients, weighted by one plus
the breaking frequency length, is bounded by $C\mathcal T(\Phi)$.
Indeed the shell count at integer maximum radius $v$ is at
most $C(1+v)^3$ and the single-variable decay is bounded by
$C(1+v)^{-8}$. This argument also covers any pair restrictions.
Normalize the separated breaking test as $\xi^T C$, using the
original charge matrix $C$, so the commuting spinor $\xi$ has
bounded value and physical first derivatives after paying the
frequency weight. Continue it antiperiodically. Then
$|\partial_\mu^c\xi|\le C a$ for the dimensionless central
difference. At a specified time $t$ every other mode gives
an ordinary transported row with counting weights at most
$C a^{3/2}$, leaving one factor $a$ per time.

Let $O$ be the ordered product of the $p$ spatially summed
ordinary rows at the fixed times. The norm of each substituted
row is bounded by a constant by
[joint compression (3)–(5)](wilson_joint_odd_blocks_dec14.md)
at **9876df4961a507eebdad50d4691c632cf7ab93f6**.
There is one compression at each time. With at most
$(p-1)/2$ distinct times for odd $p$, the total time weight is
$$
         C_p a^p(C_R/a)^{(p-1)/2}\le C_{p,R} a^{(p+1)/2}.           \tag{2}
$$
For $p=3$ the three times are identical.

Use the full [Ward identity (15),(19)–(21)](../stage30_20261124/wilson/ward/current_and_ward.md)
at **8dacbdc8b7edef99362347318f66de3fa810fbcd**. Denote by
$Q_\xi^{U}$ and $Q_\xi^\lambda$ the parts acting on the
transports and the gluinos, respectively. With the original
left odd rule,
$$
 \begin{aligned}
 \frac{a^{-1/2}}g\sum_{x\ {\rm sites}}\xi_x^TC\langle B(x)O\rangle
 &=a^{-1/2}\langle Q_\xi^U O\rangle
      +a^{-1/2}\langle Q_\xi^\lambda O\rangle\\
 &\quad+a^{-1/2}\sum_{x,\mu\ {\rm sites,\ axes}}
             (\partial_\mu^c\xi_x)^T C\langle S_\mu(x)O/g\rangle .
 \end{aligned}                                                       \tag{3}
$$
Every term, including the force and point-split cubic in $B$,
is retained by this equality.

## 2. All transport variations

For a full spatial cube and an occurrence of an edge $e$ on
a branch let $n_e$ be the number of sites below that edge,
including any end site. With edges counted once in the tree,
$$
                  \sum_{e\ {\rm tree\ edges}}\sqrt{n_e}
                               \le C b^3 .                          \tag{4}
$$
To prove this, at place $d=3^v$ split into the $(b/(3d))^3$
parents of side $3d$. Each has 27 child paths to its child
corners, each of length at most $6d$ and used by $d^3$ sites.
Split an edge shared by several such paths using
$\sqrt{u+v}\le\sqrt u+\sqrt v$, also across levels. This gives
$$
      \sum_{\substack{1\le d<b\\\rm ternary\ places}}
       (b/(3d))^3\,27\,(6d)\,d^{3/2}
               \le 6 b^3/(1-3^{-1/2}).
$$
Use only cubes meeting the support. Their number is at most
$C_R(1+1/(ab))^3$, so the right side summed over them is at
most $C_{R,C_0} a^{-3}$.

On varying a transport at $e$ the generator and the prefix
are common to the descendants. The two endpoint terms of (15)
each give one additional bounded gluino row with coefficient
bounded by $C g$. The remaining descendant sum, with the original
transport before and after this generator, costs
$C a^{3/2}\sqrt{n_e}$ in substituted norm. This uses the
counting norm of its site covector, pointwise in the spatial
links. Retain both rows in their common compression, in order.
By (4), (2) and the signed trace estimate of physical product (1),
$$
   C a^{(p+1)/2} a^{-1/2} g\,a^{3/2}a^{-3}
                      = C g a^{(p-3)/2}.                           \tag{5}
$$
The calculation includes the derivative of the inverse orientation
by $Q(U^{-1})=-U^{-1}(QU)U^{-1}$.

## 3. The gluino variation on a whole spatial slice

The replacement is $-\gamma(F)\xi/g$ with the sign from the
ordered left derivative. For its spatial sum change the weights
to absolute size at most $C a^3$ and put $a^{-3/2}$ outside.
A fixed clover divided by $g$ costs at most $C/g$ by expansion
of each magnetic leaf and the adjacent fundamental pair of each
temporal leaf in physical product (1). The other rows can be
summed by their counting norm. With (2) this gives
$$
                 C a^{(p-3)/2}/g ,
$$
which suffices for $p\ge5$. For $p=3$ we show that the reading
**with the $a^3$ weights** is $o(1)$, including both other rows
on that same slice.

Use the kinetic cut with $B=vF$ the spatial scalar weight times
Fock density, $K$ the temporal convolution, $G=B^{1/2}K^{1/2}$
and $T=G^\dagger G$ on neutral states. Here $B$ in a transfer
factor is the density, distinguished from the spinor $B(x)$
in (3). Form the Hilbert–Schmidt column
$$
           \Psi=G T^{(N-1)/2}/\sqrt{Z_1},
           \qquad \|\Psi\|_2^2=\operatorname{Tr}(T^N)/Z_1=1 .
$$
The input is neutral. Keep the full spatial output before
contractions. The two remaining rows at this time have joint
relative multiplication of norm at most $C$ by joint compression.
With a magnetic leaf the modified column multiplies $\Psi$
by its component $q^j/(2g)$, for the quaternion
$U_f=q_0 1+2q^j T_j$ in the generator basis $T_j=-i\sigma_j/2$
of the Ward calculation. For a temporal leaf based here use
[thermal contacts §2](wilson_thermal_contacts_dec19.md)
at **41523a7e5055ab66526bd1dd86eb04d311cb3544** and
[clover squares §2](wilson_clover_squares_dec20.md)
at **93146f2e39bff068e9fc9d71d1a92cac819f7648**. With $D^j$
the left or right angular derivative on the incident spatial
bond in the frame of the base, the modified column up to the
orientation sign is
$$
       \frac1{2\sqrt{\beta Z_1}}\,
          B^{1/2}D^j K^{1/2}T^{(N-1)/2}.                            \tag{6}
$$
Indeed the initial endpoint has $+D^j\log k_\beta/(2\sqrt\beta)$
and the final one has the minus, for the oriented temporal loop
of thermal contacts. Inversion reverses the coefficient.
A final endpoint on the left gives the adjoint column with
the final coefficient sign. The adjoint of $D^j$ supplies the
skew sign when written as an operator acting to the right.
This follows by differentiating the corresponding half kernel
in its **output** variable. Its product with the other half
restores the full differentiated kernel. The spatial link
transport and the central row multiplication are outside that
differentiation. In particular no derivative of a test path
is dropped from an integration by parts.

Write $\Psi_y$ for the three-component column of a single such
leaf based at $y$ with its physical $1/g$, omitting the bounded
spin factors. We require the norm of the sum of $\Psi_y$
contracted after transport with the deterministic covectors
and the weights. Indeed pairing this column with the other two
rows and the untouched $\Psi$ costs at most $C$ times that
norm by Hilbert–Schmidt Cauchy–Schwarz. For a left-hand column
conjugate the scalar coefficients when writing it as an adjoint.
The other two row sums stay independent of $y$ by the separated
test. We have imposed no restriction coupling their sites.

Fix a ternary integer $H$. For $b\ge H$ split every cube into
subcubes of side $H$. The prefix from the root to the subcube
corner is common. For fixed covector component, bound it by
one and drop this prefix in the three-component norm by its
pointwise orthogonality. More precisely expand the deterministic
covectors at the root in three components, forming a separate
weighted vector sum for each component **before** taking the
corresponding row of the prefix. For one such subcube $P$
and scalar weights $|w(y)|\le C a^3$ we have
$$
 \left\|\sum_{y\in P\ {\rm sites}}
       w(y)\operatorname{Ad}(U_{{\rm corner}\leftarrow y})\Psi_y
          \right\|_2^2
     \le C\sum_{y\in P\ {\rm sites}}|w(y)|^2
              +o_H(1)\left(\sum_{y\in P\ {\rm sites}}|w(y)|\right)^2 .
                                                                    \tag{7}
$$
Here $o_H(1)\to0$ as $N\to\infty$ at fixed $H$. In the square
each entry is a full gauge-invariant signed local product.
For magnetic leaves this follows by cycling the two columns
against the $N-1$ empty powers. For electric ones the two
derivatives in the inner product act on the two **different**
transitions immediately adjacent to the central slice. To see
this, write the intervening power $T^{N-1}$ out and join the
outer $K^{1/2}$ at each end to its undifferentiated partner.
On the central variables the two differentiated kernels are
then $D_V^j k_\beta(U,V)$ and $D_V^{j'} k_\beta(V,W)$.
The former has the negative and the latter the positive
oriented leaf sign for the loops above. The two spatial paths
join the open indices at the corner. All temporal Haar factors
are the original ones, by endpoint covariance. There is no
second derivative of a common kernel and no same-bond correction
of thermal contacts (2).

Apply [the signed local limit (1)](../joint65_20261211/wilson_patch_limit_dec12.md)
at **871e55e5485584950c62382a0ef690c997978b81**. For fixed $H$
the supports, degrees and time widths are bounded. The free
comparison sets the short paths equal to identity and inserts
one oriented linear curl with coefficient $1/4$ per leaf,
since $1/(2g)=\sqrt\beta/4$. The one-color curl covariance
is a projection in the face metric. Its norm between either
pair of lists of faces is bounded by one for injective lists,
also across distinct times, and by the bounded incidence
constant for a repeated list. Cauchy–Schwarz in this metric
gives the first term of (7) with a constant independent of
$H$, including the three colors and either sign. The uniform
entrywise error gives the other term.

At most $C_{R,C_0}a^{-3}H^{-3}$ subcubes are needed.
Sum their norms and take the upper limit at fixed $H$.
The result is at most $C H^{-3/2}$. For $b<H$ use rotation
before summation. All three colors at this time must have
the same root. There are at most $C_R a^{-3} H^6$ position
triples and the product of weights costs $C a^6$. The resulting
$C_R a^3 H^6/g$ tends to zero at fixed $H$. Sending $H$ to
infinity proves the assertion for all $b$.

## 4. The full difference of the current

In the last term of (3) put $a^{3/2}(\partial_\mu^c\xi)/a$
in the spatial profile of $S_\mu/g$. This meets (1) of
[local sheets](wilson_local_sheets_dec20.md)
at **27af1d116a8101dca529ad2ed10e0a09c93fafda** up to a fixed
constant by the box count, since $a\beta\to0$. Outside this
profile the Ward weight and difference give
$a^{-1/2} a a^{-3/2}=a^{-1}$, with another $C a^{-1}$ times
to sum. In view of (2) the net factor is $C a^{(p-3)/2}$.

We first bound the normalized fixed-time current reading
uniformly, including a tie with any of the ordinary rows.
For a magnetic leaf the matched gluino sum is bounded by
$C\sqrt\beta$ by joint compression. For a temporal one use
the one-derivative case of
[the ordered expansion §§1–3](wilson_spread_contacts_dec19.md)
at **dcafe41075ace36334db577cd3debce914c80721**. Keep the
derivative on the kernel initially. Move it to the annihilator
side or creator side as required there by its matching row,
including the entire commutator with the central multiplication.
An unspent derivative with its matching canonical row is
bounded on its half by local sheets (5), applied with one
angular row. All other transported rows cost a bounded joint
relative norm. A hit on the spatial scalar weight or on the
spatial hop in the coherent exponent gives respectively a
single row with coefficient at most $C\sqrt\beta$, or an odd
block of three local rows with coefficient at most
$C/\sqrt\beta$. Their profile sums cost at most $C\sqrt\beta$
by joint compression (5) with the remaining rows.

There is one more product rule here. A hit on a transported
ordinary row costs a generator times $1/\sqrt\beta$ at the
differentiated edge. For a fixed edge this leaves a sum over
its descendants of norm at most $C a^{3/2}\sqrt{n_e}$ as in
§2. Only boundedly many current positions can differentiate
that edge. Each has weight at most $C a^{3/2}$ and a bounded
original row. Thus the total extra cost is at most
$$
              C\beta^{-1/2}a^3
                 \sum_{e\ {\rm tree\ edges}}\sqrt{n_e}
                    \le C'/\sqrt\beta .
$$
The sorting signs are those of the original word. In particular
one joint compression still suffices after a hit. All derivatives
are in the central spatial variables, so there are no hits at a
different ordinary time. Hölder on the $2N$ halves cancels
$Z_1$ as in physical product §1. This proves the fixed-time
bound $C\sqrt\beta$, enough for all $p\ge5$.

For $p=3$ let $t$ be the common ordinary time. Current centers
within shorter cyclic distance $\lfloor a^{-1/2}\rfloor+3$ of
$t$ cost at most $C\sqrt{a\beta}$ after the sums, by replacing
the full time count above by $2\lfloor a^{-1/2}\rfloor+7$.
At larger distances use kinetic centering. Take $M$ the
current interval of width three divided by $Z_1^{3/N}$ and
$\rho=T^N/Z_1$ on neutral states. By odd parity its mean
is zero. Local sheets §4 gives, with the Hilbert–Schmidt norm,
$$
       \|\rho^{(N-6-v)/(2N)}M\rho^{v/(2N)}\|_2=o(1)
              \qquad(v,N-6-v\longrightarrow\infty).                \tag{8}
$$
This is the reflected estimate at both ends of that interval,
uniform in the admitted profiles. The ordinary slice divided
by $Z_1^{1/N}$ has Schatten $N$-norm at most $C$ by joint
compression and the two half bounds. The two blank gaps sum
to $N-4$ and both diverge. Use the larger for the larger power
in (8), using its version with the two sides exchanged if needed.
Take $v$ the smaller of the shorter gap and $\lfloor N/3\rfloor$.
Both powers fit since the longer gap is at least $(N-4)/2$.
Hölder with the remaining blank powers has reciprocal sum
$$
                       \frac12+\frac1N+
                         \frac{N-4-(N-6)/2}N=1 .
$$
This bounds the separated contribution by $o(1)$. With (5)
and (7) it proves (1), after the absolutely summable Fourier
and contact weights. The result concerns spatial transports
and the stated unpaired sector. An equation assigned to a
breaking slot, a transport changing time, or a further
physical current source requires a separate estimate.

[Exact checks](check_wilson_tree_ward_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
