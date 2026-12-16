# Two-sided comparison with the low overlap inverse in the original position measures

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. Keeping the actual low minor

Take the complete adjoint half overlap $D$, charge $C$,
positive Majorana exponent, thermal spin seam, periodic
space and gauge links, smooth collar measure $d\mu_\beta$,
$N=32b$, $b=3^i\ge3$, $V=N^4$, $\beta/\log N$ in a
fixed compact positive interval. In
[smooth bands (1)–(5)](overlap_smooth_bands_dec16.md)
**20b7ed7acf19129e967b35f7363a7f9819d4df56** at
**aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd**, keep
$x_b=2/(b+1)$ and $K=D^+-(1-EE^*)$ with $E$
the full kernel inclusion and $D^+$ the inverse
on the complement extended by zero.
Use $K_{\le d}=\phi(\Gamma D/d)K$, with chirality
$\Gamma$, the smooth even cutoff there, $1/N\le d\le1$,
and $K_{\le1}=K$. This cuts the positive inverse
only. In both readings below the same reduced factor
$p_{\rm red}=\prod_{v_l>0}v_l$ uses **all** positive
squared singular values $v_l$ once per quartet.

Fix $k_+,k_-$, put $k=k_++k_-$ and use ordered fine
coordinate line lists $I,J$ of those chiralities.
Write $h_\pm$ for the quaternionic kernel dimensions.
Use [the augmented minor (1)–(3)](overlap_soft_minors_dec16.md)
**c014c05ed04e5cba4fb18c4f936c62149c9d189c**.
For nonrepeated lines with $k_+-h_+=k_--h_-=m\ge0$
let

$$
 B_d(I,J)=p_{\rm red}
   \left|\det_{\mathbb C}T((K_{\le d})_{+-};I,J)\right|.
$$

Here $T$ uses the entire two kernel inclusions, with
the original minus sign on the lower left.
Use zero outside the selection rule or at a repeated
identical line. The empty reading is the vacuum Pfaffian
$p_0$ for every $d$. In particular $B_1$ is the original
undivided reading with factor $\lambda^TCP_i\lambda/2-1$
for the projection $P_i$ on each selected line.
No eigenvector of a degenerate positive quartet is
chosen in either operator. The low reading is a
comparison quantity.

For the tuple of sites of $I,J$ use the tree weight
$w_{N,L}$ of smooth bands §4, one on at most one
label. A pair at one site keeps its mesh chord.
With the massless gauge integral $Z_0=\int p_0\,d\mu_\beta$ put

$$
 \begin{aligned}
 M_{k_+,k_-}(d)&=\frac{x_b^k}{Z_0}
   \int\sum_{I,J\ {\rm lists}} w_{N,L}\, B_d(I,J)\,d\mu_\beta ,\\
 E_{k_+,k_-}(d)^2&=\frac{x_b^k}{Z_0}
   \int\sum_{I,J\ {\rm lists}} w_{N,L}
        \left|\sqrt{B_1(I,J)}-\sqrt{B_d(I,J)}\right|^2\,d\mu_\beta .
 \end{aligned}                                                       \tag{1}
$$

The letter $M$ with two count indices denotes a
position integral. For $L(s)=1+s$ and $d=1$ this
is exactly $\mu_N(w_N)$ in
[tree moments (1)–(6)](overlap_tree_moments_dec15.md)
**7fd558e7fbb2558c5ee66525e2478a86408f71f9**.
Write $u_0=\sqrt{\log\beta/\beta}$,
$\sigma=1/[\beta(\log\beta)^2]$ and

$$
         \epsilon=\frac{L(\log(Nd))}{Nd}
                              \left(1+\frac{u_0^2}{d^2}\right).
$$

For **either** $d'=1$ or $d'=d$, uniformly in $d,L$
as in smooth bands, at each fixed pair of counts,

$$
 \boxed{\displaystyle
 E_{k_+,k_-}(d)\le C_{k,\phi}
  \sum_{\substack{1\le p\le\min(k_+,k_-)\\{\rm matching\ sizes}}}
       \epsilon^p\,\sqrt{M_{k_+-p,k_--p}(d')}
           +C_k e^{-V\sigma/4}.}                                    \tag{2}
$$

For one chirality alone the error is identically zero.
At $k_+=k_-=1$ the only lower moment is $M_{0,0}=1$.
Thus the error estimate in that sector is unconditional,
even if the mixed moment itself is unbounded.

## 2. The empty matching cancels

Let $A$ be the plus-from-minus block of $K-K_{\le d}$.
At a fixed field and fixed lists the following estimate
holds with the same choice of $d'$ as in (2),

$$
 \begin{aligned}
 \left|\sqrt{B_1(I,J)}-\sqrt{B_d(I,J)}\right|
  \le\sum_{\substack{\mathcal M\ne\varnothing\\{\rm matchings}}}
    \left(\prod_{(i,j)\in\mathcal M}|A_{ij}|\right)
           \sqrt{B_{d'}(I_{\mathcal M},J_{\mathcal M})}.             \tag{3}
 \end{aligned}
$$

The sum uses matchings of distinct slots of opposite
chirality. The subscript removes the matched slots,
and $|\cdot|$ on a single quaternion denotes its norm.
It suffices to prove (3) for distinct lines and
balanced counts. Replace the left columns of $T$
one at a time starting from the matrix at $d'$.
For each change apply the reverse triangle inequality
for the square root of the absolute complex determinant
with the other columns fixed, proved by orthogonal
projection as in mixed minors §3. The new bound has
one column equal to a difference with zero kernel
rows. Expand each previously changed column into the
starting column and its difference, using subadditivity.
Each nonempty set of changed columns occurs once at
the step of its last member. Expand the difference
columns along individual upper entries as there.
Repeated upper rows give zero and the remaining
minor is exactly the indicated starting minor.
The sign of the difference is immaterial for either
starting matrix. Multiplication by $\sqrt{p_{\rm red}}$
proves (3).

For a matching of size $p$ keep **also** a minimizing
tree of all the unmatched slots. Its union with the
matching is a forest. Complete it to a tree using
weights at most one. This gives

$$
        w_{N,L}(I,J)
        \le w_{N,L}(I_{\mathcal M},J_{\mathcal M})
                      \prod_{(i,j)\in\mathcal M}w_L(t_{ij}).          \tag{4}
$$

This argument works for the empty unmatched list.
Square (3) with the finite number of matchings as
Cauchy–Schwarz constant, apply (4), and extend each
matched pair to all fine lines independently. Keep
the distinctness restriction in the remaining minor.
For each pair the sum costs

$$
 x_b^2\sum_{i,j\ {\rm opposite\ lines}}w_L(t_{ij})|A_{ij}|^2
      \le H_L(K-K_{\le d}) .
$$

Here the plus line is first, and one squared quaternion
norm is half its complex Hilbert–Schmidt square. By
smooth bands (2) this is at most $C_\phi\epsilon^2$
on the common event. The remaining powers of $x_b$
and the ordered lists give precisely the lower moment
of (1) after integrating, since it may be extended to
all fields by positivity. Taking square roots proves
the sum in (2) on that event.

## 3. The exceptional contribution

Off the common event use twice the sum of the two
readings to bound the squared difference and discard
$w_{N,L}\le1$. The fieldwise **unordered** sum of either
reading at balanced counts is bounded by

$$
      p_{\rm red}\,
        e_m\left(\left(\frac{1-v_l}{v_l}\right)_{v_l>0}\right)
           =p_k ,
$$

where $e_m$ is the elementary symmetric sum of degree
$m$ and $p_k$ is the degree $k$ coefficient of
$\operatorname{Pf}(C[D+u(1-D)])$ in $u$. In fact
the summed minor identity (1) of mixed minors uses
the squared quaternionic singular values of the
off-diagonal block. By [weighted marks §2](overlap_weighted_marks_dec16.md)
**987b5b12a2dbaf658d1f35061965bf92008011e0**
there is one possible value per positive quartet.
The smooth cutoff multiplies each by a number in
$[0,1]$. The forced degree is $h_++h_-$ and
$k=h_++h_-+2m$, proving the equality on the right.
Off balance the bound by $p_k$ still holds by
nonnegativity. The ordered lists cost $k_+!k_-!$.

Multiply by $x_b^k$ and dominate this one term by
the entire positive mass polynomial at $u=x_b$.
By [weighted tail §§2–3](overlap_weighted_tail_dec16.md)
**8e318cdd64ab406c5373b8433e192205900c0f6f**
the integral of that polynomial on the complement
in vacuum units is at most $e^{-V\sigma/2}$.
Taking square roots completes (2).

## 4. Absolute and relative errors

For each pair of counts, the reverse triangle
inequality bounds the difference of the two square
roots of $M$ by $E$. For a test depending also on
the gauge field and on all slot labels, with modulus
at most $w_{N,L}$, the absolute change in the
normalized reading is at most

$$
 E_{k_+,k_-}(d)\left(
             \sqrt{M_{k_+,k_-}(1)}+\sqrt{M_{k_+,k_-}(d)}\right).       \tag{5}
$$

This follows before any marginalization by factoring
the difference of squares and applying Cauchy–Schwarz.
In particular (5) bounds the sum of absolute changes
of the weighted position masses.

Fix a finite collection of pairs of counts containing
$(0,0)$ and closed under subtracting one from each
positive count when both are positive. For $d'=1,d$
let $R(d')$ be the maximum of $\sqrt{M_{k_+,k_-}(d')}$
over the collection. It is at least one. If $\epsilon\le1$,
(2) gives, with a constant depending on the collection
and $\phi$,

$$
   |R(1)-R(d)|\le
       C(\epsilon+e^{-V\sigma/4})\min(R(1),R(d)).                     \tag{6}
$$

The inequality uses both choices of $d'$ separately.
With $\epsilon$ only bounded the same proof gives
a bounded ratio in both directions, by keeping the
finite sum of powers. Thus boundedness is equivalent
on the two sides. If $\epsilon\to0$ the ratio tends
to one even without boundedness. With boundedness
the absolute changes in (5) then tend to zero.

For the original $L(s)=1+s$, take
$d=L_N N^{-1/3}(\log\beta)^{1/3}\le1$ with $L_N\ge1$.
Then

$$
 \epsilon\le C\left[
    \frac{1+\log N}{L_N N^{2/3}(\log\beta)^{1/3}}+L_N^{-3}\right].
$$

For the varying spatial test
$L(s)=1+\min(s,a+|s-\log(Nd)|)$ of smooth bands §4,
take instead $d=L_N N^{-1/3}u_0^{2/3}\le1$. Then

$$
 \epsilon\le(1+a)\left[
              \frac1{L_N N^{2/3}u_0^{2/3}}+L_N^{-3}\right].
$$

These choices obey $Nd\ge1$ eventually. With $a=0$
and $L_N=1$ the second cutoff already gives a
bounded comparison at a smaller scale. Taking
$L_N\to\infty$ and $a=L_N$ gives vanishing relative
error and a uniformly small limiting inverse tail
as the shortest allowed chord decreases to zero,
by (5) of smooth bands.

In both cases a bound on the low moments at all
counts through the terminal algebra suffices for
the full fixed-resolution word bound by tree
moments (2), (4), (7) and smooth bands (5).
Equivalence in (6) is for the **weighted position**
test. No converse from bounded terminal words to
these moments, or estimate of the remaining coherent
low readings, is claimed.

[Exact diagnostics](check_overlap_coherent_cutoff_dec16.py)
test the two starting directions, cancellation of
the empty matching, inclusion of the unmatched
tree, zero sectors and lower-order recursion.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
