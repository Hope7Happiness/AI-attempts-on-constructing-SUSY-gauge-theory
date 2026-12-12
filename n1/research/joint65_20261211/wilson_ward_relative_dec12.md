# Relative Wilson Ward estimates and local zero counts after gauge restriction

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana, C14/C18 at the [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) B08 interface.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **3e219cd4244fdb40c252ff0aa2697d4fa638cf06**.
[Complex zero estimate and common determinant comparison](wilson_ward_zero_count_dec12.md)
**f05a0c1712f3832a3db5bf1ce0579825eac6911a**.

## 1. Simultaneous estimates in the complex mass plane

Keep the [full family and table of polynomials](wilson_ward_zero_count_dec12.md),
with $t=N/3$, $3\mid N$, $V=N^4$, $\beta=4\log N$ and
$\beta^{-1/10}\le s\le s_0$. Let $M=V s^4$. In particular
$M=V\beta^{-2/5}$ at the smallest choice. For each polynomial
$Q$ in the table use the corresponding partition power $b$.
Put $0<h<1/8$. There is a finite collection of open disks
of total radius at most $hs$, common to all four polynomials,
such that on $|m|\le 2s$ outside these disks,

$$
 \boxed{\displaystyle
 e^{-C M(1+\log(1/h))}
     \le \frac{|Q(m)|}{Z_{\rm g}^b |L_s(m)|^b}
     \le e^{CM}.}                                                    \tag{1}
$$

Here $L_s$ is exactly the analytic comparison in §4 of the
cited proof. The upper estimate holds on the disks too.
Consequently outside the disks the absolute value of each
of the following ratios is between $e^{-CM(1+\log(1/h))}$
and $e^{CM(1+\log(1/h))}$, increasing $C$ if necessary.

$$
 \frac{P}{Z_N^2},\qquad \frac{\widehat\delta}{Z_N^2},
 \qquad \frac{P}{\widehat\delta},\qquad
 \left(\frac{P}{\widehat\delta}\right)' .
                                                                    \tag{2}
$$

The derivative in (2) uses the fourth polynomial divided by
$\widehat\delta^2$. The lower estimate on the denominator in
(1) costs the factor with $\log(1/h)$ in the upper estimate
on each ratio as well. No sign follows.

For the proof assemble the zero lists in (8) of the cited
proof into one multiset of length $n\le CM$. For $n=0$ no
disks are needed. Otherwise mark every center whose open disk
of radius $jhs/(3n)$ contains at least $j$ points of the list,
for any $1\le j\le n$. Starting at the largest radius, retain
disjoint disks greedily until every marked disk intersects one
of at least its radius. This is finite since each retained disk
contains a list entry. The tripled disks cover the marked
centers and have total radius at most $hs$ by counting entries.
At each unmarked center the ordered distances are bounded
below by $jhs/(3n)$. For $|m|\le2s$ every list distance is
at most $16s$ since each zero lies within $12s$ of a center
of modulus at most $3s/2$. Hence for **each** polynomial,

$$
 \prod_{j\ \mathrm{its\ listed\ zeros}}
          \frac{|m-m_j|}{32s}
 \ge \prod_{j\ \mathrm{entire\ list}}\frac{|m-m_j|}{32s}
 \ge (h/96)^n n!/n^n \ge (h/(96e))^n .
$$

For the last step integrate $\log x$ from one to $n$.
Equation (8) there gives (1).

On any real interval $I\subset[-s,s]$ of length $w>0$ and
$0<\alpha<1$, choosing $h=\alpha w/(32s)$ excludes length
at most $\alpha w$ even after the disk enlargements below.
For $s=\beta^{-1/10}$, fixed $A>0$ and
$\alpha w\ge\beta^{-A}$ the logarithmic losses in (1)–(2)
divided by $V$ tend to zero. This includes shrinking windows
of either sign and both exact integrated determinants.

## 2. Exponentially small complements in these units

For a measurable real multiplier $0\le\Phi(U)\le1$ independent
of mass, let the failure set be $\{\Phi\ne1\}$. Use the original
pure gauge probability $\mathbb P_{\rm g}$ on the same thermal
torus. Suppose

$$
              \mathbb P_{\rm g}(\Phi\ne1)\le e^{-D}.                 \tag{3}
$$

Use $\Phi$ in each original row integral separately, including
the corresponding vacuum for $Q=Z_N$. Denote the resulting
polynomials by $Q_\Phi$, taking the indicated derivative only
after the two restricted determinants are formed. The original
normalizations in (2) can still use $Z_N$ unchanged. One has

$$
 \sup_{|m|\le 4s}
   \frac{|Q_\Phi-Q|}{Z_{\rm g}^b|L_s(m)|^b}
                     \le \exp[-D/2+CM] .                           \tag{4}
$$

Indeed the pointwise estimate in
[Sections 2 and 4 of the zero estimate](wilson_ward_zero_count_dec12.md)
for each vacuum or two-row minor in units $|L_s(m)|$ is
bounded by

$$
 (C/s)\exp[C(M+V/N^2+\sqrt{VE})]
$$

for $|m|\le 6s$, where $E$ is the sum of face deficits.
The same row norms apply before gauge integration with the
two constant square profiles if the multiplier is translation
invariant. For general $\Phi$ keep the original point probe
and sum only the sink, at cost at most $N^3$, absorbed by
$e^{CM}$. Twice the exponential cost still integrates to at
most $e^{CM}$ under the pure law, since $1/\sqrt\beta\le s^5$.
Cauchy–Schwarz against the indicator gives (4) on one row.
Telescope independent products, using the unrestricted bound
for all other factors, including partially restricted ones.
For the response numerator differentiate the needed differences
and factors by Cauchy's formula at radius $N^{-4}$, using
$|L_s'/L_s|\le CV/s$ as in the input. This proves (4).
No conditional determinant has been divided out.

Consequently for a sufficiently large absolute $C_0$, whenever

$$
         D\ge C_0 M(1+\log(1/h)),                                    \tag{5}
$$

the true relative errors satisfy simultaneously

$$
 \boxed{\displaystyle
 \left|\frac{Q_\Phi}{Q}-1\right|\le e^{-D/4},
 \qquad
 \left|\frac{P_\Phi/\widehat\delta_\Phi}
                {P/\widehat\delta}-1\right|
       +\left|\frac{(P_\Phi/\widehat\delta_\Phi)'}
                     {(P/\widehat\delta)'}-1\right|
                          \le 12e^{-D/4}.}                            \tag{6}
$$

The domain is that of (1). Indeed divide (4) by the first
bound in (1). For the ordinary ratio use
$2e^{-D/4}/(1-e^{-D/4})$ and for the derivative use
$(3e^{-D/4}+e^{-D/2})/(1-e^{-D/4})^2$.
Condition (5) ensures $e^{-D/4}\le1/4$ eventually.
At real masses this preserves all four signs, including the
orientation of the physical mass response.

## 3. Inside the excluded disks

The preceding comparison also controls the number of zeros
inside each connected group. We give the details since
individual mass roots may have high multiplicity. Increase
each radius by a common factor strictly between one and two,
chosen so that the boundary circles have no tangencies or
triple intersections. Discard coincident duplicates first.
If three distinct centers are noncollinear, the intersection
point would be affine in the squared factor by subtracting the
three circle equations, leaving a nonidentical quadratic or
linear equation. For collinear centers the two subtracted
equations are inconsistent except possibly at one factor,
since at factor zero their projected midpoints differ.
Thus only finitely many factors are forbidden.

For each connected component of this enlarged union meeting
$|m|\le s$, its diameter is at most $4hs$ by summing
diameters along intersecting chains. Its closure lies in
$|m|\le 2s$. On its full boundary, including inner components,
(1) and (6) give $|Q_\Phi-Q|<|Q|$. By the argument principle
applied along every boundary with its induced orientation,
$Q_\Phi$ and $Q$ have exactly the same number of zeros inside,
counting multiplicity. Indeed the homotopy
$Q+\lambda(Q_\Phi-Q)$, $0\le\lambda\le1$, has no boundary
zeros. There are no zeros of either polynomial elsewhere
in $|m|\le s$. Every zero of either polynomial in that
smaller disk can therefore be matched with a zero of the other
within $4hs$, by bijections on the full components. The
partner may lie just outside $|m|\le s$.

On a real interval whose endpoints avoid the disks the parity
of the real zero count agrees for the two polynomials, by the
endpoint signs. Complex multiplicity matching alone would not
identify a real root of even multiplicity. No corresponding
separation of the numerator and determinant zero sets is
assumed.

## 4. The original retained integral

Use precisely the [retained multiplier of PR #518](../wilson_compact_ward_root/wilson_current_relative_tail_20261212.md),
blob `cd4a28c268556d22e5960c87575541139b518eab`, equal to one
at $E/V\le3/2$. Markov's inequality at half coupling gives

$$
 \mathbb P_{\rm g}(\Phi\ne1)
 \le 2^{9V}e^{-3\beta V/4}\le e^{-\beta V/2}
$$

eventually. Thus $D=\beta V/2$ is available and for
$s=\beta^{-1/10}$ we can take $h=\exp(-c\beta^{7/5})$
with sufficiently small fixed $c>0$. In particular
$4hs$ tends to zero faster than every fixed power of $1/N$.
The resulting complement bound (6) uses the actual determinants.
It holds off intervals of total length at most $4hs$. It
neither assumes nor implies a lower bound at a prescribed
mass in one of those intervals.

A stronger gauge restriction is possible. For the indicator
of $\beta E\le A V$ with $A>18\log2$, (3) holds with
$D=(A/2-9\log 2)V$. At the same $s$ the choice
$h=\exp(-c_A\beta^{2/5})$ satisfies (5) for small enough
$c_A>0$. Thus the normalized quotient and its response can
also be compared relatively after removing the whole large
energy tail on this scale. The full law is still used when
testing a candidate mass.

[Finite checks](check_wilson_ward_relative_dec12.py)
test the common covering, deleted factors, response
comparison, and polynomial root-count restrictions.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
