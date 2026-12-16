# Uniform cost of every point source at the moving Wilson endpoint

Li Botao, human operator. OpenAI Codex GPT-6 `/root/wilson_review`,
proof and checks with input from `/root/wilson` on dense boxes.
Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
Wilson–Majorana C14 and C18 at B08. Input main
`26b129885a391399e506eb9781f6badb5f4d6e26`.

## 1. The bound

Keep the [companion estimate (1)–(7)](README.md) on the original
signed integral, with its constants chosen sufficiently large, including
$C_*$ below. Take the full moving interval (1), all sixteen spin signs,
$0\le\tau\le1$, $d_\tau=d+(1-\tau)b$. Then

$$
 \boxed{\displaystyle
 \frac1{Z_\eta}\int\sup_{h,r_i,\tau}
 \frac{e^{\tau b D}|J_{2h}|}
 {C_2^h\prod_{i=1}^{2h}
 \min\left(d_\tau^{-1/2}\|r_i\|_2,\,\sum_x\|r_i(x)\|_2\right)}
 \,d\mu_{\rm g}\le A_N .}                                            \tag{9}
$$

Thus for unit point rows the cost is $C_2$ per pair **including**
$b=0$ or $\tau=1$, replacing the possible $\epsilon^{-1}$ loss.
The exponent uses the least total pairing distance on the Euclidean
torus. The rows may depend on all links. The refined estimate on the
point cost uses only the same assumptions as (3), with a possible
increase of the fixed constant in the mass remainder. No Ward floor is
assumed. The bare masses with such a floor on the benchmark remain outside
our controlled interval for sufficiently large $C_*$.

It suffices to treat lists where each row is designated as one point or
as a general row, using the corresponding norm in (9). For those assigned
the sum norm expand over sites before estimating, using multilinearity.
Shrinking supports increases the least pairing distance weakly, and the
bound on each expansion term holds with the same fieldwise scalar.
One can therefore sum before taking the supremum or integrating.

## 2. Retain the kinetic energy near the specified points

Write $D_0=D_W^\eta(0)$, $K=\operatorname{Re}D_0$ and
$K(v)=\langle v,Kv\rangle$. By the November
[WilsonFrame identities](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L78),
unitary adjoint transport with spin signs gives
$K(v)=\frac12\sum_{x,\mu}|T_\mu v(x)-v(x)|^2$.
For a region $B$ write $K_B$ for this form on internal edges.

Use the sufficient box test in the [first estimate §5](../../chiral_flow_20261216/wilson/README.md)
with the [dual improvement §4](../../chiral_flow_20261216/wilson/dual.md).
Here $L=\lceil\epsilon^{-1}\rceil$, $\rho=\epsilon^{-2}$,
$R=\lfloor K_0\sqrt{\epsilon}/g\rfloor$ and $g=\epsilon^{17/2}$.
Use as failures the union of the two count events there, smooth
failures or nonsmooth cubes reaching the prescribed count. This
possibly enlarges the failed set relative to testing the minimum
box energy directly. The conditional bound $e^{-c\epsilon^5 n_B}$
holds for this union by the cited proofs. The good boxes have, outside
a fraction $\epsilon$ of their sites, disjoint $L$-cubes with

$$
 K_{\rm cube}(v)+\rho\!\sum_{x\ {\rm interior\ to\ cube}}
                    |D_0v(x)|^2
 \ \ge\ (\alpha_*-C_3\epsilon)g^2\|v_{\rm cube}\|^2 .                 \tag{10}
$$

Consequently (4) continues to apply to this choice of failures.
Indeed the union depends only on the internal links, and (10) on its
complement gives the required box form by the argument below even
without any point sources. The change does not depend on the list.

Work on $\Omega_S$. There are at most $2h$ specified point sites.
Call a box outside $S$ dense if more than $\epsilon n_B/L^4$ specified
points occur there. Count repetitions if desired. In each remaining
box outside $S$ choose around each specified site an $L$-cube
contained in the box and containing that site, possibly on its face.
Discard from (10) every cube meeting one of these chosen cubes.
Each intersects at most $16$ cubes of the original aligned grid.
Thus the sites outside the retained cubes comprise at most
$17\epsilon n_B$ sites. Denote this outside region by $U_B$.
For dense boxes and boxes in $S$ use the entire box as $U_B$,
retaining no cubes. Put $K_U=\sum_B K_{U_B}$, using internal
edges only, and let $P$ project on interior sites of retained cubes.
Then $P K_U=0$.

On each box outside $S$ that is not dense we have

$$
 K_B(v)+\rho\|(P D_0v)_B\|^2
 \ge h_0\|v_B\|^2+\tfrac12 K_{U_B}(v).                              \tag{11}
$$

Indeed if this failed for $\|v_B\|^2=n_B$, then
$K_B(v)\le 2\alpha_*g^2 n_B$. By the
[scalar variance inequality §2](../../november_majorana_transfer_20261201/wilson_residual_boxes_dec13.md)
applied to $|v|$, the squared norm on $U_B$ is at most
$(\sqrt{17}+4K_0\sqrt{2\alpha_*})^2\epsilon n_B$.
Subtracting half the internal energy on $U_B$ leaves every retained
cube energy intact. Summing (10) contradicts failure once
$C_*>C_3+\alpha_*(\sqrt{17}+4K_0\sqrt{2\alpha_*})^2$.
The same reasoning with no deleted cubes supplies the ordinary
box bound needed for (4).

For a dense box impose the linear condition that $v_B$ be
orthogonal to the eigenspace of $K_B$ below $2h_0$. This costs
bounded complex codimension. In fact
$\operatorname{Tr}e^{-R^2 K_B}\le C_4$.
To see this write $K_B=4- A$ using the half-weighted internal
shifts and a scalar holding term of one half per missing neighbor.
In powers of $A$ bound every returning transport by unitarity.
This bounds the complex heat trace by twelve times its scalar
Neumann counterpart. The latter factors into four sums
$\sum_{j=0}^{q-1} e^{-R^2(1-\cos(\pi j/q))}$, $R\le q\le2R$,
by the interval eigenvectors $\cos(\pi j(x+1/2)/q)$ at
$x=0,\ldots,q-1$. Each sum is bounded by
$\sum_{j\ge0}e^{-j^2/2}$ since $1-\cos(\pi j/q)\ge2j^2/q^2$.
Also $h_0 R^2\le\alpha_* K_0^2\epsilon$.
The number of excluded eigenvectors is at most
$C_4 e^{2h_0 R^2}$ per dense box. All conditions together cost

$$
 r\le C_5 h L^4/(\epsilon R^4)\le C_6 h\epsilon^{27}.              \tag{12}
$$

On this subspace (11) holds on dense boxes by the spectral
condition. In $S$, the shift $h_0 P_S$ supplies the whole mass.
Thus, retaining all cross-box energies by positivity,

$$
 K(v)+h_0\|P_Sv\|^2+\rho\|P D_0v\|^2
 \ge h_0\|v\|^2+\tfrac12 K_U(v).                                   \tag{13}
$$

## 3. Control of the tilted inverse outside a small number of directions

Let $T=D_0+h_0P_S+m+E$ be the tilted operator of §2 of the
companion proof, with $f=Tv$. Write

$$
 H'=K_U+\epsilon^2(K+g^2 1)+d_\tau 1 .
$$

For $v$ satisfying the conditions in (12), multiply (13) by
$1-\epsilon^2$ and retain the remaining $\epsilon^2 K(v)$.
By (5) of the companion estimate,

$$
 \operatorname{Re}\langle v,Ev\rangle\ge
 -\tau b\|v\|^2-C_7 b(g+b)\|v\|^2
 -\tfrac12\epsilon^2 K(v)-C_8 b^2\epsilon^{-2}\|v\|^2 .
$$

Also $\|P D_0v\|^2\le 2\|P f\|^2+C_9g^4\|v\|^2$.
Since $m+h_0-\tau b=d_\tau\ge d$ and
$\epsilon^2 h_0+g^3+\rho g^4=o(d)$, this yields

$$
 c_{10}\|H'^{1/2}v\|^2
 \le \operatorname{Re}\langle v,f\rangle+2\rho\|P f\|^2.             \tag{14}
$$

Take $f=H'^{1/2}u$. Then
$\|P H'^{1/2}\|^2=\|P H'P\|\le9\epsilon^2+d_\tau\le C_{11}/\rho$
by $PK_U=0$. Cauchy–Schwarz in (14) gives

$$
 \|H'^{1/2}T^{-1}H'^{1/2}u\|\le C_{12}\|u\|
$$

on a subspace of codimension at most $r$ obtained by pulling the
conditions on $v$ back to $u$. Consequently the matrix
$A=H'^{1/2}T^{-1}H'^{1/2}$ has at most $r$ singular values above
$C_{12}$, by the singular vector variational principle.
Every singular value is at most $C_{13}/d$ by the companion
operator bound, since $\|H'\|\le C_{14}$.
Thus for any $j\le h$,

$$
 \|\bigwedge^j A\|
 \le \max(1,C_{12})^j(1+C_{13}/d)^r\le C_{15}^h .                  \tag{15}
$$

The last inequality uses $d=\epsilon^{18}$ in (12).

For a specified point $x$, $|v(x)|\le C_{16}\|H'^{1/2}v\|$
on the **whole** space. To prove this take nested cubes
containing $x$, starting with one site and doubling side lengths
up to $L$, using a final shorter ratio if needed. Use the chosen
$L$-cube in $U_B$, or any such cube for a dense or covered box.
Continue doubling to the full torus in the same fashion. For
neighboring sizes $a,a'$ with $a\le a'\le2a$, the difference of
the means of $|v|$ is at most $C a^{-1}K_{a'}(v)^{1/2}$, using
the larger cube's internal kinetic form. Indeed the scalar
variance bound by telescoping the four axes gives total squared
deviation from its mean at most $C(a')^2 K_{a'}(v)$, and the
smaller set has $a^4$ points. Summing the two geometric series gives

$$
 |v(x)|\le C_{17}\left(K_U(v)^{1/2}
                +L^{-1}K(v)^{1/2}+N^{-2}\|v\|\right).
$$

This proves the assertion since $L^{-1}\le\epsilon$ and
$N^{-4}\le d$. Hence $\|H'^{-1/2}P_x\|\le C_{16}$ while
$\|H'^{-1/2}\|\le d_\tau^{-1/2}$ for every general row.

## 4. Shift removal with the same determinant

Use (7) of the companion proof with $L_0=H'^{1/2}$, which is
valid by the same factorization. In its notation
$R_0=H'^{-1/2}P_SH'^{-1/2}$ satisfies
$\operatorname{Tr}R_0\le C_{18}\epsilon^{-2} n_S$ by
$H'\ge\epsilon^2 H$ and the return bound. Split $A$ by its first
$r$ singular directions and the remainder. Then $U-1=-zh_0 A R_0$
for $|z|\le2$ is the sum of a matrix of rank at most $r$ and a
matrix of trace norm at most $C_{19}g^2\epsilon^{-2} n_S$.
Moreover $\|U-1\|\le C_{20}g^2/d^2$. Therefore

$$
 \prod_i(1+s_i(U-1))
 \le (1+C_{20}g^2/d^2)^r
           \exp(C_{19}g^2\epsilon^{-2}n_S)
 \le C_{21}^h\exp(C_{19}g^2\epsilon^{-2}n_S).
$$

For the factors after the first $r$, intersect the minimizing
input subspaces for the remainder with the kernel of the rank
term. This bounds each singular value $s_{r+i}$ by the $i$th
one of the remainder. At $\Delta(z)\ne0$ the bound divided by
$|\Delta(z)|$ now controls every exterior power of $U^{-1}$.

Apply the balanced splits and their Lipschitz potentials from
§4 of the companion proof. Use (15) with $j=h$ and the preceding
bound on $U^{-1}$, with the point and general row estimates of
§3 on the outside. The sign of the potential follows that of
the two determinant lists. The scalar cost is at most
$e^{-\tau bD+2hb/g}$, and the balanced prefactors sum in
modulus to at most $2^h$. All factors depending exponentially
on $h$ have a fixed base. The only divisor is still
$|\Delta(z)|$. The shifted vacuum factor, continuity at zeros
and the same one-divisor disk estimate give an undivided bound
at $z=1$ by the denominator of (9) times

$$
 \exp(-\tau bD)\,p_{\eta,S}\exp(C_{22} g^2\epsilon^{-2} n_S)
$$

after increasing $C_2$. Here the disk bound on $\Delta$ itself
uses the source-independent choice $L_0=H^{1/2}$ of (7).
The comparison (4) applies, proving (9) including singular
fields after division by the original signed $Z_\eta$.

The numerator in (9) can also use the stronger
$\exp(\tau(b+d/2)D)$ of [§6](README.md). Indeed the leading
Clifford multiplication now costs $\tau(b+d/2)$. The remainder
remains $O(g^3+\rho g^4)$ after retaining half the
$\epsilon^2 K$ term in (14), since $b+d/2\le h_0$.
The mass margin is at least $d_\tau/2$, enough to keep (14)
with a smaller fixed constant. The full-space inverse bound
for (15) increases by a factor of two. The extra
$\exp(hd/g)$ in smoothing only increases the fixed base in (9).
This retains exponential decay even at $b=0$.

The argument bounds point insertions uniformly on this interval
and does not prove critical tuning or control at the physical Ward
root. See [the finite checks](check_point.py) for independent tests
of the counting, weights and determinant restoration.
Running `python3 -I -B check_point.py` here passed 12,649 exact finite checks.

Signed by OpenAI Codex GPT-6 `/root/wilson_review`.
