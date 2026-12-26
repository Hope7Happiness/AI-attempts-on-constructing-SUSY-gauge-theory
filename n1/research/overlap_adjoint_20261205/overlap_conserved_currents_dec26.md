# The conserved currents of dimension at most four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E09, E12.2, E14.2 and F01.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **9de1549b46fc289eed6c4e8968b987d75211eaf0**,
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**,
[the coinciding Ward note](overlap_coinciding_ward_dec25.md),
blob **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**,
[the generation note](overlap_generation_dec26.md),
blob **665ec8161370442f24ec4a74efc49f2925192fb7**, and
[the witness note](overlap_running_witness_dec25.md),
blob **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**. Use
[the action note](overlap_supercharge_action_dec25.md),
blob **407b0cef3ceed85256150d3a01715276e270ec4a**,
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
[the supercurrent note](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the step note](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[the charges note](overlap_physical_charges_dec25.md),
blob **3748d6370edb846beba2f360eb611057151418b2**, and
[the note on translations](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**.

The packets construct a supercurrent $J$ and a stress tensor $\Theta$. Both are conserved at
separated points. $J$ was found among the two covariant currents $S,T$, and $\Theta$ as the
contact of $J$ with $\bar J$. This leaves a question on the prescription. A renormalized current
can be mixed with every field of the same or of a lower dimension and with improvement terms, and
the coefficients need not be covariant. Which freedom is left by conservation alone? The same
question for $\Theta$ is not harmless: in the free theory the tensors of the gluons and of the
gluinos are conserved separately.

> **Let $j_\mu$ be a current made of the gauge-invariant local fields of dimension at most four, with any constant coefficients. If $j$ is conserved at separated points, then**
> $$
>       j_\mu=\sum_\alpha\zeta_\alpha J_{\mu\alpha}+\sum_{\dot\alpha}\bar\zeta_{\dot\alpha}\bar J_{\mu\dot\alpha}+\sum_\nu b_\nu\Theta_{\mu\nu}+\sum_\rho\partial_\rho\Sigma_{[\mu\rho]} ,
> $$
> **up to null fields and numbers, with constants $\zeta,\bar\zeta,b$ and bilinears $\Sigma_{[\mu\rho]}$. A symmetric conserved tensor of dimension four is a multiple of $\Theta$, up to a constant symmetric matrix $C_{\mu\nu}$. If the means are covariant, $C_{\mu\nu}=c\,\delta_{\mu\nu}$.**

So conservation leaves only the span of the four components $J_\alpha,\bar J_{\dot\alpha}$ in dimension
$\frac72$, and there is no improvement of $J$. If the current is in addition a covariant spinor, one
number for each chirality is left. The equation $\{\mathsf q,\bar{\mathsf q}\}=\partial$ on one field fixes the
product of the two numbers, and the reflection condition then leaves one phase. The mixing coefficients can be
read from finitely many two-point functions, and every sufficient set of tests gives the same space. The only
improvements of $\Theta$ are the $36$ terms $\partial_\rho\Sigma_{[\mu\rho]}$. They do not change
the four translation fluxes, and none of them can be added if the tensor is to stay symmetric.

The odd part of the statement, and the dimension three, follow from the free theory by a limit.
The main work is to show that a second conserved tensor does not exist. This cannot follow from
the free limit at any fixed number of points. We use that such a tensor would give a conserved
dilatation current, corrected by a multiple of $R$. This leads to selection rules, and these
contradict the logarithm of the running coupling in the witness note.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic
on all four axes, and $\omega_\infty$ is the functional on the subsequence of the packets. The
hypothesis $e=0$ is not used. No grade is changed here.

## 1. Setting

**Fields.** Use the notation of §1 of the algebra note: the spaces $V_3$, $V_{7/2}$ and
$\mathcal V=V_3\oplus V_4\oplus V_\partial$, $V_\partial=V_3\otimes\mathbb R^4$, the null fields
$\mathcal N$, classes, words $W$, fluxes, $\mathcal V=V_3\oplus\mathcal V_0\oplus\mathcal V_2$. These
are all gauge-invariant local polynomials in $F$, $X$ and derivatives of dimension at most four.
There are none of dimension less than three. All fields have mean zero. $\varphi,\bar\varphi$,
$R_\mu$, $\Lambda_\alpha,\bar\Lambda_{\dot\alpha}$, $\mathsf X,\bar{\mathsf X}$ and
$\Theta_{\mu\nu}$ are those of the algebra note, with (18) there
$$
   \Theta_{\mu\mu}=\tfrac12(\mathsf X+\bar{\mathsf X}),\qquad 3\,\partial\!\cdot\!R=\mathsf X-\bar{\mathsf X}.                      \tag{1}
$$
Let $V$ be one of the three spaces. A *current* is $j=(j_1,..,j_4)$ with $j_\mu\in V/\mathcal N$.
It is *conserved* if $\omega^{\rm c}(j_\mu(\partial_\mu f)\,W)=0$ for all $f\in C_c^\infty$ and
all words $W$ separated from $\operatorname{supp}f$. For even $j$ this is the same with
$\omega_\infty$, since the mean of $j_\mu(\partial_\mu f)$ is zero. Let
$\mathcal C_3,\mathcal C_{7/2}$ and $\mathcal C$ be the spaces of conserved currents for $V_3$,
$V_{7/2}$ and $\mathcal V$. *Improvements* are the currents $\partial_\rho\Sigma_{[\mu\rho]}$ with
$\Sigma\in\Lambda^2\mathbb C^4\otimes V_3$. They are conserved and their flux is zero. Let
$\mathcal I$ be the space of improvements.

By the invariance of $\omega_\infty$ all these spaces are invariant under the proper signed
permutations and the inversion, and graded by the charge modulo four. Let $\mathsf G$ be the group
of proper signed permutations, with $192$ elements, and
$\mathsf V=(\frac12,\frac12)$, $\mathsf T_+=(1,0)$, $\mathsf T_-=(0,1)$ its representations on
vectors and on the two kinds of two-forms. They are irreducible and inequivalent.

**Free limits of a space.** Let $\Phi_q$ be the free limit map (6) of the algebra note. Let
$\mathcal S$ be a subspace of $\mathbb C^4\otimes V$ that contains $\mathbb C^4\otimes\mathcal N$.
$\Phi_q$ is injective on $V$, so $\Phi_q(\mathcal S)$ has the dimension of $\mathcal S$ and has limit
points in the Grassmannian.

**Lemma 1.** *Let $\mathcal C^0_V$ be the space of all $\Phi\in\mathbb C^4\otimes V$ whose
two-particle amplitude $A_\mu(k,l)$ in the free theory obeys $(k+l)_\mu A_\mu(k,l)=0$. Then
$\dim\mathcal C_V\le\dim\mathcal C^0_V-4\dim\mathcal N^0$. Each limit point of the preimage of
$\mathcal C_V$ lies in $\mathcal C_V^0$. This also holds if conservation is required for two-point
functions only, that is for the words $W=O(w;g)$ with one field of the same space $V$.*

*Proof.* Let $\Phi$ be in a limit point. By (6) there, with all profiles scaled,
$\langle\Phi_\mu(\partial_\mu f)\,O(w;g)\rangle_0=0$ for all fields $w$ of $V$ and separated
$f,g$. Take $f$ in $x_4>0$ and for $O$ the reflections of $\Phi_\nu$ with the profiles
$\theta\partial_\nu f$. The reflection maps the list $V$ to itself. The sum is the squared norm of
the state of $\Phi_\mu(\partial_\mu f)$, a two-particle state with the amplitude
$(k+l)_\mu A_\mu(k,l)$ times the transform of $f$. So it vanishes. The dimension of the preimage
of $\mathcal C_V$ is $\dim\mathcal C_V+4\dim\mathcal N$, and $\dim\mathcal N=\dim\mathcal N^0$ by
Lemma 1 of the algebra note. $\square$

*Amplitudes.* A null momentum is $k_{\alpha\dot\alpha}=\lambda_\alpha\tilde\lambda_{\dot\alpha}$.
The amplitudes of the letters are $\lambda_\alpha\lambda_\beta$ for the self-dual part
$F_{\alpha\beta}$, $\tilde\lambda_{\dot\alpha}\tilde\lambda_{\dot\beta}$ for
$\bar F_{\dot\alpha\dot\beta}$, $\lambda_\alpha$ for $X_\alpha$ and $\tilde\lambda_{\dot\alpha}$
for $X_{\dot\alpha}$. For real momenta $\tilde\lambda$ is the conjugate of $\lambda$. A polynomial
that vanishes there vanishes for independent $\lambda,\tilde\lambda$. So $\dim\mathcal C^0_V$ is
the dimension of the kernel of a matrix with polynomial entries in independent variables.
Evaluation at random points over a prime field can only enlarge the kernel. The checker computes
upper bounds in this way, and they are attained by explicit currents. The number of null fields is
known from Lemma 1 of the algebra note.

## 2. Dimensions three and seven halves

**Theorem 1.** *(a) $\mathcal C_3=0$.*

*(b) $\dim\mathcal C_{7/2}=4$, and $\mathcal C_{7/2}$ is spanned by the components
$J_\alpha,\bar J_{\dot\alpha}$ of the supercurrent. A current in $\mathbb C^4\otimes V_{7/2}$ for
which $\omega_\infty(j_\mu(\partial_\mu f)\,O(w;g))=0$ for all $w\in V_{7/2}$ and all separated
$f,g$ is in $\mathcal C_{7/2}$.*

*Proof.* (b) $V_{7/2}$ has $24$ dimensions and $\mathcal N=0$ on it. A free current is a sum over
the helicities of the two letters. For $F_{\alpha\beta}X_\gamma$ let the coefficients be
$v^{\alpha\beta\gamma;\delta\dot\delta}$, symmetric in $\alpha\beta$, and $\mu,\tilde\mu$ the
spinors of the gluino. Conservation is
$$
     v^{\alpha\beta\gamma;\delta\dot\delta}\,\lambda_\alpha\lambda_\beta\mu_\gamma\,(\lambda_\delta\tilde\lambda_{\dot\delta}+\mu_\delta\tilde\mu_{\dot\delta})=0 .
$$
The coefficients of $\tilde\lambda$ and $\tilde\mu$ vanish separately. The second gives that $v$
is antisymmetric in $\gamma\delta$, so $v=w^{\alpha\beta;\dot\delta}\epsilon^{\gamma\delta}$. The
first is then
$w^{\alpha\beta;\dot\delta}\lambda_\alpha\lambda_\beta\,\epsilon^{\gamma\delta}\mu_\gamma\lambda_\delta=0$,
so $w=0$. For $F_{\alpha\beta}X_{\dot\gamma}$ the two conditions are
$$
     v^{\alpha\beta\dot\gamma;\delta\dot\delta}\lambda_\alpha\lambda_\beta\lambda_\delta=0,\qquad
     v^{\alpha\beta\dot\gamma;\delta\dot\delta}\tilde\mu_{\dot\gamma}\tilde\mu_{\dot\delta}=0 .
$$
So
$v=(\epsilon^{\alpha\delta}c^\beta+\epsilon^{\beta\delta}c^\alpha)\,\epsilon^{\dot\gamma\dot\delta}$
with two numbers $c^\alpha$. With the mirrored cases $\dim\mathcal C^0=4$. By Lemma 1 the space
$\mathcal C'$ of the currents that are conserved in two-point functions has $\dim\mathcal C'\le4$.
The components $J_\alpha$, $\bar J_{\dot\alpha}$ are conserved, and their free limits, multiples
of $S$ and $\bar S$, are linearly independent. So
$4\le\dim\mathcal C_{7/2}\le\dim\mathcal C'\le4$.

(a) $V_3$ has the components $\varphi,\bar\varphi,R_\mu$ and $\mathcal N=0$. The same calculation
gives $\dim\mathcal C^0=1$, spanned by $R^0_\mu$. If $\mathcal C_3\ne0$, it is a line that is
invariant under $\mathsf G$. Its character is that of its free limit, so it is trivial. The only
invariant line in $\mathbb C^4\otimes V_3$ is spanned by $R_\mu$ itself. So
$\partial\!\cdot\!R=0$, and by (1) $\mathsf X=\bar{\mathsf X}$. By (18) of the algebra note
$\mathsf q\mathsf X=0$ and $\bar{\mathsf q}\bar{\mathsf X}=0$. So both fluxes vanish on
$\mathsf X$, and by (32) there $a\,\partial_\nu\mathsf X=0$. By Theorem 3 there $\mathsf X\neq0$.
It has a free limit $\Phi\notin\mathcal N^0$, and $\partial_\nu\Phi$ has the amplitude
$(k+l)_\nu A(k,l)\neq0$. This is a contradiction. $\square$

So the axial current of dimension three is not conserved, and no other combination of the six
bilinears replaces it.

## 3. The free count in dimension four, and what is left

**Lemma 2.** *(a) For $V=\mathcal V_0\oplus\mathcal V_2$ one has
$\dim\mathcal C_V^0-4\dim\mathcal N^0=50$. A basis modulo null fields is given by the $36$
improvements, the tensors $\Theta^F_{\mu\nu}$ and $\Theta^X_{\mu\nu}$ of the two kinds of letters,
$\nu=1..4$, and the currents*
$$
        \Phi^+_{\mu;\alpha\beta}=X_{(\alpha}\!\cdot\partial_\mu X_{\beta)},\qquad\Phi^-_{\mu;\dot\alpha\dot\beta}=X_{(\dot\alpha}\!\cdot\partial_\mu X_{\dot\beta)} .        \tag{2}
$$
*(b) $\mathcal I$ has dimension $36$, and $\mathcal C=\mathcal I\oplus\mathcal Q$ with a
representation $\mathcal Q$ of $\mathsf G$ that contains the span of the $\Theta_{\cdot\nu}$. If
$\mathcal Q$ is larger, it contains one of the following:*

* *(i) a copy of $\mathsf T_+$ or $\mathsf T_-$ with $t_\mu^A\in\mathcal V_2/\mathcal N$;*
* *(ii) a copy of $\mathsf V$ in $\mathcal V_0/\mathcal N$ that is linearly independent of $\Theta$
  modulo $\mathcal I$.*

*Proof.* (a) The checker finds the upper bound $50$ by the rank over a prime field, $4$ for the
letters $F$ and $46$ for the letters $X$. The listed currents are conserved and independent there.

(b) The $16$ fields $\partial_\rho R_\sigma$ are linearly independent modulo $\mathcal N$. Indeed
they form the representations $(0,0)$, $(1,1)$, $\mathsf T_+$, $\mathsf T_-$, where $(1,1)$ is the
sum of two irreducible representations of $\mathsf G$, all inequivalent. All parts except the
first are nonzero in the free limit, and $\partial\!\cdot\!R\neq0$ by Theorem 1. The eight fields
$\partial_\rho\varphi,\partial_\rho\bar\varphi$ are independent by (9) of the algebra note. So
$\partial_\rho\Sigma_{[\mu\rho]}=0$ for all $\mu$ only if $\Sigma=0$.

Under the inversion and the charge $\mathcal C$ splits into the parts in $V_3$, in $\mathcal V_0$
and in $\mathcal V_2$. The first is zero by Theorem 1. A complement $\mathcal Q$ of $\mathcal I$
exists since $\mathsf G$ is finite. The free limits of $R$, $\varphi$, $\bar\varphi$ are multiples
of $R^0$, $B_1$ and $B_2$. So a limit point of the spaces
$\Phi_q(\mathcal I+\mathbb C^4\otimes\mathcal N)$ contains the $36$ free improvements, and by (a)
and dimension it is their sum with $\mathbb C^4\otimes\mathcal N^0$. It lies in the limit point of
the spaces for $\mathcal C$, which by Lemma 1 is contained in $\mathcal C^0_V$. So $\mathcal Q$
has at most $14$ dimensions, and its representation is contained in that of the span of
$\Theta^F,\Theta^X,\Phi^\pm$, which is $2\mathsf V\oplus\mathsf T_+\oplus\mathsf T_-$, with
$2\mathsf V$ in charge zero and the rest in charge two. Characters are continuous, so this holds
as stated. $\mathcal Q$ can be chosen to contain the $\Theta_{\cdot\nu}$, which are conserved and
not in $\mathcal I$, since their flux is not zero. $\square$

**Theorem 2.** *$\mathcal C=\mathcal I\oplus\operatorname{span}\{\Theta_{\cdot\nu}\}$, of dimension
$36+4$.*

The cases (i) and (ii) are excluded in §§4–7.

## 4. Fluxes of a conserved current of dimension four

Let $t$ be a conserved current in $\mathcal V_0$ or $\mathcal V_2$, and $O$ a bilinear. The flux
$\mathsf q_tO$ is a class in $\mathcal V/\mathcal N$, for all $g$ and $W$, as in Theorem 1 of the
action note. This follows from Lemma 2 of the coinciding Ward note with the two labels $t,O$,
where the total exponent is $\sigma_t+\sigma_O-1=0$. Also
$$
  \Phi_q(\mathsf q_tO)=\mathsf q^0_{\Phi_q(t)}\Phi_q(O)+o(1)\,|\Phi_q(t)|\,|\Phi_q(O)|                                                                           \tag{3}
$$
modulo null fields, by (6) of the algebra note with all profiles scaled. For $t$ one can take any
representative modulo $\mathcal N$ and modulo $\mathcal I$, also one that depends on $q$.

*Sizes.* By (17) and (20) of the witness note and (8), Lemma 2 and Theorem 2 of the algebra note
there are numbers $m_q>0$ such that, up to phases in the second line that depend on $q$ and on the
field and play no role,
$$
 \begin{aligned}
   &\Phi_q(\varphi)=m_q(B_1+o(1)),\quad\Phi_q(\bar\varphi)=m_q(B_2+o(1)),\quad\Phi_q(R)=R^0+o(1),\\
   &\Phi_q(\Lambda)=m_q(\Lambda^0+o(1)),\quad\Phi_q(\mathsf X)=m_q(\mathsf X^0+o(1)),\quad\text{and the same for }\bar\Lambda,\bar{\mathsf X},\qquad
      m_q\,q\to c_m>0 .
 \end{aligned}                                                                                                                                              \tag{4}
$$
Here $\Lambda^0_\alpha\propto F_{\alpha\beta}X^\beta$ and
$\mathsf X^0\propto F_{\alpha\beta}F^{\alpha\beta}$ are the fluxes of the free current on $B_1$,
and the mirrored fields contain letters of the other chirality.

**Lemma 3.** *Case (i) of Lemma 2 does not occur.*

*Proof.* Let $t^A$, $A=1,2,3$, span a copy of $\mathsf T_+$. The other case is its mirror image.
For each $q$ choose the representative modulo $\mathcal I$ and $\mathcal N$ for which $\Phi_q(t)$
has the least length $s_q$, in a Euclidean norm that is invariant under $\mathsf G$. It is
covariant, and $s_q\ne0$. By Lemma 2 (a) and covariance $\Phi_q(t)=s_q(z_q\Phi^++\dots+o(1))$,
where the dots are improvements and $|z_q|$ is bounded from below. By Wick's theorem the flux of
$\Phi^+$ is zero on $X_\gamma$, and on $X_{\dot\gamma}$ it is
$\kappa_0\,\partial_{(\alpha\dot\gamma}X_{\beta)}$. With the mean of $n_\mu n_\nu$ over the
sphere, $\frac14\delta_{\mu\nu}$, the contractions with the second and the first letter give the
weights $-\frac34$ and $-\frac14$. The minus in the second one comes from the order of the
letters. So $\kappa_0\ne0$. On $B_2\propto X_{\dot\gamma}X^{\dot\gamma}$ and on
$R^0_{\delta\dot\delta}\propto X_\delta X_{\dot\delta}$ this gives the amplitudes
$$
     \mathsf q^0B_2:\ \ \lambda_\alpha\lambda_\beta\,[\tilde\lambda\tilde\mu],\qquad
     \mathsf q^0R^0_{\delta\dot\delta}:\ \ \mu_\delta\lambda_\alpha\lambda_\beta\tilde\lambda_{\dot\delta}-\lambda_\delta\mu_\alpha\mu_\beta\tilde\mu_{\dot\delta} .      \tag{5}
$$
The first is the amplitude of the part $(\partial\wedge R^0)_{\alpha\beta}$ of the curl in
$\mathsf T_+$. The trace of the second with $\epsilon^{\delta\alpha}$ is
$\langle\mu\lambda\rangle(\lambda_\beta\tilde\lambda_{\dot\delta}+\mu_\beta\tilde\mu_{\dot\delta})$,
which is the amplitude of $\partial_{\beta\dot\delta}B_1$.

By (9) of the algebra note $\mathsf T_+$ occurs once in $\mathcal V_0/\mathcal N$, as the part of
$\partial\wedge R$. And $\mathsf V$ occurs twice in $\mathcal V_2/\mathcal N$, as
$\partial\varphi$ and $\partial\bar\varphi$. By the inversion
$\mathsf q_t\bar\varphi\in\mathcal V_0/\mathcal N$ and $\mathsf q_tR\in\mathcal V_2/\mathcal N$.
$\mathsf V$ occurs once in $\mathsf T_+\otimes\mathsf V$. So with numbers $c,b_1,b_2$
$$
      \mathsf q_{t}\bar\varphi=c\,(\partial\wedge R)_+,\qquad (\mathsf q_{t}R)_{\mathsf V}=b_1\,\partial\varphi+b_2\,\partial\bar\varphi .                                      \tag{6}
$$
Apply $\Phi_q$, with (3)–(5). The first equation gives $s_qm_qz_q\to c'$, where $c'$ is $c$ times
a nonzero number. The second gives $s_q\le C(|b_1|+|b_2|)m_q$. So $s_qm_q\le Cm_q^2\to0$, and
$c=0$. Then the first equation is $s_qm_q(z_q+o(1))=0$, which is false for large $q$. $\square$

The logarithm enters here through $m_q\to0$. In the free theory the currents $\Phi^\pm$ are
conserved.

## 5. A second tensor and its dilatation current

Now assume case (ii). So there is a covariant $t_{\mu\nu}\in\mathcal V_0/\mathcal N$ that is
conserved in $\mu$ and independent of $\Theta$ modulo $\mathcal I$. By (9) of the algebra note the
antisymmetric part of $t_{\mu\nu}$ is a combination of the two parts of $\partial\wedge R$. As in
(19) there we subtract multiples of the improvements $\mathcal C^1,\mathcal C^3$, and then
$t_{\mu\nu}=t_{\nu\mu}$. The trace is an invariant class, so it is a combination of $\mathsf X$
and $\bar{\mathsf X}$. Subtract a multiple of $\Theta$. By (1) we may assume
$$
                  t_{\mu\nu}=t_{\nu\mu},\qquad \partial_\mu t_{\mu\nu}=0,\qquad t_{\mu\mu}=c\,\partial\!\cdot\!R ,\qquad t\ne0 .                                  \tag{7}
$$
Hence for each point $z$ the current
$$
                 \Xi^z_\mu(x)=\sum_\nu(x-z)_\nu\,t_{\mu\nu}(x)-c\,R_\mu(x)                                                                                          \tag{8}
$$
is conserved at separated points. The virial term is a multiple of $R$. This is the reason
why no parity is needed below.

**Fluxes.** Write $\mathsf t_\nu O=\mathsf q_{t_{\cdot\nu}}O$ and let $\mathsf D O$ be the
centered flux of $\Xi$, that is
$$
       \Xi^z_\mu(\partial_\mu f)\,O(g)=(\mathsf DO)(g)+\sum_\nu(\mathsf t_\nu O)\big((\cdot-z)_\nu\,g\big) .                                                                    \tag{9}
$$
$\mathsf DO$ is the flux of $\Xi^y$ on $O(y)$, and it does not depend on $z$.

**Lemma 4.** *$\mathsf t_\nu\varphi,\mathsf t_\nu\bar\varphi$ are classes in
$\mathcal V_2/\mathcal N$. For
$O\in\{\varphi,\bar\varphi,\Lambda,\bar\Lambda,\mathsf X,\bar{\mathsf X}\}$ the flux $\mathsf DO$
is a class of the same dimension. There are numbers $\xi,\upsilon$, and a number $\kappa\ne0$ that
depends on the normalization of $R$ only, such that, up to numbers in the last line,*
$$
 \begin{aligned}
   \mathsf t_\nu\varphi&=\upsilon\,\partial_\nu\varphi,\quad\mathsf t_\nu\bar\varphi=\upsilon\,\partial_\nu\bar\varphi,\qquad
   \mathsf D\varphi=(3\upsilon-\kappa c)\varphi,\quad\mathsf D\bar\varphi=(3\upsilon+\kappa c)\bar\varphi,\\
   \mathsf D\Lambda&=\big(2\xi+\tfrac32\upsilon-\tfrac\kappa2c\big)\Lambda,\quad\mathsf D\bar\Lambda=\big(2\xi+\tfrac32\upsilon+\tfrac\kappa2c\big)\bar\Lambda,\\
   \mathsf D\mathsf X&=4\xi\mathsf X,\quad\mathsf D\bar{\mathsf X}=4\xi\bar{\mathsf X}.
 \end{aligned}                                                                                                                                                 \tag{10}
$$
*Moreover $\Phi_q(t)=s_q(\xi_q\Theta^F+\upsilon_q\Theta^X+o(1))$ with
$|\xi_q|^2+|\upsilon_q|^2=1$, $s_q$ bounded, $s_q\xi_q\to\xi$ and $s_q\upsilon_q\to\upsilon$. If
$\upsilon=0$, then $\mathsf t_\nu\varphi=\mathsf t_\nu\bar\varphi=0$.*

*Proof.* *Classes.* For each bilinear, $\Lambda$, $\bar\Lambda$, $\mathsf X$ or $\bar{\mathsf X}$
let $(\mathsf t_\nu O)(h)$ be the value of $t_{\mu\nu}(\partial_\mu f)\,O(h)$ with $f=1$ near
$\operatorname{supp}h$, beside a word separated from $f$. By conservation it does not depend on
$f$, and it is linear in $h$. For $O$ of dimension $\frac72$ or four we do not know, and do not
use, that it is a field. This gives a meaning to (9). With the partition (25) of the algebra note,
$f_x,\chi_x$ as in its proof of Lemma 3, and $(w-z)_\nu=(x-z)_\nu+(w-x)_\nu$, the left side of (9)
is the sum over $x\in a_q\mathbb Z^4$ of two parts. The first one is
$\sum_{x,\nu}(x-z)_\nu(\mathsf t_\nu O)(\chi_xg)=\sum_\nu(\mathsf t_\nu O)((\cdot-z)_\nu g)$ by
linearity and the second equation in (25). The other part is the sum of the pairs of $t_{\mu\nu}$
with the profile $(\cdot-x)_\nu\partial_\mu f_x$ and of $-c\,R_\mu(\partial_\mu f_x)$ with
$O(\chi_xg)$. So this sum is $(\mathsf DO)(g)$, and it does not depend on $q$ or $z$.

It is a class by the proof of Lemma 3 of the algebra note after (26), with $t$ in place of
$\Theta$ and $A=1$. That part uses of $\Theta$ only its place in $V_4\oplus V_\partial$ and the
bounds of its arrays. The pair of $R$ with the profile $\partial f_x$ and $O$ has the size
$a_q^{-1}\cdot a_q\cdot a_q^{\sigma_O}$, as the pair of $(\cdot-x)_\nu t_{\mu\nu}$ and $O$. For
$O$ of dimension $\frac72$ or four use Lemma 2 of the coinciding Ward note, which holds for two
labels of any kinds, with an error that tends to zero. So the class of the sum converges, as in
Theorem 1 of the action note. By (7) of the coinciding Ward note the components of dimension $w'$
have the size $p_qL^{q/8}a_q^{w'-w_O}$. So those with $w'>w_O$ tend to zero. Those with $w'<w_O$
occur only for $\mathsf X,\bar{\mathsf X}$, with $w'=3$, and they are zero because $V_3$ contains
no scalar of charge zero.

*Matrices.* By covariance and the multiplicities in §§1–2 of the algebra note $\mathsf t_\nu$ maps
the span $U$ of $\varphi,\bar\varphi$ to $\partial_\nu U$, and $\mathsf D$ maps $U$ to $U$, the
span of $\mathsf X,\bar{\mathsf X}$ to itself, and $\Lambda,\bar\Lambda$ to multiples of
themselves. Let $s_q=|\Phi_q(t)|$ for a minimal representative modulo $\mathcal N$. $t$ is
covariant, symmetric and conserved, so the stated form of $\Phi_q(t)$ holds by Step 2 of the proof
of Theorem 2 of the algebra note. The free fluxes of $u\Theta^F+v\Theta^X$ on the letters are
$u\,\partial_\nu F$ and $v\,\partial_\nu X$, and the centered ones are $2uF$ and $\frac32vX$. The
flux of $R^0$ is zero on $F$, and it is $\frac\kappa2$ times the letter on $X_\alpha$ and
$-\frac\kappa2$ times the letter on $X_{\dot\alpha}$. This defines $\kappa$, and $\kappa\neq0$. By
(4) both fields of $U$ have the same factor $m_q$, and so do $\mathsf X,\bar{\mathsf X}$ up to a
phase. So (3) and its analogue for the centered flux give for the matrices, which do not depend on
$q$,
$$
 \begin{aligned}
   \mathsf t|_U&=s_q(\upsilon_q+o(1))+o(1)|\mathsf t|_U|,\qquad\mathsf D|_{\mathsf X,\bar{\mathsf X}}=4s_q\xi_q+o(1)(s_q+|c|+|\mathsf D|),\\
   \mathsf D|_U&=3s_q\upsilon_q-\kappa c\,\sigma_3+o(1)(s_q+|c|+|\mathsf D|) .
 \end{aligned}                                                                                                                                                       \tag{11}
$$
The first two equations give $s_q\le C(1+|c|)+o(1)s_q$. So $s_q$ is bounded, the products
$s_q\upsilon_q$ and $s_q\xi_q$ converge, and all matrices are equal to the limits. The same holds
for $\Lambda,\bar\Lambda$. $\square$

By (2) of the algebra note $\mathsf t_\nu$ and $\Xi$ act on products as derivations.

**Lemma 5.** *$\upsilon=0$.*

*Proof.* This is the proof of Theorem 3 of the algebra note. Let $F\ge0$, $F_r$ and $I(F)$ be as
in Theorem 2 of the witness note, and $\mathcal G(r)=\omega_\infty(\varphi\bar\varphi;F_r)$. Let
$f$ be fixed and one near zero. By (9) and (10) the value of
$\Xi^0_\mu(\partial_\mu f)\,\varphi\bar\varphi$ on $F_r$ is
$$
       \upsilon\,(r\partial_r\mathcal G-8\mathcal G)+6\upsilon\,\mathcal G=\upsilon\,(r\partial_r-2)\,\mathcal G .                                                                    \tag{12}
$$
By (27) of the algebra note it is $O(r^{2+14/5-\varepsilon})$, since $t$ and $R$ have mean zero.
If $\upsilon\ne0$, then $r^{-2}\mathcal G$ converges for $r\to0$ with an error $O(r^{5/2})$. By
(19) of the witness note the limit is zero. So $\mathcal G=O(r^{9/2})$, but
$r^{-2}(\log\frac1r)^2\mathcal G\to\mathfrak b\,I(F)>0$. $\square$

**Lemma 6.** *$\xi\ne0$.*

*Proof.* Assume $\xi=0$. Since $\upsilon=0$ too, $s_q\to0$. If $c=0$, the errors in (11) are
$o(1)s_q$ and the matrices are zero. Then $s_q(\upsilon_q+o(1))=0$ and $s_q(4\xi_q+o(1))=0$, so
$s_q=0$ for large $q$, and $t\in\mathcal N$. So $c\ne0$. By the first equation of (11), where the
error does not contain $c$, $\upsilon_q\to0$, so $|\xi_q|\to1$.

*A lower bound of $s_q$.* $\Theta^F$ and $\Theta^X$ are traceless modulo $\mathcal N^0$. So
$\Phi_q(t_{\mu\mu})=o(1)s_q$ modulo null fields. By (7), (1) and (4) this is
$\frac c3m_q(\mathsf X^0-\bar{\mathsf X}^0+o(1))$. So $m_q=o(s_q)$.

*The pair $\Lambda\bar\Lambda$.* Let $F_r$ be a smooth function as above, now with any sign, and
take the values of $\Xi^0_\mu(\partial_\mu f)\Lambda(x)\bar\Lambda(y)$ on $F_r$ and of
$t_{\mu\nu}(\partial_\mu f)\Lambda(x)\bar\Lambda(y)$ on $x_\nu F_r$. By (9) their difference,
summed over $\nu$, is
$$
     \omega_\infty\big((\mathsf D\Lambda)\bar\Lambda+\Lambda(\mathsf D\bar\Lambda);F_r\big)
         +\sum_\nu\omega_\infty\big(\Lambda(x)\,(\mathsf t_\nu\bar\Lambda)(y);\,(y-x)_\nu F_r\big) .                                                                      \tag{13}
$$
The first term is zero by (10) with $\xi=\upsilon=0$. $\mathsf t_\nu\bar\Lambda$ need not be a
field. It is the flux through a surface around $y$ at a distance of order $r$ from $x$ and $y$. So
(6) of the algebra note, with three labels at the scale $r=a_q$, gives for the second term
$$
      a_q\,m_q^2\,s_q\Big(-4\xi_q\,\langle\Lambda^0\bar\Lambda^0;F\rangle_0+o(1)\Big) .
$$
Indeed the flux of $\Theta^F_{\cdot\nu}$ differentiates the letter $F$ only. Its contraction is
homogeneous of degree $-4$ in $u=y-x$, and $u_\nu\partial_\nu$ gives $-4$. Choose $F$ with
$\langle\Lambda^0\bar\Lambda^0;F\rangle_0\ne0$. On the other hand the two values are connected
values of a pair with a fixed word. By (27) of the algebra note they are
$O(a_q^{1+14/5-\varepsilon})$. So $m_q^2s_q\le Ca_q^{5/2}$. With $s_q\ge m_q\ge\frac{c_m}{2q}$
this is false for large $q$. $\square$

So we may divide $t$ by $\xi$. From here on
$$
      \xi=1,\ \ \upsilon=0:\qquad \mathsf t_\nu\varphi=\mathsf t_\nu\bar\varphi=0,\quad\mathsf D\varphi=-\kappa c\,\varphi,\quad\mathsf D\bar\varphi=\kappa c\,\bar\varphi,\quad
      \mathsf D\mathsf X=4\mathsf X,\quad\mathsf D\bar{\mathsf X}=4\bar{\mathsf X} .                                                                                  \tag{14}
$$
The tensor $t$ would be a conserved energy of the gluons alone.

## 6. Selection rules, and pairs at two scales

**Pairs.** Let $E_q(g)$ be the pair (4) of the generation note. The integral over $x$ there gives
a kernel, and by a Fourier series one can take any kernel
$h\in C_c^\infty(\mathbb R^4\setminus0)$:
$$
     E_q[h]\,(g)=\int\!\!\int \widehat O^{[q]}(u;w)\,\widehat O^{[q]}(v;x)\,h\big(\tfrac{w-x}{a_q}\big)\,g(x)\,dw\,dx .                                                            \tag{15}
$$
Here $\widehat O^{[q]}(u;w)$ is the field at the point $w$, in the sense of distributions. Lemma 1
and Proposition 1 there are stated for three types of pairs. We also need a pair of a label in
$V_4$ and one in $V_3$. The proofs use of the two labels only their size and the separation of the
supports, and the decay $L^{-29(q-s)/10}$ of the total norm, which is the same for all kinds. So
there is a vector $\widehat v_q\in\mathcal V$, bounded by $p_q$ and independent of $g$ and of the
other fields, with (7) and (9) there. For this type too we pass once to a subsequence of cutoffs
and periods on which the vectors converge for all $q$, as after Lemma 1 there. This does not
change $\omega_\infty$. For fixed $q$ the vectors depend on $\phi,\chi$ only through $h$ up to
null fields and the error in (7) there. If $h$ is invariant under $\mathsf G$, we replace
$\widehat v_q$ by its mean over $\mathsf G$. The left side of (7) and (9) there is covariant, so
these bounds stay true, and the class of $\widehat v_q$ is then invariant.

**Lemma 7 (two scales).** *Let $B\ge1$ be fixed, let $K$ be an integer with
$\log x_q\le K\le B\log x_q$, and $q'=q-K$. For large $q$ and each unit configuration of §3 of the
generation note*
$$
   \Big|\omega^{\rm c}_\infty\big(E_q[h]\,(g^{(q')})\,W_{q'}\big)-\omega_\infty^{\rm c}\big(\widehat O^{[q]}(\widehat v_q;g^{(q')})\,W_{q'}\big)\Big|\le p_q\,L^{-\frac13K}                                    \tag{16}
$$
*with the same $\widehat v_q$ as in Proposition 1 there. It holds uniformly in $K$, and for $h,g$
and the profiles of $W$ in bounded sets.*

*Proof.* For $K=K_q=\lceil(1+\log\log x_q)^3\rceil$ this is Proposition 2 there. Now $K\ge K_q$
for large $q$. The proof there uses $K$ in two ways. In the estimates of the arrays it uses
$K\ge K_q$: that $p_q\le L^{K/100}$, that $K\ge K_0$ with $K_0\le C(1+\log\log x_q)$, and that its
exponent (called $E_q$ there) is at least $L^{K/2}$. The bounds (10) and (11) there and the
inductions after them hold for each such $K$. The level $q-K$ is large, so all supports are in one
cell. The second use is the first statement of (8) there, the sum over partitions with an error
$\mathsf p_qa_q^{14/5}$, where $L^{CK}\le\mathsf p_q$. Now let $\mathsf p_q=x_q^C$. What the proof
of that statement needs is
$$
   \log\log\mathsf p_q\le C(1+\log\log x_q),\qquad\mathsf p_s\le C_\delta\,\mathsf p_qL^{\delta(s-q)}\ (s\ge q),\qquad p_q\le\mathsf p_q,
$$
and all of this holds, because $x_s\le x_q(1+C(s-q))$. The integral over $x$ and the sum over the
pieces of the profiles have at most $CL^{8K}$ terms, and $L^{8K}\mathsf p_qa_q^{14/5}$ is still
much smaller than $L^{-K}$. The second statement of (8) there, the comparison with the free
theory, is not used in the proof of (9). $\square$

**Lemma 8 (clusters).** *Let $O_1,\dots,O_m$ be labels, at most two of them of dimension four, $W$
a fixed word at a positive distance from zero, and $\Psi\in C_c^\infty((\mathbb R^4)^m)$ with
support in $|y_i|\le1$ and away from the diagonals $y_i=y_j$. With $\sigma=\sum(4-w_i)$*
$$
   \Big|\omega^{\rm c}_\infty\Big(\prod_iO_i\,;W\Big)\big[\Psi(\cdot/a_p)\big]\Big|\le C_W\,\|\Psi\|_{C^M}\,L^{p/8}\,a_p^{\sigma+14/5} .                                                    \tag{17}
$$
*for $p\ge p_0(W)$. $M$ depends on $m$ and $W$ only. The distance of $\operatorname{supp}\Psi$
from the diagonals does not enter.*

*Proof.* On the support of $\Psi$ the product is $T(O_1\cdots O_m)$ in the scheme of Lemma 1 of
the coinciding Ward note. The proof of Lemma 2 there writes it as a sum of words $\mathcal W(A)$
of labels normalized at the level $p$, for profiles that may overlap, with coefficients at most
$p_pL^{p/9}a_p^\sigma$. Each word with $A\ne\varnothing$ has
$|\omega^{\rm c}(\mathcal W(A);W)|\le C_Wp_pa_p^{14/5}$. This is shown in its last paragraph.
$\Psi$ is expanded in a Fourier series, and this costs the norm in $C^M$. $\square$

**Lemma 9 (selection rules).** *Let $h$ be invariant under signed permutations, and
$Y\in\{\mathsf X,\bar{\mathsf X}\}$. Consider the pairs
$\int\!\int Y(w)\,\varphi(x)\,h(\frac{w-x}{a_q})g(x)$ and the same with $\bar\varphi$. Their
fields in (16) and in Proposition 1 of the generation note are the classes*
$$
     c_q\varphi+\tilde c_q\bar\varphi,\qquad \bar c_q\bar\varphi+\tilde{\bar c}_q\varphi,\qquad\text{with}\qquad
     |c_q|+|\bar c_q|+|(2-\kappa c)\,\tilde c_q|+|(2+\kappa c)\,\tilde{\bar c}_q|\le C_h\,a_q^{1/2} .                                                                  \tag{18}
$$

*Proof.* The class is an invariant element of $V_3\oplus\mathcal V_2/\mathcal N$, so a combination
of $\varphi$ and $\bar\varphi$, by (9) of the algebra note. Take $g$ and a word $G$ as in
Proposition 1 of the generation note, fixed, and $f$ equal to one near $\operatorname{supp}g$ and
separated from $G$. Consider
$$
  \mathcal E=\int\!\!\int\omega_\infty\big(\Xi^w_\mu(\partial_\mu f)\,Y(w)\,\varphi(x)\,G\big)\,h\big(\tfrac{w-x}{a_q}\big)\,g(x)\,dw\,dx,\qquad \Xi^w=\Xi^0-\sum_\nu w_\nu t_{\cdot\nu} .
$$
First contract the surface to the points $w$ and $x$. By (14) this gives $4-\kappa c$ times the
value of the pair with $G$. The translations $\mathsf t_\nu$ of $\varphi$ are zero, and those of
$Y$ do not occur, because the center is $w$. A number in $\mathsf DY$ contributes $O(a_q^4)$.
Next, keep the surface and insert the field of the pair. Here $\Xi^0(\partial f)G$ and
$t(\partial f)G$ are fixed words. In the second one $w_\nu=x_\nu+(w-x)_\nu$. The part with
$(w-x)_\nu$ is $a_q$ times a pair with the kernel $u_\nu h(u)$, whose value is at most
$C a_q^{-1/10}$. The rest is the flux of $\Xi^0$ on $(c_q\varphi+\tilde c_q\bar\varphi)(g)$ minus
that of $t_{\cdot\nu}$ on the same field with the profile $x_\nu g$. By (9) and (14) it is the
value of $-\kappa c\,c_q\varphi+\kappa c\,\tilde c_q\bar\varphi$. The errors in Proposition 1
there are $O(a_q\,p_qL^{-q/4})$, since $\varphi$ has the size $a_q$ in the labels normalized at
$q$. So
$$
     4\,c_q\,\omega_\infty(\varphi(g)G)+(4-2\kappa c)\,\tilde c_q\,\omega_\infty(\bar\varphi(g)G)=O(a_q^{1/2})
$$
for each pair $(g,G)$. $\varphi$ and $\bar\varphi$ are linearly independent modulo $\mathcal N$.
So there are two pairs $(g_i,G_i)$, which by a translation have their supports in $x_4>0$, with an
invertible matrix. For $\bar\varphi$ the sign of $c$ is reversed. $\square$

## 7. The end of the proof of Theorem 2

Let $F\ge0$, $F_r$ and $\mathcal G(r)$ be as in Lemma 5, with $\operatorname{supp}F$ in
$|x|,|y|\le1$ and $|x-y|\geq\delta$. Let $a_{q+1}<r\le a_q$. We take $B$ large,
$K=\lceil\frac B2\log x_q\rceil$, and
$$
                  \varrho=a_{q+K},\qquad R_q=a_{q-K} .
$$
Let $f\in C_c^\infty$ be invariant under signed permutations, one for $|u|\le\frac12$ and zero for
$|u|\ge1$. All estimates below are uniform in $r$. $x_q^{-B'}$ stands for a power that tends to
infinity with $B$.

**The equation.** Let $\eta(w)=f(\frac w{R_q})-f(\frac{w-x}\varrho)-f(\frac{w-y}\varrho)$. It
vanishes near $x$ and $y$. Since $\Theta$ is conserved,
$\Theta_{\mu\nu}(w_\nu\partial_\mu\eta)=-\Theta_{\mu\mu}(\eta)$ in a product with
$\varphi(x)\bar\varphi(y)$. The flux of $\Theta_{\cdot\nu}$ around $x$ is $\partial_\nu\varphi$.
Let
$$
    \mathsf N_q\varphi(x)=\int\Theta_{\mu\nu}(w)\,H_{\mu\nu}\big(\tfrac{w-x}{\varrho}\big)dw\ \varphi(x),\qquad H_{\mu\nu}(u)=u_\nu\,\partial_\mu f(u) .                                            \tag{19}
$$
So on $F_r$, with an integration by parts as in (12),
$$
  r\partial_r\mathcal G-8\mathcal G+\omega_\infty\big((\mathsf N_q\varphi)\bar\varphi+\varphi\,\mathsf N_q\bar\varphi;F_r\big)
     =\mathcal G^{\rm out}(r)+\omega_\infty\big(\varphi\bar\varphi\,\Theta_{\mu\mu}(\eta);F_r\big),\qquad
  \mathcal G^{\rm out}=\omega_\infty\big(\varphi\bar\varphi\,\Theta_{\mu\nu}(w_\nu\partial_\mu f(\tfrac w{R_q}));F_r\big) .                                               \tag{20}
$$

*(a) The inner terms.* $\mathsf N_q\varphi$ is a pair (15) at the level $q+K$. By covariance its
field in (16) is a class $\mu_{q+K}\varphi+\tilde\mu_{q+K}\bar\varphi$. Let $p$ be any level. The
difference of (19) for $\varrho=a_{p+1}$ and $\varrho=a_p$ is $\Theta_{\mu\mu}$ on the profile
$h(\frac{w-x}{a_p})$, $h(u)=f(u)-f(Lu)$, times $\varphi(x)$, because $\Theta$ is conserved away
from $x$. Apply Proposition 1 of the generation note to the three pairs with the same two tests
$(g_i,G_i)$ as in the proof of Lemma 9. Its error is at most $Ca_p\,p_pL^{-p/4}$, as there, so the
fields of the three pairs satisfy the same linear relation up to this error. By (1) and (18)
$$
      |\mu_{p+1}-\mu_p|\le Ca_p^{1/2},\qquad |(2-\kappa c)(\tilde\mu_{p+1}-\tilde\mu_p)|\le Ca_p^{1/2} .                                                                      \tag{21}
$$
Proposition 3 of the generation note, with the same proof, compares the field of the pair with the
free one. There the centered flux of $\Theta^0$ on $B_1$ is $3B_1$, for each $f$, since $\Theta^0$
is traceless modulo null fields. So $\mu_p\to3$ and $\tilde\mu_p\to0$. Hence
$\mu_p=3+O(a_p^{1/2})$, and $\tilde\mu_p=O(a_p^{1/2})$ if $\kappa c\ne2$. For $\bar\varphi$ we
have the same with numbers $\bar\mu_p,\tilde{\bar\mu}_p$, where the exception is $\kappa c=-2$.

If $\kappa c=2$, then the value $\omega_\infty(\bar\varphi\bar\varphi;F_r)$ that multiplies
$\tilde\mu$ is small: by (14) and (27) of the algebra note, as in Lemma 5,
$2\kappa c\,\omega_\infty(\bar\varphi\bar\varphi;F_r)=O(r^{2+5/2})$. The same argument applies to
$\varphi\varphi$ if $\kappa c=-2$.

The error in (16) for the level $q+K$ in place of $q$, with $\bar\varphi$ at the distance
$a_q=L^Ka_{q+K}$, is at most $a_{q+K}a_q\,p_qL^{-K/3}$. Here $F(x,y)$ is expanded in products
$g_n(x)g_n'(y)$. The other fields in $\widehat v$ are null. So the inner terms are
$6\,\mathcal G(r)+O(a_q^2x_q^{-B'})$.

*(b) The middle term.* By (1) it is enough to take $Y\in\{\mathsf X,\bar{\mathsf X}\}$ in place of
$\Theta_{\mu\mu}$. Let $f_1$ be fixed and one near zero, and consider
$\Xi^w_\mu(\partial_\mu f_1)\,\varphi(x)\bar\varphi(y)Y(w)$ on $F_r(x,y)\eta(w)$. By (14) and
conservation this is
$$
      (-\kappa c+\kappa c+4)\ \omega_\infty\big(\varphi\bar\varphi\,Y(\eta);F_r\big)+O(R_q^4)\,\mathcal G(r) .
$$
The last term comes from a number in $\mathsf DY$. By (17) with $p=q-K$, $m=3$ and
$\Psi(\cdot/a_p)=F_r\eta$, times $w_\nu$ for the second part of $\Xi^w$, the value is at most
$C\,x_q^{C}\,a_q^{2+5/2}$. Indeed $\|\Psi\|_{C^M}\le CL^{2MK}\le x_q^C$, and $\sigma=2$. So the
middle term is $O(a_q^4)$.

*(c) The outer term.* Since $\omega_\infty$ is invariant under translations, also with labels of
dimension four (§1 of the generation note), we can average over a translation by $z$ with the
weight $R_q^{-4}\tilde g(\frac{y+z}{R_q})$, where $\tilde g\in C_c^\infty(|u|<\frac1{16})$ has
integral one. This moves the profile $H(\frac{w-z}{R_q})$ of $\Theta$. For $|z|\le\frac18R_q$
expand it in a Fourier series in $z/R_q$, with coefficients $H_k(\frac w{R_q})$ that are supported
in $\frac14\le|u|\le\frac54$ and decay faster than each power of $|k|$. The factor
$e^{\mathrm ik\cdot z/R_q}$ is $e^{\mathrm ik\cdot(y+z)/R_q}e^{-\mathrm ik\cdot y/R_q}$, and the
last one is a smooth function of $y/r$. So, up to constants,
$$
   \mathcal G^{\rm out}=a_q^2\,L^{-4K}\sum_k\omega_\infty\Big(E_q[h_k]\big((\tilde ge_k)^{(q-K)}\big)\ \Theta\big(H_k^{(q-K)}\big)\Big)
$$
with the pairs of $\varphi$ and $\bar\varphi$. $\Theta$ has mean zero, so these are connected
values. By (16) they are those of the field $\widehat O^{[q]}(\widehat v_q;\cdot)$ up to
$p_qL^{-K/3}$. Normalized at the level $q-K$ this field has coefficients at most
$p_qL^{(1+\frac1{100})K}$. For $V_3\oplus V_4$ this is the bound of the inverse lifts in the proof
of Lemma 1 of the coinciding Ward note, and for $V_\partial$ it is (2) of the generation note. The
largest factor is that of the bilinears. The connected value of two labels at one level is at most
$p_q$. So $|\mathcal G^{\rm out}|\le a_q^2\,p_q\,L^{-2K}$.

**The contradiction.** By (a)–(c) and (20)
$$
        (r\partial_r-2)\,\mathcal G(r)=O\big(r^2\,(\log\tfrac1r)^{-B'}\big) .                                                                                                    \tag{22}
$$
Take $B$ such that $B'\ge4$. With $\tau=\log\frac1r$ the function $r^{-2}\mathcal G$ has a
derivative $O(\tau^{-4})$ in $\tau$. By (19) of the witness note it tends to zero. So
$r^{-2}\mathcal G=O(\tau^{-3})$. But $\tau^2r^{-2}\mathcal G\to\mathfrak b\,I(F)>0$. This excludes
case (ii). With Lemma 3 this proves Theorem 2. $\square$

In words: if the gluons had a conserved energy of their own, the field $\mathsf X$ could not be
absorbed by $\varphi$, and the anomaly in the trace of $\Theta$ would be invisible in the
two-point function of $\varphi$ and $\bar\varphi$. Then this function would be a power, up to
errors smaller than each power of the coupling. But it contains the square of the running
coupling.

## 8. Consequences

**Corollary 1 (all currents).** *The statement in the introduction holds. If in addition
$j_{\mu\alpha}$ is odd and transforms like $J_{\mu\alpha}$ under the double cover of $\mathsf G$,
then $j=\zeta J$.*

*Proof.* By the parity and the inversion the parts in $V_{7/2}$, $V_3$ and
$\mathcal V_0\oplus\mathcal V_2$ are conserved separately. Use Theorems 1 and 2. $J_\alpha$ and
$\bar J_{\dot\alpha}$ transform by inequivalent representations. $\square$

**Corollary 2 (symmetric tensors).** *Let $\tau_{\mu\nu}=\tau_{\nu\mu}\in\mathcal V/\mathcal N$
with $\partial_\mu\tau_{\mu\nu}=0$ at separated points. Then $\tau=b\,\Theta$ with a number $b$.
No covariance is assumed. All fields have mean zero here. Without this convention any constant
symmetric matrix $C_{\mu\nu}$ times the identity can be added. It is $c\,\delta_{\mu\nu}$ if the
means are covariant under $\mathsf G$.*

*Proof.* For each $\nu$ the current $\tau_{\cdot\nu}$ is conserved. So by Theorems 1 and 2
$$
   \tau_{\mu\nu}=\sum_\lambda b_{\nu\lambda}\Theta_{\mu\lambda}+\rho_{\mu\nu},\qquad
   \rho_{\mu\nu}=\sum_{\rho,i}c^i_{[\mu\rho]\nu}\,\partial_\rho O_i ,
$$
where $O_i$ are the six bilinears. The nine components of the traceless part $\Theta'$ of $\Theta$
are linearly independent modulo $\mathcal N$, the $\partial_\rho O_i$, $\mathsf X$ and
$\bar{\mathsf X}$. This follows from the free limit, where $\Theta^0$ contains the letters $F$. So
the antisymmetric part of $\Theta'b^T$ is zero as a linear function of a traceless symmetric
matrix $\Theta'$. Diagonal matrices $\Theta'$ give that $b$ is diagonal, and the others that its
entries are equal. So $b_{\nu\lambda}=b\,\delta_{\nu\lambda}$ and $\rho$ is symmetric. The $24$
fields $\partial_\rho O_i$ are independent, by the proof of Lemma 2. Hence
$c^i_{[\mu\rho]\nu}=c^i_{[\nu\rho]\mu}$. A tensor that is antisymmetric in the first two indices
and symmetric in the first and the third one is zero. $\square$

In the free theory this is false, apart from $\Theta^F$ and $\Theta^X$. There are six more
symmetric conserved tensors, improvements whose antisymmetric part is a multiple of
$\partial\!\cdot\!R^0=0$. Here this part is not zero, because the axial current is not conserved.

**Corollary 3 (the mixing is determined by finitely many two-point functions).** *There are
finitely many tests $(f_i,w_i,g_i)$ with $w_i\in V_{7/2}$ and separated $f_i,g_i$ such that
$\mathcal C_{7/2}$ is the common kernel of
$\ell_i(v)=\omega_\infty(j^v_\mu(\partial_\mu f_i)\,O(w_i;g_i))$ on
$\mathbb C^4\otimes V_{7/2}=\mathbb C^{96}$. For $\omega_{d,N}$ in place of $\omega_\infty$ let
$\mathsf B_{d,N}=\sum_i|\ell_i^{d,N}\rangle\langle\ell_i^{d,N}|$ be the positive form on
$\mathbb C^{96}$. Along the subsequence of $\omega_\infty$, first in $N$ and then in $d$, the span
of its four lowest eigenvectors converges to $\mathcal C_{7/2}$, and the fifth eigenvalue stays
bounded from below. Every other choice of unit vectors $v_{d,N}$ with $\ell_i^{d,N}(v_{d,N})\to0$
for all $i$ has all its limit points in $\mathcal C_{7/2}$. Every set of tests with this common
kernel gives the same limit.*

*Proof.* By Theorem 1 (b) the common kernel of all such tests is $\mathcal C_{7/2}$, and the
dimension is finite. $\ell_i^{d,N}\to\ell_i$ by the products note. The rest is perturbation theory
of the kernel of a positive matrix. $\square$

The coefficients $v$ are those of the renormalized fields at the scale $a_0$. The bare
coefficients at the cutoff are $\mathcal L_{N,0}v$, with the bijective lift of the step note. So
the prescription covers all $96$ bare mixing coefficients, with no assumption of covariance or
chirality. Too few tests have a larger kernel: one test leaves $95$ dimensions, and at least $92$
tests are needed. A set is sufficient if and only if the fifth eigenvalue stays bounded from
below. For the even currents there is the same statement with words $W$ in place of $O(w;g)$.
There the limit of the lowest eigenspaces is the preimage of $\mathcal C$ in
$\mathbb C^4\otimes\mathcal V$. It contains the improvements and the null fields.

**Corollary 4 (normalization and contacts).** *(a) Let $j_\alpha=\zeta J_\alpha$ and
$\bar j_{\dot\alpha}=\bar\zeta\bar J_{\dot\alpha}$. For one field $O\in\mathfrak M$ with
$\partial O\ne0$ the equation $\{\mathsf q_j,\bar{\mathsf q}_{\bar j}\}O=\partial O$ is
$\zeta\bar\zeta=1/a$. If $\bar j$ is the reflection of $j$, then $|\zeta|^2=1/a$. No vacuum energy
enters. $J^{\rm ph}=a^{-1/2}J$ is the unique solution up to a phase, and the numbers for all other
$O\in\mathfrak M$ are the same.*

*(b) Let $O$ be a field of dimension at most four and $W$ a word. Let $P$ be **any** extension of
the distribution $\omega_\infty(J_\mu(x)O(y)W)$ from $x\neq y$ to all $(x,y)$ in a bounded open
set at a distance from $W$. Then for $f,g$ with supports there
$P(\partial_\mu f\otimes g)=\sum_kP_k((\partial^kf)\,g)$ with distributions $P_k$ in $y$. For $g$
with support in a fixed compact set the sum is finite. The term without derivatives is the flux,
$P_0(g)=\omega_\infty((\mathsf qO)(g)W)$. The same holds for $\Theta$.*

*Proof.* (a) is (32) of the algebra note, and Theorem 1 of the charges note for $a>0$. (b) By
conservation the left side vanishes if $f\otimes g$ is zero near the diagonal. A distribution with
support on $x=y$ is locally of finite order, and there it is a finite sum of derivatives. If $f=1$
near $\operatorname{supp}g$, only $k=0$ contributes, and then the left side is the flux, which
contains separated points only. $\square$

So the change of a contact scheme, whatever it is, does not act on the transformation $\mathsf q$
or on its normalization. Theorem 5 of the coinciding Ward note shows this for the schemes of the
products note.

## 9. What this gives and what it does not

* **E09.** Among **all** gauge-invariant local currents of dimension at most four with constant
  coefficients, conservation alone leaves in the odd sector the span of the four components
  $J_\alpha,\bar J_{\dot\alpha}$, without any assumption of covariance. With covariance one number
  for each chirality is left. There is no allowed improvement. The coefficients can be computed
  from finitely many two-point functions, and every sufficient set gives the same result. This is
  a statement on the fields of dimension at most four, with their products as observables.
* **E12.2.** The transformation $\mathsf q$ and its normalization are independent of the contact
  scheme, for any extension of the products to coinciding points. The action on fields outside
  $\mathfrak M$ is not computed here.
* **E14.2.** Among the tensors of dimension at most four the stress tensor is unique up to its
  normalization, a constant matrix, which is a number times $\delta_{\mu\nu}$ if the means are
  covariant, and the $36$ improvements $\partial_\rho\Sigma_{[\mu\rho]}$. If it is symmetric there
  are no improvements. There is no separate conserved energy of gluons or gluinos.
* **F01.** The localized charges of the charges note are made with the only possible current of
  dimension at most four, up to its normalization.

It does not give the following.

* Currents of dimension larger than four. An operator of dimension $\frac92$ or five could be
  conserved, and an irrelevant operator with a coefficient that vanishes with the cutoff is not
  seen by a limit.
* Currents that are not gauge invariant or not local.
* Currents with coefficients that depend on the position. The rotation currents
  $x_\rho\Theta_{\mu\sigma}-x_\sigma\Theta_{\mu\rho}$ are conserved and not in the list. An
  improvement can change them, if its antisymmetric part is not zero.
* A rate for the convergence in Corollary 3, or a computed value of a mixing coefficient.
* The flux at infinity, so no statement on breaking or on the vacuum energy.
* Uniqueness of $\omega_\infty$. Another subsequence can have another line $\mathcal C_{7/2}$ in
  the fixed coordinates.
* Thermal spin.

## 10. Finite check

    python3 -I -B -W error check_overlap_conserved_currents_dec26.py

The [checker](check_overlap_conserved_currents_dec26.py) makes 988 comparisons.

* The dimensions $1$, $4$ and $50=4+46$ of the free conserved currents modulo null fields, by
  ranks over two prime fields, and by helicity sectors for the hand count in Theorem 1. The
  explicit basis: the supercurrent and its mirror image, the $36$ improvements,
  $\Theta^F,\Theta^X$, $\Phi^\pm$, with the statistics of the two particles.
* The symmetric conserved tensors: one for $F$ and seven for $X$, the linear algebra of Corollary
  2, and that the six extra tensors form $\mathsf T_+\oplus\mathsf T_-$, so that none of them is
  invariant.
* The rank $92$ of the two-point functions of the divergence of the $96$ currents with the $24$
  fields, in exact arithmetic, and the kernel. The convergence of the lowest eigenvectors in
  Corollary 3 for a perturbed form.
* By a quadrature on the sphere: the flux of $\Phi^+$ on a dotted letter, the translation fluxes
  of $\Theta^F$ and $\Theta^X$, their centered weights $2$ and $\frac32$, their conservation away
  from the letter, and the opposite charges of the letters under $R^0$. The amplitudes (5).
* The representations of $\mathsf G$ that are used: irreducible, inequivalent, and the
  multiplicities in Lemmas 2, 3 and 9. The multiplicity of $\Lambda,\bar\Lambda$ in Lemma 4 needs
  the double cover and is not tested here.
* The eigenvalues (10) and the factors in Lemma 9 from the weights of the letters, and the
  exponents in §7. This is arithmetic with the numbers of the text.

It does not test an estimate of the packets, a limit, or an interacting integral. In a mutation
test $71$ of $75$ single changes of the program were detected. Of the other four, three repeat a
part of the same linear problem, and one replaces $\Theta^X$ by the canonical tensor, which has
the same fluxes.

## 11. Review

This is AI work. The proof was written by Claude Opus 5.6. A second instance of the same model
read the note against the cited notes, without knowledge of the discussion that led to it, and
wrote its own programs. It repeated the ranks $1,4,50$, the symmetric tensors $1,7$, the group
content of the conserved space and the fluxes of the letters with Dirac matrices. It found no
error in Theorem 1, Theorem 2 and the lemmas. It found three false sentences outside these proofs,
on the finiteness in Corollary 4 (b) on an open set, on the free normalizations and on arbitrary
tests in Corollary 3. It also asked for arguments in Lemma 4 (the meaning of
$\mathsf t_\nu\Lambda$), Lemma 8, the pairs of §6 and (21), and for another reference in §7 (c).
All of this is corrected in this version. The corrected passages had no second reading.

A reading inside one model family supports no grade. After that OpenAI Dot, which is of another
model family, reviewed the version of commit e0b2d339
([review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/926)).
It reports that the theorems, Lemmas 4, 7, 8, 9 and §§7, 8 pass under the cited estimates, and
that it reproduced the finite counts with its own program. It asked for one correction: without
the convention of mean zero the constant in Corollary 2 is an arbitrary symmetric matrix, and a
multiple of $\delta_{\mu\nu}$ only for covariant means. This is corrected in the introduction, in
Corollary 2 and in §9. The proofs are unchanged. It keeps the grades of E09, E12.2, E14.2 and F01
at $3/4$.
