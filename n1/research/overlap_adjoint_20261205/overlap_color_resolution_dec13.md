# An exact resolution of the local color identity with small hopping cost

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. Statement

Work on the common event of
[binary averages (1)–(6)](overlap_binary_averages_dec13.md)
**2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f**. Thus $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ lies in a fixed compact positive interval
and $u_0=\sqrt{\log\beta/\beta}$. Keep the thermal
adjoint overlap with the smooth gauge collar, positive
Majorana exponent, periodic links and spatial spin and
antiperiodic time. The construction is for color alone.

For each site $x$ we construct a real three-row matrix
$F(x)$, with columns in a common set of copies of
three-dimensional color. Write $O(x,x')$ for adjoint
transport from a neighboring site $x'$ to $x$.
With $\langle\cdot\rangle$ the site mean, we have

$$
 \boxed{\begin{aligned}
  F(x)F(x)^\dagger &=1_3\qquad\text{at every site},\\
  \left\langle\sum_{x'\ {\rm neighbor\ of}\ x}
       \|O(x,x')F(x')-F(x)\|_{\rm HS}^2\right\rangle
     &\le C u_0^2 .
 \end{aligned}}                                                       \tag{1}
$$

The first equality is exact even off the event. Tensoring
by spin identity defines a multiplication operator,
also written $F$, from the copies of the free spin-color
lattice space into the original space with $FF^\dagger=1$.
Such a map is called a coisometry. The temporal seam acts
on spinors on both sides in precisely the same way.
These copies serve only for comparison of operators on
the full physical space. In particular no physical
terminal row is replaced by $F$.

## 2. Normalizing a row only at controlled loss

Use $h_j=2^j$ with $h_J\le1/u_0<2h_J$, $H$ as in
binary averages and $e_j=h_j(1+h_j/H)/\sqrt\beta$.
Take the row of binary averages for each length $h_j$
and call it $B_j(x)$. Write

$$
       E_j(x)=\operatorname{tr}(1-B_j(x)B_j(x)^\dagger),
       \qquad
       b_j(x,x')=\|O(x,x')B_j(x')-B_j(x)\|_{\rm HS}.
$$

From binary averages (2), also for reversed bonds by
translation and orthogonality,

$$
      0\le B_j B_j^\dagger\le1,\qquad
      \langle E_j^2\rangle\le C e_j^4,\qquad
      \langle b_j(x,x')^4\rangle\le C h_j^{-4}.                     \tag{2}
$$

The last mean is for a fixed neighbor direction.
Let $\theta(s)$ be zero for $s\le1/4$, increase linearly
to $\pi/2$ at $s=1/2$ and stay there. Put
$c_j(x)=\cos\theta(E_j(x))$, $s_j(x)=\sin\theta(E_j(x))$.
When $c_j(x)>0$, take

$$
              U_j(x)=(B_j(x)B_j(x)^\dagger)^{-1/2} B_j(x).
$$

Every eigenvalue in the inverse square root is above
$1/2$ because each deficit is nonnegative and their
sum is below $1/2$. Then $U_j(x)U_j(x)^\dagger=1_3$.
Where $c_j=0$, take any fixed three orthonormal rows
of this width for $U_j$; the resulting product $c_j U_j$
is independent of the choice.

For any neighbors, omitting $j$ and using primes at $x'$,

$$
     \|c U-O c' U'\|_{\rm HS}^2+3(s-s')^2\le C b_j(x,x')^2 .        \tag{3}
$$

Indeed $|E-E'|\le2\sqrt3\, b_j$ by the row norms.
The differences in both scalar coefficients are thus
bounded by $C b_j$. This suffices if one cosine is zero.
Otherwise compare $B$ with $O B'$ directly. The two
row squares differ in operator norm by at most $2 b_j$.
For positive matrices $X,Y\ge1/2$, their inverse square
roots differ by at most $C\|X-Y\|$ in operator norm.
To see this, subtract the two integrals

$$
 X^{-1/2}=\frac2\pi\int_0^\infty (X+t^2)^{-1}\,dt
$$

using the resolvent identity and integrate
$(1/2+t^2)^{-2}$. Since normalization commutes with
the left orthogonal rotation, this proves (3).

## 3. Combining the rows

Take a starting row $F_{-1}(x)$ equal to the identity
in the copy labeled by $x$, zero in other copies. It
has row square identity and squared difference at most
twelve on each bond. Recursively concatenate on disjoint
columns,

$$
              F_j(x)=\big[\,c_j(x)U_j(x),\ s_j(x)F_{j-1}(x)\,\big],
                 \qquad F(x)=F_J(x).
$$

The row square identity follows by induction at every
field. Let $a_j=\|F_j(x)-O F_j(x')\|_{\rm HS}^2$ on this
bond. Both lower rows have squared norm three, so

$$
 \begin{aligned}
    \|s F_{j-1}(x)-s' O F_{j-1}(x')\|_{\rm HS}^2
          &=3(s-s')^2+s s' a_{j-1},\\
    a_j&\le C b_j^2+s_j(x)s_j(x') a_{j-1}.
 \end{aligned}                                                       \tag{4}
$$

In particular there is no constant greater than one on
the recursive term. On iterating, every $b_j^2$ with
$j<J$ carries a product at most
$\mathbf1_{\{E_{j+1}(x)>1/4\}}$. By (2), Cauchy–Schwarz
and the bound on the starting row,

$$
 \begin{aligned}
 \langle a_J\rangle
  &\le C h_J^{-2}+C e_0^4+
        C\sum_{\substack{0\le j<J\\{\rm levels}}}
            h_j^{-2}\langle\mathbf1_{\{E_{j+1}>1/4\}}\rangle^{1/2}\\
  &\le C\left[h_J^{-2}+e_0^4+
                  \sum_{\substack{0\le j<J\\{\rm levels}}}
                         h_j^{-2} e_{j+1}^2\right]\\
  &\le C'\left[h_J^{-2}+\frac{1+J+h_J^2/H^2}{\beta}\right]
   \le C''u_0^2.
 \end{aligned}
$$

Here $J\le C\log\beta$ and $h_J^2/H^2\le C\log\beta$.
Sum over the eight bonds in (1). The simultaneous
rectangle event suffices for all lengths. No estimate
uses independence between neighboring sites or levels.

## 4. Quadratic cancellation in a color trace

For any path of $l$ fixed signed coordinate steps,
write $x'$ for its endpoint from $x$ and $P$ for
the ordered adjoint transport back to $x$. The rows
are real, so for the trace on three colors,

$$
 \boxed{\displaystyle
 \operatorname{tr}\!\left[P F(x')F(x)^\dagger-1_3\right]
             =-\tfrac12\|P F(x')-F(x)\|_{\rm HS}^2.}                \tag{5}
$$

Indeed the two squared row norms are exactly three.
The site average of the absolute value on the left is
at most $C\min(1,l^2 u_0^2)$ by telescoping, then
Cauchy–Schwarz and translation in the site mean at
each step. In particular one power of a hopping error
in a color trace costs the **square** of its typical norm.
For a general matrix spectator one still has only the
linear bound from (1) by this argument.

[Exact checks](check_overlap_color_resolution_dec13.py)
test concatenation with singular rows, propagation of
the bond error, color trace cancellation and the
expectation bound with dependent losses.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
