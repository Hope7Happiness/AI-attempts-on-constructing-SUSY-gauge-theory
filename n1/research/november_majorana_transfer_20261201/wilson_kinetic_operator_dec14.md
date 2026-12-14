# The full magnetic Wilson commutator on arbitrary columns and kinetic form domains

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles.
Input main **9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4**.

## 1. Uniform operator estimate

Li Botao and ChatGPT GPT-6.2 proposed
[kinetic control on the physical columns](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7690729852)
and [reentry after magnetic words](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7692040640).
We obtain a bound on the **whole operator** and a
square-summed bound on all link forms. Neither requires
a moment hypothesis on the first measured current.

Use [magnetic increments §1](wilson_magnetic_increments_dec13.md)
**14c7ed6b8ddf66afadb2d476a6e7b4217265e180**,
[magnetic generator §3](wilson_magnetic_generator_dec13.md)
**7f7f715d36921086cab865a35b4e9a3a9ba06564**
and the separate open input [#292, color contraction (2),(3),(6)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md)
**c7583abcece761d8ac4a7362f31b2bc2f6291110** by
ChatGPT GPT-6 Astra Pro /root/transverse_physical_bound at
**1d6bffee514273087b97dde167bc66598b41695e**.

Keep the original signed thermal law, negative Majorana
exponent, periodic gauge and spatial spin, antiperiodic spin
time, $N\ge36$, $V_s=N^3$, $\beta=4/g^2\ge1$,
$-3/4\le m\le1/2592$. Use product Haar probability on
spatial links with the full canonical Fock space.
Write $Q=K/\lambda_0^{3V_s}$ for the normalized temporal
gauge convolution and $H_K=-\log Q$. With $l_e$ the
doubled spin on a link $e$, $I_\nu$ the modified Bessel
function at $\beta$ and $\lambda_0=2e^{-\beta}I_1/\beta$,

$$
 H_K=\sum_{e\ {\rm spatial\ links}}H_e,\qquad
 H_e=u_{l_e},\qquad u_l=\log(I_1/I_{l+1}).
$$

Use the original four-output balanced magnetic multiplier
$\widehat\chi_f$ with real plane profiles $f_{ij}(y)$
on the four-leaf clovers **before** the complete spatial
matrix $B_m^{-1/2}$. Put $A=\partial_m^k\widehat\chi_f$
for any fixed integer $k\ge0$, differentiating only
the row at fixed canonical variables. The operator norm
includes all outputs in squares and allows arbitrary
Hilbert space spectators. The physical common profile
is $N^{-3/2}$ on all three planes with a separate $1/g$.

For $s>0$ define the following real maximum for one
profile. The labels $\alpha=(y,i,j)$ run over sites and
spatial planes $i<j$. Write $\|f\|_2$ for the Euclidean
norm and $\|f\|_\infty$ for the maximum absolute entry.

$$
 \mathcal B_f(s)=
 \max_{\substack{v_\alpha\ge0\\
       \sum_{\alpha\ {\rm site\ planes}}v_\alpha\le1/s}}
 \left(\sum_{\alpha\ {\rm site\ planes}}
     |f_\alpha|^2\log^2(1+\sqrt{v_\alpha/\beta})\right)^{1/2}.
$$

This optimization is only in the bound. The operator
keeps every link and spin. Uniformly in the indicated
domain and $s>0$,

$$
 \boxed{\begin{aligned}
 \|[Q^s,A]\|_{\rm op}
 &\le C_k\min\left\{\|f\|_2,\
               s(\|f\|_2/\beta+\mathcal B_f(s))\right\}\\
 &\le C_k\left[\frac{s}{\beta}\|f\|_2
                  +\sqrt{\frac{s}{\beta}}\|f\|_\infty\right].
 \end{aligned}}                                                       \tag{1}
$$

For $s=0$ the commutator vanishes. In particular for
the scaled common physical row, uniformly for $0\le s\le1$,

$$
 \|[Q^s,g^{-1}\widehat\chi_f]\|_{\rm op}
           \le C(s/\sqrt\beta+\sqrt s\,N^{-3/2}).
$$

For columns $\psi$ on the common link form domain,

$$
 \boxed{\begin{aligned}
 \left(\sum_{e\ {\rm spatial\ links}}
          \|[H_e^{1/2},A]\psi\|^2\right)^{1/2}
    &\le \frac{C_k}{\sqrt\beta}\|f\|_2\,\|\psi\|,\\
 \|[Q^s,A]\psi\|
    &\le C_k s\|f\|_2
       \left(\frac{\|\psi\|}{\beta}
       +\frac{\max_e\|H_e^{1/2}\psi\|}{\sqrt\beta}\right).
 \end{aligned}}                                                       \tag{2}
$$

The first commutator column extends boundedly to every
input. In (1)–(2) one can take
$C_k$ depending only on $k$ and the stated mass band.

## 2. The kinetic energy required by a spin change

From [kinetic cut §3](wilson_kinetic_cut_dec13.md)
**6f98eefc66519ada12048b3d934343d7c0b5b9ad** and the
[adjacent ratio (11)](../joint65_20261211/electric_thermal_law_dec12.md)
**8c04257a1db4009561a18ff25846855a63fec957**,

$$
 \operatorname{arsinh}((l+3/2)/\beta)
 \le u_{l+1}-u_l\le\operatorname{arsinh}((l+2)/\beta).
$$

Write $L(v)=\log(1+\sqrt{v/\beta})$ on $v\ge0$.
The last half of the increments bounds
$u_l/\beta\ge(t/2)\log(1+t/2)$ for $t=l/\beta$.
For $t\le1$ this is at least $t^2/6$, and for
$t\ge1$ it is at least $t/6$. Thus
$\log(1+t)\le C L(u_l)$, using
$\log(1+t)\le2\log(1+\sqrt t)$ in the second case
and concavity of the logarithm in both. For every
allowed change $|\delta|\le r$, $r\ge1$,

$$
 \begin{aligned}
 |u_{l+\delta}-u_l|
       &\le C r [L(u_l)+(1+r)/\beta],\\
 |\sqrt{u_{l+\delta}}-\sqrt{u_l}|
       &\le C r/\sqrt\beta .
 \end{aligned}                                                       \tag{3}
$$

For the first line sum the adjacent upper bounds using
$\operatorname{arsinh} z\le\log(1+2z)$ and
$l'\le l+r$ for intermediate labels. For the second,
at $l=0$ use $u_1\le2/\beta$. For each adjacent pair
starting at $l\ge1$ divide the first line with $r=1$
by $\sqrt{u_l}+\sqrt{u_{l+1}}$, using
$u_l\ge c/\beta$ and $L(u_l)\le\sqrt{u_l/\beta}$.
Sum in either direction.

## 3. A square sum over sites

The adjoint spatial shifts are unitary on all site and
color coordinates and commute with spin. The November
[WilsonFrame.lap and lap_factor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L56)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
give the spatial matrix as

$$
 B_m=(1+m)1+\tfrac12\sum_{i\ {\rm spatial\ axes}}
                       (1-T_i)^\dagger(1-T_i).
$$

In particular with $\lambda=1+m$ its spectrum lies in
$[\lambda,\lambda+6]$. Use the binomial walk expansion
in magnetic generator §3. The absolute coefficients
summed over walks of length $n$ at fixed start have
bound $C_k(1+n)^k(12/13)^n$, since $3/(4+m)\le12/13$.
For one fixed walk shape, plane and spin output denote
by $W_y$ the odd multiplier at start $y$ before its
scalar coefficient and profile. Its norm and adjoint
norm are uniformly bounded by the color contraction.
Its link support has at most $n+16$ members. For each
such link the doubled-spin change is at most $2n+4$
by the [tensor rule (3)–(4)](../joint65_20261211/wilson_kinetic_transport_dec12.md)
**638320f46db1e1318213e67d8cd290322bcb3a58**.

Fix one distinct touched link $e$ relative to this
shape. Let $e_y$ be its translate to start $y$.
For a fixed integer shift $\delta$, the pieces
$P_{l+\delta} W_y P_l$ on this link have orthogonal
inputs and outputs as $l$ varies, where $P_l$ is
the one-link spin projection. Use (3) and sum the
at most $4n+9$ shifts. With $C(1+n)^C$ denoting
a fixed polynomial upper bound, we obtain

$$
 \begin{aligned}
 \|[H_{e_y},W_y]\psi\|
 &\le C(1+n)^C\big[\beta^{-1}\|\psi\|
                          +\|L(H_{e_y})\psi\|\big],\\
 \|[H_{e_y}^{1/2},W_y]\psi\|
 &\le C(1+n)^C\beta^{-1/2}\|\psi\| .
 \end{aligned}                                                       \tag{4}
$$

The adjoints satisfy the same estimates by using
$W_y^\dagger$ as the multiplier. Work first on finite
harmonic sums.

For the second line of (4), the map $y\mapsto e_y$
is injective. In the direct sum indexed by all links,
the squared norm after summing over starts therefore
costs just the sum with factors $|f_{ij}(y)|^2$.
Sum the distinct touched links by triangle inequality,
then all walks, planes and outputs. This proves the
first line of (2). Finite harmonic sums are a form
core by joint spectral truncation. The walk partial
sums converge in operator norm, and their square-root
commutators converge by the same summable estimate.
Closedness proves the stated domain preservation.

For the first line of (4) write
$J_y=[H_{e_y},W_y]$, $J=\sum_{y\ {\rm sites}} f_{ij}(y)J_y$.
On disjoint supports the odd operators anticommute
also with one adjointed. Indeed the link generator
commutes with the other multiplier and the two odd
rows use distinct canonical modes. Expand
$\|J\psi\|^2+\|J^\dagger\psi\|^2$. Only pairs at
periodic distance at most $2n+8$ contribute. Bound each
pairing by half the sum of the two squared norms with
their profile factors. Each start has at most
$(4n+17)^3$ remaining partners. Consequently

$$
 \|J\psi\|\le C(1+n)^C
 \left[\frac{\|f\|_2}{\beta}\|\psi\|
 +\left(\sum_{y\ {\rm sites}} |f_{ij}(y)|^2
                 \|L(H_{e_y})\psi\|^2\right)^{1/2}\right].           \tag{5}
$$

The same localization holds on winding walks. The
displacement count may exceed the volume, which only
weakens the polynomial bound.

## 4. The operator bound without an input energy hypothesis

Use (5) on $Q^t\psi$ for $0<t\le s$. On a joint spin
summand let $E=\sum_{e\ {\rm spatial\ links}}u_{l_e}$.
If $E\le1/s$, insert $v_{(y,i,j)}=u_{l_{e_y}}$ into
the maximum of §1 and use zeros for other planes.
Injectivity makes this allowed. Otherwise divide these
values by $sE$ and use $L(a v)\le\sqrt a\,L(v)$ for
$a\ge1$ by concavity of $\log(1+z)$ in $z$. It follows
on the entire column that

$$
 \sum_{y\ {\rm sites}} |f_{ij}(y)|^2
      \|L(H_{e_y})Q^t\psi\|^2
 \le (1+s/(2et))\,\mathcal B_f(s)^2\|\psi\|^2 ,
$$

using $\sup_{E\ge0} E e^{-2tE}=1/(2et)$ with Euler's
number $e$. For the form-domain version use instead
$L(H_{e_y})^2\le H_{e_y}/\beta$.

For each walk partial sum $A_n$ integrate

$$
 [Q^s,A_n]\psi=-\int_0^s Q^{s-t}[H_K,A_n]Q^t\psi\,dt .
$$

The derivative is valid on finite harmonic sums.
The integrable factor $1+\sqrt{s/t}$ costs $3s$.
All polynomial factors in (5) and the number of touched
links sum against the geometric walk coefficients.
Pass to $A$ in norm and to arbitrary input by density,
using form convergence for the last bound of (2).
The alternative $C_k\|f\|_2$ follows by contraction
and the full canonical square. Finally
$\mathcal B_f(s)\le\|f\|_\infty/\sqrt{\beta s}$
by $L(v)^2\le v/\beta$. This proves (1)–(2).

## 5. Repeated insertions with all output indices

At $k=0$ put $M_f=\sqrt{8/\lambda}\,\|f\|_2$, so
$\|\widehat\chi_f\|\le M_f$ by the clover bound and
the complete canonical square. Take any ordered word
$X$ of $l$ such multipliers, interleaved with arbitrary
nonnegative powers of $Q$. Previous spin outputs are
spectators. For any set $S$ of spatial links put
$q_S(\psi)=\sum_{e\in S\ {\rm links}}\|H_e^{1/2}\psi\|^2$.
The following hold with the same constants for all $S$,

$$
 \begin{aligned}
 \sqrt{q_S(X\psi)}
 &\le\left(\prod_{j\ {\rm insertions}} M_{f_j}\right)
          \left[\sqrt{q_S(\psi)}+ C l\,\|\psi\|/\sqrt\beta\right],\\
 \|[Q^s,X]\|_{\rm op}
 &\le C\sum_{j\ {\rm insertions}}
    \left(\prod_{\substack{i\ne j\\{\rm insertions}}} M_{f_i}\right)
     \min\{\|f_j\|_2,s(\|f_j\|_2/\beta+\mathcal B_{f_j}(s))\}.
 \end{aligned}                                                       \tag{6}
$$

For the first line apply (2) on the direct sum restricted
to $S$, before adding the term with the multiplier on
$H_e^{1/2}\psi$. The form core proof needs only the
selected links. Iterate using contraction and commutation
of $Q^t$ with each link energy. The second line follows
by telescoping and (1). Zero profiles give zero words.
The estimates apply to physical columns at the specified
kinetic cut by restriction, with all polar changes applied
to the entire column. No identification between kinetic
and potential multipliers or sign of the first physical
Ward numerator follows from (6).

[Exact checks](check_wilson_kinetic_operator_dec14.py)
test the shift bounds, link indexing, the energy allocation,
form reentry and the disjoint odd cancellation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
