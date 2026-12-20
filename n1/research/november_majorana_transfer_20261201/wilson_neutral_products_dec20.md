# Growing Wilson products on both cuts and the transverse electric estimate

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4008e2068201d30fe33081231cfbe5103265a7d8**.

## 1. The kinetic expansion with ordered products

Use [real multiplication (1)–(4)](wilson_neutral_square_dec20.md)
at **474e747481d72fb61e94fbebda372eb0befbf868** with $S=1$.
Keep $N^4$, $h=1/\beta$, $\beta/\log N$ in a compact positive interval,
$m\in J\Subset(-1,\infty)$ real, periodic gauge and spatial spin,
antiperiodic time spin, negative Majorana exponent and charge divisor.
Keep both cuts of the full Gauss trace $Z_1$. The norms below have
this denominator throughout.

Take ordered products of at most $L$ fundamental link matrices
or inverses, allowing repeated bonds, on a fixed finite number
of tensor slots with constant contractions of bounded norm at the
ends. Allow fixed unitary factors and boundedly many contractions
inside. Fixed spin transports are included by symmetric powers,
counting the fundamental factors. Take linear combinations with
sum of absolute coefficients at most $M\ge1$ supported on at
most $\beta^{10}$ bonds. Take $1\le L\le\beta^{1/100}$.
Use a column $A$ of a fixed number of such real components $f$
in an orthonormal basis, as in real multiplication §1.
Define $d_\nu=\sqrt h D_\nu$ and
$$
 X=\sum_{\nu\ {\rm bond\ directions}}(D_\nu A)d_\nu,
 \qquad
 U=\sum_{\nu\ {\rm bond\ directions}}(D_\nu A)^\dagger D_\nu A .
$$
The first derivative in $X$ hits only $A$, the last acts to the right.
With $k,s$ the kinetic and spatial cuts and $\ell=1+\log\beta$,
$$
 \boxed{\begin{aligned}
  \left|h^{-1}\sum_{f\ {\rm components}}\langle[W(f),V(f)]\rangle_{1,k}
                 -4\langle U\rangle_{1,s}\right|
                         &\le C M^2 L^3\sqrt h\,\ell^2,\\
  \|W(A)-V(A)-4\sqrt h X\|_{1,k}&\le C M L^2 h\,\ell^2,\\
  \|W(X)-X\|_{1,k}+\|V(X)-X\|_{1,k}
                         &\le C M L^2\sqrt h\,\ell^2.               \tag{1}
 \end{aligned}}
$$

First restrict input to maximum doubled spin $u=\sqrt\beta\,\ell$
on the support. For any larger bound $u$ as well, all intermediate
labels are at most $u+2L+4$ for two words. For one matrix factor $F_1$
the conjugate $W(F_1)$ or $V(F_1)$ differs from $F_1$ in operator
norm on those labels by at most $Ch(u+2L+6)$. Indeed the two
one-link shifts have norms at most one separately by orthogonality
at different input labels. Use the adjacent ratio bounds of
[transport (3)](wilson_static_transport_dec19.md) on each shift.
Thus intact strings have norm at most
$$
             C(1+C h(u+2L+6))^{2L}.
$$
This uses the entire unitary matrix at each step. Expanding and
bounding each internal color sum separately would lose this estimate.

At $u=\sqrt\beta\,\ell$ the last bound is uniform. A conjugated
word differs from its multiplication by at most $CL\sqrt h\,\ell$
by telescoping. To compute an entry commutator for two words,
lift their auxiliary matrix slots to separate tensor factors on
the same link Hilbert space. The commutator product rule gives at
most $L^2$ terms. Each uses one factor commutator on the two
slots with the original order on either side. By real multiplication
(3) extended linearly to matrix entries it equals the contracted
derivative product times $4h$ with error $O(h^{3/2}\ell)$,
including zero for distinct bonds. Replacing the remaining strings
by multiplication costs $O(L h^{3/2}\ell)$ per term. Contract the
outside indices and sum the paired coefficients for a total error
$O(M^2 L^3 h^{3/2}\ell)$ about $4h U$. In the expectation replace
$U$ by $W(U)$ at the same order after multiplication by $h$,
since $U$ costs at most $CM^2L^2$ in coefficients and $2L$ in
length, allowing a fixed factor two in the bounds. The paired
basis identity gives $\langle W(U)\rangle_{1,k}=\langle U\rangle_{1,s}$
even using the unrestricted output and the diagonal input entries.

For $\mathcal C=-\sum_{\nu\ {\rm bond\ directions}}D_\nu^2$
the one-factor expansions are
$$
 W(F_1)=F_1-h[\mathcal C,F_1]+O(h\ell^2),\qquad
 V(F_1)=F_1+h[\mathcal C,F_1]+O(h\ell^2).
$$
Indeed on the shift $l\to l+1$ half the log ratio is
$-h(l+3/2)/2+O(h^2(l+2)+h^3(l+2)^3)$ by the ratio proof
of real multiplication §2. The main coefficient is minus $h$
times the Casimir change. Reverse the shift for the other sign,
then expand the exponential. The first-order term has norm
$O(\sqrt h\,\ell)$. Two telescopings bound the terms past first
order for a word by $C L^2 h\ell^2$. The first-order sums are
commutators with the whole word. Thus the difference is
$-2h[\mathcal C,A]$ up to the error in (1). Its coefficient-only
second derivatives cost $CM L^2 h$, leaving $4\sqrt h X$.
Lastly $d_\nu$ commutes with $K$ and has restricted norm $O(\ell)$.
The sum over differentiated words costs at most $CM L$ since one
hit selects one occurrence and one of three directions. Apply
the first telescoping to prove the third bound.

For removal of the restriction use dyadic input shells with maximum
in $(u,2u]$ starting at $\sqrt\beta\,\ell$. By
[all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md)
at **4d01fefe00c6e817c8ac07ce44c0dd16299f33eb**, the input probability
of a shell is at most $C\beta^{10}e^{-c u\log(1+hu)}$.
After division by the indicated coefficient powers, each product
on the shell costs at most
$$
     C(1+\beta+u)^C(1+C h(2u+2L+6))^{2L}
$$
by the whole-matrix estimate and boundedly many derivatives.
The last log cost is at most $C' L\log(1+hu)$ and $L/u\to0$
uniformly. The first shell has $u\log(1+hu)\ge c'\ell^2$ and
this exponent at least doubles at each step. The sum of the
norm bounds times the square roots of the probabilities is
smaller than every fixed inverse power of $\beta$. This justifies
(1), including for sums with different supports within the stated union.

## 2. The derivative term

Write $B=vF$ as in real multiplication. For differential operators $L_1$
use the spatial reading
$$
 \mathcal I(L_1)=\|B^{1/2}L_1 B^{-1/2}\|_{1,s}^2,\quad
 p_\nu=d_\nu+\alpha_\nu/2,\qquad \alpha_\nu=d_\nu\log v.
$$
Let $X_p$ be $X$ with the rightmost $d_\nu$ replaced by $p_\nu$,
and let $X_\alpha$ use multiplication by $\alpha_\nu$ instead.
Then
$$
 \boxed{\displaystyle
 \left|\|X\|_{1,k}^2-\mathcal I(X_p)+\tfrac14\mathcal I(X_\alpha)\right|
                         \le C M^2 L^3\sqrt h\,\ell^2 .}           \tag{2}
$$
Indeed $\|X\|_{1,k}\le CML$ by the one-bond moment and the
derivative count. Thus the real part of the kinetic column product
of $W(X),V(X)$ differs from $\|X\|_{1,k}^2$ by at most the error
in (2) by (1). The paired eigenbasis identities of
[transport §1](wilson_static_transport_dec19.md) identify this product
with the spatial column product of
$B^{-1/2}XB^{1/2}$ and $B^{1/2}XB^{-1/2}$. The factors
$\sqrt r,1/\sqrt r$ cancel. Before the common $B^{1/2}, B^{-1/2}$
similarity these two operators are
$$
 X_p+\tfrac12 X_\alpha+
      \sum_{\nu\ {\rm bond\ directions}}(D_\nu A)F^{-1}(d_\nu F),
 \qquad X_p-\tfrac12 X_\alpha .
$$
The Fock term after similarity has norm at most $CML\sqrt h$
by transport (4). The other terms have $\mathcal I$ at most
$CM^2 L^2$ by [mixed moments (1)–(3)](../joint65_20261211/wilson_mixed_moments_dec12.md)
and the unrestricted periods in all periods §2. Take real parts
to obtain (2). In particular one can drop the **negative** force
square in the upper bound for $\|X\|_{1,k}^2$.

## 3. Full thermal covariance at every mass in the compact interval

For use with (2) take $x_f=\sqrt\beta\,\boldsymbol q_f$ on a face
$U_f=q_{0,f}1-{\rm i}\boldsymbol q_f\cdot\boldsymbol\sigma$.
Use the translated coordinate boxes of side between
$R_0=\lfloor\beta^{1/4}\rfloor$ and $2R_0$ and their tree rotations
as in [slice covariance (1)](wilson_slice_covariance_dec14.md) at
**dd6d729366a144db0b3e2f7a97617d2c1dd47f10**.
Let $C$ here be spatial curl on the periodic grid in the counting
metrics, $H=[C^\dagger C(C^\dagger C+4)]^{1/2}$ on bonds, and use
zero on the kernel for the inverse. In the column Gram matrix of
the rotated $x,p$ for $\mathcal I$, averaged over translations,
every entry equals the corresponding entry of
$$
      \begin{pmatrix}
         CH^{-1}C^\dagger & -C/4\\
         -C^\dagger/4    & H/16
      \end{pmatrix}
          +O_J(h^{1/50})\quad\text{entrywise}.                     \tag{3}
$$
The blocks act identically on the three colors. Here and below
$H$ in this formula is a **bond** operator.

We give the change of hypotheses for the full thermal trace.
In slice covariance §§1–3 take $\Psi=(T'^N/Z_1)^{1/2}$ on
Gauss invariants. The denominator $\|\Psi\|_2^2$ is exactly one.
In its §2 use all periods (1),(2) in place of the two separate
parity measurements. These give all the required electric and
face tails, the same $3/2$ for the kinetic Casimir divided by
$\beta$, and the four-dimensional curl projection with the same
error $O(\sqrt\eta)$ for the fixed neighboring face combinations,
$\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$.
The mixed bounds just used in (2) hold uniformly on $J$.
In particular for a single $d_\nu$, Haar integration by parts gives
$$
 \mathcal I(d_\nu)=\|d_\nu\|_{1,k}^2+
  \tfrac12\left\langle B^{-1/2}(d_\nu^2B)B^{-1/2}\right\rangle_{1,s}.
$$
This follows from
$2d_\nu B d_\nu=d_\nu^2 B+B d_\nu^2-(d_\nu^2B)$,
where parentheses denote coefficient differentiation, by pairing
the two outside terms against the kinetic eigenvectors using
$[d_\nu,K]=0$. Expanding $p_\nu$ and integrating the cross term
once therefore gives
$$
  \mathcal I(p_\nu)
     =\|d_\nu\|_{1,k}^2+\tfrac14\mathcal I(\alpha_\nu)+O_J(\sqrt h).
$$
In fact the terms left besides the two squares are the spatial
expectation of $F^{-1/2}[\alpha_\nu(d_\nu F)+d_\nu^2F]F^{-1/2}/2$.
This supplies slice covariance (3) without a shifted column or
a parity denominator. The tree error in its (4) uses only the
mixed moments, the bounded Fock derivative and
$R_0\sqrt h+1/R_0+R_0^{3/2}\sqrt h=O(h^{1/8})$.
Thus its (2)–(4) hold for this $\Psi$. Its multiplier proof (5)–(6)
uses just these three estimates and translation invariance.
It gives the same trace norm per spatial volume $O(\eta^{1/4})$
and therefore (3), since $\eta^{1/4}=O(h^{1/50})$.
This extension is for the full thermal trace only.

[Exact checks](check_wilson_neutral_products_dec20.py) test the
two-cut derivative identity, ordered matrix telescoping, kinetic
coefficients, zero and nonzero covariance blocks and power bounds.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
