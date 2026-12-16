# A contact bound of order eight suffices at every terminal degree

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. Actual low spectral subspaces

Use the [massless terminal hierarchy (1)–(5)](separated_soft_source_hierarchy.md)
**b967e1bfda787018888832c17bb6abfa2cb82447**,
[the Gram bound (1)–(6)](overlap_terminal_distances_dec15.md)
**139cce8ec0e65a66606bf5243763abcfa37a5f0c**
at **fc4338c7aa4071ddbacb08315db08954652b09f3**,
[the one-site resolvent bound §1](overlap_site_occupation_dec15.md)
**43475010d3e27577eb832d650250ca49ed5f954b**
and [the original Wilson forms (2)–(3)](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**.
Take $N=32b$, $b=3^j\ge3$, and the original thermal
adjoint half overlap $D$ with smooth gauge collar and
positive Majorana exponent. Fix the physical singular
threshold $M>0$ in the hierarchy. Take $N\ge16M$.
For **any** paired isometric inclusion $E$ into the
spectral subspace $|D|\le M/N$, including both chiralities
and the full kernel, a unit column $z$ in its range satisfies

$$
 \begin{aligned}
 \langle z,Lz\rangle
 &\le 1-1/\sqrt2+14 M^2/N^2
   \le 293/1000+14/256,\\
 \|z(x)\|^2
 &\le \frac{157}{500}
       \left(\frac{293}{1000}+\frac{14}{256}+\frac1{32}\right)
       <\frac18 .
 \end{aligned}
$$

Here $L$ is the covariant Laplacian given by the sum of
$1-(T_i+T_i^*)/2$ over the four shifts with seam.
Use $L=2DSD^*+1-(S+X)/2$ with the right and left
Wilson moduli $1/\sqrt2\le S,X\le7$, normality and
the diagonal bound for $(L+1/32)^{-1}$.
For the site projection $P_x$, half the complex trace
of $E^*P_x E$ is less than $6/8$ by the six available
quaternionic lines per site. The Gram bound therefore
applies without a gauge exception.

For the ordered position law of $E$ let $X_i$ denote
the physical position of label $i$. The site counts
have generating polynomial
$\det_{\mathbb H}(\sum_{x\ {\rm sites}}z_x E^*P_xE)$
in the site variables $z_x$, with $\det_{\mathbb H}$
the positive complex determinant square root on
nonnegative inputs. Labels are ordered uniformly.
For $n\ge2$ quaternionic columns, use the shortest
squared chord $\delta$ and the weight $\Psi_n$ of
the Gram bound (2). In particular

$$
 \begin{aligned}
 \delta&=\min_{i<j}\sum_{\ell\ {\rm axes}}
               (2-2\cos(2\pi(X_i-X_j)_\ell)),\\
 \det_{\mathbb H}(E^*Q_b^*Q_bE)
     &\le C_n\mathbb E_E\Psi_n
      \le C_n\mathbb E_E\min(1,\delta^4) .                            \tag{1}
 \end{aligned}
$$

The physical average $Q_b$ carries the original
transports and $b^{-2}$ per site. All position tests
on the right vanish at **every** pair coincidence.

## 2. The positive measures to be tested

Keep the notation $d$ of the terminal hierarchy for
the **complex** dimension of the actual kernel.
The index and paired degeneracies imply $4\mid d$.
The complex terminal rank is $r=12\cdot32^4$ and the
strength $x_b=2/(b+1)$. For nonnegative integers $m$
with $2\le n=d/2+2m\le r/2$, introduce the following
positive measure on $n$ ordered positions. Its value
on a test $F$ is

$$
 \begin{aligned}
 \mu_{N,d,m}(F)
    &=\frac{x_b^n}{Z_0}\int_{\dim_{\mathbb C}\ker D=d}
          \sum_{\substack{|I|=|J|=m\\{\rm retained\ chiral\ line\ sets}}}
           p_{\rm red}
           \left(\prod_{i\in I}v_i\right)
           \left(\prod_{j\in J}v_j\right)
                   \mathbb E_{E_{I,J}}F\,d\mu_\beta ,\\
 v_i&=\sqrt{(1-u_i)/u_i},\qquad 0<u_i\le M^2/N^2 .
 \end{aligned}                                                       \tag{2}
$$

Here $d\mu_\beta$ is the gauge weight and $Z_0$ the
original positive massless vacuum integral. The squared
singular value $u_i$ labels a positive fine quartet by
its line index $i$, with repetitions in the spectrum
kept separate. Take $I$ on the plus lines and $J$ on the
minus lines, using the polar identification in the
cited hierarchy. The inclusion $E_{I,J}$ uses the
whole kernel and both sets. The product $p_{\rm red}$
of square roots of all nonzero singular values includes
a factor $u_i$ for each positive quartet below one. If
selected $\ell_i=\mathbf1_{i\in I}+\mathbf1_{i\in J}$
times, that factor becomes
$u_i^{1-\ell_i/2}(1-u_i)^{\ell_i/2}$. No inverse power
remains. The measures are finite at each cutoff.

For basis independence let $E$ now include the whole
kernel and all retained positive lines. Let $P_{\rm soft}$
be the projection on just those positive lines in the
domain of $E$ and $T$ act as one on the kernel and
as $\sqrt{z_\pm v_i}$ on the indicated chiral lines.
At fixed field take

$$
 [z_+^m z_-^m]\ p_{\rm red}\,
 \det_{\mathbb H}\!\left(P_{\rm soft}
             +T E^*\left(\sum_{x\ {\rm sites}}z_xP_x\right)E T\right).
                                                                         \tag{3}
$$

Expanding in the diagonal entries of $P_{\rm soft}$
leaves all kernel lines and the selected positive lines,
with one factor $z_\pm v_i$ per retained row of the
remaining principal determinant. This is the diagonal
shift identity of (4) in the hierarchy, now keeping every
site argument. Equation (3) is the full count polynomial
of the inner sum in (2), invariant under rotations in
each degenerate chiral eigenspace. Uniform ordering
recovers all tests. There is no factorial multiplying
(2). For example, at $m=0$ restricted to kernels of a
single chirality, (2) equals $x_b^n Z_N(F)/n!$ by
[the ordered chiral normalization (1)](overlap_chiral_collision_dec15.md)
**2707f9c1a667840613584bb2a4e78e625a6f18bc**.

## 3. The complete terminal algebra

Write $C$ for the charge matrix and $c_b=(1-b^{-1})/2$.
Use the [original terminal density and word bound](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**,

$$
 T_b=c_b^{r/2}\operatorname{Pf}\!\left(
              C[D+(bc_b)^{-1}Q_b^*Q_b]\right).
$$

For a constant independent of $N$ and the gauge field,

$$
 \boxed{\displaystyle
 \frac{\int T_b\,d\mu_\beta}{Z_0}
 \le C_{M,r}\left(1+
   \sum_{\substack{4\mid d,\ m\ge0\\2\le n=d/2+2m\le r/2\\
                          {\rm kernel\ dimensions\ and\ pole\ degrees}}}
          \mu_{N,d,m}(\Psi_n)\right) .}                               \tag{4}
$$

Indeed, in (1) of the hierarchy the omission of the higher
positive modes costs at most $e^{64r/M}$ by singular
value variation on the projected terminal complement.
The exact kernel stays in the formula. With $K_{+-}$
the retained plus-from-minus inverse on that complement,
the physical determinant is the product of the kernel
Gram volume and $\det_{\mathbb H}(1+x_b^2K_{+-}^*K_{+-})$.
For degree $x_b^{2m}$ use the two Gram factors of
the hierarchy (2) for the chiral maps with weights
$\sqrt{v_i}$. Expanding them selects $I,J$ separately.
The kernel Gram factor times the two projected Gram
factors is exactly the enlarged Gram volume in (1)
by the Schur complement. This gives the weights in
(2), including $x_b^{d/2}$ from the kernel. If the
kernel loses rank after physical projection the
original density and all enlarged volumes vanish.
The only term with $n=0$ is the original vacuum on
invertible fields. The factor $[(1+b^{-1})/2]^{r/2}$
is at most one. Apply (1) and sum the finitely many
degrees. This proves (4).

Consequently one sufficient estimate for **all**
normalized coordinate words at this fixed resolution,
uniformly against gauge spectators with supremum norm
at most one, is the following. For each indicated $d,m$,
let $\Delta$ be the union of the pair diagonals of the
$n$ positions. Require a constant independent of $N$
with

$$
 |\mu_{N,d,m}(F)|\le C_{d,m,M}\|F\|_{C^8}
       \qquad (\operatorname{supp}F\cap\Delta=\varnothing) .          \tag{5}
$$

Here $F$ is smooth and the norm takes the maximum
supremum of all coordinate derivatives through order
eight including the function itself. By
[the contact order criterion (1)](overlap_contact_order_dec15.md)
**3bd3d50b539c55505c5c7c193ddf363a65a65d8a**,
(5) is equivalent to boundedness of
$\mu_{N,d,m}(\delta^4)$, which suffices in (4).
For a terminal coordinate subset of size $k$, the
original unnormalized coefficient is bounded in modulus
by $2^k c_b^{(k-r)/2}T_b$ fieldwise. This proves the
claim. Fixed physical test rows are included by
finite-dimensional expansion.

The derivative order in (5) is independent of both
the number of kernel modes and the degree of the
terminal inverse. Any one coincident pair removes the
whole tuple from this sufficient test. The criterion
uses spectrally selected measures and the positive
majorization that separates $I,J$. A converse for the
physical words would have to account for interference.
The interacting estimates in (4) or (5) and bounds at
increasing terminal resolution remain open.

[Exact checks](check_overlap_terminal_contacts_dec15.py)
test the site bound, count polynomial, line choices,
kernel saturation and positive comparison of degrees.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
