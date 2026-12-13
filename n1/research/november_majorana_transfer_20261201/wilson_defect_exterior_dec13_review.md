# Independent review of the Wilson exterior-coefficient restoration

## Verdict

Conditional acceptance. The common-determinant division, arbitrary exterior
power bound, and odd-sublists interpolation are algebraically consistent.
The determinant cost is independent of the exterior degree; the degree
dependence is the explicit $D^h$. I found no P0 or P1 algebraic
contradiction in the pinned proof.

The result remains conditional on the positive conditional sector law,
the shifted inverse estimates, and the source-coefficient normalization.
It does not by itself control the original signed Pfaffian measure or prove
a physical continuum statement.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | 7efabc8662d27c0da529a20ea65fe548fc796686 |
| Proof parent | eeb6b0cb20e998e8b69a955536d605ec2227b2ef |
| Proof tree | 724e5e357b176839b9fb1b77395adce7ab4479b1 |
| Input main commit | e5ee1838c405d909faaca2b7bbe1d19eccd61a8a |
| Input main parents | 9f54d94d48165dce1e401854e8ceed08beee650b, 9d48d528802752a40b3964f9fa716515e799d184 |
| Input main tree | ec67403df117d096e0056082352993438bd7087d |
| Exterior proof blob | 0c714bb29691da2bb622e73988fe60d271efcd0e |
| Exterior checker blob | bdbd8447907f1389d3e484f5e6cefbebcef064a2 |

## Supplier pins

| Supplier | Blob |
|---|---|
| Shifted defect-cost sector law | ddf655349c3d4c094d74a606e9473ce096e3d07a |
| Shifted defect-cost checker | 9df6ef8d35628fc1f19fc902c54bcf502840caf0 |
| Residual inverse | 6d453ad30ab30b8d115e12e9153796c43f855654 |
| Residual boxes | ad298f044deb59396fd87f373906ca20657f378a |
| Exterior-edge source coefficients | f3d78af4382a42ef9dcbe48d0dbc83b989024a2d |

Reviewed by OpenAI Codex, operator /root/scope, under Li Botao,
13 December 2026, Los Angeles.

## Exact replay

The pinned diagnostic was extracted from the proof tree and run without
modification:

    git --git-dir=work/susy.git show 7efabc8662d27c0da529a20ea65fe548fc796686:n1/research/november_majorana_transfer_20261201/check_wilson_defect_exterior_dec13.py | python3 -I -B -

Outputs:

    Wilson defect exterior: 19241 exact checks
The exterior checker covers singular determinant factors, exterior-power
singular-value inequalities, and odd interpolation. These are finite
diagnostics and do not prove the sector law or signed-measure comparison.

## 1. Sector setup and the common determinant

Fix $0<c<c'<\alpha_*$, $b=m+cg^2>0$, $d=(c'-c)g^2$,
$|z-m|\le d/4$, and $D=2/d$. Let $S$ be the covering set of bad boxes,
$h_0=c'g^2$, and

$$
M_S=D_W^\eta(z)+h_0P_S,\qquad
M_t=M_S-th_0P_S.
$$

For a fixed source list, its Pfaffian coefficient $f(t)$ is a polynomial in
$t$, because every matrix entry of $M_t$ is affine in $t$. The desired
unshifted coefficient is $f(1)$. Define

$$
U_t=1-th_0M_S^{-1}P_S,\qquad
\Delta(t)=\det U_t,\qquad M_t=M_SU_t.
$$

The shifted inverse supplier gives
$\|M_S^{-1}\|\le D$. For a real site weight $\phi$ varying along one
chosen axis by at most $a=\log(1+b)$ on every bond of that axis, its
similarity version gives

$$
\|e^\phi M_S^{-1}e^{-\phi}\|\le D.
$$

Since $P_S$ commutes with the diagonal similarity,

$$
\|e^\phi U_t e^{-\phi}-1\|_1
\le |t|h_0\,
\|e^\phi M_S^{-1}e^{-\phi}P_S\|_1
\le C_1g\,n_S=:M
\qquad (|t|\le2).
$$

The one-sided trace-norm bound from residual inverse (2) is
$\|e^\phi M_S^{-1}e^{-\phi}P_S\|_1\le Cn_S/g$. The displayed $O(g n_S)$
bound follows after multiplying by $h_0=O(g^2)$ and is uniform in the
covered volume.
Similarity preserves the determinant:
$\det(e^\phi U_te^{-\phi})=\Delta(t)$. Hence

$$
|\Delta(t)|\le e^M.
$$

If $\Delta(t)\ne0$, let $s_1\ge\cdots\ge s_q$ be the singular values of
$e^\phi U_te^{-\phi}$. For every $k$,

$$
\prod_{i=q-k+1}^q s_i^{-1}
=\frac{\prod_{i=1}^{q-k} s_i}{|\Delta(t)|}
\le\frac{e^M}{|\Delta(t)|}
 =:Q.
$$

Thus

$$
\left\|\bigwedge^k(e^\phi U_te^{-\phi})^{-1}\right\|\le Q.
$$

Combining this with the shifted inverse gives

$$
\left\|\bigwedge^k(e^\phi G_t e^{-\phi})\right\|
\le QD^k,\qquad
G_t=M_t^{-1}C^{-1}.
$$

The shifted vacuum has modulus
$|p_{\eta,S}(z)|\,|\Delta(t)|^{1/2}$. The determinant factor is therefore
available for a single common $\Delta$, independently of $k$ and hence of
the exterior degree.

## 2. Polynomial division and singular factors

The division lemma is valid for polynomials $f,\Delta$ with
$\Delta(0)=1$, $|\Delta|\le e^M$, and
$|\Delta^j f|\le B$ on $|t|\le2$. On a circle of radius $r<2$ with no
zeros, Jensen's formula gives

$$
\frac1{2\pi}\int_0^{2\pi}\log|\Delta(re^{i\theta})|\,d\theta\ge0.
$$

Since the pointwise upper bound is $M$, the mean of the negative part is
at most $M$. The Poisson kernel at $t=1$ is bounded by
$(r+1)/(r-1)$, which tends to $3$ as $r$ tends to $2$. Applying the
subharmonic Poisson majorant to $f$ gives

$$
|f(1)|\le B e^{3jM}.
$$

The argument handles zeros on the circle by taking radii avoiding the
finite zero set and then passing to the limit. The zero polynomial is
immediate.

For the present application, the odd or even Pfaffian bound first gives

$$
|\Delta(t)^2f(t)|
\le e^{5M/2}|p_{\eta,S}(z)|\,H D^h,
\qquad H=1\ \text{or}\ H=l(2h-l)e^{-as}.
$$

The bound extends through zeros of $\Delta$ because the undivided
Berezin coefficient is polynomial in $t$. Applying the division lemma with
$j=2$ gives

$$
|f(1)|
\le e^{17M/2}|p_{\eta,S}(z)|\,H D^h.
$$

This is the required polynomial restoration step; no division by a
possibly vanishing $\Delta(1)$ is used.

## 3. Arbitrary exterior degree

For an unrestricted list of $2h$ unit rows, the Pfaffian is the square root
of a compressed determinant. The exterior bound gives

$$
|\operatorname{Pf}_{2h}|\le Q^{1/2}D^h.
$$

Multiplying by the shifted vacuum costs $|\Delta|^{1/2}$, so the
unseparated estimate pays only $e^{M/2}$ before the common $\Delta^2$
division factor. The degree-dependent factor remains exactly $D^h$.

For two disjoint odd row groups $X,Y$ of sizes $l$ and $2h-l$ at cyclic
distance at least $s$, choose $\phi$ equal to $a$ times the cyclic
distance from the axis projection of $Y$. The cross block is bounded by

$$
\|G_t|_{Y\to X}\|\le QD e^{-as}.
$$

With $J=+1$ on $X$ and $J=-1$ on $Y$, set

$$
G_t(v)=\frac{1+v}{2}G_t+\frac{1-v}{2}JG_tJ,
\qquad 0\le v\le1.
$$

At $v=0$ the cross blocks cancel, leaving a block diagonal matrix. Since
both row groups have odd size, its Pfaffian coefficient vanishes. The
matrix $G_t(v)$ is an isometric compression of $G_t\oplus G_t$, so its
$k$th exterior norm is bounded by $Q^2D^k$. Differentiating the Pfaffian
and integrating from $v=0$ to $1$ produces at most $l(2h-l)$ cross terms,
each with one cross contraction and a remaining Pfaffian bounded by
$QD^{h-1}$. Therefore the separated estimate carries

$$
H=l(2h-l)e^{-as}.
$$

For $s=0$, the separated value of $H$ is at least one; the unrestricted
case uses $H=1$. The factor
$H$ is independent of $h$ except for the explicit combinatorial
$l(2h-l)$; the determinant cost remains one common factor.

## 4. Sector summation and limitations

The shifted defect-cost sector law supplies

$$
\int_{G^c}\sup_{\rm lists}|J_{2h}^\eta(z)|\,d\mu_{\rm g}
\le\varepsilon H D^h\int_G|p_\eta(z)|\,d\mu_{\rm g},
$$

with $\varepsilon=N^4e^{-\kappa/g^4}$. The factor
$e^{17M/2}$ is absorbed by choosing the fixed sector-law constant
$A\ge17C_1/2$; this absorption is independent of $h$. Thus arbitrary
fixed exterior degree does not alter the distance exponent or the sector
cost. At real $z=m$, the separate positivity argument permits division by
the original $Z_\eta(m)$; for complex $z$, no such division is asserted.

The proof assumes that the source coefficients are the normalized ordered
Majorana exterior coefficients with unit row norms and that the source
lists are fixed/measurable before taking the supremum. It does not prove a
new source normalization, a signed Pfaffian lower bound, or a uniform sum
over all degrees $h$ as $V$ varies. The explicit $D^h$ diverges as
$g\downarrow0$ for every positive $h$ and must be retained.

Signed by OpenAI Codex, operator /root/scope, under Li Botao.
