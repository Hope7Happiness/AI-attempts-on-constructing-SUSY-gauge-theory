# Repeated endpoint averaging up to every fixed exponent below one half

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14/C18 at B08.
Separate pure and spectral estimates for [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
Human operator Li Botao. OpenAI Codex GPT-6 /root/wilson_review, derivation
and exact checks. 13 December 2026.

## 1. Scales and conclusions

Use the complete thermal operators, laws and conventions of
[smoothed transport §§1–3](wilson_smoothed_transport_dec13.md)
and [inner slopes §1](wilson_inner_slopes_dec13.md).
Thus $V=N^4$, $\beta/\log N$ lies in a fixed compact positive interval,
gauge and spatial spin are periodic and temporal spin antiperiodic.
At fixed integer $p\ge3$ put

$$
 \alpha=\frac{p}{2p+1},\qquad q=\beta^{-\alpha},\qquad
 T=\sqrt\beta,\qquad a_0=\beta q^4.
$$

Every constant and large-$N$ threshold below may depend on $p$.
For each fixed $B>0$, on a pure gauge event of failure probability
at most $e^{-BV q^2}$, at all real masses of the respective spectral
domains and every $t\ge0$,

$$
 \begin{aligned}
 \#\{i:\sigma_i(D_m)\le t\}&\le C_{B,p} V(t^4+q^4),\\
 V^{-1}|\operatorname{Tr}J(A^{-1}-A_{\rm f}^{-1})|
     &\le C_{B,p}(\beta^{-1}+q^4/u)
                    &&(\sigma_{\min}(D_m)\ge u>0).                 \tag{1}
 \end{aligned}
$$

Here $A=\mathrm{chir}\,D_m$, subscript $\rm f$ means identity links,
and $J$ is any site-diagonal spin contraction with color identity.
Wilson uses every large side and $D_W(m)$ on a fixed compact
subinterval of $(-1,\infty)$. Overlap uses $N=32\cdot3^j$,
its original smooth gauge collar and $D_m=m+(1-m)D$, $0\le m\le1$.
The count includes kernels. Each pure event uses its own regulator.

In the original signed Wilson thermal pressure, for $\tau=\log(1+m)$,

$$
 \frac{|\partial_\tau\log Z_1(m)-\partial_\tau\log P_m(1)|}{V}
       \le C_p q^2\qquad (|m|\le a_0).                              \tag{2}
$$

In particular this covers every fixed $|m|\le M/\beta$ eventually.
On the [residual disk band](wilson_residual_disks_dec13.md) the
all-center zero-free radius with its full normalized source bounds
can be taken to be $\kappa_p/(Vq^2)$ for some $\kappa_p>0$.
At $p=4$ the three exponents for the count remainder, pressure
slope and radius numerator are $16/9,8/9,8/9$, respectively.
No uniformity as $p$ grows is asserted.

## 2. Use reversed strips to control the midpoint error

Take one family of rectangles as in
[wide rectangles §§2–4](wilson_wide_rectangles_dec13.md), avoiding
one open-chain cut and disjoint in elementary gap-bond coordinates.
Use fixed transverse and time axes. Let $d\le l$ denote the short
and long sides. For any fixed $D_*>0$ we now allow

$$
          d\le D_*\beta^{(p-1)/(2p)},\qquad l\le D_*\sqrt\beta .
$$

At one time gap a path has $d$ links $X_i$ on the first slice,
$Y_i$ on the second, $\Delta_i=X_i-Y_i$, $M_i=(X_i+Y_i)/2$.
Let $f$ be one signed coordinate of the ordered quaternion product.
For $i\le j$ denote by $X_{i:j}$ the ordered product on this
subinterval, with empty product one, and likewise for $Y,M$.
Define
$$
 S=\sum_i|\Delta_i|,\qquad
 P=\max_{i\le j}|X_{i:j}-Y_{i:j}|.
$$
The scalar error satisfies
$$
 |f(X)-f(Y)-Df(M)[\Delta]|
         \le C S^2,\qquad
 |f(X)-f(Y)-Df(M)[\Delta]|\le C S P^2\quad(S\le1).                 \tag{3}
$$

Indeed the difference of the two prefix products at step $i$ is
their previous difference times $M_i$ plus their previous average
times $\Delta_i$. Their average is the previous average times $M_i$
plus one fourth the previous difference times $\Delta_i$. Iterating
both equations, the quaternion error before taking the coordinate is

$$
 \frac14\sum_{i<j}(X_{1:i-1}-Y_{1:i-1})
      \Delta_i M_{i+1:j-1}\Delta_j M_{j+1:d}.
$$

This is bounded by $P S^2/8$, and $P\le2$. On each suffix after $i$,
the corresponding midpoint derivative is bounded by $P+P S^2/8$,
by the very same identity on that suffix. Sum first in $j$ to get
the second bound in (3). The order of the factors is essential.

Call a gap path bad if some subinterval of length $k$ has squared
product difference greater than $L k\log\beta/\beta$, with $L$
a fixed large number. Otherwise $P^2\le Ld\log\beta/\beta$ and
$S\le d\sqrt{L\log\beta/\beta}\le1$ eventually. Thus the good
error is at most $C_L d^2(\log\beta/\beta)^{3/2}$.

For any prescribed set $I$ of distinct gap paths of the family,
all of which are bad, one has for any fixed $K>0$ by choosing $L$
sufficiently large,
$$
 \Pr_{\rm g}(\text{all paths in }I\text{ bad})
   \le \exp(C N^3(1+\log\beta))\,\beta^{-K|I|}.                     \tag{4}
$$
In fact choose an offending interval on each path, at most $d^2$
choices per path. In the original time gauge its product difference
has precisely the chord of the $1$ by $k$ strip with the axes
**interchanged**. These chords are gauge invariant and the strips
have disjoint elementary faces. On the new time circle choose a cut
avoiding at least half of the selected strips, possible by averaging
since $d<N/2$. This choice uses the fixed interval locations only.
In the new time gauge the retained normalized vector differences
use disjoint gap-bond coordinates, even for different lengths.
[Joint strip (1), §3](../joint65_20261211/joint_strip_law_dec12.md)
gives a moment for the exponential of one fourth the sum of the
retained scaled squares $\beta|1-U_{1\times k}|^2/k$, bounded by
$4^{|I|}\exp(C N^3(1+\log\beta))$. Indeed integrating independent
Gaussian tilts gives squared tilt cost $1/4$ per Gaussian squared
length by disjointness. Markov gains $\beta^{-L|I|/8}$.
This pays for the interval choices, proving (4).

## 3. From paired features to a wider rectangle event

In the feature argument of wide rectangles §2 clip each vector to
the ball of radius $1+1/d$ in place of the unit ball. The gradient
and off-diagonal derivative block norms are at most $e$ because
$(1+1/d)^d\le e$. Thus the same bijections and Jacobian bound hold
for $|t|d/\beta\le c$ with sufficiently small fixed $c$. The normal
feature variable $z_i$ has mean $M_i$ and covariance $(4\beta)^{-1}1$.
Its clipped mean differs from $M_i$ by at most $C e^{-c'\beta/d^2}$,
by integrating the four-dimensional Gaussian beyond radius $1/d$
around $M_i$. Independence and multilinearity give
$|\mathbb E g(z)\cdot\Delta-Df(M)[\Delta]|\le C d S e^{-c'\beta/d^2}$.
Since $S\le2d$ and $\beta/d^2\ge c_{D_*}\beta^{1/p}$, this error is
smaller than $\beta^{-3}$ eventually.

For gap paths $j$ use coefficients $t_j$ with $|t_j|d/\beta\le c$.
In the pointwise lower bound for the log feature ratio from
wide rectangles (2), besides $C t_j^2d/\beta$ it now suffices to pay

$$
 C_L|t_j|d^2(\log\beta/\beta)^{3/2}
   + C |t_j|d\,{\bf1}_{j\ {\rm bad}}\sum_i|\Delta_{ji}|^2.
$$

This follows from (3) and $S^2\le d\sum_i|\Delta_i|^2$.
As in wide rectangles §3, double the tilts in the feature comparison
and use Cauchy–Schwarz to remove the last random cost.
For any required fixed constant $C'$ on this cost, and sufficiently
small $c$, expand its exponential over subsets $I$ of bad paths.
Each subset term is bounded above by
$$
 \Pr_{\rm g}(\text{all }I\text{ bad})^{1/2}
 \left(\mathbb E_{\rm g}
   \exp\!\left[2 C'\sum_{j\in I}|t_j|d\sum_i|\Delta_{ji}|^2\right]
 \right)^{1/2}.
$$
For this use the product expansion of $1+{\bf1}_{j\ {\rm bad}}(e^{a_j}-1)$
and drop the subtracted one in the selected factors. **For this step**
impose $|t_j|\le C_*\beta/(dl)$ for a sufficiently small fixed $C_*$.
The Gaussian integral in wide rectangles §3 then costs in logarithm
at most $C N^3(1+\log\beta)+C\sum_{j\in I}|t_j|d^2/\beta$,
which is bounded by $C N^3(1+\log\beta)+C|I|$ since $d\le l$.
With $K=8$ in (4), summing over subsets costs at most
$C N^3(1+\log\beta)+C n l\beta^{-4}$ in logarithm for $n$ rectangles.

To telescope, set $t_j=s_i\sqrt{\beta/(dl)}$ on all gaps of
rectangle $i$, with $|s_i|\le C_*\sqrt{\beta/(dl)}$. The total
deterministic cost per rectangle is bounded by
$$
 C_L\left[s_i^2+|s_i|\,\frac{\sqrt{d^3l}(\log\beta)^{3/2}}{\beta}\right]
 \le C_{L,p,D_*}(s_i^2+|s_i|).
$$
Indeed the second multiplier is at most
$C\beta^{-3/(4p)}(\log\beta)^{3/2}$. For the joint tail on a subset
of rectangles only tilt those in the subset, so $n l\beta^{-4}$
here costs at most a constant per selected rectangle.
The eight signed coordinate choices, integer thresholds, product
expansion, coloring, cut average and Markov argument of wide
rectangles §4 now apply verbatim, with log allowance $(B+1)Vq^2$.
In its notation we obtain simultaneously on the stated size range

$$
 V^{-1}\sum_{y:\ X_{d,l}(y)\ge h}|1-U_{d\times l}(y)|^2
 \le C_{B,p,D_*}\big[(dl/\beta)e^{-c h}
                              +(dl)^2 q^2/\beta\big]               \tag{5}
$$

for all thresholds $h\ge0$ and orientations, with failure probability
at most $e^{-BV q^2}$. The one-cut costs and the logarithm of the
number of tests are $o(Vq^2)$.

## 4. The repeated endpoint changes

Use the path $P(x,y)$ and normalized tent weights of smoothed
transport §2. The scalar $P$ in §2 above is no longer used.
Fix a column $y$ and let $r_x=1+\operatorname{dist}(x,y)$.
At stage $i$ take $w_i(x)=r_x^{i/p}$ and put
$$
 F_p(x)=P(x,y),\qquad
 F_i(x)=\sum_z p_{w_i(x)}(z-x)P(x,z)F_{i+1}(z)
              \quad(i=p-1,\ldots,1).
$$
This finite path average on the whole torus is contractive and
$F_1(y)=1$. Choose a fixed tie convention for long displacements.
In the estimates, start at $x$ with $r=r_x\le3T$ and write
$w_i=r^{i/p}$, $0\le i\le p$. Throughout every comparison below,
new centers stay within $C_p r^{1-1/p}$ of $x$, by iterating the
support bound on the tents. Thus all current radii are comparable
to $r$ with constants depending on $p$. Indeed the total shift is
less than $r/2$ for large $r$ and other $r$ are bounded. All
widths are then comparable to the corresponding $w_i$, and no
displacement tie enters. Take $D_*$ sufficiently large depending
only on $p$.

At stage $i$ compare $P(v,v')F_i(v')-F_i(v)$ where
$\operatorname{dist}(v,v')\le C_p w_{i-1}$. Start with a single hop
at $i=1$. For $i<p$, let $a_z,b_z$ denote respectively the weights
at $v',v$ in the common intermediate variable $z$. Then
$$
 \sum_z|a_z-b_z|\le C_p w_{i-1}/w_i .
$$
Indeed the centers differ by at most $C_p w_{i-1}$ and the relative
width change is at most $C_p w_{i-1}/r$ by the mean value theorem on
the comparable radii. Each tent factor is bounded by one and changes
by at most $C_p w_{i-1}/w_i$ on the combined support, which has at
most $C_p w_i^4$ sites. The unnormalized weight sum is bounded below
by $c_p w_i^4$ counting sites in the central half of the tent, so
normalizing gives the bound.

Decompose the difference **exactly** as
$$
 \begin{aligned}
 &\sum_z a_z [P(v,v')P(v',z)-P(v,z)] F_{i+1}(z)\\
 &\quad+\sum_z(a_z-b_z)[P(v,z)F_{i+1}(z)-F_{i+1}(v)] .
 \end{aligned}                                                       \tag{6}
$$
The first line costs a bounded number of rectangle chords per $z$,
of sides at most $C_p w_{i-1},C_p w_i$, by commuting the shorter
list of runs past the longer one and joining like axes. In the
second line recurse with centers $v,z$ and stage $i+1$. At $i=p$
the difference of the paths themselves has the same rectangle
bound with sides $C_p w_{p-1},C_p r$.

Thus the norm of the original one-hop defect is bounded by a sum
over stages of positive chord combinations. At stage $i$ the
total weight is at most $C_p/w_{i-1}$ by telescoping the relative
weights in (6). Each chord lies in (5) since its shorter side
is at most $C_p w_{p-1}$ and its longer side at most $C_p r$.
Zero-area interchanges cost zero. For fixed displacement and
path offsets the weights are independent of the links and of
the translated base, which allows averaging **before** maximizing
over the bounded number of hop directions. No maximum over the
growing set of intermediate sites is taken.

Let $b_y(x)$ be the largest of these eight adjoint Hilbert–Schmidt
defects, as in smoothed transport §2, with $F_1$ in place of $Q_y$.
Split the chord combinations at threshold $h\ge1$ as in that proof,
writing $b_y(x)\le b_1+b_2$. At stage $i$ the two square costs are
at most
$$
 C_{B,p}\frac{w_i}{w_{i-1}}\frac h\beta,\qquad
 C_{B,p}\left[\frac{w_i}{w_{i-1}}\frac{e^{-ch}}\beta+
                        w_i^2 q^2/\beta\right]
$$
respectively, the second averaged over $y$ at fixed displacement.
This is weighted Cauchy–Schwarz with chord areas at most
$C_p w_{i-1}w_i$. Summing the fixed number of stages gives
$$
 b_1^2\le C_p h r^{1/p}/\beta,\qquad
 V^{-1}\sum_y b_2^2\le C_{B,p}
       [r^{1/p}e^{-ch}/\beta+r^2 q^2/\beta].                       \tag{7}
$$

For the first color trace use independent expanded paths exactly
as in smoothed transport (4). Each complete path, also with a
single appended hop, differs from $P(x,y)$ by at most $C_p$ swaps
of runs, each rectangle having sides at most $C_p w_{p-1}, C_p r$.
To see this, merge the shorter runs in sequence into the ordered
long path, from inside out. The assembled path at each step has
length at most $C_p r$. The real orthogonal trace identity and (5)
therefore bound the averaged absolute color trace per hop by
$$
 C_{B,p}\left[r^{2-1/p}/\beta+r^{4-2/p}q^2/\beta\right].           \tag{8}
$$

## 5. Summing the errors

Use $F_1$ in place of $Q_y$ in the matrices $K,L$ of smoothed
transport §3 with our $T=\sqrt\beta$. The derivation of (5) there
uses only contraction, the value at $y$ and the two intertwining
identities. These hypotheses hold for the new matrices.
The first trace per volume now costs at most
$$
 C_{B,p}\left[T^{-2}+
   \sum_{R\le4T\ {\rm dyadic}}
   (R^{-1/p}/\beta+R^{2-2/p}q^2/\beta)\right]\le C'_{B,p}/\beta ,
$$
since $1-1/p-2\alpha<0$. The term quadratic in the hopping errors
is covered by (7) at $h=1$, which fits (8).

For any orthonormal list of length at most $Vv^4$, $q\le v\le4$,
write $S(M)^2=\sum_i\|M^*u_i\|^2$ on its unit columns. As in
smoothed transport (7), $S(K)\le C\sqrt V v$. The two parts of
(7) here on the dyadic shell $R\le r<2R$ give respectively
an operator norm bound $C_p R\sqrt{hR^{1/p}/\beta}$ and a squared
Hilbert–Schmidt bound $C_{B,p} V[R^{-2+1/p}e^{-ch}+q^2]/\beta$
on the corresponding parts of the residual other than the cutoff
commutator. Exponential contour kernels absorb fixed powers of
neighboring distance ratios, using (7) only for $r\le3T$ as in
the single-step proof. For $vR<1$ take $h=1+C\log(1/(vR))$,
$C$ large enough that $e^{-ch/2}\le vR$. For $vR\ge1$ take
the full Hilbert–Schmidt bound at $h=1$. Since
$(vR)^2\sqrt h\le C'vR$ in the first range, the cost per shell
is bounded by
$$
 C_{B,p}\sqrt{V/\beta}
       [R^{-1+1/(2p)}\min(1,vR)+q].
$$
Summing below and above $1/v$, and adding the cutoff cost
$C\sqrt V/T^2$, gives
$$
        S(L)\le C_{B,p}\sqrt{V/\beta}\ v^{1-1/(2p)}.                \tag{9}
$$
Here $q(1+\log\beta)\le C_p q^{1-1/(2p)}$ and
$\beta^{-1/2}q^{1-1/(2p)}=q^2$.

For a list of all eigenvectors of $A$ through absolute threshold $t$,
take $Vv^4$ equal to its length. When $v\ge q$, the identity
$AK=1+L$ gives
$v^2\le C t v+C_{B,p}\beta^{-1/2}v^{1-1/(2p)}$.
Thus $v\le C'_{B,p}(t+q)$ and the first part of (1) follows.
For the trace, $L^* A^{-1} L$ on eigenvalues through $q$ costs
at most $C_{B,p} V q^4/u$ by (9) and the count. Above $q$ each
dyadic range of absolute eigenvalues from $v$ to $2v$ costs
$C_{B,p} V v^{1-1/p}/\beta$ by the same estimates, using a fixed
enlargement of the list parameter or $4$ when it suffices for all
slots. These costs sum to $C'_{B,p}V/\beta$ by the bounded operator
norm. The identity $A^{-1}=K-K^*L+L^* A^{-1}L$ and the first trace
therefore prove (1).

## 6. The signed pressure and the physical disks

Apply [inner slopes §§2–4](wilson_inner_slopes_dec13.md) with (1)
and the new $q,a_0$. The Wilson exponent is negative with division
by $\operatorname{Pf}(C)$ and $\beta=4/g^2$. The fieldwise positive
log slope on $m\ge a_0$ differs from the free one per volume by at
most $C_{B,p}/\beta$ since $q^4/a_0=1/\beta$. The pure second-moment
log loss $C V(1+\log\beta)^2/\beta=o(Vq^2)$ still pays for the bad
event after Cauchy–Schwarz. At $a=a_0$ we have
$$
    N a\to\infty,\qquad a^4\le q^4,\qquad
    b_a=q^4+a/\beta=2q^4,\qquad \sqrt{b_a}/a=\sqrt2\,\beta^{-1/(2p+1)}.
$$
Thus the five real samples and fifth singular moment of inner slopes
§3 give the normalized log upper bound $C_p V q^4$ on $|z|\le32a$.
The all-field complement estimate there uses only these powers and
$|\log a|\le C(1+\log\beta)$. I checked the same November donor
[Disk.Valid, lines 74–77](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Disk.lean#L74-L77)
and [Disk.harnack, lines 26–49](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Interior.lean#L26-L49).
After dividing out every zero on the closed core in the scaled
disk, the holomorphic quotient is continuous on the closed disk,
bounded by one and nonvanishing on the core. The center lower
bound passes to the unit disk with factor five in the logarithm.
As in inner slopes §4 the removed logarithms and the bounded
remainder cost $C_p V q^4/\sqrt{b_a}$ in the averaged secants,
the free variation costs $C V\sqrt{b_a}$, and (2) follows.

All real centers in [residual disks (1)–(6)](wilson_residual_disks_dec13.md)
have $m>-cg^2$, $0<c<c'<\alpha_*$, $m\le m_1$. Their logarithmic
$O(V^{-1/2})$ enlargements use (2) or the positive slope above.
The two real tests at $r=2048\kappa_p/(Vq^2)$ cost
$C_p V(q^2r+r^2)\le1$ for small fixed $\kappa_p$. The shifted gap
and quadratic remainder conditions hold since $r=o(g^2)$ and
$V(1+\log(1/g^2))r^2\to0$. For interval width $w$ in that proof
the enlarged integrated curvature costs $C_p V(w+q^2)$ by the
same endpoint bounds. Hence its interval formula uses $q^2$
in place of $\beta^{-2/3}$. The same centered margin, all real
spin signs, complete source list and derivative bounds and separated
odd-group factors of that proof apply on the resulting disks.
The exceptional interval set can still include a prescribed mass.

[Exact checks](check_wilson_iterated_transport_dec13.py) cover
ordered midpoint products, reversed cuts, telescoping the repeated
tents and the exponents. No mass tuning, physical Ward sign,
positive lower bound on the shrinking disk radius or score change
is inferred.

Signed by OpenAI Codex GPT-6 /root/wilson_review under Li Botao.
