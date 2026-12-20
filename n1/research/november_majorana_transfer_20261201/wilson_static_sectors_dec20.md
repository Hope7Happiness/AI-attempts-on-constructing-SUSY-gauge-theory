# Local spin bounds before the Wilson Gauss projection

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**33293204296a2de9f60cb67970ce7beef149f742**.

## 1. Physical trace and statement

Use [the original signed Wilson transfer](wilson_signed_pressure_dec12.md)
on a spatial torus of side $N\ge8$, with thermal period $M\ge3$,
periodic links and spatial spin, antiperiodic time spin, negative
Majorana exponent, divisor $\operatorname{Pf}(C)$, real $m>-1$
and $\beta=4/g^2>0$. The spatial shift bound
$B_m\ge(1+m)1$ follows by retaining the full three spatial squares
as in [transport §2](wilson_static_transport_dec19.md) and the
[November Wilson frame, lines 21–56](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L56).
Write $B$ for the magnetic weight times the complete Fock density
and $K$ for the positive temporal convolution.

Use [the character expansion (1)](wilson_twist_charge_dec20.md).
For a list $l$ of doubled spins $l_x\ge0$ at the spatial sites,
$Z_l^{\rm stat}$ is the trace of $(K^{1/2}BK^{1/2})^M$
on singlets after adjoining the indicated irreducible representations.
This is the multiplicity trace. Write
$$
 d_l=\prod_{x\ {\rm sites}}(l_x+1),\qquad
 |l|=\sum_{x\ {\rm sites}} l_x,\qquad
 Z_{\rm un}=\sum_{l\ {\rm lists}} d_l Z_l^{\rm stat}.
$$
The probability of a list in the unrestricted trace is
$d_l Z_l^{\rm stat}/Z_{\rm un}$. The zero list has weight $Z_1$
in the notation for the original thermal partition. The character
expansion works unchanged with $M$ powers instead of $N$ by
cycling the commuting gauge rotations. All sums converge by trace
class. These are properties of the transfer. They do not assign a
positive probability to the fine signed gauge integrand.

Choose $p=1$ or $2$ and put
$$
 L_1=12,\qquad L_2=15,\qquad
 q_j=1+\frac{j}{216\beta},\qquad
 \Phi_p(k)=\frac1p\sum_{\substack{L_p\le j\le k\\
                              {\rm doubled\ spins}}}\log q_j .
$$
For $p=2$ one may fix the parities of the doubled spins at **all**
sites, including an arbitrary allowed set of odd sites. For either
$p$ one may impose $|l|\le D$ for any integer $D\ge0$ or omit it.
Use any such law of positive mass. At one site $x$ also condition
on any event concerning only the labels **outside** $x$ and its
six nearest neighbors, of positive conditional probability. For
$u\ge L_p$ an integer we prove
$$
 \boxed{\displaystyle
 \Pr(l_x\ge u\mid{\rm event})
 \le \prod_{\substack{i\ge0,\ u-ip\ge L_p\\{\rm reduction\ steps}}}
                  (p+1)^3 q_{u-ip}^{-M}.}                           \tag{1}
$$
In particular the probability of any label above 11 in the full
unprojected law is at most $8N^3 q_{12}^{-M}$. With prescribed
parities the corresponding bound above 14 is $27 N^3 q_{15}^{-M}$.
Both decay exponentially in $N/\beta$ on $M=N$, $\beta/\log N$
in a compact positive interval. There is no spatial spin change
or comparison with an all-antiperiodic partition in these bounds.

## 2. Sending a part of the spin over one bond

Fix $l$ with $Z_l^{\rm stat}>0$ and $k=l_x\ge p$.
Split the spin $k/2$ at $x$ isometrically into
$(k-p)/2$ and $p/2$ in their highest-spin channel. Use the
inclusion of symmetric tensors on $k$ fundamental slots into
the tensor product symmetric separately on the two groups.
Write $A$ for this inclusion. With $S$ the generator vector on
the last $p$ slots and $J_x$ that on the original static spin,
$$
                A^\dagger S A=(p/k)J_x .                            \tag{2}
$$
Indeed each fundamental generator has the same compression
by permutation invariance, and their sum is the original generator.

Use the Hermitian generator convention of
[transport §3](wilson_static_transport_dec19.md). A dot denotes
the supplied Euclidean inner product on the three generators.
For each directed edge $e$ from $x$ to $y$ let $P_e$ multiply
the moving factor by the spin-$p/2$ matrix of $U_e^{-1}$.
Thus $P_e A$ is an isometry into singlets with the residual
spin at $x$ and **both** factors at $y$. They decompose with
multiplicity one. Write $\mathcal C_e(l)$ for the output lists,
unchanged off $x,y$, with
$$
 l'_x=k-p,\qquad l'_y=|l_y-p|,\,|l_y-p|+2,\ldots,l_y+p .
$$
The output trace is exactly
$\sum_{l'\in\mathcal C_e(l)\ {\rm lists}} Z_{l'}^{\rm stat}$.
In particular $|l'|\le |l|$. For $p=2$ no parity changes.

For the input use the kinetic eigenvectors $\psi_i$, eigenvalues
$\lambda_i$ and weights $w_i=\lambda_i^M/Z_l^{\rm stat}$.
Let $\langle\cdot\rangle_{l,{\rm kin}}$ denote the corresponding
expectation. For any of the isometries $X=P_e A$,
$$
 \left\langle (K^{1/2}XK^{-1/2})^\dagger
                     (K^{1/2}XK^{-1/2})\right\rangle_{l,{\rm kin}}
 \le
 \left(\frac{\sum_{l'\in\mathcal C_e(l)\ {\rm lists}}Z_{l'}^{\rm stat}}
                 {Z_l^{\rm stat}}\right)^{1/M}.                    \tag{3}
$$
Indeed in the spatial bases of $B^{1/2}KB^{1/2}$ the isometry
commutes through $B$. The corresponding kinetic entry after the
conjugation is the spatial entry times
$\sqrt{\lambda'_j/\lambda_i}$ with output eigenvalue $\lambda'_j$.
Hölder on the two indices uses column square sums one and row
square sums at most one, exactly as in [transport (1)](wilson_static_transport_dec19.md).
No uniform label cap is needed in this identity. At each fixed
finite list the smooth-vector argument there applies since $X$
shifts only one bond by at most two. In particular (3) does
not use a tail estimate with a constant depending on $l$.

For the link action $J_e$ based at $x$, the change of its
Casimir after multiplication by $P_e$ is
$$
 H_e=P_e^\dagger J_e^2 P_e-J_e^2
        =p(p+2)/4+2J_e\cdot S .
$$
This follows by differentiating the inverse matrix in $P_e$.
It commutes with $J_e^2$. At input electric label $a$ and
coupled label $a'$ its eigenvalue is
$[a'(a'+2)-a(a+2)]/4$. Before compression by $A$, the
positive square on the left of (3) acts by
$I_{a'+1}(\beta)/I_{a+1}(\beta)$ on this block by
[the convolution eigenvalues (1)](../wilson_signed_electric_flux/README.md).
Here $I_n$ is the modified Bessel function. We use the inequality
$$
          \frac{I_{a'+1}(\beta)}{I_{a+1}(\beta)}
                   \ge 1-\frac{2}{\beta}H_e                         \tag{4}
$$
on every allowed block.

For $p=2$ this is [transport (7)](wilson_static_transport_dec19.md),
or directly the recurrence for changes by two using
$0<I_{n+1}/I_n<1$ for integers $n\ge0$. This last inequality
follows from the positive power series and the adjacent bound
in [kinetic (2)](wilson_forest_kinetic_dec19.md), or the
differential equation below at a first crossing of one.
For $p=1$ put $n=a+1\ge1$, $r=I_{n+1}/I_n$ and $z=n+1/2$.
The derivative recurrence gives
$$
 r'=1-r^2-2zr/\beta,\qquad
 \left.(1-r^2-2zr/\beta)\right|_{r=1-z/\beta}
                         =z^2/\beta^2>z/\beta^2 .
$$
Starting at $\beta=z$ with $r>0$, comparison gives
$r\ge 1-z/\beta$ for all $\beta>0$, including the trivial
range $\beta<z$. Also $I_{n-1}/I_n=r+2n/\beta\ge
1+(n-1/2)/\beta$. These are exactly (4) for the two changes.
At $a=0$ only the raising term is used.

## 3. The Gauss sum and its iteration

The Fock generator $J_{\rm F}(x)$ has spin at most two.
The two spin components each have three adjoint modes,
whose exterior degrees have spins $0,1,1,0$.
On input singlets the six link generators sum to
$-J_x-J_{\rm F}(x)$. Since link and static generators commute,
(2) gives on that space
$$
 \begin{aligned}
 \sum_{e:\,x\to y\ {\rm bonds}} A^\dagger H_e A
 &=\frac{3p(p+2)}2-\frac{2p}{k}
      \left[\frac{k(k+2)}4+J_{\rm F}(x)\cdot J_x\right]\\
 &\le\frac p2\left(3p+8-k+\frac8k\right)
   \le-\frac{k}{72}\qquad(k\ge L_p).
 \end{aligned}                                                       \tag{5}
$$
The least scalar product with spin $s\le2$ is
$-\min(k/2,s)(\max(k/2,s)+1)\ge-2(k/2+1)$ by the coupled
Casimir. The last inequality follows at $12,15$ respectively
and after division by $k$ the upper bound decreases.

Average (3) over all six edges, insert (4)–(5) and use
convexity of the $M$-th power. The result, also valid when
the input trace vanishes, is
$$
 \boxed{\displaystyle
 q_k^M Z_l^{\rm stat}
   \le\frac16\sum_{e:\,x\to y\ {\rm bonds}}
        \sum_{l'\in\mathcal C_e(l)\ {\rm lists}}Z_{l'}^{\rm stat}
              \qquad(k=l_x\ge L_p).}                              \tag{6}
$$
For the weighted sum over the event in (1) one has
$d_l/d_{l'}\le(p+1)^2$ since each of the two labels changes
by at most $p$. At fixed edge each output has at most $p+1$
preimages, since its old label at $x$ is fixed and its old
label at $y$ belongs to the inverse spin product. All the
output lists satisfy the same exterior event and restrictions.
Thus the probability at height $u$ is at most
$(p+1)^3q_u^{-M}$ times that at height $u-p$. This proves
(1). The argument works as well with the dimension omitted.
For a set of sites with no nearest-neighbor pair the bounds
(1) multiply, by taking as exterior event the preceding
thresholds one at a time.

## 4. The complete trace with a weight on every large spin

Let $\mathcal L$ denote any of the restrictions of §1
**before** imposing the exterior event. Write
$\Phi_p(l)=\sum_{x\ {\rm sites}}\Phi_p(l_x)$ when the argument
is a list. With either $a_l=d_l$ or $a_l=1$, put
$$
              \delta=(p+1)^3 N^3 q_{L_p}^{-M/2} .
$$
For $\delta<1$ we prove
$$
 \boxed{\displaystyle
 \sum_{\substack{l\in\mathcal L\\\max l_x\ge L_p}}
     a_l e^{M\Phi_p(l)/4}Z_l^{\rm stat}
 \le\frac{\delta}{1-\delta}
 \sum_{\substack{l\in\mathcal L\\\max l_x<L_p}}a_l Z_l^{\rm stat}.}    \tag{7}
$$
For each input in the left sum choose the first maximizing site
in a fixed ordering. With $k=l_x$, every output in (6) has
$$
           \Phi_p(l)-\Phi_p(l')\le 2\log q_k .
$$
Indeed a decrease at either endpoint drops at most $p$ summands
of size at most $(\log q_k)/p$ at that endpoint. An increase
does not need an estimate. Multiply (6) by
$a_l e^{M\Phi_p(l)/4}q_k^{-M}$ and sum. Counting as in §3
and now summing the possible choices of maximizing site
bounds the result by $\delta$ times the sum over all lists with
the same exponential weight. First impose a finite total cap
$D$. Move the high part to the left, then take increasing caps
by positivity. This proves (7), including convergence without
an imposed cap.

For example the Fourier series $Z(g)$ of prescribed temporal
holonomies in [the static sum (1)](wilson_twist_charge_dec20.md)
has, uniformly in the entire array $g$, error at most
$\delta/(1-\delta)$ times the **retained value at identity**
on dropping all lists with some label above 11. Use
$|\chi_l(g)|\le d_l$ in (7) with $p=1$. Projecting on any
fixed parity pattern instead uses 14 with $p=2$.
For the positive density matrix of the full trace its
compression to the retained labels, renormalized by its own
trace, has trace distance in norm $\|\cdot\|_1$ at most
$2\delta$, by the two orthogonal blocks. The same statement
holds after any of the indicated list restrictions of positive
mass. These estimates compare to the full or indicated
restricted trace. The neutral constraint on **each** neighbor
of $x$ is not an allowed exterior event in (1). In particular
(7) alone cannot replace the retained trace at identity by
the original neutral thermal partition.

[Exact checks](check_wilson_static_sectors_dec20.py) test the
symmetric tensor projection, electric Casimirs, Bessel bounds,
spin products, multiplicity, restrictions and weighted sums.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
