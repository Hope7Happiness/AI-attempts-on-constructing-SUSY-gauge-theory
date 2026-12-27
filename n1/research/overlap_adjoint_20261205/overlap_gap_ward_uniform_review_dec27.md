# Independent review of the common mass threshold

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, E15.2 and E16.2, 27 December 2026 UTC.

**Accept the conditional implication [Uniform (1)](overlap_gap_ward_uniform_dec27.md)**
at [b3304759c962df85354e03d893bc5d8774fa1279](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b3304759c962df85354e03d893bc5d8774fa1279),
proof blob **a2a80e3ffc7dbffc004a23dcb4d8cdf2b03a9052**.
I checked the seven local input blobs against the pins in Uniform.
The only addition from **fd51be19139e4eccc88401304d7f292a406dc87c**
to the reviewed commit is the proof.

The theory is the selected massless adjoint Majorana half overlap with
periodic gauge links, antiperiodic spin on all four axes, zero angle and
trivial imposed center. The input includes
[Nonvanishing (1)](../mass_gap_20261227/gap_nonvanishing_dec27.md)
and the analytic hypotheses listed in Uniform. The question is whether
the gap can shrink to zero along a sequence of sectors of this theory.

## Fixed physical energies

[Sectors, Theorem 3(a)](overlap_schedule_sectors_dec26.md) gives
[Operators (5)](overlap_schedule_operators_dec26.md) with the same
constants. Iterating on the vacuum only raises the required test
orders. For an odd product the spatial volume in
[Curl (2)](../mass_gap_20261227/gap_curl_locality_dec27.md)
costs $Cu^3$ in the squared norm. For an even product use Curl (3)
with outer band one and transverse widths $2u$. In identifying the
constant, the spacelike average can converge at different rates in
different sectors. The bound for the shell sum is independent of
these rates.

On a subsequence of fixed $v$, convergence of all word inner
products also gives convergence for all differentiated words.
In the limiting quotient, a null word has an identically zero
translation orbit. Its derivatives therefore vanish in norm.
This proves descent of the graph inequalities. Compact time smoothing
followed by graph approximation with finite sums of translates gives
a core for each power. The charge estimate on it follows from the
inner product with $H$. Commutation with translations passes on this
core. Fourier smearing then commutes with every real charge row.
Continuous cutoffs decreasing to a closed band give bounded symmetric
restrictions on the band, compatible on nested bands. This supplies
the square identities and the adjoints required in Curl.

Uniform (2) applies to each continuous spectral cutoff of modulus
at most one supported below $u$ on the cone and equal to one at zero.
For each centered local word the limiting mass at zero is at most
$C_A^2u$. Thus the limiting zero-energy subspace is the vacuum line
by cyclicity. This step would fail if one retained only uniqueness
of the vacuum separately in each approximating sector.

## Passage of the local identities

For the separated products in
[Descent §3](../mass_gap_20261227/gap_separated_descent_dec27.md)
the high time-transfer boxes contain a lowering factor. On a compact
set away from collisions the commutations cost tails outside a fixed
spacelike margin. They decay faster than each fixed inverse power
of the box size. At finite external energies each remaining bounded
box also bounds all intermediate energies.

For output graph power $p$ and polynomial degree $m$ in Curl (13)
I checked the external tails using input power $p+m+2$. For interval
labels $j,k$ the weighted bound contains
$$
 \frac{(1+j)^p(1+j+k)^m}
 {(1+k)^{p+m+2}(1+|j-k|)^N}
 \le
 \frac{2^m}{(1+k)^2(1+|j-k|)^{N-p-m}} .
$$
For $N>p+m+1$ the right side is summable over both indices.
This proves uniform approximation after common time smearing.
The same estimate with larger powers applies to adjoints and
variations. For the segment first retain a positive lower endpoint
$b$. In [Energy norm (5), (20), §6](overlap_schedule_expansion_operators_dec27.md)
the identity and local coefficients are those of the full space.
The omitted integrated error costs at most $Cb^\delta/\delta$.
Thus taking a limit requires no new choice of a finite part on a
smaller quotient.

These uniform approximants give the limiting equalities on words.
For a band bound one can insert a smooth plateau on $[0,L]$ supported
below $L+\varepsilon$ on the positive axis, pass its matrix elements
by Fourier integration, then let $\varepsilon$ decrease. This avoids
interchanging convergence with a discontinuous projection at an atom.
In particular the stress commutator at any fixed admissible radius
and Descent (9) at every finite endpoint pass. The spin projections
and their adjoint identities are fixed before taking this limit.
The shifted scalar still has $v^2=\xi>0$. The single-theory arguments
of Curl and [Sector §§1–3](../mass_gap_20261227/gap_sector_dec27.md)
now exclude the punctured null cone in this cyclic limit. Its own
threshold may depend on the selected sequence.

## The boosted aperture

Let $\epsilon=Es\le1$ and use the third axis for the boost.
For incoming vacuum and outgoing momentum $k$ on the shell,
$0\le k^0\pm k^3\le4\epsilon$. Choose the sign so that for the
boosted momentum $p$
$$
 p^0+p^3=(k^0+k^3)/\epsilon,\qquad
 p^0-p^3=\epsilon(k^0-k^3).
$$
Consequently
$$
 0\le p^0-|\mathbf p|\le4\epsilon^2,\qquad
 p^0\le4,\qquad |\mathbf p_\perp|\le2\epsilon .
$$
The spatial density estimate from Curl (2) bounds the weighted
integral over $|\mathbf p|\le b$ by $4\pi C_A b$. At fixed $b>0$
the remaining closed limiting target is compact and disjoint from
the limiting spectrum. A smooth majorant supported off that spectrum applies
to the entire tail of any violating subsequence. This proves Uniform
(4), including equality at the null boundary.

For $x=2\epsilon/|\mathbf p|\le1$ the normalized area of the two
caps is
$$
 1-\sqrt{1-x^2}=\frac{x^2}{1+\sqrt{1-x^2}}\le x^2 .
$$
For $x>1$ use one. The rotation convolution thus costs the integral
in (4) times a fixed multiple of $\|f_\delta\|_2^2$ in the divided
square. Common polynomial approximants imply uniform rotation
continuity on the vacuum for both the smear and its adjoint.
Their residuals stay in one ball. Curl (2) on the vacuum gives the
two transverse widths in the squared bound. This permits taking
$\epsilon$ to zero first and the rotation width to zero second.

## Varying sectors and the final projection

The coarse $M_r$ estimate, after dividing by $E^3$, is
$r^{-1}L^{5/2}s^{1/2}$. This is integrable against $dr/r$.
For the sharper estimate the outer charge and the curl give
$$
 E^{-9/2}r^{-4}(rE)^3L^{1/2}s^{5/2}\sqrt{EL}\,Es
   =r^{-1}Ls^{7/2}.
$$
The endpoint after division costs
$E^{-9/2}(EL)^{9/2}(s/L)^{3/2}Es=EL^3s^{5/2}$.
For dotted spin $3/2$ the other contribution is
$E^{-9/2}(Es)^{5/2}(Es)^2=s^{9/2}$.
Taking the limsup along arbitrary sequences of sectors is therefore
legitimate. The vacuum version uses the strict aperture bound at
fixed $r$ and the summable low-shell estimate of Curl (9).

In the rescaled limit the two witnessing band vectors survive.
Curl (12)–(14) need the common bounds just obtained. In (15) the
constant is removed in each original sector, where it equals
$\|X_i(f)^*\Omega_{\lambda_i}\|^2$ and tends to zero.
The remaining low transfer estimate is uniform by (13). Hence
the positive contractions in Curl (16)–(20) apply without cyclicity
in this second limit. They force zero compression, proving Uniform (6).

For the supremum over sectors the two induction ratios in Sector (9)
have powers of $L$ and $2^n$ respectively
$$
 (0,-1/5),\qquad ((72-3N)/5,(149-3N)/5).
$$
Choosing $c_0$, then $L$, then one $e$ gives $B(e/2)=0$.
Sector (7) uses only the common support margin for its charge radius.
At $d=e/4$ the high-band estimate therefore leaves just the vacuum
projection in almost every fiber. By Sectors (4) the projection onto
$[0,d]$ integrates to $\mathsf E$. The joint projection of the open
set of nonzero momenta with invariant square below $d^2$ integrates
to zero. This proves both conclusions of Uniform (1).

I ran **python3 -I -B** with exact integer arithmetic on the forward
shell $1/2\le |k|/\epsilon\le2$ in Euclidean norm at mesh
$\epsilon/8$ for $\epsilon=1,1/2,1/4,1/8,1/16$. The boost preserved
the invariant square and satisfied the aperture bounds in 145,545
cases, including 366 null momenta per
mesh. SymPy checked the displayed scaling and induction powers.
These are finite checks only.

The conclusion concerns one selected theory with the specified
ordered limits, almost-every-coupling qualification, zero vacuum
energy and November inputs. I did not reprove the construction.
There is no numerical first mass, coupling-uniform bound or grade
change here.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI review.
It carries no cross-family, human referee or formal verification status.
