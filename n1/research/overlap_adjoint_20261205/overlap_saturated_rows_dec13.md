# Exact saturation of the zero modes in each overlap source degree

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. The physical source including the high scalar

Use [ordinary degrees §§1–3](overlap_ordinary_degrees_dec13.md)
**267cf8fcbc8ae51faf3076381eb5244caede2cf7**,
including the original positive Majorana exponent,
auxiliary division by $\operatorname{Pf}(-C)$ for
charge $C$, thermal adjoint half overlap $D$,
$N=32\cdot3^i$, $V=N^4$, periodic gauge and spatial
spin, antiperiodic time spin and the full smooth
gauge collar $d\mu_\beta$. Use $\beta/\log N$
in a compact positive interval. The following
formulas hold on each field of the original
integration domain.

At ternary width $1\le b\le N/32$ let $Q$ be
the prescribed real coisometry on a nonempty
selection of tested terminal sites, all spin and
color slots, with $2R$ rows. Set
$s_b=(1+b^{-1})/2$, $x_b=1/(b s_b)=2/(b+1)$.
For $0<h\le1$ use the spectral projection
$\Pi_h$ of $|D|$ through $h$ and let $\Pi_0$
be the kernel projection. Set

$$
 \begin{aligned}
 K_{\rm lo}&=Q(D^{-1}-1)(\Pi_h-\Pi_0)Q^T,\\
 K_{\rm hi}&=Q(D^{-1}-1)(1-\Pi_h)Q^T ,
 \end{aligned}
$$

where each inverse acts only on its indicated
positive singular space. For arbitrary complex
$z$ use the exterior polynomial in the original
odd tags $\eta$ on the left,

$$
 F(z)=\exp[\eta^T z K_{\rm hi} C^{-1}\eta/(2b)]\,F_h .
$$

Here and below $F_h$ as named in ordinary degrees
is the low polynomial, with the original contact
and **all** high scalar factors. Thus
$F(0)=F_h$ and $F(1)=F$, the actual $\chi_b$
polynomial, by [massless visibility (4)–(5)](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**.
Use the degree norm

$$
 N_a(F(z))=\frac{\|[F(z)]_{2a}\|_1}{s_b^a\sqrt{\binom R a}},
                         \qquad 0\le a\le R ,
$$

with $\|\cdot\|_1$ the Hilbert norm of the ordered
coefficients. Write $p(x)$ for the full doubled
mass insertion at $xQ^TQ$ and $p_h(x)$ for its
low polynomial retaining the same high scalar
product, so $p(0)=p_h(0)=p_0=\operatorname{Pf}(C D)$.

## 2. The compression enforced by the exterior coefficient

Put $2r=\dim\ker D$. Let $\mathcal V=Q\ker D$
and $B=Q\Pi_0 Q^T$ on the tested coordinates.
If $\dim\mathcal V<2r$ then $F(z)=0$ for every
$z$ and $p(x)=p_h(x)=0$ for every $x$. Otherwise
let $\mathcal W=\mathcal V^\perp$ in the Hermitian
metric and write $L,E$ for the compressions to
$\mathcal W$ of $x_b K_{\rm lo},x_b K_{\rm hi}$,
respectively. Define

$$
       \omega=x_b^r\sqrt{\det(B|_{\mathcal V})}
               \prod_{\substack{i:\,v_i>0\\{\rm quartets}}} v_i ,
$$

where $v_i$ are the squared singular values once
per quartet, including both low and high in the
product on positive values. Use empty determinant
and product one. The two compressed matrices are
anti-Hermitian, anticommute with chirality and have
the transpose charge relation in the adapted basis
below. They need not commute with one another.

The squared singular values of $1+L+zE$ have even
multiplicity. Let $\lambda_i(z)$ be these values
once per pair, $1\le i\le R-r$, and $e_j$ the
elementary symmetric polynomial of degree $j$
on this list, taken as zero outside $0\le j\le R-r$
and one at $j=0$. Then

$$
 \boxed{\begin{aligned}
 N_a(F(z))^2
        &=\frac{\omega^2}{\binom R a}\,e_{a-r}(\lambda(z)),\\
 p_h(t x_b)&=\omega t^r\det(1+t^2 L^\dagger L)^{1/4},\\
 p(t x_b)&=\omega t^r\det(1+t^2(L+E)^\dagger(L+E))^{1/4}
                                      \qquad(t\ge0).
 \end{aligned}}                                                       \tag{1}
$$

At $r=0$ use $t^0=1$ also at zero. In particular
the first possible degree at an injectively
observed kernel is exactly $2r$, with
$N_r=\omega/\sqrt{\binom R r}$ independent of
the high quadratic.

## 3. Charge pairs and the leading kernel coefficient

Use [measure and charge identities](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**
and [exterior marks §§1–2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
Normality follows from the unitary $2D-1$.
The matrix $D^\dagger D=(D+D^\dagger)/2$
commutes with chirality and has transpose charge
symmetry. The same holds for its spectral projections
by polynomial interpolation. On each invariant
positive singular space the circle identity gives
$D^{-1}+(D^{-1})^\dagger=2$, and chirality
conjugates $D^{-1}$ to its adjoint. This proves
the anti-Hermitian and chirality assertions before
the final compression. Each inverse and both
$K_{\rm lo},K_{\rm hi}$ have transpose charge
symmetry because $Q$ is real and spin independent.

On the output the antiunitary $u\mapsto C^{-1}\bar u$
squares to minus one and commutes with chirality.
The Hermitian $B$ commutes with this antiunitary
by $B^T C=C B$. Its range is exactly $\mathcal V$
since $B=(Q\Pi_0)(Q\Pi_0)^\dagger$. Both $\mathcal V$
and $\mathcal W$ are invariant under chirality
and the antiunitary. Choose orthonormal pairs
adapted to these spaces, diagonalizing $B$ and
chirality together. In each joint eigenspace
a unit vector and its antiunitary image are
orthogonal by skewness, and their complement
is invariant. Iterate. If $U$ collects the basis
columns then $U^\dagger C^{-1}\bar U$ is block
diagonal with unit skew pairs. For a matrix $A$
with $A^T C=C A$ the skew matrix $A C^{-1}$ becomes

$$
            U^\dagger A C^{-1}\bar U
                =(U^\dagger A U)(U^\dagger C^{-1}\bar U)
$$

under the unitary tag change $\eta=\bar U\eta'$.
Thus each diagonal compression inherits the
charge relation. In particular $1+L+zE$ times
the compressed inverse charge is skew for every
complex $z$, giving the paired singular values
by unitary skew congruence.

For the computation only, give the zero space
eigenvalue $\epsilon>0$ while keeping all spectral
projections fixed. The low matrix becomes
$D(\Pi_h-\Pi_0)+\epsilon\Pi_0+1-\Pi_h$.
This preserves the charge relation. The corresponding
vacuum including the high scalar is

$$
       p_{0,\epsilon}
          =\epsilon^r\prod_{\substack{i:\,v_i>0\\{\rm quartets}}} v_i .
$$

Indeed its square is the determinant with the
high factors restored. The positive sign follows
by going from one to the physical nonzero blocks
through positive real masses, keeping the zero
block positive. This is the original orientation
of [the quartet product](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27**.
The same vacuum results on giving this eigenvalue
to the kernel of the full matrix.

By the Gaussian identity of
[contact norm §§1–2](overlap_contact_norm_dec13.md)
**f9921d0b30d1b33cee589d0f434ef490b15dbc20**
the interpolated polynomial for this calculation is

$$
  p_{0,\epsilon}
   \exp\!\left[\frac{s_b}2\eta^T
    \left(1+x_b K_{\rm lo}+z x_b K_{\rm hi}
                  +x_b(\epsilon^{-1}-1)B\right)C^{-1}\eta\right].
$$

Only completion of the Gaussian and the original
noise contact are used here, since the auxiliary
eigenvalue need not obey the circle identity.
The unexpanded source integral is polynomial in
$\epsilon$ times a fixed exterior exponential,
so the limit is exactly $F(z)$.

The $B$ term can supply at most
$\dim\mathcal V/2$ pairs. Only the power $r$
of $\epsilon^{-1}$ survives. Thus deficient
image rank kills the whole source. For full image
rank this term uses every $\mathcal V$ tag.
Its coefficient including the vacuum has modulus
$s_b^r\omega$ by the charge basis above. Every
other surviving pair must then lie on $\mathcal W$,
so the remaining polynomial is the ordinary
Gaussian with matrix $s_b(1+L+zE)$ times the
compressed inverse charge. Unitary skew congruence
decomposes this Gaussian into pairs with squared
coefficients $s_b^2\lambda_i(z)$. An exterior
unitary is isometric at each degree. Multiplying
the squared norms and taking the indicated degree
proves the first line of (1).

## 4. Terminal mass

For $t>0$ square the doubled mass insertion at
$t x_b Q^TQ$ using exterior marks (1) before
removing $\epsilon$. Factor out the invertible
vacuum determinant and interchange the rectangular
factors in the residual determinant. For the low
and full mass respectively this gives

$$
      p_{0,\epsilon}^2\det\!\left[
           1+t x_b(K_{\rm lo}+zK_{\rm hi})
                +t x_b(\epsilon^{-1}-1)B\right],\qquad z=0,1 .
$$

The determinant has degree at most
$\dim\mathcal V$ in $\epsilon^{-1}$. Deficient
rank therefore gives zero after multiplication
by the squared vacuum and passage to the limit.
Otherwise the leading term fills all $\mathcal V$
rows and columns. The limit is
$\omega^2 t^{2r}\det(1+t(L+zE))$.
By anti-Hermiticity the modulus of this last
determinant equals
$\det(1+t^2(L+zE)^\dagger(L+zE))^{1/2}$.
The limiting insertion is nonnegative by exterior
marks §1 and massless visibility §2. Take the
nonnegative square root and then use continuity
at $t=0$. This proves (1), including the case
$\mathcal W=0$.

[Exact checks](check_overlap_saturated_rows_dec13.py)
test rank deficiency, top saturation, contact
powers and complex high factors. The compression
is forced by the coefficient on the original
field. It introduces no change of measure.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
