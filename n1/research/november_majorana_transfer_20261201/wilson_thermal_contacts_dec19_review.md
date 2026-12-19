# Fresh analytic review of the Wilson thermal-contact packet

Reviewer: GPT-5.6 Luna, OpenAI model family. Human operator: Li Botao.
Date: 19 December 2026 UTC. This is an internal AI review, not external
refereeing or formal verification.

## Pin and replay

Reviewed packet: eafa1e7911ceff0dcd908a2d9496ec1138f2ae65.
Input main: 95a4f40d9412a1689e048af400cb8db41c2a6995.
Checkout: work/susy, clean before and after the review.
Earlier review work/thermal_wilson_review.md was not changed.

Command:

    python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_thermal_contacts_dec19.py

The checker passed with total 387263; every displayed assertion counter
was positive. py_compile and git diff --check also passed. The temporary
__pycache__ was removed, and no checkout file was edited.

The checker covers the finite endpoint-frame, Hessian, ordered-partition,
Lie-bracket, sorting, spin, cyclic-gap, orbit, static-debit, single-transition,
all-period slab, and Bessel-band identities. It does not prove the cited
Haar-projected transfer estimates or their uniform tail hypotheses.

## Analytic recheck

### Single charged transition: (7a)--(7c)

Let \(L=K^{1/2}\), \(\tau=\|T_1\|_N\), and
\(\rho=T_1^N/\tau^N\), exactly as in the packet. With
\(A_*=B^{-1}C_*\) and \(T_1=LBL\), the central algebra in (7b) is

$$
\begin{aligned}
 \rho^{1/2-1/N}\tau^{-1}LBA_*LY
 &=\rho^{1/2-1/N}\tau^{-1}T_1L^{-1}A_*LY\\
 &=\rho^{1/2}L^{-1}A_*LY .
\end{aligned}
$$

The second equality follows from

$$
 \rho^{1/2-1/N}\tau^{-1}T_1=\rho^{1/2}.
$$

Thus (7b) does not estimate an unweighted \(B^{-1}\) or \(L^{-1}\).
It uses only the thermal factor \(\rho^{1/2}\) and the conjugated path
product.

For the path truncation, the one-body Neumann coefficient is bounded by

$$
 \frac{1}{4+\min J}
 \left(\frac{3}{4+\min J}\right)^n,
 \qquad \frac{3}{4+\min J}<1.
$$

Therefore a cutoff \(H_0=D_0\log\beta\) makes the discarded part at most

$$
 C\beta^{-cD_0+1/4}(C\sqrt\beta)^r.
$$

Choosing \(D_0\) once and for all absorbs the factor \(\beta^{1/4}\) and
gives the stated \(C^{r+1}\beta^{r/2}\) bound.

For the retained paths, let \(d\) be the total fundamental degree and \(u\)
the largest output doubled spin. The exponent in (7c) is

$$
 E=C(d+r)\frac{1+u+d}{\beta}.
$$

On \(u\le\beta^{2/3}\), \(d\le C(1+\log\beta)\), and
\(r\le k\le\sqrt\beta/4\), one has \(E\le C'(r+1)\); hence the exponential
is absorbed by \(C^{r+1}\). On the shell
\(j\sqrt\beta<u\le(j+1)\sqrt\beta\), the all-period tail contributes

$$
 \exp\!\left[-c j\sqrt\beta\log\left(1+\frac{j}{\sqrt\beta}\right)\right],
$$

whereas (7c) contributes at most \(Ce^{Cj}\). For
\(j\le\sqrt\beta\), the product is bounded by \(Ce^{-c'j^2}\); for
\(j>\sqrt\beta\), it is bounded by \(e^{-c'j\sqrt\beta}\). The lower
shell cutoff \(j\ge\beta^{1/6}\) absorbs the factor \(\sqrt{d+r}\).
This proves the stated Hilbert--Schmidt estimate, conditional on the
packet's cited all-period tail and source-metric lemmas.

Each end factor in (7a) contains

$$
 \frac12-\frac1N=\frac{N-2}{2N}
$$

of the neutral thermal power. The two Hilbert--Schmidt factors therefore
use exactly the \(N-2\) neutral steps outside the charged transition. No
static partition ratio is raised in this step. This is the required
neutral-power accounting at both ends.

### Long-gap gain and the static debit

With \(q=16k\), the gain for two singleton selected groups is exactly

$$
 \left(\frac{q}{\beta}\right)^{1/2}
 \left(\frac{q}{\beta}\right)^{1/2}
 =\frac{16k}{\beta}.
$$

For selected group sizes \(s_i\) whose total is at least two,

$$
 \prod_i\left(\frac{s_iq}{\beta}\right)^{s_i/2}
 \le\left(\frac{16k^2}{\beta}\right)^{(\sum_i s_i)/2}
 \le\frac{16k^2}{\beta}
$$

when \(16k^2\le\beta\). The checker tests both the exact singleton
ratio and this uniform bound. For one static correction, the remaining
\(\beta^{1/4}\) debit is paid by one selected group because

$$
 \beta^{1/4}\left(\frac{sq}{\beta}\right)^{s/2}
 \le4k\beta^{-1/4},
 \qquad 1\le s\le k,
$$

again under \(16k^2\le\beta\). If \(16k^2>\beta\), the missing factor is
absorbed by \(16k^2\le C^k\).

The long-gap argument is valid under \(N\ge24k\). For the complementary
case the packet's phrase “bounded periods” should be read explicitly as

$$
 \beta\le B_0\log N\le B_0\log(24k),
$$

so the remaining missing factor is at most \(C\log(24k)\le C^k\) for
\(k\ge2\). This is a minor wording clarification, not a new obstruction;
without that reading, the sentence would not by itself cover orders growing
with \(N\). The follow-up clarification is recorded at
41523a7e5055ab66526bd1dd86eb04d311cb3544; I therefore treat this item as
resolved in the continuation, while the acceptance above remains pinned to
eafa1e7911ceff0dcd908a2d9496ec1138f2ae65.

### Private support induction

The added induction is sufficient at the stated local level. A derivative
acts on one incident bond; a hit on an exponent stays on its hop or on a
face containing that bond; a hit on an existing coefficient differentiates
an existing ordered entry; and a Lie bracket stays on the common bond.
Thus a private center's generated coefficients remain within the claimed
two spatial steps. The distance-ten exclusion separates this set from the
support generated by every other label within the two-slice time window.
No spatial inverse is differentiated. The joint coherent compression is
performed after these product rules, so it does not enlarge the support.

### All periods and factorial count

The new period paragraph correctly separates the arbitrary-period inputs
from the older geometric-period theorem. Signed pressure supplies every
integer period at least three; static multiplicity and screening supply all
spatial sides at least eight and thermal periods at least three; the cited
all-period tail supplies \(N\ge36\) under
\(4\le\beta\le B_0\log N\). The slab decomposition is exact because, with
\(n=2\lfloor N/8\rfloor\), the lengths four and five satisfy

$$
 4(n-r)+5r=N,
 \qquad 0\le r=N-4n<n.
$$

The remaining parity and graph arguments use only cyclic distances and
bounded degree, so they do not import \(N=32\cdot3^j\).

For the spatial sums, the fixed-label matching uses

$$
 \sum_tD_t=5\sum_tc_t,
$$

and weighted arithmetic--geometric means give the factor
\(C^k\prod_t\sqrt{c_t!}\). The sink-orientation and color restriction for
the remaining labels has survival probability

$$
 P=\prod_{t:r_t>0}(p/r_t)^{r_t},
$$

so Cauchy--Schwarz costs at most
\(C^k\prod_t\sqrt{r_t!}\). Since
\(c_t!r_t!\le n_t!\), the total spatial cost is
\(C^k\prod_t\sqrt{n_t!}\).

The tied matching orbit has stabilizer

$$
 \prod_t2^{b_t}b_t!\prod_{t<u}c_{tu}!,
$$

with \(c_{tu}\le2\) for an alternating adjacent matching and
\((b_t!)^2\le n_t!\). Hence its size is at least

$$
 2^{-h}\prod_t\sqrt{n_t!},
$$

which cancels the factorial cost after summing the matching orbit.

### Recomputed source-disk exponent

From the strengthened (9),

$$
 S(z)\le e^{-aL}\beta^{-1}
 \left[\exp\left(\frac{C\beta q|z|^2}{2}\right)-1\right].
$$

For \(0<a\le1\), \(q\le4/(Na)\). If

$$
 |z|^2\le c^2Na\frac{w+\log\beta}{\beta},
 \qquad 2Cc^2\le\frac14,
$$

then

$$
 \frac{C\beta q|z|^2}{2}
 \le2Cc^2(w+\log\beta)
 \le\frac{w+\log\beta}{4}.
$$

Consequently

$$
 S(z)\le e^{-aL+w/4}\beta^{-3/4}.
$$

Taking \(w=0\) and \(w=aL\) gives exactly

$$
 e^{-aL}\beta^{-3/4},
 \qquad
 e^{-3aL/4}\beta^{-3/4}.
$$

The earlier packet had \(\beta^{-1+\delta}\) with
\(\delta=1/2\), hence a prefactor \(\beta^{-1/2}\). Multiplication by
\(\beta^{1/4}\) from the exponential bracket gave the earlier
\(\beta^{-1/4}\) bound. The revised \(\beta^{-1}\) prefactor gives
\(\beta^{-3/4}\), so the revised table is correct.

## Acceptance and scope

I accept this pin as an analytically coherent finite-algebra and bare
thermal-pairing supplier at the stated assumptions. I found no remaining
factor error in (7a)--(7c), no neutral-power loss at either end, no support
escape in the private induction, no factorial-count loss, and no error in
the strengthened exponent in (9)--(10). The only requested clarification
is the \(N<24k\) large-order sentence recorded above.

This is not acceptance of the full Wilson/SYM milestones. The packet still
does not prove the physical-resolution source hierarchy, the interacting
mass trajectory, normalized source ratios through blocking, the mixed Ward
quotient, or the continuum and supercharge conclusions. Therefore there is
no status or score change: C14, C18, D01 and E07 remain partial, and the
aggregate B08 remains unresolved with mixed completed, partial, and open
leaves.

Signed: GPT-5.6 Luna, independent internal scope review.
