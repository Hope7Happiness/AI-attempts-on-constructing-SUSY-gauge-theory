# The graded time-reflected form of the paired integral

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Keep [the thermal geometry and source pins](overlap_gram_target_dec25.md).
This is a finite-cutoff statement for the **auxiliary** integral.
Use the Wilson matrix $H=\Gamma H_0$ of
[Gap.lean, lines 20–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51)
and [November (125.1)–(125.4), proof of Lemma 125.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).
Use the operators, paired orientations, field order and $X$
of [words §§1–3](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
In particular $C=-J_{\rm spin}\Gamma$. In this note write
$B=-X^TCX/2$ for [the signed insertion (2)](overlap_charged_action_dec25.md),
blob **6d9d9c3b0f2f35b0856586b211cf4c278dc2e548**.

## 1. The functional

Take time representatives $1-P,\ldots,P$ at period $2P=n_N(i)$,
$P\ge2$. The positive half consists of times $1,\ldots,P$.
Move the thermal minus to the hop from $P$ to $1-P$ and
its reverse by the signed change of site coordinates.
Use that change also on the rows. It has no effect on
the links, the paired bra, the paired initial vector or $B$.
Write $\Theta$ for [time reflection (9)–(12)](sources20_temporal_forms.md),
so the site permutation in these coordinates is $t\mapsto1-t$.

The initial vector is the unnormalized onsite pair state
$$
 \mathcal P=\exp\!\left(\tfrac12(a^\dagger)^TJ_{\rm spin}
                                     a^\dagger\right)|\emptyset\rangle .
$$
Write $\Gamma(e^{uH})$ for exterior second quantization,
as distinguished by its argument from the chirality matrix.
For $u\ge0$, a real constant $m$ and gauge parameter
$\beta_{\rm bare}\ge0$, set
$$
 \widetilde N(F)=\int\prod_e dU_e\prod_p W_{\beta_{\rm bare}}(U_p)
     \langle\Omega_+, A(F)\,e^{mB}\Gamma(e^{uH(U)})\mathcal P\rangle .
                                                                    \tag{1}
$$
Here $e$ runs over positive links, $p$ over elementary faces.
For a centered field row $f$ use $A(f\psi)=\mathrm i fX$,
multiplying in field order with no conjugation of the row.
Scalar link functions multiply as given. For an algebra of raw
fields with the original contact use
$A(f\lambda)=\mathrm i f(a+J_{\rm spin} a^\dagger)$ instead.
The full columns in either choice anticommute among themselves.
Equivalently reduce a whole raw word by the contact rule of
words §2 before the insertion, with the mass exponential
still to its right. Both choices leave $m$ in (1) a parameter
of the comparison ket. It is not the physical gluino mass.

For every finite sum $F$ of gauge-invariant positive-half
words with bounded measurable coefficients depending on links
with **both** ends in that half,
$$
                           \widetilde N((\Theta F)F)\ge0.             \tag{2}
$$
Arbitrary spin and color rows are allowed subject to invariance
of the resulting polynomial. There is no restriction to even
words or to a single exterior degree.

## 2. Physical order and the two boundary channels

Write $R=\gamma_4\Gamma$ with the site reflection understood
on one-particle vectors. With $a^\dagger(v)$ linear and
$a(v)$ antilinear in $v$, use the antilinear multiplicative
map $\Theta_p$ of November (125.2),
$$
 \Theta_p a^\dagger(v)=-\mathrm i a(Rv),\qquad
 \Theta_p a(v)=\mathrm i a^\dagger(Rv).
$$
It also conjugates coefficients and reflects links. In the
actual time frame $R$ is real, $R^T=-R$, $R^2=-1$.
In columns these rules give
$\Theta_p a^\dagger=\mathrm i R a$,
$\Theta_p a=-\mathrm i R a^\dagger$.
Since $R$ interchanges $P_\pm$, commutes with $J_{\rm spin}$
and $J_{\rm spin}\gamma_4\Gamma=C\gamma_4$, one obtains
$$
 \Theta_p X=\mathrm i P_+J_{\rm spin}R a-\mathrm i P_-R a^\dagger
            =\mathrm i J_{\rm spin}R X,\qquad
 \Theta_p(a+J_{\rm spin}a^\dagger)
       =\mathrm i J_{\rm spin}R(a+J_{\rm spin}a^\dagger).
$$
For $k$ fields the reversing $\Theta$ in field order therefore has
$$
 A(\Theta F)=\mathrm i^k(-1)^{k(k-1)/2}\Theta_p A(F)
            =\mathrm i^{k\bmod2}\Theta_p A(F).                       \tag{3}
$$
Indeed $\Theta_p(\mathrm i X)=J_{\rm spin}R X$ before row
conjugation. This proves (3) also on a sum of degrees of one
parity. With $S=C\gamma_4$ the identity $S^TCS=-C$ gives
$\Theta_p B_+=B_-$ for the two restrictions of $B$.
There are no cross-half contacts in the whole-word rule.

At fixed crossing link values make site gauge changes at the
two **negative** boundary rows that set the two crossing
links on each spatial line to the identity. They are distinct
rows. Change variables in all remaining Haar integrals by
these gauge changes. The adjoint exterior implementation fixes
$\Omega_+$ and $\mathcal P$ and intertwines $B$, the generator
and the insertion. This uses invariance of the whole word.
The integrand in the new variables is independent of the old
crossing links, so their probability integrals give one.
In particular the product of the remaining temporal links
still carries the full holonomy in this gauge.

Let $Q$ be the projection onto the positive sites. For the
two independent interiors use $A_+=d\Gamma(QHQ)$ and its
negative-half counterpart $A_-$. Here $d\Gamma$ sums the
one-particle action over the wedge slots. Under $\Theta_p$
a one-particle quadratic with Hermitian matrix $T$ becomes
$\overline{\operatorname{Tr}T}-d\Gamma(RTR^\dagger)$
at reflected arguments. This follows by moving the removal
through the creation once. The diagonal spin trace is zero
for the compressed Wilson kernel. Equation (14) of the
thermal forms thus gives $A_-=\Theta_p A_+$.

For an orthonormal coordinate vector $e_\lambda$ on the
positive entry or exit row take respectively
$$
 v_{0\lambda}=\tfrac{1-\gamma_4}{2}e_\lambda,\qquad
 v_{1\lambda}=\tfrac{1+\gamma_4}{2}e_\lambda .
$$
At the entry, the negative-to-positive matrix block
(row negative, column positive) is
$-\Gamma(1-\gamma_4)/2$ from the forward shift. At the
exit the backward shift with the thermal sign gives
$+\Gamma(1+\gamma_4)/2$. Precisely
$$
 (\gamma_4\Gamma)\tfrac{1-\gamma_4}{2}
        =\Gamma\tfrac{1-\gamma_4}{2},\qquad
 (\gamma_4\Gamma)\tfrac{1+\gamma_4}{2}
        =-\Gamma\tfrac{1+\gamma_4}{2}.                               \tag{4}
$$
For half-operators of common parity $q$ put
$[Y,Z]_q=\mathrm i^q(\Theta_p Y)Z$. Then
$$
 [a(v),a(v)]_1+[a^\dagger(v),a^\dagger(v)]_1
       =-a^\dagger(Rv)a(v)-a^\dagger(v)a(Rv).
$$
Sum over all basis channels on boundary $b=0,1$ with
$v=v_{b\lambda}$, calling the sum $C_b$. The projections
square to themselves. Thus
$$
                d\Gamma(H)= A_-+A_++C_0+C_1.                        \tag{5}
$$
In particular the two plus signs in (5) would give the
wrong generator for a periodic spin direction.

## 3. Factorization

On one site and one color the filled plus pair is
$|12\rangle$. Applying $1-a_1a_2$ adds the empty state
with coefficient one. On the empty minus pair apply
$1+a_3^\dagger a_4^\dagger$. Hence
$$
 \mathcal P=e^{Y_-}e^{Y_+}\Omega_+,\qquad
 Y_+=\tfrac12 a^T P_+J_{\rm spin}^*a\big|_{\rm positive\ sites}
        +\tfrac12(a^\dagger)^T P_- J_{\rm spin}a^\dagger
                                      \big|_{\rm positive\ sites},
 \qquad Y_-=\Theta_pY_+ .
$$
The last identity follows from the two column rules and
$R^T J_{\rm spin} R=J_{\rm spin}$. Every factor being
multiplied here is even. The vector state on each half
is the filled-plus vector state. The negative expectation
of a reflected half-operator is the complex conjugate of
the positive expectation. For example the defining killers
$P_+a^\dagger,P_-a$ are interchanged up to unitaries and
phases by $\Theta_p$. They determine the vector state
uniquely by the canonical anticommutators. Expectations of
odd half-operators vanish individually in the factorized
state.

For $r=u/l$ substitute
$$
 \big[e^{rA_-}e^{rA_+}(1+r C_0)(1+r C_1)\big]^l
$$
for the evolution. At each boundary select the unit or a
single channel with a factor $\sqrt r$ on each side.
For homogeneous half-operators,
$$
 [Y,Z]_q[Y',Z']_{q'}=[YY',ZZ']_{(q+q')\bmod2}.
$$
Commuting disjoint halves costs $(-1)^{qq'}$, exactly
the correction of the two powers of $\mathrm i$. Use
(3) before the mass factors. The mass, evolution and
initial exponentials give the half-operators in that
order. Only terms of even **final half-parity** survive.
For an odd insertion each half must therefore have an
odd total number of crossing channels. These terms
carry exactly the same positive pairing as the even ones.

Every cut face now has weight $W_{\beta_{\rm bare}}(U_-^{-1}U_+)$
up to inversion or cyclic permutation, with the two tangential
links in the reflected orientation. By
[gauge weight §2](gauge_weight.md),
blob **b48862a87ad76d1e70707bb647f582671a73238f**,
this is the inner product of the two link vectors, obtained
by tensoring the translated bump with the direct sum of the
tensor powers of the fundamental matrix weighted by
$\sqrt{(\beta_{\rm bare}/2)^j/j!}$ for power $j$.
Each vector has squared norm $W_{\beta_{\rm bare}}(1)$.
Tensor over cut faces. Multiply this vector by the internal
face weights, the half matrix element just obtained and
integrate over all positive interior links. Denote the
result by $K_l[F]_{\alpha\beta}$ for channel strings
$\alpha,\beta$ on the two boundaries. The two interior
integrals are independent under product Haar measure.
Consequently for $F,G$ of one parity,
$$
 \widetilde N((\Theta F)G)
     =\lim_{l\to\infty}
       \sum_{\substack{\alpha,\beta\\\mathrm{boundary\ strings}}}
             \langle K_l[F]_{\alpha\beta},K_l[G]_{\alpha\beta}\rangle .
                                                                    \tag{6}
$$
The layer error is bounded by a constant times $r^2$
uniformly on the compact link space for fixed lattice and $u$.
Telescoping the product costs at most $C l r^2$ with
$C$ independent of $l$. Boundedness and finite volume
justify integration and the limit. Opposite parities pair
to zero in (1). This proves (2) with all cross degrees.
No lower bound on a normalized physical integral follows
from (6) alone.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
