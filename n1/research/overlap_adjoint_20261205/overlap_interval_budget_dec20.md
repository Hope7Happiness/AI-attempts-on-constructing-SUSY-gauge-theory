# A telescoping determinant estimate for all interior boundary responses

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use [interval observation (1)–(4)](overlap_interval_observation_dec20.md)
at **b7e4ee796c852cb54cf48a0b9869f94733037bbd**.
Keep the full thermal Hermitian matrix $M=2\Gamma D$ on
$N=32\cdot3^i$, $V=N^4$, with the original one-Majorana law.
Take $T=1+\log N$ and finite total slice cost
$\sum_{j\ {\rm time\ slices}}\log^+(1/\lambda_j)\le C_0 N T$
as in [link §3](overlap_cut_observation_dec19.md). The estimate
in §1 only uses finiteness. It does not require the massless
matrix $M$ to be invertible.

## 1. Use the same real part at every width

For each time interval $I$ of length at least two write $M_I$
for the **principal compression of this same $M$**. Put
$$
 B_I=M_I+\mathrm i F_I,\qquad
 W'_I=T_I^\dagger B_I^{-1}T_I,\qquad
              u_I=\|W'_I\|_{\rm HS}^2 .
$$
Here $F_I=T_I T_I^\dagger$ comes from the reflected double of
$I$, whereas $M_I$ still depends on all exterior links.
The matrix $F_I$ is strictly positive by [link (3)](overlap_cut_observation_dec19.md).
Taking imaginary parts implies invertibility of $B_I$.
The resolvent identity gives
$W'_I-(W'_I)^\dagger=-2\mathrm i(W'_I)^\dagger W'_I$
and $\|W'_I\|\le1$ by the unitarity of $1-2\mathrm iW'_I$.
The latter is identity off a finite-dimensional space.
Below we may always restrict the observation variables to
$\operatorname{ran}T_I^\dagger$, since $T_I$ vanishes on
the orthogonal complement.

There is a fixed integer $d_0\ge1$ such that whenever $Y$
extends $I$ by at least $d_0$ slices on **each** side,
$$
 \boxed{\displaystyle
 \log|\det B_Y|-\log|\det B_I|
        \le C N^3(|Y|-|I|)-u_I/4 .}                                 \tag{1}
$$
Here $|I|$ counts time slices. Choose $d_0$ by interval (3)
so the factor there has norm at most $1/\sqrt2$. Thus
$F_Y$ compressed to $I$ is $T_I E T_I^\dagger$ with
$0\le E\le1/2$. Write $U=1-E$. In the decomposition of
$Y$ into $I$ and the $q=12N^3(|Y|-|I|)$ remaining complex slots,
$$
 B_Y=\begin{pmatrix}
 B_I-\mathrm i T_I U T_I^\dagger&T_I C_1\\
 C_2T_I^\dagger&C_3
 \end{pmatrix},\qquad \|C_j\|\le C .
$$
In the diagonal the real parts agree exactly by compression.
The off-diagonal real parts factor by interval (1) in the
original field with just $I$ selected, using Hermiticity for
the other order. For the imaginary parts use
$F_Y=T_Y T_Y^\dagger$, $\|T_Y\|\le1$ and interval (3).
The two off-diagonal factors need not be adjoints.

Divide by the determinant of $\mathrm{diag}(B_I,1_q)$.
By $\det(1+XY)=\det(1+YX)$, cycling the column factor
$\mathrm{diag}(B_I^{-1}T_I,1_q)$ and then cycling
$\mathrm{diag}(T_I^\dagger,1_q)$ gives the determinant of
$$
 \begin{pmatrix}
 1-\mathrm i W'_I U&W'_I C_1\\ C_2&C_3
 \end{pmatrix}.
$$
More explicitly the correction to the identity before cycling is
$\mathrm{diag}(B_I^{-1}T_I,1_q)
 \left(\begin{smallmatrix}-\mathrm i U&C_1\\C_2&C_3-1_q\end{smallmatrix}\right)
 \mathrm{diag}(T_I^\dagger,1_q)$.
Conjugate by $\mathrm{diag}(U^{1/2},1_q)$, so the first block
becomes $1-\mathrm i G$ with $G=U^{1/2}W'_I U^{1/2}$.
The bounds for all other blocks remain uniform by $1/2\le U\le1$.
Putting $A=U^{1/2}(W'_I)^\dagger W'_I U^{1/2}$ gives
$$
 \begin{aligned}
  (1-\mathrm iG)^\dagger(1-\mathrm iG)
     &=1-2A+G^\dagger G\le1-A,\qquad
                     \operatorname{Tr}A\ge u_I/2.
 \end{aligned}
$$
For any square matrix $X$,
$\log|\det X|\le\frac12\operatorname{Tr}(X^\dagger X-1)$
by the scalar log bound on squared singular values.
Each of the other three blocks has squared Hilbert–Schmidt
norm at most $Cq$ by its norm and rank. This proves (1).

## 2. The determinant at the largest widths

For $0\le r\le12V$ let $p^{[r]}$ be the product of square
roots of the largest $12V-r$ singular values of $D$. Suppose
$p^{[r]}>0$. For any partition $\mathcal P$ of the full
time circle into intervals $Y$ of length $l\mid N$ with
$C_4 T\le l\le N/2$,
$$
 \boxed{\displaystyle
 -\sum_{Y\in\mathcal P}\log|\det B_Y|
     \le 2\log(1/p^{[r]})+C(V+r l T+N^3 T) .}                        \tag{2}
$$
In fact the same proof also gives, for
$b_Y=\Gamma+K_Y+\mathrm i F_Y$ and
$W_Y=T_Y^\dagger b_Y^{-1}T_Y$, the comparison
$$
 \boxed{\displaystyle
 p^{[r]}\le
  \left(\prod_{Y\in\mathcal P}\sqrt{p_{YY}}\right)
    \exp\left\{C\left[\sum_{Y\in\mathcal P}\|W_Y\|_1
                               +r l T+N^3 T\right]\right\}.}         \tag{3}
$$
Here $p_{YY}$ is the original massless Majorana weight on
the time double of $Y$, and $\|\cdot\|_1$ is trace norm.
The second comparison remains valid if $p^{[r]}=0$.

We give both estimates at once. Take $\mathcal B$ the direct
sum over the partition of $B_Y$ or of $b_Y$. In either case
$$
       M=\mathcal B+\mathcal T L\mathcal T^\dagger,\qquad
                          \|L\|\le C .                              \tag{4}
$$
For the second choice this is interval (1), including the
common chirality and subtracting the imaginary boundary
square. For the first choice remove also the block diagonal
of the Hermitian correction. Block diagonal compression of
its middle factor has norm at most its full norm.
Both choices have imaginary part $\bigoplus_{Y} F_Y$.

Here are the inverse costs. By link (3) and the total slice
cost, $\|\mathcal B^{-1}\|\le e^{C NT}$. Outside at most
$C N l$ singular directions the inverse has norm at most
$e^{C l T}$. Indeed [slabs §2](overlap_cut_slabs_dec19.md)
constructs a subspace of codimension $C l^2$ per slab on
which the quadratic form of $F_Y$ is at least $e^{-C l T}$
on unit vectors. The proof uses the same periodic spatial
Laplacians and powers of the Dirichlet compression, for any
such length. The imaginary part on this subspace gives
the singular bound for **either** real part by min–max.
Summing codimensions over $N/l$ slabs proves the assertion.

To delete $r$ singular slots of $M$ add $Y_1Y_2^\dagger$
in its singular frames to set those values to two, with
$r$ columns, $\|Y_1\|\le2,\ \|Y_2\|\le1$. The deleted product uses $D$, whereas the update acts on
$M=2\Gamma D$. Thus **every retained slot** also carries a
factor of two by unitarity of $\Gamma$. With increasing slots,
$$
 \begin{aligned}
 |\det(M+Y_1Y_2^\dagger)|
 &=2^r\prod_{\substack{r<i\le12V\\\mathrm{retained\ slots}}}
                                                    \sigma_i(M)\\
 &=2^r\,2^{12V-r}
       \prod_{\substack{r<i\le12V\\\mathrm{retained\ slots}}}
                                                    \sigma_i(D)
   =2^{12V}(p^{[r]})^2 .
 \end{aligned}
$$
For example at $r=0$ this must still include $2^{12V}$.
No factor is absorbed into an error term in this equality.
After division by $\det\mathcal B$ and finite cycling as
in [graph (3)](overlap_cut_graphs_dec19.md), the determinant
is that of identity plus
$$
 \begin{pmatrix}
  \mathcal W L&\mathcal T^\dagger\mathcal B^{-1}Y_1\\
  Y_2^\dagger\mathcal B^{-1}\mathcal T L&
                              Y_2^\dagger\mathcal B^{-1}Y_1
 \end{pmatrix},
 \qquad \mathcal W=\mathcal T^\dagger\mathcal B^{-1}\mathcal T .
$$
The first block has trace norm at most $C\|\mathcal W\|_1$.
In the three other blocks use the inverse split above.
The larger part contributes rank at most $C Nl$ by grouping
the last row and the last column, and norm at most $C e^{C NT}$.
The remaining part contributes rank at most $2r$ and norm
at most $C e^{C l T}$. For any matrix $X$, the product
of $1+\sigma_j(X)$ over all singular slots bounds
$|\det(1+X)|$ by exterior expansion. Removing an addition
of rank $k$ bounds every singular value after the first
$k$ by that of the remainder $k$ places earlier in
decreasing order, by min–max. Apply this first to the
larger part, then to the smaller one. Their log cost is
at most $C(N^2lT+r l T)$, bounded by $C(N^3 T+r l T)$.
The remaining log cost is at most $C\|\mathcal W\|_1$.
For the first choice $\|\mathcal W\|_1\le12V$ since
each $W'_Y$ is contractive and ranks sum to at most
$12V$. This proves (2). For the second choice use
$p_{YY}=2^{-12N^3 l}|\det b_Y|$ from link §3 to prove (3).

## 3. Sum over lengths and positions

Use the cyclic time labels $p=0,\ldots,N-1$. Write
$I(p,k)$ for the interval of $k$ consecutive slices starting
at $p-\lfloor k/2\rfloor$ modulo $N$. Uniformly for
$C_4 T\le l\le N/2$ dividing $N$, for sufficiently large $N$,
$$
 \boxed{\displaystyle
 \sum_{\substack{p\ {\rm time\ positions}\\
         \lceil l/5\rceil\le k\le\lfloor4l/5\rfloor\
                          {\rm lengths}}}
          u_{I(p,k)}
     \le C l\left[V+\log(1/p^{[r]})+r l T+N^3 T\right] .}            \tag{5}
$$
For a fixed $p$ split the lengths into their $2d_0$ residue
classes. On each list extend by $d_0$ slices at both ends
at every step and append $I(p,l)$ as the last extension.
The last step adds at least $d_0$ at each end since
$l/5\ge2d_0+2$ eventually. In (1) the dimension costs
sum to at most $C N^3 l$ per list. At the first interval
$\log|\det B_I|\le12N^3 l\log3$ by the matrix norm.
Thus the sum at this center costs at most
$C N^3 l-8d_0\log|\det B_{I(p,l)}|$ when each residue is
present, which holds at large $l$. Group the centers by
their residue modulo $l$. Each group of final intervals
partitions the circle. Apply (2) to each of these $l$
partitions. This gives (5). Neither independence between
nested fields nor a temporal boundary condition on an
open compression was used.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
