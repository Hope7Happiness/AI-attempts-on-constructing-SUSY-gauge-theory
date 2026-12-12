# A deterministic logarithmic interval count for the adjoint Wilson kernel

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C15 and C17.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **86ea1af8b6b3bb87bd4ff701d84d06848e14303d**.
[Full straight-link law](full_terminal_haar_dec12.md)
**6e613ac6c16baa59f1fc7128524c65043cb9a33b**.

## 1. What survives without a plaquette cap

Consider the literal [November Wilson kernel, lines 21–48](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48)
evaluated on a period-$n$ array of fundamental $SU(2)$ links.
This will test the feasibility of imposing a fresh sign
condition on the [actual straight products](uv20_exact_blocking.md).
The exact blocked action need not equal this test operator.

Use the full adjoint shifts $T_\mu$, acting from the next
site back to the present one with the prescribed spin seam,
the Hermitian Clifford matrices $\gamma_\mu$ and chirality
$\mathrm{chir}$. In the [original normalization](../joint65_20261211/overlap_pressure_integral_dec12.md)
with $P_\mu^\pm=(1\pm\gamma_\mu)/2$,

$$
  H=\mathrm{chir}\left[3-\sum_{\mu\ \mathrm{axes}}
              (P_\mu^-T_\mu+P_\mu^+T_\mu^*)\right],
                 \qquad H^*=H,\quad \|H\|\le7.                      \tag{1}
$$

Each parenthesis in the sum is unitary by orthogonality
of the two spin projections and commutation with the shifts.
For $n\ge2$, every real $E\in[-7,7]$ and $0<t<1$,

$$
 \boxed{\displaystyle
  \frac{\operatorname{Tr}\mathbf1_{[E-t,E+t]}(H)}{12 n^4}
         \le C\left(\frac1n+\frac1{1+\log(1/t)}\right).}             \tag{2}
$$

This is a fieldwise statement for **arbitrary** links.
All spin signs are allowed. At a single eigenvalue the
normalized multiplicity is at most $C/n$ by decreasing
$t$ to zero. We prove (2) by propagating in two
coordinates because one forward spin projector alone
has a kernel.

## 2. Propagation with two empty layers

Take a rectangular support of sides at most $l$ in
coordinates 1 and 2, with both other coordinates unrestricted.
Use coordinates $x,y$ from $1$ through the respective side
lengths, extended by zeros in directions 1 and 2. We use
ordinary integer coordinate labels in the following recursion.
Work first on the infinite two-coordinate covering space
with support in this one rectangle. Any seams are included
in the unitary link matrices. Let $\psi$ have that support,
$\rho=\mathrm{chir}(H-E)\psi$, and let $M_{x,y}$ denote
the norm of the full spin-color array $\psi_{x,y}$ over the
remaining two coordinates. Take $R=\|\rho\|$ including
the exterior layer. Put $P=P_1^+$, $Q=P_1^-$.

In the row at $(x-1,y)$ the forward first-axis term is
$-T_1 Q\psi$ in operator notation. Its norm there equals
$\|Q\psi_{x,y}\|$. The diagonal term
$3-E\,\mathrm{chir}$ costs at most ten, and the other
two axes 3 and 4 cost one each. The remaining neighbors
give

$$
 \|Q\psi_{x,y}\|\le
 R+12M_{x-1,y}+M_{x-2,y}+M_{x-1,y-1}+M_{x-1,y+1}.                   \tag{3}
$$

Next project the row at $(x,y-1)$ by $P$. The unknown
forward first-axis term drops by $PQ=0$. The forward
second-axis term includes $P P_2^-P\psi_{x,y}$ up to
unitary transport. Anticommutation of $\gamma_1$ and
$\gamma_2$ gives $P\gamma_2P=0$, so $PP_2^-P=P/2$.
Isolate it, bounding the other input by $\|Q\psi_{x,y}\|$.
We obtain

$$
  \tfrac12\|P\psi_{x,y}\|
  \le R+12M_{x,y-1}+M_{x-1,y-1}+M_{x,y-2}
                                 +\|Q\psi_{x,y}\|.                   \tag{4}
$$

Every $M$ on the right of (3)–(4) has smaller weight
$2x+y$ than the output, including the forward neighbor
in the preceding first-axis layer. Let $B_j$ be the
maximum of $M_{x,y}$ at interior weights at most $j$,
zero for empty sets. By the triangle inequality,

$$
  B_j\le 5R+73 B_{j-1},\qquad B_0=0,\qquad
  \|\psi\|\le l\,80^{3l} R .                                       \tag{5}
$$

In fact $2\cdot14+3\cdot15=73$, and the last norm
sums at most $l^2$ squared slice norms.

## 3. Counting all modes including any exact eigenspace

Choose $1\le l\le n$, with $n\ge8$. In each of the first
two cyclic coordinates divide the sites into at most
$\lceil n/l\rceil$ successive intervals of length at most
$l$. Require $\psi=0$ on the last two layers in each
interval, or on the whole interval if shorter. The total
codimension of these requirements is at most

$$
        12 n^4\,4\lceil n/l\rceil/n .
$$

If a residual strip of length at most two is all zero,
it only increases the separation. On each remaining
rectangle the support together with its one-step exterior
embeds in the torus. The one-step enlargements are disjoint,
also across the wrapping gap. Thus the squared bounds
(5) add, giving $\|\psi\|\le l\,80^{3l}\|(H-E)\psi\|$
on this subspace.

If $t l\,80^{3l}<1$, no nonzero vector of the spectral
subspace in (2) can satisfy the empty-layer requirements.
Its dimension is therefore at most their codimension.
For $\log(1/t)\ge8\log80$ take

$$
       l=\min\left(n,\left\lfloor
                \frac{\log(1/t)}{4\log80}\right\rfloor\right).
$$

Then $t l\,80^{3l}\le l\,80^{-l}<1$.
The dimension estimate gives (2), increasing $C$ for
the remaining $t$ or $n$. Neither the volume nor the
gauge law enters the recurrence constants.

## 4. Stability in normalized squared trace

For a Hermitian matrix define $\operatorname{sgn}$ by
$+1$ on strictly positive eigenvalues and $-1$ on strictly
negative ones. At zero permit either sign or zero, fixed
for that eigenspace. Let $\widetilde H$ be another Hermitian
matrix on the same space. For $0<t<1$,

$$
 \boxed{\displaystyle
 \frac{\|\operatorname{sgn}H-\operatorname{sgn}\widetilde H\|_{\rm HS}^2}
             {12n^4}
 \le 4 C\left(\frac1n+\frac1{1+\log(1/t)}\right)
       +\frac{4\|H-\widetilde H\|_{\rm HS}^2}{12n^4 t^2}.}          \tag{6}
$$

The Hilbert–Schmidt norm is the square root of the
trace of the adjoint times the matrix. In orthonormal
eigenbases $u_i,v_j$ for the two matrices with eigenvalues
$\lambda_i,\widetilde\lambda_j$, the square on the left
before division equals

$$
 \sum_{\substack{i,j\\\mathrm{eigenstates}}}
    |\operatorname{sgn}\lambda_i-
          \operatorname{sgn}\widetilde\lambda_j|^2
                                  |\langle u_i,v_j\rangle|^2 .
$$

For $|\lambda_i|\le t$ use completeness in $j$ and (2).
For the rest, a difference of signs implies
$|\lambda_i-\widetilde\lambda_j|\ge t$. Replacing the
sign square by $4|\lambda_i-\widetilde\lambda_j|^2/t^2$
there gives the second term of (6).
This estimate in normalized trace supplies neither
an operator-norm sign gap nor a locality radius.

[Finite checks](check_wilson_kernel_log_count_dec12.py)
test both projectors, the slice recurrence, periodic
separations, and the scalar estimate in (6).

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
