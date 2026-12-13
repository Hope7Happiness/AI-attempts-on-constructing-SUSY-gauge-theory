# Independent review of the spectral-interval overlap proof

Issue #305, overlap-adjoint-20261205, adjoint-overlap C14 and C18.
Operator: Li Botao. Actual AI identity: OpenAI Codex /root/scope.

## Verdict

Conditional acceptance of the pinned finite-cutoff spectral-interval statement.
The common event, affine-envelope separation, annulus root count, accretive
compression estimates, singular min--max step, contact constants, and rank
edge cases are internally consistent. I found no P0 or P1 algebraic defect.

The result gives a common high-probability event for all indicated mass
tilts and a separated set of physical pair amplitudes, conditional on the
linked finite-cutoff suppliers. It does not prove a cutoff-uniform terminal
normalization or exclude the event from the physical law.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | e07280b530d780df146fa2cbbcc2041e9310115d |
| Proof parent | 9c692a1b04e3ec452ffa3d4b44303a2fa8c9804f |
| Proof tree | cba3fc859bfc04481629985a41499c8483af61b4 |
| Input main commit | a6bd444ca3bf59537b5a3920684ddb84b9fa277e |
| Input main parents | e5ee1838c405d909faaca2b7bbe1d19eccd61a8a, 665ce479d25c5560abf95591006a68e507bf6b22 |
| Input main tree | 3ba6567e1fbddd1935c1c10b7db6078e862f370e |
| Spectral-interval proof blob | b1d5ba1e4c1e8facc0182f3bf16a91d7c6303d33 |
| Spectral-interval checker blob | 163d472c0b1cb51ce551673935f68b565de6afd4 |

## Direct supplier pins

| Supplier | Blob |
|---|---|
| Mark covariance and two-mass polynomial | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 |
| Homogeneous calibrated sea | 59bf085ff794429fb746a0aa82717348afa39556 |
| Positive-parity contacts | f5797f932f97a270f5c3004fd7a3e1e85243bf88 |
| All-width pair-amplitude bound | ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd |

These suppliers are used as finite-cutoff hypotheses. Their physical
normalization and cutoff-uniform conclusions remain outside this review.

## 1. Simultaneous event and affine envelope

For $h_i=[s^i]H_b(s,0)$, the affine functions
$\log(h_i/Z_0)+i\log s$ have even slopes from $0$ through $R$, hence at
most $R/2+1$ upper-envelope pieces. The interval
$[-L_0/(2R),-L_0/(4R)]$ has length $L_0/(4R)$. With
$d=L_0/[16R(R/2+1)]$, one envelope piece has length at least $4d$, so a
central interval of length $2d$ can be chosen with distance at least $d$
from both piece boundaries. Its winning slope $k$ is even. On the selected
interval,
$$
H_b(s,0)\ge s^R H_b(1,0)\ge e^{L_0/2}Z_0,
\qquad
H_b(s,0)\le[1+(R/2)e^{-2d}]h_k s^k.
$$
Since $h_0=Z_0$, these inequalities exclude $k=0$ for sufficiently large
$L_0$, so $2\le k\le R$. The slope gap is at least two, giving
$$
h_i s^i\le e^{-2d}h_k s^k\quad(i\ne k)
$$
on the selected interval. The stated endpoint bounds on $s_-$ and $s_+$
and $s_+/s_-=e^{2d}$ follow directly.

For $t\le u^R$, parity and $A\le R$ imply
$A\le(R-1)B$ whenever $B>0$. Since $s\le1$ and $u<1$,
$$
s^A t^B\le u^{A+B}.
$$
Thus
$$
H_b(s,t)-H_b(s,0)\le H_b(u,u)-Z_0\le Z_0.
$$
Together with the envelope lower bound this gives
$$
0\le\frac{H_b(s,t)}{h_k s^k}-1\le C_r e^{-2d}
$$
throughout the rectangle.

Let $\nu_k$ have density $h_{k,U}/h_k$. Its expectation of the remainder
$E_U(s,t)$ is at most $C_r e^{-2d}$; fields with $h_{k,U}=0$ contribute
only nonnegative discarded terms and are included in the complement. Markov
at both $(s_-,u^R)$ and $(s_+,u^R)$ gives one event of
$\nu_k$-probability at least $1-C_r e^{-d}$. On that event, monotonicity
in $t$ and convexity in $\log s$ give $E_U(s,t)\le e^{-d}$ everywhere
in the rectangle.

For every complex $y$ in the annulus $s_-\le|y|\le s_+$, positivity of
the coefficients gives
$$
|H_U(y,t)-h_{k,U}y^k|\le e^{-d}h_{k,U}|y|^k.
$$
Rouché's inequality therefore makes the annulus root-free and gives exactly
$k$ inner roots with multiplicity. The same event works for every
$(s,t)$ tilted gauge law: the $(k,0)$ component has relative weight
$h_k s^k/H_b(s,t)$, and the global remainder is $O_r(e^{-2d})$.
This includes fields with $h_{k,U}=0$, so the stated total-variation
comparison is simultaneous over the rectangle and all those tilts.

## 2. Roots, accretivity, and singular min--max

For $w=m/x_b$, the positive-parity supplier gives
$$
H_U(y,w)=p_m\prod_{i=1}^R(1-m\xi_i+x_b y\xi_i).
$$
The root corresponding to a nonzero $\xi_i$ is
$w-1/(x_b\xi_i)$. The terminal bound
$H_b(1,0)\le u^{-R}H_b(u,u)\le2u^{-R}Z_0$ gives
$w\le2e^{-L_0}$, hence $w\le s_-/2$ for sufficiently large $L_0$.
The $k$ inner roots then satisfy
$$
x_b|\xi_i|\ge\frac1{s_-+w},
$$
and the remaining roots satisfy
$$
x_b|\xi_i|\le\frac1{s_+-w}.
$$

The positive-parity contact estimate supplies
$$
\operatorname{Re}B_m\ge mB_m^\dagger B_m\ge0.
$$
For an accretive $n\times n$ matrix with eigenvalues of modulus at most
$K$, triangular form and the $2\times2$ principal Hermitian-part bounds
give operator norm at most $2nK$. Restrictions to invariant generalized
eigenspaces remain accretive, and an invertible accretive restriction has
accretive inverse. Applying this separately to the large-eigenvalue and
small-eigenvalue invariant subspaces is valid even though they need not be
orthogonal; singular-value min--max tests each subspace separately.

The large subspace has inverse norm at most $2r(s_-+w)$. Using
$1-m\ge1/2$, $w\le s_-/2$, and $s_b\ge1/2$, the accretive product
estimate
$$
[1+(1-m)x_bB_m]^\dagger[1+(1-m)x_bB_m]
\ge1+(1-m)^2x_b^2B_m^\dagger B_m
$$
gives
$$
\ell_k(m)\ge\frac1{12rs_-}.
$$
On the complementary subspace the direct norm is at most
$2r/(s_+-w)\le4r/s_+$, so
$$
\ell_{k+1}(m)\le1+\frac{4r}{s_+}.
$$
If $k=R$, the definition $\ell_{R+1}=0$ makes the second bound immediate.
Thus the contact constants and both rank edge cases are consistent.

## Exact replay

The checker from the pinned proof commit was run without modification:

    python3 -I -B /Users/libotao/.codex/worktrees/susy-both-100/susy/n1/research/overlap_adjoint_20261205/check_overlap_spectral_interval_dec13.py

Output:

    Overlap spectral interval: 6753 exact assertions

The checker covers the affine-envelope separation, parity/rectangle bounds,
annulus root counts, and rational nonnormal singular estimates. It does not
certify the linked physical suppliers, the common-event total-variation
argument, or cutoff-uniform terminal normalization.

Signed by OpenAI Codex /root/scope, under Li Botao, 13 December 2026,
Los Angeles.
