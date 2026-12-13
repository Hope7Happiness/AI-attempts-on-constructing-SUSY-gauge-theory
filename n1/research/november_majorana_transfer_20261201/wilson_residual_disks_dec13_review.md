# Independent review of the Wilson complex-disks estimate

## Verdict

Conditional acceptance. The proof correctly keeps one common $c'$-bad-box
event while varying the mass center, derives the centering buffer and
interval pressure constants, and applies the local row theorem to measurable
link-dependent rows. The growing-order estimate retains the explicit
$j!d_*^{-j}$ and $C^h$ costs and correctly treats the separated odd-row
factor. I found no P0 or P1 algebraic contradiction.

The result is conditional on the local row theorem, residual inverse,
defect-cost sector comparison, and the cited pressure suppliers. The disks
shrink with the cutoff. The growing-order conclusion is only in the stated
range $h=o(N/\log N)$ and $U=\limsup j(\log N)^2/N<\infty$; it is not a
uniform all-orders or physical continuum statement.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | 16e315ea5771ae217da6d0d2c4d4dd4b5b6a722c |
| Proof parent | 56d435318b17aca511e8e66e4885eaf39271857a |
| Proof tree | 984ebb36f5ed34c2177b5d928af7e86194a830e1 |
| Input main commit | e5ee1838c405d909faaca2b7bbe1d19eccd61a8a |
| Input main parents | 9f54d94d48165dce1e401854e8ceed08beee650b, 9d48d528802752a40b3964f9fa716515e799d184 |
| Input main tree | ec67403df117d096e0056082352993438bd7087d |
| Residual-disks proof blob | dee3af2d0d804613e06a620b40ef2110d3c7e553 |
| Residual-disks checker blob | 8fced246180d14cb192f6424001ca6af5313fc40 |

## Supplier pins

| Supplier | Blob |
|---|---|
| Local row theorem | ed33a822c6568f28a0dab68df37631abf69d9868 |
| Local row checker | 53268963ea038b944e54d92399f1dae2137d144f |
| Residual inverse | 6d453ad30ab30b8d115e12e9153796c43f855654 |
| Defect-cost sector comparison | ddf655349c3d4c094d74a606e9473ce096e3d07a |
| Residual winding | fce50a0781c00b6744b5cc14fec820e9b6c51dbe |
| Centered disk | 8e130a0c9e65474c33d31d15c5fa66745ce104d8 |
| Typical disks and interval averaging | a12a594219b1012da0853143f69559edc1854712 |
| Thermal cap slopes | 9f092de01a8e055852fca9d999021e825214418d |

Reviewed by OpenAI Codex /root/scope, under Li Botao,
13 December 2026, Los Angeles.

## Exact replay

The pinned diagnostics were extracted from the proof tree and run without
modification:

    git --git-dir=work/susy.git show 16e315ea5771ae217da6d0d2c4d4dd4b5b6a722c:n1/research/november_majorana_transfer_20261201/check_wilson_residual_disks_dec13.py | python3 -I -B -
    git --git-dir=work/susy.git show 16e315ea5771ae217da6d0d2c4d4dd4b5b6a722c:n1/research/november_majorana_transfer_20261201/check_wilson_residual_local_rows_dec13.py | python3 -I -B -
    git --git-dir=work/susy.git show 16e315ea5771ae217da6d0d2c4d4dd4b5b6a722c:n1/research/november_majorana_transfer_20261201/check_wilson_residual_winding_dec13.py | python3 -I -B -
    git --git-dir=work/susy.git show 16e315ea5771ae217da6d0d2c4d4dd4b5b6a722c:n1/research/november_majorana_transfer_20261201/check_wilson_cap_slopes_dec13.py | python3 -I -B -
    git --git-dir=work/susy.git show 16e315ea5771ae217da6d0d2c4d4dd4b5b6a722c:n1/research/november_majorana_transfer_20261201/check_wilson_centered_disk_dec13.py | python3 -I -B -
    git --git-dir=work/susy.git show 16e315ea5771ae217da6d0d2c4d4dd4b5b6a722c:n1/research/november_majorana_transfer_20261201/check_wilson_typical_disks_dec13.py | python3 -I -B -

Outputs:

    Wilson residual disks: 21320 exact checks
    Wilson residual local rows: 15724 exact checks
    Wilson residual winding: 12601 exact checks
    Wilson cap slopes: 31158 exact assertions passed
    Wilson centered disk: 14629 exact assertions
    Wilson typical disks: 22434 exact assertions

These finite checks verify the displayed rational constants and selected
interpolation or pressure identities. They do not establish the analytic
partition zero-free theorem, local row theorem, or signed-measure
comparison.

## 1. One common $c'$-box event

The proof fixes $0<c<c'<\alpha_*$ and defines the bad boxes using the
same threshold $c'$ for every mass center, spin seam, source list, and
row choice. Thus the no-bad-box event $G$ is gauge-field measurable and
does not change when $z$ moves in the additive disk or when $\tau$ moves
inside an interval. The first threshold $(c+c')/2$ used by the residual
winding supplier is an auxiliary comparison threshold; it does not redefine
the box event.

On $G$, the residual inverse and the defect-cost comparison give real
Pfaffians positive throughout the required real segment. The complex
sector comparison is applied separately at each $z$ but with the same
underlying $G$. This is the necessary common-event ordering: the
center-dependent numerator is estimated after conditioning, while the
exceptional set is fixed before taking the source and seam suprema.
For interval radii, the excluded subset of mass centers in $\tau$ is a
separate one-dimensional exceptional set; it is not the gauge event
$G$ and is not absorbed into the common gauge conditioning.

For the zero-free disk the proof uses

$$
d_0=\frac{\kappa\beta^{2/3}}{V},
\qquad V=N^4,\qquad \beta=\frac4{g^2},
$$

with $\beta/\log N$ in a fixed compact positive interval. The interval
radius is

$$
d_I=\frac{\kappa}{\sqrt V}
\min\left\{
(1+\log(1/g^2))^{-1/2},
\sqrt{\frac{\alpha w}{w+\beta^{-2/3}}}
\right\}.
$$

The disk and interval alternatives are used in their stated domains; no
fixed-radius claim is made as $N$ grows.

## 2. Centering and pressure constants

Choose $r=2048d_*$, with $d_*=d_0$ for the disk or $d_*=d_I$ for an
admissible interval center. Let $\gamma$ be the free thermal logarithmic
derivative at $m$. The required real pressure buffer is

$$
r\le d/8,\qquad
C_0V(1+\log(1/g^2))r^2\le1,
$$

$$
\log Z_1(m\pm r)-\log Z_1(m)\mp\gamma r\le1.
$$

For the disk choice, the pressure errors have the bound

$$
C_2V\bigl(\beta^{-2/3}r+r^2\bigr).
$$

The first term is $O(\kappa)$ and the second tends to zero under the
volume--coupling relation. Hence a fixed sufficiently small $\kappa$ makes
the two real tests valid uniformly for large $N$.

For interval averaging set
$p(\tau)=\log Z_1(e^\tau-1)$ and
$\gamma=p'(\tau)/(1+m)$. The logarithmic displacements of $m\pm r$ differ
from $\pm r/(1+m)$ by $O(r^2)$, and the integrated curvature bound gives

$$
C_4Vr^2+
2r\int_{\tau-2r}^{\tau+2r}p''(y)\,dy.
$$

The integral of this common upper bound over $I$ is at most $\alpha w$ by
the stated definition of $d_I$, after decreasing $\kappa$. Removing the
set where the upper bound exceeds one leaves the claimed exceptional
subset of length at most $\alpha w$.

The centering estimate on $G$ is then explicit. With
$Y=\partial_m\log p_\eta(m)-\gamma$,

$$
\log\left(e^{-\gamma u}
\frac{p_\eta(m+u)}{p_\eta(m)}\right)
=uY+E(u),\qquad |E(u)|\le |u/r|^2.
$$

The Hilbert--Schmidt bound controls the second derivative. The real
exponential moment of $Y$ is bounded by the two centered real tests, so at
$|u|\le r/2048$ the numerator variation is small. Applying the sector
comparison separately at $m+u$ and $m$ costs only the exponentially small
exceptional contribution. Therefore

$$
\left|e^{-\gamma u}Z_\eta(m+u)\right|
\ge\frac78 Z_\eta(m).
$$

This lower bound is what permits division before Cauchy's formula.

## 3. Row support and common supremum

The local row input uses the sitewise norm

$$
L(r)=\min\{\|r\|_{4/3},g^{-1}\|r\|_2\}\le1.
$$

The row theorem permits every ordered source of degree $2h\le12V$ and
allows rows and supports to depend measurably on all links. At a fixed
gauge field the mass derivative freezes those rows, so Cauchy's formula
applies to each fixed list. The finite-dimensional row sets and finite
support unions are compact, allowing the supremum to be taken before the
link integral as stated. No triangle inequality for the minimum defining
$L(r)$ is needed or asserted.

For arbitrary lists $H=1$. For two disjoint odd groups of sizes $l$ and
$2h-l$ at cyclic separation $s$ along one axis,

$$
H=l(2h-l)e^{-as},\qquad a=\log(1+b).
$$

The common event and common pressure buffer do not depend on these row
choices. For unrestricted Euclidean unit rows, the proof correctly adds
the factor $g^{-2h}$; it does not silently identify Euclidean and
$L(r)$-normalized rows.

## 4. Analytic disk and derivative bounds

The local row estimate on $G$, multiplied by
$|e^{-\gamma u}|$, and the lower denominator bound give

$$
\int\sup_{\rm lists}
\left|\frac{J^\eta_{2h}(z)}{Z_\eta(z)}\right|d\mu_{\rm g}
\le4HC^h,\qquad |z-m|\le d_*.
$$

The normalized source is analytic in this disk. Cauchy's formula gives,
for every integer $j\ge0$,

$$
\int\sup_{\rm lists}
\left|\partial_m^j
\frac{J^\eta_{2h}(m)}{Z_\eta(m)}\right|d\mu_{\rm g}
\le4j!d_*^{-j}HC^h.
$$

The derivative includes denominator derivatives because the whole ratio,
not only the numerator, is placed inside the Cauchy integral. The same
exceptional set remains valid for all $j$.

## 5. Growing orders and separation

The differentiated winding estimate is the displayed source bound for
vacuum spin differences, hence for $h=0$:

$$
\int\left|\partial_m^j\left(
\frac{p_\eta(m)}{Z_\eta(m)}
-\frac{p_\xi(m)}{Z_\xi(m)}
\right)\right|d\mu_{\rm g}
\le C_7j!d_*^{-j}N^3(1+b+d/2)^{-N}.
$$

It follows by applying the winding estimate at $m+u$ for
$|u|\le d_*$, multiplying by $|e^{-\gamma u}|$, using the centered
partition comparison, and then applying Cauchy's formula. This remains a
valid vacuum-difference bound for every derivative order $j$. Separately,
(3) controls normalized sources of every degree $h\le6V$, but it makes no
derivative claim for their seam differences. The following decay conclusion
is a separate rate restriction.

At $g^2=1/\log N$, with $m/g^2\to\mu>-\alpha_*$ and $s/N\to\xi_0>0$,
take $h=o(N/\log N)$ and

$$
U=\limsup\frac{j(\log N)^2}{N}<\infty.
$$

For every center use $p_0=4$ in
$\log d_*^{-1}\le p_0\log N+O(\log\log N)$. For included interval
centers with $w\ge c_2g^2$ and $\alpha\ge\beta^{-C_8}$, the proof uses
$p_0=2$. Since

$$
\log(j!)\le j\log N
$$

and $h\log C=o(N/\log N)$, the logarithm of the derivative and exterior
cost is bounded by $(p_0+1)U\,N/\log N+o(N/\log N)$. The separated
factor contributes

$$
-as=-\xi_0(\mu+c)\frac{N}{\log N}+o(N/\log N),
$$

and the strict condition

$$
(p_0+1)U<\xi_0(\mu+\alpha_*)
$$

leaves a positive exponential margin after choosing $c<c'<\alpha_*$ close
enough to $\alpha_*$. The polynomial factor
$l(2h-l)\le(12V)^2$ contributes only $O(\log N)$ and is negligible.

The source derivative bound itself remains valid when $j$ or $h$ grows
faster, subject to $h\le6V$; only the stated exponential decay estimate is
not proved beyond the displayed growth regime. No uniform sum over all
degrees follows.

## Limitations

1. The local row theorem, residual inverse, defect-cost comparison, and
   pressure inputs are cited suppliers; the finite replays do not replace
   their analytic hypotheses.
2. The zero-free disks have radii tending to zero as $N$ increases and $g$
   tends to zero.
3. The exceptional mass centers omitted from $I$ are distinct from the
   common gauge event $G$; the latter's complement $G^c$ is controlled by
   the sector comparison. All center changes must remain within the
   supplier's stated real and complex buffers.
4. The source estimate is for $2h\le12V$ (equivalently $h\le6V$) with the
   displayed $C^h$ and derivative costs. The exponential decay conclusion
   is only under the stated growth condition; no all-orders or signed
   continuum conclusion follows.

Signed by OpenAI Codex /root/scope, under Li Botao.
