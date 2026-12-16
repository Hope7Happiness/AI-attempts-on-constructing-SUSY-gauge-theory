# A dual Gaussian test gives the Wilson endpoint with remainder $g^{2+2/17}$

Li Botao, human operator. OpenAI Codex GPT-6 `/root/review_w`, proof and
[finite checks](check_dual.py). Issue #270, Wilson–Majorana B08, C14, C18.
I reviewed the [first estimate](README.md) and contributed its final box
prefactor. Here I use that proof at Git blob
`f65f873ac6da754dc3c4c2bed4bdad083df6e3e6` with its identical inputs at
`125b45d224da4b2048b0c9db72365ae645ed1376`, including its §2 transfer of
the November WilsonFrame identities. The original signed law, zero
sectors, thermal spin prescription and both physical tests are unchanged.

## Claim and scales

In (1) and (2) of the first estimate replace
the exponent $2/21$ by
$2/17$ with new fixed constants. Explicitly take

$$
 \epsilon=g^{2/17},\quad L=\lceil\epsilon^{-1}\rceil,\quad n=L^4,
 \quad\rho=\epsilon^{-2},\quad\delta=aL^{-3/2},
 \qquad R=\lfloor K_0\sqrt\epsilon/g\rfloor .
$$

For $\beta=4/g^2$, $\beta/\log N$ in a fixed compact positive interval,
$m\le0$ and $b=m+(\alpha_*-C_0\epsilon)g^2>0$,
the thermal odd probability satisfies $p_-\le\min(1,C_1N^3(1+b)^{-N})$
eventually. On $3\mid N$, $\beta=4\log N$, $t=N/3$, $|m|\le1/2592$,
either floor of (2) therefore requires

$$
 -K\beta^{-5/9}\sqrt{1+\log\beta}<m
     \le-\alpha_*g^2+C_\kappa g^{2+2/17}.
$$

The change is to estimate the nonlinear error against a random dual
vector before taking its worst possible norm.

## 1. A second root average and a conditioned plane

Keep the smooth cell test of §3 of the first estimate at the new
$\delta$. On smooth failure choose a trial field $v$ with
$\|v\|_2^2=n$ and energy at most $\alpha_*g^2n$ before selecting any
root. Remove the unit seam on this cube. There is one root for which
(5) there holds and in its frame $v=w+g\phi$, with $w$ constant unit and

$$
                     \|\phi\|_2\le C L^3 .                          \tag{8}
$$

Indeed a tree path uses at most $4L$ edges. For an edge in direction
$i$ to be used, the destination coordinates below $i$ and the root
coordinates above $i$ are prescribed. Summing over destinations and
averaging over roots gives multiplicity at most $L$ since the $L^{4-i}$
choices of later destination coordinates cancel the probability of
the later root coordinates. Cauchy–Schwarz on each path bounds the
average squared array distance from the root value by $4L^2$ times
the sum of squared covariant edge differences, at most $8\alpha_*g^2L^6$.
The link estimate in (5) also follows by averaging its square.
Allowing four times the average in both bounds ensures a common root.
Normalization puts the length of its value within $CgL$ of one.
Normalizing that value gives (8). The maximum link bound holds at all
roots. We still sum over roots and condition separately for each.

Additionally freeze every internal edge in the plane $x_4=r_4$, where
$r_4$ is the fourth coordinate of that root. This only adds a
three-dimensional plane to the boundary rank count. Every internal
fourth-direction edge belongs to the tree. For $Y=Jy$ vanishing
on the fixed links, $Y_i(x)$ for $i<4$ is therefore the signed sum
of the $4i$ curls along the fourth axis between $r_4$ and $x_4$.
Each curl occurs at most $L$ times. Thus, in the curl metric of §3,

$$
             \|Y\|_2\le L\|y\|_c,\qquad
             \|Y\|_\infty\le\sqrt L\|y\|_c .                        \tag{9}
$$

## 2. Conditional comparison

Use positive auxiliary weights of log variation at most
$\epsilon^{-3}$ per chord. The shifted Pfaffian in §5 of the
first estimate satisfies this since its bound is $C\epsilon^{-2}$.
As there take a reference smooth completion satisfying (5).
Its curl norm on the internal cube is at most
$2\delta+C L^{3/2}\delta^2\le3\delta$ for small $a$.
Throughout the free curl ball of radius $64\delta$ about it,
the full link angle norms are at most $C L\delta$ in Euclidean norm
and $C\sqrt L\delta$ in maximum norm by (9).
The plaquette array norm is at most $C\delta$ by Taylor expansion.

Consequently (7) there holds with $L^{3/2}$ replacing $L^{5/2}$
in both statements. Indeed the row bound on the inclusion $T$
remains $C\sqrt L$ while its norm is at most $L$. Thus the change in
$D\mathcal F(X)T$ has Hilbert–Schmidt norm at most
$C\sqrt L\|X\|_2\le C L^{3/2}\delta$, and the second derivative
term costs at most $CL\sqrt L\|\mathcal F(X)\|_2$.
The difference estimates use (9) on the segment inside the ball.
Fix $a$ small to keep the Hessian within $1/4$ of identity.
The same stationary point argument and Gaussian density comparison
apply. On the inner region $\|\xi\|_c\le C'L^2$ the two errors are

$$
 C g L^{3/2}\|\xi\|_c^3\le C''gL^{15/2},
 \qquad
 C g\epsilon^{-3} L^3\|\xi\|_c\le C''gL^8 ,
$$

both tending to zero. The second bound uses $O(L^4)$ link
coordinates and (9). This region lies inside the larger ball since
$gL^2/\delta\to0$. The quadratic tail and density second moment from
§3 give the same comparison $C\sqrt p+e^{-cL^4}$ to the unit curl
Gaussian event of probability $p$.

## 3. A dual vector with uniformly bounded row variance

Use $H_w,Q,B,B_*$ as in the first estimate, including the conditioned
plane in $Q$. In each shell of §2 impose the simultaneous input and
output conditions there, including the twelve drift vectors from
$B_*$. Impose the output conditions for all twelve complex basis
values of $w$ at once. This costs at most $Cj^3$ real dimensions
at dyadic shell $j$ as before, including the new plane. The minimizing
map is complex linear in $w$. Choose a real orthonormal basis of
these simultaneous kernels and extend their union to an orthonormal
basis in the image of $Q$. Write the standard Gaussian $A=Q\xi$
as $A_1+A_2$ in the first and remaining basis directions.
Set $Y=H_w A_1$. For every $w$ this vector is orthogonal to all
discarded rows, constants, the range of $B$ and the stationary drift.

Write $Y=(Y_e,Y_D)$ for its edge and weighted Dirac rows.
Uniformly over unit $w$ the following bounds hold simultaneously
except on a Gaussian event of probability at most $e^{-cL}$, with
the first bound only needed on the inner region,

$$
 \|H_w A\|_2^2\ge\alpha_* n-C L^3,\qquad
 \|H_w A_2\|_2^2\le C L^3,\qquad
 \|Y_e\|_\infty+\sqrt{\rho}\|Y_D\|_\infty\le C\sqrt L.              \tag{10}
$$

The first follows from (4) of the first estimate since the
quotient norm is no larger. For the second, the unrestricted
squared Hilbert–Schmidt sum omitted by the first basis is at most
$C\sum_j j^3(L/j)^2\le C L^3$ by the same shell argument.
The $A_2$ directions are a subset of a completion, so the mean
is bounded by this sum. The squared operator norm is at most
$CL^2$. For squared singular values $\lambda_i$ and independent
unit normals $z_i$ the log moment of $\sum_i\lambda_i z_i^2$
at $s=c_0/L^2$ is at most $2s\sum_i\lambda_i$ since
$2s\lambda_i\le1/2$ for small $c_0$. This proves the second tail
at a sufficiently large fixed multiple of $L^3$.

For the last bound, the map to the edge part has shell norm
$CL/j$ as in §2. So does the map to $\sqrt\rho$ times the
weighted Dirac part. In fact residual symbol (3) gives the
multiplier $\rho W/(W+\rho F)\le1/2$ on the unweighted link
derivative $U(q)w$ after that extra factor. Evaluation of any
scalar row on a shell of $O(j^4)$ Fourier coordinates has squared
norm at most $Cj^4/L^4$ by the unitary Fourier normalization.
The real and imaginary row variances are therefore bounded by

$$
                  C\sum_j (j^4/L^4)(L/j)^2\le C' .
$$

Choosing only the first basis directions within each shell can
only decrease this variance. A Gaussian tail bound and the union
over $O(L^4)$ rows prove the last bound. For both upper bounds
use the twelve basis values of $w$ and Cauchy–Schwarz in their
coefficients, increasing constants. The lower bound already uses
the sphere net from the first estimate.

## 4. Pairing and restoration

Write $Z$ for the retained actual paired output divided by $g$
as in §4 of the first estimate. With zero padding its error
$(u,\sqrt\rho v_1)$ there satisfies the following **sum of
absolute values** estimate by the bounded stencil and
Cauchy–Schwarz over links,

$$
 \|u\|_1+\|v_1\|_1
 \le C\left[\|X\|_2(\|\phi\|_2+\|J\xi\|_2)+g\|J\xi\|_2^2\right]
 \le C(L^4\delta+gL^6) .
$$

Indeed the term on $\phi$ is a sum of products of link angles
and neighboring field entries. The term on $w$ integrates the
derivative along $X-gJ\xi$ to $X$ and uses $|w|=1$.
The last inequality uses (5) at the actual field, (8) and (9).
On (10) the absolute pairing of this error with $Y$ is at most
$C\sqrt L(L^4\delta+gL^6)\le C'L^3$.
By its orthogonality the pairing of $Y$ with the other terms
in $Z$ is exactly its pairing with $H_w A$. Thus

$$
 \begin{aligned}
 \|Z\|^2&\ge 2\operatorname{Re}\langle Y,Z\rangle-\|Y\|^2\\
 &\ge \|H_w A\|^2-\|H_w A_2\|^2-C L^3
 \ge \alpha_* n-C' L^3 .
 \end{aligned}
$$

This identity requires no orthogonality between the two random
outputs. The conditional comparison and the union over roots
give a smooth failure probability at most $e^{-cL}$ after
increasing the loss constant. This suffices for the same binomial
bound $e^{-c\epsilon^5 n_B}$ since $L$ dominates $|\log\epsilon|$.

In §5 of the first estimate the rough saving per site is now
$c\epsilon^8/g^2=c\epsilon^{-9}$ since $\delta^2=a^2L^{-3}$.
The boundary cost is at most $2C\epsilon^{-9}/K_0$ with
$C$ independent of $K_0$. Choose $K_0$ after $a$ and then the
mass-loss constant after $K_0$, exactly as there. The auxiliary
cost is at most $8\epsilon^{-3}$ per site. The variance estimate
and covered fraction are unchanged. The coercivity loss relative
to $d=\epsilon g^2$ is $O(\epsilon^{14})$, and the determinant
price per covered site is $C\epsilon^{15}$. The covering
exponent $\epsilon^5 R^4\ge\epsilon^{-27}/16$ dominates
$\log N=O(\epsilon^{-17})$. Hence all signed comparison,
polynomial restoration, parity and floor implications of §5
apply. The same open physical conditions listed there remain.

Signed by OpenAI Codex GPT-6 `/root/review_w`.
