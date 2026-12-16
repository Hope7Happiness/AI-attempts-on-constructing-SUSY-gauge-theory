# A spatial estimate for deleting smooth bands of the overlap inverse

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. The operator and the spatial test

Use [the paired decomposition](overlap_centered_minors_dec15.md)
**33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c**
and [the third commutator bound (4)](overlap_screened_pair_dec16.md)
**3bbc73f30fe14bd68c73f4147922c7fe9e826f87**.
Keep the full massless adjoint half overlap $D$, thermal
seam, periodic space and gauge links, smooth collar,
positive Majorana exponent, $N=32b$, $b=3^i\ge3$,
$V=N^4$, $x_b=2/(b+1)$. For spin chirality $\Gamma$
write $A=\Gamma D$, so $A=A^*$ and $A^2=D^*D$.
Use $D^+$ for the inverse on the kernel complement
extended by zero, $E$ for the whole kernel inclusion,
and $K=D^+-(1-EE^*)$. For an even real smooth function
$\phi$ equal to one on $[-1,1]$, zero off $(-2,2)$
and with $0\le\phi\le1$, set

$$
 K_{\le d}=\phi(A/d)K,\qquad N^{-1}\le d\le1.
$$

Evenness makes this a function of $D^*D$ times $K$.
It preserves pairing and skew adjointness, reverses
chirality and leaves both kernels unchanged as null
subspaces. It agrees with $K$ through singular value
$d$ and vanishes from $2d$ on. This changes only the
inverse in a comparison, never the Pfaffian weight.

Use the clipped chord $t_{12}$ of
[chord differences (2)–(3)](overlap_chord_differences_dec16.md)
**4b880b08dc092981c91a07ef54db2cf03cd2b74a** between
physical grid sites $X,Y$, including $t_{12}=1/N$
at equality. Let $L$ on $[0,\infty)$ satisfy
$L(0)=1$, $L\ge1$, $|L(s)-L(t)|\le|s-t|$. Put

$$
 w_L(t)=t^4 L(\log(1/t))^2,\qquad
 H_L(B)=x_b^2\sum_{X,Y\ {\rm sites}}
              w_L(t_{12})\|B(X,Y)\|_{\rm HS}^2 .
$$

The Hilbert–Schmidt norm uses all complex coordinates.
The weight increases to one because
$L(s+h)/L(s)\le1+h\le e^h$ for $h\ge0$.
The original tree calculation uses $L(s)=1+s$.

Write $n(t)$ for the complex rank of the projection
onto $0<|A|\le t$. At every field,

$$
 \boxed{\displaystyle
 \sqrt{H_L(K-K_{\le d})}
 \le C_\phi\sum_{\substack{q\ge0,\ 2^qd<1\\{\rm dyadic\ bands}}}
       \frac{\sqrt{n(4\cdot2^qd)}}{(N2^qd)^3}
                         L(\log(N2^qd)).}                            \tag{1}
$$

In particular, on the common event of
[weighted tail §2](overlap_weighted_tail_dec16.md)
**8e318cdd64ab406c5373b8433e192205900c0f6f** at
**7ad78757416aab1bef61e70e8a5f9e8f73ad4437**
for $\beta/\log N$ in a fixed compact positive interval
and $u_0=\sqrt{\log\beta/\beta}$,

$$
 \boxed{\displaystyle
 \sqrt{H_L(K-K_{\le d})}
 \le C_\phi\frac{L(\log(Nd))}{N d}
                  \left(1+\frac{u_0^2}{d^2}\right).}                 \tag{2}
$$

Indeed $n(4t)\le C V(t^4+u_0^4)$ there, counting four
complex coordinates per quartet, and
$L(\log(N2^q d))\le (1+q\log2)L(\log(Nd))$.
The sums with factors $2^{-q}$ and $2^{-3q}$ converge.

## 2. One smooth band

For $t=2^q d<1$ put $f(s)=\phi(s/2)-\phi(s)$,
$g(s)=f(s)/s$ extended by zero at zero.
Using $D^+=A^+\Gamma$ and $f(0)=0$ gives the band

$$
 B_t=f(A/t)K=t^{-1}g(A/t)\Gamma-f(A/t).
$$

Both scalar functions are smooth with support in
$1\le|s|\le4$. In particular $\|B_t\|\le C_\phi/t$
and $\operatorname{rank} B_t\le n(4t)$. Telescoping
over $2^qd<1$ gives $K-K_{\le d}$ since $\|A\|\le1$.
For $d=1$ the sum is empty.

For a lattice axis $\ell$ and $0\le j\le\lfloor\log_2(N/2)\rfloor$
let $U$ multiply at $X$ by $\exp(2\pi\mathrm i\,2^j X_\ell)$.
Use $\partial T=UT-TU$ and $m_j=2^j/N$. Equation
(4) of the screened pair gives $\|\partial^a A\|\le C_a m_j^a$
for $1\le a\le3$ since $U$ commutes with $\Gamma$.
For $F=f,g$ Fourier inversion gives

$$
 \|\partial^3 F(A/t)\|\le C_\phi (m_j/t)^3 .
$$

Here is the operator bound explicitly. Commute
$\exp(\mathrm i u A/t)$ once by integrating the
derivative of
$\exp(\mathrm i(1-s)u A/t)\,U\,\exp(\mathrm i s u A/t)$
over $0\le s\le1$. This inserts
$\mathrm i(u/t)\partial A$ between unitaries.
Repeat the product rule twice. A term with $p$ insertions
has differentiated orders summing to three and norm at
most $C m_j^3 |u/t|^p$, $1\le p\le3$, since all time
fractions have modulus at most one. The Fourier transforms
have finite absolute moments through three by integration
by parts. Use $t\le1$ to get the claimed bound.

The third commutator is a linear combination of the
four matrices $U^a B_t U^{3-a}$ for $0\le a\le3$.
Its rank is at most $4n(4t)$. Combining the operator
bound and the trivial $8\|B_t\|$ gives

$$
 \|\partial^3 B_t\|_{\rm HS}^2
     \le C_\phi\,n(4t)t^{-2}
                   \min(1,(2^j/(Nt))^6).                            \tag{3}
$$

## 3. The position norm

For any $B$ the following bound uses the same
four axes and levels as in §2,

$$
 \begin{aligned}
 H_L(B)\le C x_b^2\bigg[
    &w_L(1/N)\|B\|_{\rm HS}^2\\
    &+\sum_{\substack{j,\ell\\{\rm levels,\ axes}}}
       2^{-4j}L(j\log2)^2
         \|(\operatorname{ad}_{U_{j,\ell}})^3 B\|_{\rm HS}^2
                   \bigg] .                                        \tag{4}
 \end{aligned}
$$

Here $\operatorname{ad}_{U}$ is the commutator
$\partial$. For distinct sites choose the largest
shortest coordinate distance $a$ and the largest
level with $2^j a\le1/2$. As in chord differences
§2 the sixth power on that axis is at least eight.
The clipped chord is between $a$ and $4\pi a$,
so $|\log(1/t_{12})-j\log2|$ is bounded.
The Lipschitz bound and $L\ge1$ make the ratio
of the two $L$ factors bounded in either direction.
Use the mesh term at equality and sum the pointwise
bound by chord differences (3).

Put $z=Nt\ge1$ for the band in (3). Uniformly in $L$,

$$
 \begin{aligned}
 &N^{-4}L(\log N)^2+
  \sum_{j\ {\rm levels}}2^{-4j}L(j\log2)^2\min(1,(2^j/z)^6)
       \le C z^{-4}L(\log z)^2 .
 \end{aligned}
$$

For the mesh term use $N\ge z$ and monotonicity
of $w_L$. After dividing by $z^{-4}L(\log z)^2$,
at $s=j\log2-\log z$ the summand is bounded by
$(1+|s|)^2\min(e^{2s},e^{-4s})$, summable uniformly
under translations of the grid. Combining (3),
(4), $x_b^2\le64^2/N^2$ and the rank bound for
the mesh term proves

$$
         H_L(B_t)\le C_\phi\,n(4t)(Nt)^{-6}L(\log(Nt))^2 .
$$

The triangle inequality for the weighted
Hilbert–Schmidt norm now proves (1).
No unweighted bound on the low inverse was used.

## 4. Keeping the inverse spatial test integrable

For the ordered product probability $\lambda_N$
on the prescribed terminal cells of
[tree moments (2)–(5)](overlap_tree_moments_dec15.md)
**7fd558e7fbb2558c5ee66525e2478a86408f71f9**
use $w_{N,L}$ for the minimum tree product formed
with $w_L$, one for fewer than two labels. For
$k\ge2$ define $I_L(a)=\int_a^\infty L(s)^{-2}\,ds$.
Then

$$
 \begin{aligned}
 \lambda_N(1/w_{N,L})&\le C_k I_L(0)^{k-1},\\
 \lambda_N(\mathbf1_{\{\min_{i<j}t_{ij}\le\rho\}}/w_{N,L})
       &\le C_k I_L(0)^{k-2} I_L(\log(1/\rho)),
             \qquad 0<\rho\le1 .
 \end{aligned}                                                       \tag{5}
$$

Indeed the conditional probability of $t_{ij}\le u$
given either endpoint is at most $C u^4$. Start
dyadic shells at $u=\rho$ or one and halve it
successively. The inverse expectation on $(u/2,u]$
costs at most $C/L(\log(1/u))^2$, bounded by a
constant times the integral of $L^{-2}$ on that
logarithmic shell by the Lipschitz bound. For the
shortest-edge test use a minimizing tree containing
a shortest edge, sum over possible trees and marked
edges, and integrate leaves inward, as in tree
moments (5).

In addition to $L(s)=1+s$, one can use, for
$c=\log(Nd)$ and $a\ge0$,

$$
        L(s)=1+\min(s,a+|s-c|).
$$

This satisfies all the hypotheses, with $L(c)\le1+a$
and $I_L(t)\le (1+t)^{-1}+2/(1+a)$ by bounding the
maximum of two inverse squares by their sum.
At $a=0$ this removes the logarithm from (2) while
keeping the first bound of (5) uniform. For a moving
center $c\to\infty$ the second bound need not have
a uniformly vanishing tail at $a=0$. Taking $a$
tending to infinity restores that conclusion along
the sequence, with the indicated cost in (2).

[Exact diagnostics](check_overlap_smooth_bands_dec16.py)
test the band telescoping including zero, the
commutator expansion, dyadic cost and varying
inverse tests. The remaining low insertion bounds
in the interacting measure are open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
