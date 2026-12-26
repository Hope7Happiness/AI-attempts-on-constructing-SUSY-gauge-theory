# The trace of the tensor is the lattice action density

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D10.2, E13.2, E14.2 and F01.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **4948af20704f7318cd053b5dbaf790e845d850e8**. Use
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**,
[the note on coinciding points](overlap_coinciding_ward_dec25.md),
blob **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**,
[the witness note](overlap_running_witness_dec25.md),
blob **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**,
[the action note](overlap_supercharge_action_dec25.md),
blob **407b0cef3ceed85256150d3a01715276e270ec4a**,
[the supercurrent note](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the step note](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[the charges note](overlap_physical_charges_dec25.md),
blob **3748d6370edb846beba2f360eb611057151418b2**,
[the note on translations](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**,
[trajectory](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
[startup](overlap_occupied_startup_dec24.md),
blob **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**,
[the gauge weight](gauge_weight.md),
blob **b48862a87ad76d1e70707bb647f582671a73238f**,
[components](overlap_occupied_components_dec24.md),
blob **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**,
[inverse](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
[continuation](overlap_division_continuation_dec25.md),
blob **bd2785fc5830c219a381d9bb9764159d89393331**,
[its transfer to the present spin](overlap_ap_continuation_dec25.md),
blob **72ec66ac6a46411007cbba0bef466b6790145857**,
[lifts](overlap_occupied_lifts_dec24.md),
blob **fe1f110e8e3131c4253062172201c54d73afc2d4**,
[scalar](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**,
[target](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**, and
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.

The algebra note finds a symmetric conserved tensor $\Theta_{\mu\nu}$, whose flux around a field is
$\partial_\nu$. Its trace is not zero. This is the anomaly. That note gives the trace as a
combination of the two fields $F,\bar F$, with constants that are not computed. Here we identify it
with the simplest field of the lattice theory. Let
$$
      \mathsf P_N(g)=\sum_{p\ \rm plaquettes}g_p\,\big(1-\tfrac12\operatorname{Tr}U_p\big)               \tag{1}
$$
be the bare action density, without any factor. Here $g_p$ is the average of $g$ over the four
corners of $p$. In each finite box, for all $g$ and all words $W$
of the renormalized fields at a positive distance from $\operatorname{supp}g$,
$$
 \boxed{\ \omega\big(\Theta_{\mu\mu}(g)\,W\big)-\omega\big(\Theta_{\mu\mu}(g)\big)\omega(W)
      =\frac3{\pi^2}\,\lim_{N\to\infty}\Big[\omega_N\big(\mathsf P_N(g)\,W\big)-\omega_N\big(\mathsf P_N(g)\big)\omega_N(W)\Big]\ } \tag{2}
$$
(Theorem 1). Here $N\to\infty$ on a subsequence, and the coupling at the reference scale is such that the compensated partition function of the
box does not tend to zero. All but discretely many values are allowed. The tensor $\Theta$ is normalized by its flux: $\Theta_{\mu\nu}(\partial_\mu f)$ acts as $+\partial_\nu$ on the
fields inside, for $f$ equal to one there. So the plaquette energy has a cutoff limit at separated points without a
multiplicative renormalization. The factor is the coefficient of the running,
$\beta_q=\frac3{\pi^2}\log\frac1{a_q}\,(1+o(1))$. It is exact. The number comes from the determinants in the running packets, and no perturbative expansion of correlation functions is used.

The proof compares two derivatives. The derivative of a two-point function in the bare coupling is
the insertion of the action density. By the algebra this is a change of scale, with an unknown
factor. On the other side the running of the charged bilinears is known, for all couplings at
once. So the same derivative can be computed from the trajectory. This fixes the factor
(Theorem 2). The sign comes out too.

We work in **one box** at a time, that is on a torus of fixed physical side, with the cutoff
removed. The constants depend on the box. We make no statement on the functional
$\omega_\infty$ in four-space, and none on the vacuum energy. Both need the uniformity in the volume,
which is not studied here. The result is conditional on the packets cited and on their November
inputs. Spin is antiperiodic on all four axes. No grade is changed here.

## 1. One box

**The box.** Let $d=3^i$, $i\ge0$, be the side of the torus, $n_0=1/a_0$, $V_0=(n_0d)^4$ and
$a_s=a_0L^{-s}$. For real $\delta$ with $|\delta|<r_0/8$ the trajectory note gives the couplings
$\beta_0=x+\delta,\beta_1,\dots,\beta_N$. They depend on $i,N$ and $\delta$. Let
$\mathcal Z_N(\delta)$ be the partition function and $D_N(\delta)=e^{-u_0}\mathcal Z_N(\delta)$.
By §1 of the target note $D_N$ is holomorphic and bounded by $e^{MV_0}$ for $|\delta|<r_0/8$, and
on a sequence $N_j\to\infty$ it converges locally uniformly to a function $D$, which is not
identically zero and is nonnegative on the real interval. Fix a real $\delta^0$ with
$$
                                D(\delta^0)>0 .                                                   \tag{3}
$$
Only a discrete set of values is excluded. All constants $C$ below may depend on $i$ and
$\delta^0$, and on nothing else that is not listed. As in the short-distance note $p_q$ is a
number at most $C(1+b_q+S_q)^C$, with constants that can increase. So
$p_q\le C_\varepsilon L^{\varepsilon q}$ for each $\varepsilon>0$, and
$\log p_q\le C(1+\log\log x_q)^2$.

Let $\omega_N=\omega_{d,N}$ be the normalized functional at $\delta^0$, and
$\omega=\lim\omega_{N_j}$ on a further subsequence, for all words of the products note. It exists by
Theorem 2 there. We write $N\to\infty$ for this subsequence, and
$\omega^{\rm c}(A;B)=\omega(AB)-\omega(A)\omega(B)$.

**The density at level zero.** In a box the bounds are simpler than in four-space. The torus has
$V_0$ roots at level zero. By (3) and Theorem 2 of the products note a product, whose arrays at
level zero are bounded, is bounded. More precisely, let a product be written as a sum over
partitions of its labels into sets, with an array at level zero or a scalar for each set. If in
each term one of the sets has an array and a sum of scalars of size at most $\epsilon$, and the
others are at most $C$, then the value is at most $C\epsilon$. We use this in place of the filled
torus and the chessboard estimate.

**Lemma 1.** *Let $O_1,\dots,O_k$ be labels normalized at the level $q$, on profiles
$f_i^{(q)}$ with disjoint supports as in Theorem 2 of the short-distance note, and let $W$ be a
fixed word separated from them. With the numbers $w_J$ of that note*
$$
 \begin{aligned}
  \Big|\omega\Big(\prod_iO_i\Big)-\sum_\pi\epsilon_\pi\prod_{J\in\pi}w_J\Big|&\le C\,p_q\,L^{-\frac{29}{10}q},&
  \Big|\omega^{\rm c}\Big(\prod_iO_i\,;W\Big)\Big|&\le C_W\,p_q\,L^{-\frac{29}{10}q}.
 \end{aligned}                                                                                     \tag{4}
$$

*Proof.* Lemma 1 (c) of the short-distance note bounds the total sum of the arrays and scalars of
each set of the $O_i$ by $p_qL^{-29(q-s)/10}$ at the levels $s<q$. This does not depend on the
volume. In $\mathcal W(A)$ of Theorem 2 there the scalars of the levels are subtracted, and at
least one array occurs at level zero. This gives the first bound. With $W$ present, a set that
contains some $O_i$ and a label of $W$ has cover at least $cL^{19s/20}$ by (13) of the products
note. If it is formed at a level $s\ge q$ this factor alone is enough. The products of arrays that
form it at a level $s<q$ cost at most $p_qL^{-29(q-s)/10}e^{-cL^{19s/20}}$, and the sum over $s$
is at most $Cp_qL^{-29q/10}$. The terms without such a set and without an array of the $O_i$
cancel in $\omega^{\rm c}$. $\square$

**What holds in the box.** The notes cited state their theorems for $\omega_\infty$. The table lists
those used below, and where the limit $d\to\infty$ enters.

| Result | Use of the volume in its proof | In the box |
|---|---|---|
| Products, Theorems 1, 2 and 5 | None. Stated at a fixed period | As stated. Theorem 2 replaces Theorem 4 and the bound (16) there. Reflection positivity holds for each half of the torus |
| Translations, Theorem 1 | Proved for $\omega_d$ first | Invariance of $\omega$ under all translations of the torus |
| Supercurrent, Theorem 3 | None. The vectors $u$ depend on $N$ and $d$ | One limit $u$ in $N$. So $J,\bar J$ are conserved at separated points |
| Short distance, Theorems 1, 2, 4 | Filled torus in Theorem 2. The numbers $w_J$ are estimated uniformly in $d$ | (4) in place of (7) there. So (5) there holds with an additional error $Cp_qL^{-29q/10}$ |
| Action, Lemma 1 and Theorems 1–3 | Filled torus in Lemma 1 | (12) there gives the size $p_qP_qL^{-q/3}$ at level zero for the pair minus the field. If the two labels are in different sets, each has $p_qL^{-29q/10}$ relative to its size, and there are at most $CL^{4q}$ points |
| Action, Lemmas 2–4 and Theorem 4 | (20) there is at fixed $d$. Step 3 uses planes | The function $f$ in Step 3 is taken with $\operatorname{supp}\partial f$ in $\frac18\le\max\lvert x_\nu\rvert\le\frac14$. The two words lie in different halves of the torus, cut at the planes $\pm x_\lambda=2a_q$ and $\pm x_\lambda=2a_q+\frac d2$ |
| Charges, Theorem 1 (a) | Short distance only, and the reflection image of $J$ in the notes cited there, which is at a finite cutoff | $a>0$ |
| Algebra, Lemmas 1–3 and Theorems 1–4 | Free limits, and Proposition 1 there | (4) in place of Proposition 1 |
| Coinciding points, Lemmas 1, 2 and Theorem 1 | Filled torus in (8a) and at the end of Lemma 2 | (4). The exponents $\frac{14}5$ there may be replaced by $\frac{29}{10}$ |
| Witness, Theorems 1 and 2 | Theorem 1 is uniform in the period | Theorem 2 follows from it and from the row on short distance |

So in the box we have the fields $\varphi,\bar\varphi,R$, the currents, a number $a>0$, and a
symmetric tensor $\Theta_{\mu\nu}$ of mean zero that is conserved at separated points and has the
flux $\partial_\nu$ on the bilinears and on $\Lambda,\bar\Lambda$. $\mathcal N$ is the space of
null fields for $\omega$. By the proof of Theorem 3 of the algebra note
$\Theta_{\mu\mu}\notin\mathcal N$. The errors in the free limits tend to zero as $q\to\infty$ in
the given box.

**Complex couplings.** The recursion of the couplings is solved on complex disks in §2 of the
trajectory note. In §4 we also need the marks of dimension three there. By §1 of continuation, and
by its transfer to the present spin, the local marked integration has the domain
$|\beta_j-c_j|<3r_j$ at every step. The constants of linear (1) are still fixed before $L$ and
$h$, the absolute sums of connected (1)–(3) hold, $\|L^3M_s-1\|\le\frac14$ as in inverse (1), and
the compensated unnormalized marked integrals and their scalars are holomorphic. We use this for
two bilinears on separated profiles only, where no column of dimension four occurs. No statement
on a sign or on reality is used for complex couplings, and no disk without zeros that is uniform
in the volume. The columns of dimension four are used at real couplings only.

## 2. Parity and the scalars of dimension four

**Parity.** Let $\vartheta$ be the reflection of the axis $4$. Put
$$
             \varpi:\quad X(x)\mapsto\mathrm i\gamma_5\gamma_4X(\vartheta x),\qquad U\mapsto\vartheta U .                 \tag{5}
$$
This is a **linear** map. With $S_\varpi=\mathrm i\gamma_5\gamma_4$ one has
$S_\varpi^TCS_\varpi=C$, $S_\varpi^TC\gamma_\mu S_\varpi=\epsilon_\mu C\gamma_\mu$ and
$\det S_\varpi=1$, with $\epsilon_4=-1$ and $\epsilon_\mu=1$ otherwise. So $\varpi$ is a symmetry
of $X^TCD(U)X$, of the Majorana integral and of the gauge weight, and
$\omega_N\circ\varpi=\omega_N$. On the arrays it is the product of two antilinear maps, a
reflection as in §6 of the products note and the real structure of §1 of scalar. The placements in
the linear and in the nonlinear operations are averaged over the signed permutations in §4 of the
hierarchy note, where the improper ones act antilinearly. Conjugate pieces of the contours are
grouped on the same supports in §1 of lifts, and by §1 of scalar the paired placements preserve
this. So both maps intertwine the steps, also on the arrays of several labels. The columns and
matrices of dimension three are covariant by scalar §1, and those of dimension four by the
uniqueness of the solution of the three conditions in Theorem 2 of the step note. So all
subtractions, those for pairs included, are covariant under $\varpi$ and under the proper signed
permutations.

$\varpi$ exchanges the chiralities. So it exchanges $\mathsf M_+$ and $\mathsf M_-$ of the witness
note, and
$$
                     \mathsf M=\mathsf M_++\mathsf M_-                                              \tag{6}
$$
is invariant, up to the reflection of the profile. Let $\Gamma$ be the group generated by $\varpi$
and the proper signed permutations.

**Lemma 2.** *(a) A linear map of the span of $\mathsf M_\pm$ that commutes with $\varpi$ maps
$\mathsf M$ to a multiple of $\mathsf M$.*

*(b) The space $\mathcal S$ of the vectors in $\mathcal V$ of charge zero modulo four that are
invariant under $\Gamma$ has dimension two. It lies in $V_4$ and is spanned by the coordinates of
$\sum_pF_p\cdot F_p$ and $\sum_\mu X^TC\gamma_\mu\nabla_\mu X$.*

*(c) The classes $\Theta_{\mu\nu}$ have representatives in $\mathcal V_0$ that $\Gamma$ transforms
as a symmetric tensor. We fix them. Then $\theta=\sum_\mu\Theta_{\mu\mu}\in\mathcal S$, and
$\theta\notin\mathcal N$.*

*Proof.* (a) $\varpi$ acts on the span as the exchange, and $\mathsf M$ spans the eigenspace of the
eigenvalue one.

(b) The six bilinears contain the two charged scalars, of charge two, and one vector, which has no
invariant. In $V_3\otimes\mathbb R^4$ the neutral part has one invariant under the proper signed
permutations, $\partial_\mu\mathsf A_\mu$. It is odd under $\varpi$, because
$S_\varpi^TC\gamma_\mu\gamma_5S_\varpi=-\epsilon_\mu C\gamma_\mu\gamma_5$. The $21$ fields
$F_p\cdot F_{p'}$ have the two invariants $\sum F_p\cdot F_p$ and $F\cdot\widetilde F$, and the
second is odd. The invariants in the $K_{\alpha\beta\mu}$ of charge zero are the contractions with
$C\gamma_\mu$ and with $C\gamma_\mu\gamma_5$, and the second is odd. The checker confirms the
count by averaging over the group.

(c) $\varpi$ maps $\omega$ to itself, so it maps $\mathcal N$ to $\mathcal N$. It maps $J$ to a
conserved current of minus output spin. By Lemma 4 of the action note this is $\bar J$, up to a
matrix on the spinor index. So $\varpi$ maps $\varphi$ and $\Lambda=\mathsf q\varphi$ to multiples
of $\bar\varphi$ and to combinations of the components of $\bar\Lambda$. $\Theta$ has the flux
$\partial_\nu$ on these fields. So the image of $\Theta_{\mu\nu}$, with the two indices reflected,
has the flux $\partial_\nu$ on $\varphi$ and $\Lambda$ too. Its difference from $\Theta_{\mu\nu}$
is symmetric and conserved, and has no flux on $\varphi$ and $\Lambda$. By Step 2 of the proof of
Theorem 2 of the algebra note such a class is zero. For the proper signed permutations the same
argument applies, with $J$ in place of $\bar J$. So $\Gamma$ transforms the classes
$\Theta_{\mu\nu}$ as a symmetric tensor. It acts on $\mathcal V_0$ through a finite group and
preserves $\mathcal N$. So the map from the symmetric tensors to $\mathcal V_0/\mathcal N$ has an
equivariant lift to $\mathcal V_0$, by averaging. $\square$

**The equation of motion.** Let $[\,\cdot\,]_0$ be the part of charge zero, and
$$
     \mathsf Y_N(g)=h^{-2}\sum_og(a_No)\big[X^TC(o)\,(DX)(o)-\tau_o\big]_0 ,                              \tag{7}
$$
with the function $\tau_o$ of the links near $o$ that is the bracket at one site as in (10) of the
algebra note.

**Lemma 3.** *(a) If $W$ is separated from $\operatorname{supp}g$, then
$|\omega_N^{\rm c}(\mathsf Y_N(g);W)|\le C_{g,W}e^{-c/a_N}$ with $c>0$.*

*(b) For disjoint supports of $f_1,f_2$*
$$
    \omega_N\big(\mathsf Y_N(1)\,\mathsf M(f_1)\mathsf M(f_2)\big)=\nu\,\omega_N\big(\mathsf M(f_1)\mathsf M(f_2)\big)+O(e^{-c/a_N}),\qquad\nu=4h^{-2}. \tag{8}
$$

*Proof.* (a) is the statement on (10) of the algebra note, summed over the two chiralities.

(b) In $\mathsf M(f_1)\mathsf M(f_2)$ all parts have charge zero modulo four. So by the charge
rule we may omit the brackets $[\,\cdot\,]_0$ in (7). Next to the ket
$DX\Psi=(D-1)C^{-1}X^\dagger\Psi$, by (9b) of the supercurrent note. Move $X^\dagger$ to the left,
where it gives zero. The bracket with the factor $X^TC(o)$ gives $\tau_o$. The bracket with a
letter $X_\gamma(z)$ of a field $\mathsf M$ replaces it, after the sum over $o$, by
$$
       -\big(X^TC(D-1)C^{-1}\big)_\gamma(z)=-\big((D-1)X\big)_\gamma(z)=X_\gamma(z)-(DX)_\gamma(z) ,             \tag{9}
$$
since $CD$ is antisymmetric. The first term, summed over the four letters, gives $4$. To the
second one apply (9b) again. The bracket with the other letter at the same site $z$ leaves a
function of the links times one field $\mathsf M(f_j)$. It has charge two modulo four, so its
expectation is zero at each configuration of the links. The bracket with a letter of the other
field contains $D(z,z')$ with $|z-z'|\ge c/a_N$. This is a bare array of two letters with an
exponentially small norm, and its value is exponentially small, as in the proof of Lemma 3 of the
supercurrent note. $\square$

## 3. The action density as a renormalized field

The gauge weight is $\prod_pW_{\beta_{\rm bare}}(U_p)$ with
$W_\beta(U)=e^{\frac\beta2\operatorname{Tr}U}w(U)$. The collar $w$ does not depend on $\beta$, and
by (3) of trajectory $\beta_{\rm bare}$ is $\beta_N$ minus a constant. The kernel $D$ and the raw
stencils do not depend on $\delta$. Let a prime denote $\partial_\delta$ at
$\delta^0$. So for a word $A$ of bare fields with fixed coefficients
$$
   \partial_\delta\,\omega_{N}(A)=-\beta_N'\;\omega_N^{\rm c}(\mathsf P_N(1);A) .                                       \tag{10}
$$

**Lemma 4.** *There are numbers $x_N,y_N$ with $|x_N|+|y_N|\le C_\varepsilon L^{\varepsilon N}$ for
each $\varepsilon>0$, such that for each smooth $g$*
$$
      -\beta'_N\,\mathsf P_N(g)=x_N\,O_N(\theta;g)+y_N\,\mathsf Y_N(g)+\mathsf Q_N(g)+\text{number},                         \tag{11}
$$
*where $O_N(\theta;g)$ is the renormalized field with the vector $\theta$ at the cutoff $N$, and
the arrays of the bare field $\mathsf Q_N$ at the levels $s\le N$ are at most
$C_\varepsilon\|g\|\,L^{\varepsilon N-\frac13(N-s)}$.*

*Proof.* *The arrays.* $\mathsf P_N$ is a sum over the sites of gauge-invariant functions of the
links near the site, invariant under $\Gamma$: the site gets one quarter of each plaquette of
which it is a corner. The value at identity is zero, and on good links the function and its
normalized derivatives cost at most $p_Nt_N^2$. It is bounded by two on flagged plaquettes, where
the weight supplies $e^{-cS_N^2}$ as in §4 of the supercurrent note. So $\mathsf P_N$ is an even
one-label array of norm at most $C$ at the bare level. $\mathsf Y_N$ is an array of norm at most
$C$ by the proof of Lemma 1 of the algebra note, and its reading at level $N$ is a multiple of
$\sum X^TC\gamma_\mu\nabla_\mu X$ that is bounded below, up to $o(1)$.

*The expansion.* Let $G_N$ be one of the two arrays. Expand it from the level $N$ downwards as in
(9) of the action note, without forcing. All readings lie in $\mathcal S$, by covariance. With
$c_N,z_s,Q_s$ as there $|c_N|\le C$ and $|z_s|+|Q_s|\le C(CL^{-2/5})^{N-s}$. The field
$O_N(v;\cdot)$ with $v=c_0$ has arrays that differ from those of $G_N$ by
$$
     Q_s-\mathcal D_s\Big[\sum_{t<s}\mathcal L_{s,t}z_t\Big],\qquad\text{at most }C\,L^{-\frac13(N-s)},                \tag{12}
$$
by (12) of the step note and for $L$ large. On $\mathcal S\subset V_4$ the products of the
matrices $L^4M_s^{(4)}$ and of their inverses grow slower than each power, by Theorem 2 of the
step note. So $|v|\le C_\varepsilon L^{\varepsilon N}$. For $\mathsf Y_N$ the lower bound on the
reading gives also $|v|\ge C_\varepsilon^{-1}L^{-\varepsilon N}$, as in the proof of Lemma 1 of
the algebra note.

*Two directions.* Let $\hat y_N\in\mathcal S$ be the vector $v$ of $\mathsf Y_N$, divided by its
norm. By Lemma 3 (a), (12) and the cover bound (13) of the products note each limit point of
$\hat y_N$ is in $\mathcal N$. By Lemma 2 $\theta\in\mathcal S$ is not in $\mathcal N$, and
$\dim\mathcal S=2$. So for large $N$ the vectors $\theta,\hat y_N$ are a basis of $\mathcal S$,
and the coordinates in it are bounded by a constant times the norm. Write the vector of
$-\beta_N'\mathsf P_N$ in this basis. With (12) for both arrays this is (11), after a change of
$\varepsilon$. $\square$

**Lemma 5.** *Let $f_1,f_2$ have disjoint supports, and let $T$ be the scheme of Lemma 1 of the
note on coinciding points, with the representatives of Lemma 2 (c). There are numbers $c_N$,
independent of $f_1,f_2$, such that*
$$
    \partial_\delta\omega_N\big(\mathsf M(f_1)\mathsf M(f_2)\big)
       =x_N\,\omega_N\big(T(\Theta_{\mu\mu}\mathsf M\mathsf M)(1\otimes f_1\otimes f_2)\big)
          +c_N\,\omega_N\big(\mathsf M(f_1)\mathsf M(f_2)\big)+O(L^{-N/4}) .                                      \tag{13}
$$
*Here $\mathsf M(f)$ on the left is the bare operator that is the renormalized field at $\delta^0$.*

*Proof.* Use (10) and (11) with $g=1$. All products are products of bare operators, also where the
position of the first factor meets the others. The number drops out of $\omega_N^{\rm c}$. The second
term of (11) gives $y_N\nu\,\omega_N(\mathsf M\mathsf M)$ up to an exponentially small error, by (8).
Its mean $\omega_N(\mathsf Y_N(1))$ is exponentially small by the same argument.

*The first term.* In the scheme $T$ the product of the two labels $\theta$ and $\mathsf M(f_j)$ is
the product of the bare operators plus a counterterm at one site. By Lemma 1 (a), (b) there and
$\sigma=1$ the counterterm has dimension three and no scalar, since the charge is two. It is a
linear map of the span of $\mathsf M_\pm$, applied to $\mathsf M(gf_j)$. It commutes with
$\varpi$. So by Lemma 2 (a) it is a number times $\mathsf M(f_j)$, for $g=1$. There is no
counterterm for sets that contain both $\mathsf M(f_1)$ and $\mathsf M(f_2)$.

*The third term.* Give the label $\mathsf Q_N$ the arrays of Lemma 4, and use the same scheme for
the pair of $\mathsf Q_N$ and $\mathsf M(f_j)$. We follow the proof of Lemma 1 there with
$\sigma=1$. The forcing at the level $s$ is at most
$$
   p_s\,C_\varepsilon L^{\varepsilon N-\frac13(N-s)}\,L^{-(1-\varepsilon)s}\le C_\varepsilon L^{-(\frac13-\varepsilon)N}\,L^{-(\frac23-2\varepsilon)s} .    \tag{14}
$$
It increases when $s$ decreases, and the first recursion contracts. So $Q_s$ and $z_s$ have this
bound. In the components of dimension four $v_s=\sum_{t\ge s}\mathcal L^{-1}_{t,s}z_t$, with
factors at most $L^{(\frac1{10}+\varepsilon)(t-s)}$. In those of dimension three
$v_s=-\sum_{t<s}\mathcal L_{s,t}z_t$, with factors at most $L^{-(1-\varepsilon)(s-t)}$. In both
cases the sum is at most $C_\varepsilon L^{-(\frac13-3\varepsilon)N}$ at all levels. The
counterterm is again a number times $\mathsf M(f_j)$. Label sets that contain labels with disjoint
supports have the cover bound, which pays every power of $L^s$. So all arrays at level zero of
sets that contain $\mathsf Q_N$, and their scalars, are at most
$C_\varepsilon L^{-(\frac13-3\varepsilon)N}$. By §1 the value with the subtracted products is at
most $CL^{-N/4}$. The scalars of the single label $\mathsf Q_N$ are numbers, and drop out.
$\square$

## 4. The derivative from the trajectory

Fix $f,g\in C_c^\infty$, $f,g\ge0$, not zero, with disjoint supports in $|x|<1$. For a function
$F(y_1,y_2)$ that is a finite sum of products let $\omega(\mathsf M\mathsf M;F)$ be the linear
extension. Put $F=f\otimes g$, $F_r(y_1,y_2)=F(y_1/r,y_2/r)$ and for $0<r<r_1$
$$
    G_N(r)=\omega_N(\mathsf M\mathsf M;F_r),\qquad G=\lim G_N,\qquad\widehat G=r^{-2}G,\qquad t=\log\tfrac1r .     \tag{15}
$$
By Theorem 2 of the witness note, in the box,
$$
                      t^2\,\widehat G(t)\to\mathfrak b_F>0\qquad(t\to\infty) .                            \tag{16}
$$
In the derivative $\partial_\delta G_N$ at $\delta^0$ the bare operator $\mathsf M(\cdot)$ is kept
fixed. It is the renormalized field at $\delta^0$.

**Restarting the trajectory.** Let $q\ge0$ and $\eta=\beta_q-c_q$, with the numbers $c_s$ and
$r_s$ of trajectory §2. The couplings $\beta_s$ for $s\ge q$ solve
$$
         \beta_s=c_s+\eta+\sum_{q\le j<s}\Delta_j(\beta_{j+1},\dots,\beta_N)\qquad(q\le s\le N) .                        \tag{17}
$$
For complex $\eta$ with $|\eta|\le\frac12r_q$ the argument in §2 there gives a unique solution in
$|\beta_s-c_s|\le r_s$. Indeed the right side has distance at most $\frac12r_q+\frac14(r_s-r_q)$
from $c_s$, and the Lipschitz constant is at most $\frac1{400}$. It is holomorphic in $\eta$. The
couplings of the original trajectory are the solution with $\eta=\eta_q(\delta)$ real and
$|\eta_q|\le\frac18r_0+\frac14(r_q-r_0)\le\frac14r_q$. By (6) there and its consequence after (9)
$$
   \tfrac{398}{399}\le\partial_\delta\beta_q\le\tfrac{400}{399},\qquad
   |\partial_\delta(\beta_t-\beta_q)|\le\frac1{399\,(1+\log x_q)}\quad(q\le t\le N) .                                       \tag{18}
$$
So the disk of radius $\frac14r_q$ about $\eta_q(\delta)$ is in the domain. Let $\beta_q'$ also
denote the limit of $\partial_\delta\beta_q$ at $\delta^0$ for $N\to\infty$ at fixed $q$, on a
subsequence for all $q$. By (18) the limit
$$
                \beta'_\infty=\lim_{q\to\infty}\beta'_q\in\big[\tfrac{398}{399},\tfrac{400}{399}\big]                          \tag{19}
$$
exists, and $\partial_\delta\beta_N\to\beta_\infty'$ as well.

**Lemma 6 (small on the real axis).** *Let $f$ be holomorphic in $|\eta-\eta_0|<\rho$, with
$|f|\le M$ there and $|f|\le\epsilon\le M$ on the real points of the disk. Then for
$0<\kappa\le\frac12$*
$$
              |f'(\eta_0)|\le\frac1{\kappa\rho}\,\epsilon^{1-2\kappa}M^{2\kappa} .                                             \tag{20}
$$

*Proof.* Let $\rho=1$, $\eta_0=0$. In the upper half disk $\log|f|$ is at most
$(1-w)\log\epsilon+w\log M$, where $w$ is the harmonic measure of the arc. The Möbius map
$\zeta=((1+\eta)/(1-\eta))^2$ takes the half disk to the upper half plane and the arc to the
negative axis. So $w=\frac2\pi\arg\frac{1+\eta}{1-\eta}\le\frac2\pi\cdot2\arctan|\eta|\le2|\eta|$.
Use Cauchy's estimate on $|\eta|=\kappa$. $\square$

**The factors of the bilinear.** Let $\lambda_j$ be the factor of $\mathsf M$ in one step, as in
Lemma 1 of the witness note. It is a holomorphic function of $\beta_{j+1},\dots,\beta_N$, since
the equality of the two diagonal and of the two off-diagonal entries of $M_j$ extends from real
couplings. By inverse (2) $|\lambda_j-1|\le\frac14$ on the disks. The proof of Theorem 1 of the
witness note uses the levels from $q$ to $N$ and the actual couplings there, as is noted at the
end of its §5. So the theorem holds for each solution of (17) with real $\eta$,
$|\eta|\le\frac12r_q$. Put
$$
   E_q=\sum_{q\le j<N}\Big(\log\lambda_j-\log\frac{\beta_{j+1}}{\beta_j}\Big),\qquad |E_q|\le\varepsilon_q\ \text{ for real }\eta .    \tag{21}
$$
Write $E_q$ as the sum over the blocks $[q_k,q_{k+1})$, $q_k=2^kq$, cut at $N$. The part of one
block is a holomorphic function of $\eta_{q_k}$. It is at most $2\varepsilon_{q_k}$ at real
points, and at most $Cx_{q_k}$ on the disk of radius $\frac14r_{q_k}$. Use (20) with
$\kappa=1/\log x_{q_k}$. Then $M^{2\kappa}\le C$ and $\varepsilon_{q_k}^{-2\kappa}\le C$. With
(18) and $r_s=x_s/(1+\log x_s)^{30}$
$$
     |\partial_\delta E_q|\le\sum_{k\ge0}C\,\varepsilon_{q_k}\frac{(1+\log x_{q_k})^{31}}{x_{q_k}}\le C\,\varepsilon_q\,\frac{(1+\log x_q)^{31}}{x_q} .        \tag{22}
$$

**The value at the level $q$.** Let $a_{q+1}<r\le a_q$, $r=\rho a_q$. In terms of the field
normalized at the level $q$ the bare operator $\mathsf M(f_r)$ is
$$
   \mathsf M(f_r)=k_{N,q}\prod_{q\le j<N}\lambda_j\ O^{[q]}\big(v_{\mathsf M};f(\cdot/\rho)^{(q)}\big),              \tag{23}
$$
with a number $k_{N,q}$ that does not depend on $\delta$. By (4) and its proof
$$
    h^4\,\omega_N\big(O^{[q]}O^{[q]};F(\cdot/\rho)^{(q)}\big)=h^4\sum_{0\le s<N}w_s+R_q ,                            \tag{24}
$$
where $w_s$ is the scalar of the pair in the step to the level $s$, and $R_q$ is the contribution
of the arrays at level zero. Let $0<u<1$ and $K=\lceil(\log x_q)^u\rceil$.

* The sum over $s\ge q-K$ is a holomorphic function of $\eta_{q-K}$ on the disk of radius
  $\frac14r_{q-K}$, bounded by $p_q$, by Lemma 1 of the short-distance note. In the proof of
  Theorem 1 there this truncated sum is computed from the steps between $q-K$ and $q+2K$ with
  their actual couplings. So at real points it differs by at most $Ce^{-c(\log x_q)^u}$ from the
  free value $b(\rho)$. This value does not depend on the couplings, and it is bounded below for
  $L^{-1}\le\rho\le1$. By (20) with a small fixed $\kappa$ and with
  $\log p_q\le C(1+\log\log x_q)^2$ the derivative of the sum in $\delta$ is at most
  $Ce^{-c(\log x_q)^u}/r_q$.
* For $s<q-K$ the scalar $w_s$ is holomorphic in $\eta_s$ on the disk of radius $\frac14r_s$ and
  at most $p_qL^{-29(q-s)/10}$ there. So its derivative is at most $Cp_qL^{-29(q-s)/10}/r_s$, and
  the sum is at most $Cp_qL^{-2K}/r_q$.
* $R_q$ is a quotient. The numerator is holomorphic for $|\delta|<r_0/8$ and at most
  $Cp_qL^{-29q/10}$, and the denominator is $D_N$. So the derivative at $\delta^0$ is at most
  $Cp_qL^{-29q/10}$.

With (23), (21) and (22) the logarithmic derivative of $G_N$ is
$$
 \boxed{\ \partial_\delta\log G_N(r)=2\,\frac{\partial_\delta\beta_N}{\beta_N}-2\,\frac{\partial_\delta\beta_q}{\beta_q}+O(e_q),\qquad
     e_q=C\,\frac{(1+\log x_q)^{31}}{x_q}\Big(\varepsilon_q+e^{-c(\log x_q)^u}\Big)\ } ,                                                 \tag{25}
$$
uniformly in $N$ for large $q$. Here $\varepsilon_q\le C(1+\log x_q)/S_q$ for large $q$, so
$x_qe_q$ tends to zero faster than each power of $\log x_q$.

## 5. The derivative as a change of scale

**Lemma 7.** *There is a number $c'$ with*
$$
     r^{-2}\,\omega\big(T(\Theta_{\mu\mu}\mathsf M\mathsf M)(1\otimes F_r)\big)=-\partial_t\widehat G+c'\,\widehat G+O(e^{-27t/10}) .       \tag{26}
$$

*Proof.* Let $\chi\in C_c^\infty$ be one for $|x|\le\frac18$, with support in $|x|<\frac14$. Apply
Theorem 1 of the note on coinciding points to the current $\Theta_\nu$, the labels
$\mathsf M,\mathsf M$ and the function $\Phi_\nu(x,y_1,y_2)=x_\nu\chi(x)F_r(y_1,y_2)$, and sum
over $\nu$. Here $x_\nu$ is defined on $\operatorname{supp}\chi$. The two points $y_1,y_2$ are
separated, so only the sets $I$ with one element occur. By (10) and Table 1 there the local terms
at the point $y_i$ are the flux $\partial_\nu\mathsf M$ and a bilinear with the profile
$(\partial^x_\lambda\Phi_\nu)|_{x=y_i}$. By covariance and Lemma 2 (a) the latter is
$c_1\mathsf M$ with $\lambda=\nu$. So
$$
 \begin{aligned}
  \omega\big(T(\Theta_{\mu\mu}\mathsf M\mathsf M)(\chi F_r)\big)&+\omega\big(T(\Theta_{\mu\nu}\mathsf M\mathsf M)(x_\nu\partial_\mu\chi\,F_r)\big)\\
     &=-\sum_i\omega\big(\mathsf M\mathsf M;\partial_{y_i\nu}(y_{i\nu}F_r)\big)+8c_1\,G(r)=r\partial_rG-8G+8c_1G ,
 \end{aligned}                                                                                                   \tag{27}
$$
because $\sum_iy_i\!\cdot\!\partial_{y_i}F_r=-r\partial_rF_r$. In the second term $\Theta$ has a
fixed profile with support at a positive distance from the origin. The same is true for the
remainder with the profile $1-\chi$. $\Theta$ has mean zero. So by (4) both are at most
$C\,r^2p_qL^{-29q/10}$ with $a_{q+1}<r\le a_q$, since $\mathsf M$ is $a_q$ times a field
normalized at the level $q$ with a coefficient at most $p_q$. Finally
$r\partial_rG=r^2(2\widehat G-\partial_t\widehat G)$. $\square$

**Proposition 1.** *The numbers $x_N$ and $c_N$ are bounded. On each further subsequence on which
they converge, $\partial_\delta G_N$ converges for all $0<r<r_1$. Put
$\widehat G'=r^{-2}\lim\partial_\delta G_N$ and $\varkappa=-\lim x_N$. There is a number $c$ with*
$$
          \widehat G'=\varkappa\,\partial_t\widehat G+c\,\widehat G+O(e^{-27t/10}) .                            \tag{28}
$$

*Proof.* Suppose that $m_N=\max(1,|x_N|,|c_N|)\to\infty$ on a subsequence. Divide (13) by $m_N$,
and let $N\to\infty$ at a fixed $r$ with $q$ large. By (25) and (16) the left side of (13) is
bounded in $N$, and $(x_N,c_N)/m_N\to(x_*,c_*)\neq0$ on a further subsequence. With (26)
$$
      0=x_*\big(-\partial_t\widehat G+c'\widehat G\big)+c_*\widehat G+O(e^{-27t/10})\qquad\text{for all large }t .     \tag{29}
$$
If $x_*=0$, then $c_*\widehat G=O(e^{-27t/10})$ with $c_*\ne0$, against (16). If $x_*\ne0$, then
$\partial_t\widehat G=c''\widehat G+O(e^{-27t/10})$ with a number $c''$. For
$\operatorname{Re}c''>-\frac{27}{10}$ this gives $\widehat G=Ae^{c''t}+O(e^{-27t/10})$ with a
constant $A$, and otherwise $\widehat G=O(te^{-27t/10})$. Both contradict (16). The rest is (13)
and (26). $\square$

## 6. The result

**Theorem 1.** *In the box, for each $g\in C_c^\infty$ and each word $W$ of the products note that
is separated from $\operatorname{supp}g$*
$$
   \lim_{N\to\infty}\omega_N^{\rm c}\big(\mathsf P_N(g);W\big)=\frac{\pi^2}3\,\omega^{\rm c}\big(\Theta_{\mu\mu}(g);W\big) .          \tag{30}
$$

**Theorem 2.** *With the bare operators $\mathsf M$ that are the renormalized fields at
$\delta^0$, with $\beta'_\infty$ of (19), on the subsequence of $N$ there, and as $t\to\infty$*
$$
 \boxed{\ \widehat G'=\varkappa\,\partial_t\widehat G+O(e^{-27t/10}),\qquad\varkappa=\frac{\pi^2}3\,\beta'_\infty>0\ } .   \tag{31}
$$

*Proof.* Take a subsequence as in Proposition 1 on which also (19) holds. Let $N\to\infty$ in (25)
at fixed $r$. Then $\beta_N\to\infty$, and with (18)
$$
      \frac{\widehat G'}{\widehat G}=-2\,\frac{\beta_q'}{\beta_q}+O(e_q),\qquad t=q\log L+O(1) .                              \tag{32}
$$
By (17) of the witness note $\beta_q=\frac3{\pi^2}t\,(1+o(1))$. Integrate (32) over $T\le t\le2T$.
By (19) the first term gives $-\frac{2\pi^2}3\beta'_\infty\log2+o(1)$. The second one gives
$O(\sum_{t_q\in[T-C,2T]}e_q)=o(1)$. On the other hand (28) and (16) give
$$
  \int_T^{2T}\frac{\widehat G'}{\widehat G}\,\mathrm dt=\varkappa\log\frac{\widehat G(2T)}{\widehat G(T)}+cT+o(1)=-2\varkappa\log2+cT+o(1) . \tag{33}
$$
So $c=0$, and $\varkappa=\frac{\pi^2}3\beta'_\infty$. This is Theorem 2. The limit of
$x_N/\partial_\delta\beta_N$ is $-\frac{\pi^2}3$ on each such subsequence, so it is the limit in
$N$.

For Theorem 1 take the word $W$ in (11). The second term contributes $y_N\,O(e^{-c/a_N})$ by Lemma
3 (a), and the third one $O(L^{-N/4})$, by the cover bound for the sets that contain it with a
label of $W$ and by §1. So
$\beta_N'\,\omega_N^{\rm c}(\mathsf P_N(g);W)=-x_N\,\omega_N^{\rm c}(O_N(\theta;g);W)+o(1)$.
Divide by $\beta'_N$. $\square$

*Remarks.* 1. (30) is (2). Neither $\delta$ nor $\beta'_\infty$ occurs in it. The number
$\frac3{\pi^2}$ is $\mathrm d\beta/\mathrm d\log\frac1a$ at large $\beta$. With $\beta=4/g^2$ this
is $\mathrm d g/\mathrm d\log\frac1a=-\frac{3N_c}{16\pi^2}g^3$ with $N_c=2$, the one-loop
coefficient of $N=1$ gauge theory. So (30) is the lattice form of the anomaly: per plaquette the
trace is $\frac{\mathrm d\beta}{\mathrm d\log(1/a)}\big(1-\frac12\operatorname{Tr}U_p\big)$.
Higher orders do not occur, because the field on the right is the bare one and $\beta_N\to\infty$.

2. A normalization of $\Theta$ is not assumed. It is fixed by its flux $\partial_\nu$, that is by the
translations. The conserved currents enter through the existence of $\Theta$ only.

3. By (18) of the algebra note $\Theta_{\mu\mu}=-\frac1{2a}(\bar rF+r\bar F)$. With (16) there $F$
and $\bar F$ are iterated fluxes of $J$ and $\bar J$ on $\varphi$ and $\bar\varphi$. So by (30)
the lattice action density, minus its mean, is at separated points the sum of two iterated fluxes.
This is the statement that the action density is a top component.

**Corollary.** *For $g_1,g_2$ with disjoint supports*
$$
   \lim_{N\to\infty}\omega_N^{\rm c}\big(\mathsf P_N(g_1);\mathsf P_N(g_2)\big)=\frac{\pi^4}9\;\omega\big(\Theta_{\mu\mu}(g_1)\,\Theta_{\mu\mu}(g_2)\big) .   \tag{34}
$$

*Proof.* Use (11) for the first factor only. The second factor $\mathsf P_N(g_2)$ is a sum of
plaquettes, so it is strictly local, and its bare array has the norm
$C_\varepsilon L^{\varepsilon N}$. So Lemma 3 (a) applies to $\mathsf Y_N(g_1)$ against it, and
$\mathsf Q_N(g_1)$ is small against it by the cover bound and §1. There remains
$x_N\,\omega_N^{\rm c}(O_N(\theta;g_1);\mathsf P_N(g_2))$. The field $O_N(\theta;g_1)$ is a word
with the limit $\Theta_{\mu\mu}(g_1)$, so Theorem 1 with $g=g_2$ applies to it. Since
$-x_N/\beta_N'\to\frac{\pi^2}3$, the constant is $(\frac{\pi^2}3)^2$. $\square$

## 7. What is not shown

* Nothing is said on $\omega_\infty$, on uniformity in the box, or on boxes with $D(\delta^0)=0$.
* The number $\omega_N(\mathsf P_N(g))$ is not discussed. It diverges like $a_N^{-4}/\beta_N$, and
  the mean of the energy density is not the subject of (30). In particular the vacuum energy is
  neither computed nor bounded.
* No statement is made at coinciding points beyond (13) and (26). The number $c=0$ in (31) is the
  sum of several constants that depend on the scheme.
* The marked estimates at complex couplings are taken from continuation §1. We did not check its
  proof.
* The transfer of the algebra to a box is argued with the table in §1. The proofs there are not
  repeated.

**Relation to the gates.** E13.2 and E14.2 ask for the tensor with its anomaly and for a
normalization of the energy. The result identifies the anomaly with a lattice operator, with its
constant. It does not address the open clauses on the generators or on the vacuum energy. **No
grade is proposed here.**

## 8. Finite check

    python3 -I -B -W error check_overlap_trace_action_dec26.py

`PASS` from this folder. Needs Python 3.13 and NumPy 2. The checks are finite models, not proofs.

* The matrices of (5), for each axis, and the exchange of $\mathsf M_+$ and $\mathsf M_-$.
* Lemma 2 (b) by the fixed spaces of the generators of $\Gamma$ on $F\cdot F$, on the neutral
  $X\nabla X$ and on the derivatives of the neutral bilinears. Without $\varpi$ the dimensions are
  $2,2,1$, and with it $1,1,0$.
* Lemma 3 (b) for a random operator $D$ with $CD$ antisymmetric in $12$ dimensions: the insertion
  of $X^TCDX$ in products of two and four letters, with all moments as Pfaffians, against (9) and
  against the form after the second use of (9b).
* The dilatation identity after (27) on a model function with the logarithm of (16).
* (18), (19), (31) and (32) in a model of the recursion, with small holomorphic corrections, and
  the constants $\frac{398}{399},\frac{400}{399}$.
* The harmonic measure in Lemma 6, and (20) on functions that are small on the axis.
* That a function $t^{-2}$ excludes (29), and that (32) determines $c$ and $\varkappa$.
* The exponents in (4), (14) and (25), the recursions after (14) with logarithms of the sizes, and
  the one-loop number.

No interacting functional is tested.

## 9. Review

Two readings by a separate agent of the same model family (Claude Opus 5.6). It worked read only,
from the text and the cited passages, and had no part in writing the note. This is an AI review,
and not a reading by another model family.

*First reading.* No fatal error. Eight points were raised, and all are repaired here. The main
ones: the domain of the marked estimates at complex couplings is stated in §1 of continuation, and
is now cited and restricted to the dimension three. The covariance of the subtractions under
$\varpi$ had no source for the nonlinear steps. The proof of (34) used Lemma 3 (a) for a second
factor that is not a word of the products note. The introduction did not say that $N\to\infty$ on
a subsequence and for $D(\delta^0)>0$. The reader derived again Lemmas 2–7, (9), (28)–(33) and the
constants, with a program of their own for Lemma 2.

*Second reading,* of the repairs: accepted after two further changes, which are made. The sources
for the averages in §2 are now stated as they are, and in the proof of (34) only one factor is
expanded, because $\mathsf Y_N$ contains the operator $D$ with its exponential tails and so has no
separated support. These two last changes have not been read again.

The program was tested with $42$ deliberate changes of its formulas and constants. Each one makes
it fail.
