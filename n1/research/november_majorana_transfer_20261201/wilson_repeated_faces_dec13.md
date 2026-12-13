# A signed estimate for repeated plaquette patterns with all Majorana rows

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

## 1. Positive scalar summands of the gauge weight

Use the [Gaussian restriction (1)–(2)](wilson_gaussian_restriction_dec12.md)
**81db7883b8dac9461a4493044bf8440fa6d6ae2f**,
[box sign (1)–(4)](wilson_box_sign_dec13.md)
**2a9039c1a74803ad85dbca484d41594b2b2089b9**
and [the uniform clipped moment (2)](wilson_many_line_dec12.md)
**0b9c9b70c2525f261b7132c1d999b318567fa96a**.
Use $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval,
$V=N^4$ and $N=nL$ with $8\mid n$. The integer $L$ satisfies

$$
 L\ge8,\qquad L^{-2}\le u=|m|\le1/2592,\qquad
               \beta^{-221/220} L^4=o(\beta).                       \tag{1}
$$

Use periodic links, negative Majorana exponent, division by
$\operatorname{Pf}(C)$, and four antiperiodic signs after
the four reflections. The original vacuum in these signs
is $Z_4$ with the full Wilson weight. We work at both mass
signs.

On one fundamental plaquette $U$ with deficit
$E=1-\operatorname{tr}_{\mathbf2}U/2$ set
$k(U)=e^{-\beta E}$. Use the Gaussian kernels $k_\rho$
of the restriction for
$\rho_0\le u/4096$, $\beta\rho_0^2\ge128$.
Double $\rho_0$ successively up to the last $\rho_{J-1}\le1$,
and take $\rho_J=2$. Decompose

$$
 k=\sum_{\substack{0\le j\le J\\{\rm layers}}}\ k^{(j)},\qquad
 k^{(0)}=k_{\rho_0},\quad
 k^{(j)}=k_{\rho_j}-k_{\rho_{j-1}}\ (0<j<J),\quad
 k^{(J)}=k-k_{\rho_{J-1}} .
$$

Each summand is nonnegative because the two cut Gaussian
vectors increase pointwise in $\rho$. It vanishes outside
$|1-U|\le\rho_j$. For $j>0$, use the upper bound
$k-k_{\rho_{j-1}}$ and $\rho_j\le4\rho_{j-1}$ to obtain

$$
       k^{(j)}\le C e^{-\beta\rho_j^2/256} k^{1/2},\qquad
       k^{(j)}\le C e^{-\beta\rho_j^2/512} k^{3/4}.                  \tag{2}
$$

The second inequality interpolates with $k^{(j)}\le k$.
No positivity as a convolution is assumed for $j>0$.

Assign one label $j_f$ to each positive face, using
the modulus of its chord independent of orientation. Call
the faces with $j_f>0$ exceptional. Let $l$ be their number,
and put

$$
     W=\sum_{\substack{f\ {\rm faces}\\j_f>0}}\rho_{j_f}^2 .
$$

For a repeated pattern require that the labels, including
zeros, are the successive reflections of those in one
closed cell of side $L$ steps. At a reflecting slice the
shared face is used once. Use $I_4$ with the indicated
weight $\prod_f k^{(j_f)}(U_f)$ in place of the full
weight, writing the weight as a subscript below. Let
$F$ be any scalar function of all links of modulus at most
one. For $h$ ordered unit or smaller rows $r_i$ on the
whole Majorana space, allowed to depend measurably on
the links, we prove at all sufficiently large $N$

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I_{4,\{j_f\}}\!
     \left[F\prod_{i=1}^{h}\lambda(r_i)\right]\right|
       \le (C\sqrt\beta)^h \exp(C l-\beta W/1024).}                  \tag{3}
$$

Here $\lambda(r)$ is evaluation of the row on the
Majorana generator list, in the indicated order.
The strong restriction in (3) is on the **pattern**.
The links on different copies are integrated independently
in product Haar before applying the gauge and fermion
weights. They are not required to coincide.

## 2. Two bounds for an arbitrary label assignment

Write $Z_{\rm g}$ for the full pure integral and
$\mathbb E_{\rm g}$ for its probability. On this torus
we first show, without repeating the input labels,

$$
 \begin{aligned}
      |I_{4,\{j_f\}}[1]|/Z_4
          &\le \exp(C l-\beta W/256),\\
 \mathbb E_{\rm g}\exp\left(\tfrac\beta2
                       \sum_{f\ {\rm exceptional}} E_f\right)
          &\le \exp(C l).
 \end{aligned}                                                       \tag{4}
$$

Use the [slab argument (5)](../joint65_20261211/wilson_thermal_tails_dec12.md)
**bdd92061d8a44a6f38bc55222cb440319b45cd2e**,
now cutting through **every integer slice** along one axis
and then through every slice of the remaining axes in turn.
For the second line use the pure weight $k^{1/2}$ at each
exceptional face, $k$ elsewhere, with no fermions.
Both calculations use bounded nonnegative scalar face
weights. A spatial face on a cut slice puts its square root
on the two adjacent slabs. A mixed face belongs entirely
to the transition, a bounded kernel at fixed cutoff.
With fermions, split the full canonical Fock density into
its positive square roots at the slice as in
[the coherent gluing (4)](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**.
These scalar square roots commute with the density.

Each one-step slab $A_i$ is Hilbert–Schmidt on the
spatial-link space with the finite Fock factor if present.
Indeed the spatial kernel is bounded after integration of
the temporal links. Adjoint reverses the transition, with
the central scalar weights unchanged under inversion.
Schatten Hölder bounds the trace modulus by the product
over slabs of $(\operatorname{Tr}(A_i^\dagger A_i)^{N/2})^{1/N}$.
Every power therefore uses $N$ alternating copies of the
selected slab. The two half weights at a shared endpoint
multiply to the original face weight there. The spin about
that cycle is antiperiodic. The canonical density and its
normalization are retained in every copy.

Thus log modulus is bounded by the mean terminal log modulus
under the successive uniform slab choices. If a necessary
factor vanishes the estimate is immediate. The expected
terminal values of $l,W$ equal their initial values exactly.
A face in a transition has $N$ images with probability $1/N$.
A face in a slice has $N/2$ images in either adjacent slab,
each selected with probability $1/N$. This proves the
claim successively for all four axes. Each terminal pattern
comes from one closed unit cell. In the presence of an
exceptional face at least $(N/2)^4$ exceptional copies
result, even counting only the images of that one face.

An empty terminal pattern in the first calculation costs
at most one in $Z_4$ units by Gaussian restriction (1)
for $k_{\rho_0}$, and in the second costs exactly one
in pure units. For a nonempty terminal pattern with
counts $l',W'$ use (2) and the fixed-field bound
$|P_m|\le(8+m)^{6V}$. Use also
$Z_4\ge e^{-18V}\min(1,1+m)^{6V} Z_{\rm g}$ from
[the canonical bounds (3)–(4)](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**
and $Z_{\rm g}(\beta/2)\le 2^{9V}Z_{\rm g}(\beta)$ from
[the pure comparison (4)](../wilson_signed_electric_flux/README.md)
**a05dd65782d515e86dafe15a0d18e70575f8b251**.
The log costs are respectively at most $CV+C l'-\beta W'/256$
and $CV$. Since $V\le16l'$ in this case, expectation gives
(4). In particular the first estimate of (4) is a bound
**after signed integration**.

## 3. Pointwise sign or enough exceptional faces

For a repeated pattern let $W_0$ be the sum of squared
exceptional radii counted once each on the closed model
cell of side $L$. For $W_0\le\delta^2$ with $\delta=10^{-6}$,
every link field in the support satisfies the hypotheses
of box sign §4. At either mass sign the vacuum is then
positive and the singular gap at least $u/2$. By the
complementary Pfaffian estimate of
[the ordered-row argument §2](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**,
the entire fixed-field coefficient is bounded by
$(2/u)^{h/2}$ times that vacuum. Odd or excessive
degree gives zero. Now discard $F$ and use the first
line of (4) on the vacuum. Since $u\ge4096\rho_0$
this implies (3).

For $W_0>\delta^2$ each exceptional face in the closed
cell contributes at least $(n/2)^4$ copies. Distinct
faces of this one closed cell have disjoint sets of
images, since reflections act bijectively on each closed
cell and the bordering copies agree at their common slice.
Hence

$$
                    W\ge\delta^2 V/(16 L^4).                        \tag{5}
$$

Apply (2) with exponent $3/4$. For the fixed-field
coefficient use $(\sqrt\beta)^h C_m^{(4)}(\beta^{-1})$
by the same complementary bound, where the last product
counts singular values once per skew pair, each floored
at $\beta^{-1}$. This retains saturation, including at
exact zeros. With $s=\beta^{-221/220}$ the uniform
clipped moment (2) at zero link shift gives

$$
    \mathbb E_{\rm g}\left[
       (Z_{\rm g} C_m^{(4)}(\beta^{-1})/Z_4)^2\right]\le e^{C V s},
$$

since $0<Z_1\le Z_4$ for the original thermal spin
by the canonical spin comparison. Cauchy–Schwarz
and the second line of (4) now bound the left side
of (3) by

$$
          (\sqrt\beta)^h\exp(C l-\beta W/512+CVs).
$$

By (1) and (5), $CVs\le\beta W/1024$ eventually.
This proves (3) also when the pointwise sign test fails.

In particular one can multiply the right side of (3)
by $\beta^{C_0 l}$ when the scalar factor has precisely
that enlarged supremum on the pattern support. Such
losses are absorbed by half of the negative exponent
if $\beta\rho_0^2\ge C_1\log\beta$ with $C_1$ sufficiently
large depending on $C_0$. The full integral requires
a sum over all assignments, including nonrepeated ones.

[Exact checks](check_wilson_repeated_faces_dec13.py)
test the reflection multiplicities, layer costs, two
parts of (4), the two uses of the action and (5).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
