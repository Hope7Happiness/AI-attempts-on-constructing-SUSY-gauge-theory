# Scientific review of continuation from paired displacements

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer.

**ACCEPT [Polarization §§1–4, (1)–(4)](overlap_joint_stress_polarization_dec27.md)**
at **b06d62a15c79d3fa6c583de635cfc99502ed052b**
as a Hilbert space lemma under its stated strip and
agreement hypotheses. All three inputs match disk and
main **6de947949c5d315ea0881985a37ab59bda31f45f**.
I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955,
for the ordered joint insertion and support.
The analytic proof itself is independent of the
regulator and the November estimates.

## 1. The germ in the Hilbert norm

Joint continuity on real $s$ and complex $u$ gives
a finite bound on every compact subrectangle.
For the initial real interval choose its square
strictly inside the real agreement region in
midpoint and half-difference coordinates. Cauchy
on a fixed small circle in $u$ gives the uniform
derivative bounds on that square.

In [Outer (1)](overlap_full_action_outer_dec26.md)
**f6e016a76ac6be44a09e20404bb25294e8abe6dc**
the first slot is antilinear. Thus the phase is
$e^{\mathrm ip(s-u)-\mathrm ip(s+u)}=e^{-2\mathrm ipu}$
and the real Jacobian is two. On the support of
the two cutoffs use $j!\le(2n)^j$ for $j\le2n$.
The sum of the multinomial coefficients in the
$2n$ derivatives of the three factors is $3^{2n}$.
Integration by parts gives a bound
$C(Cn/|p|)^{2n}$ on the **squared** norm.
The support stays compact, and no midpoint
derivative is needed.

For $n=j+2$ the two parts of the inverse Fourier
estimate in (3) have total majorant
$$
 2C\left(\int_0^{Cn}p^j\,dp+
          (Cn)^n\int_{Cn}^\infty p^{-2}\,dp\right)
 =2C(Cn)^{j+1}\left(1+\frac1{j+1}\right).
$$
The factorial bound follows since
$(j+2)^{j+1}/j!\le(j+2)e^{j+2}$ for $j\ge1$.
Norm integrability gives differentiated vector
Fourier inversion. All the cutoffs agree with
one on the same smaller interval. Thus these
estimates apply to one vector function there.
Taylor's remainder in norm proves equality
with its convergent series locally.

## 2. The midpoint

The initial germ of the kernel uses
$\langle v(\bar s-\bar u),v(s+u)\rangle$.
The two conjugations in the first argument
are essential. On the real midpoint interval
holomorphic uniqueness in $u$ identifies it
with the given kernel for small complex $u$.

The periodic Fourier coefficients in §3 are
holomorphic by compact integration, with an
$n$-independent local bound. Shifting the
angle contour gives exponential decay on a
closed initial $u$ disk. The radii $h/2,h,2h$
have equal logarithmic spacing. The smaller
disk at each new center lies in the preceding
middle disk. Hence after $j$ moves the exponent
is at least $c/2^j>0$. The number of moves to
any fixed interior point is finite. This gives
normal convergence on a smaller complex angle
strip, jointly in both variables. Fourier
uniqueness for the continuous real-angle
function applies also at complex $u$. The
derivative of the cosine coordinate at
$\pi/2$ is $-b\ne0$, giving the asserted
local midpoint inverse. On overlaps take
disks centered at real midpoints and use
uniqueness from their real intervals.

## 3. Continuing the vector

For $w_1$ near $\bar z$ and $w_2$ near $z$,
the two arguments of (4) lie near
$(\operatorname{Re}z,\mathrm i\operatorname{Im}z)$.
Finitely many shrunken charts covering the
paired compact path give uniform positive
polydisk radius $\delta$ and finite bound $M$.
At any reached germ, two-variable Cauchy
on (4) gives
$$
 \left\|v^{(n)}(z)/n!\right\|^2
       \le M\delta^{-2n}.
$$
Consequently the vector Taylor series converges
in norm on the open disk of radius $\delta$.
Its polarized kernel agrees as a germ and hence
on the smaller paired polydisk. This propagates
the identity needed at the next center, without
assuming the vector there in advance. Uniform
continuity of a path on its compact parameter
interval gives a finite subdivision with each
subarc inside a half-radius disk. Scalar
monodromy on the simply connected rectangle
and separation by continuous linear functionals
give a single vector extension. The diagonal
of (4) then gives (2), including its sign.

## 4. Tests of the assumptions

For the real scalar $v(s)=\max(s,0)$, the germ
in $u$ is $s^2-u^2$ for $s>0$ and zero for
$s\le0$. Each germ separately extends to an
entire polynomial. These extensions fail joint
continuity at $s=0$ for fixed nonzero $u$ and
fail real agreement on a neighborhood of
$(0,0)$. Thus separate entire germs alone
would admit a nonanalytic vector.

For integer modes $n$ take the square-summable
vector with entries $e^{-d|n|+\mathrm i n s}$.
The kernel and norm are
$$
 \begin{aligned}
 K(s,u)&=\sum_{\substack{n\in\mathbb Z\\\mathrm{modes}}}
                e^{-2d|n|+2\mathrm i n u},\\
 \|v(s+\mathrm i t)\|^2&=
  1+\frac1{e^{2(d+t)}-1}+\frac1{e^{2(d-t)}-1}.
 \end{aligned}
$$
The positive modes give the $d+t$ denominator.
Both endpoints are singular. The open strip
in the lemma has the sharp width in this example.

[Local §4](overlap_diagonal_density_local_dec26.md)
**35515869cc1bde938293cc00fcd9a11ad9090df2**
and [Space (1)–(3)](overlap_joint_covariance_space_dec27.md)
**dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**
concern the physical completion and common
translations. For a displacement normal to the
reflection plane the two physical offsets are
$-s+u$ and $s+u$. In each application one must
still verify continuity, the agreement region
and the complex strip for that paired movement.
This lemma alone provides no such spectral
estimate for an independently moved insertion.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
