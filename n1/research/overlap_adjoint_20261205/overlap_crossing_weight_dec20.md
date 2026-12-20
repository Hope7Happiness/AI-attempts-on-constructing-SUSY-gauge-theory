# The unmatched crossing integral in terms of the trace of one half response

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **eaca3d64be76d40d22a4b2b896387c53ae7ffec1**.

Use the original antiperiodic time and periodic spatial spin,
all adjoint links and the positive exponent in [link §§1–2](overlap_cut_observation_dec19.md)
and [sign §§1–3](overlap_boundary_sign_dec20.md). The Wilson
gap is that of the [November construction](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216)
on the closed gauge support. Put $N=32\cdot3^i$,
$V=N^4$, $T=1+\log N$. Use $w_A,w_B$ for the internal
gauge products and $w_{AB}$ for the original crossing
product after gauge rotation. On **any** measurable set
of halves with positive internal gauge weight and finite
slice costs, write
$$
 d\mu(A)=w_A\sqrt{p_{AA}}\,dA,\qquad
                  \|W_A\|_1\le K\le 6V ,
$$
where $dA$ is internal probability Haar restricted to the set,
$W_A=T_A^\dagger b_A^{-1}T_A$ and the norm is trace norm.
The same restriction is used for the second half. We prove
for all $\beta\ge0$ and sufficiently large $N$ that
$$
 \boxed{\displaystyle
 \iint w_{AB}\,d\mu(A)d\mu(B)
       \le \exp\{C(N^3+K)T\}
             \iint w_Aw_Bw_{AB}p_{AB}\,dA\,dB .}                     \tag{1}
$$
All pairs are integrated on the left, including any
zero-vacuum pairs. The right side is bounded above by the
full original vacuum $Z_0$. There is no small singular
threshold on a mixed pair.

## 1. Analytic coordinates common to a set of halves

In [mixed (4)](overlap_cut_mixed_dec19.md) coordinates
$t=\tan(\theta/2)$, $P_A$ of sign §1 is multiplication by
$$
 P_A(\theta)=
 \begin{pmatrix}1&0\\0&0\end{pmatrix}
 +J B^\dagger\cos(\theta/2)
  [H_{AA}\cos(\theta/2)-\mathrm i\sin(\theta/2)]^{-1}B ,
                                                                    \tag{2}
$$
where $B=\operatorname{diag}(L,L)$ and $J$ here is the block
rotation in the sign proof. In particular (2) is periodic.
Use a fixed orthonormal basis of the boundary fiber localized
at individual spatial sites, ends, spin projections and colors.
The Fourier coefficients at integer $l$ of entries from
site $y$ to site $x$ have bounds
$$
        |(P_A)_l(x,y)|\le C e^{-c(|l|+\operatorname{dist}(x,y))}.     \tag{3}
$$
The distance is the periodic spatial graph distance and other
labels have bounded multiplicity. To prove (3), on the real
axis the inverse in (2) has norm at most $\sqrt2$ by the
doubled gap. Changing $\theta$ into a fixed narrow strip and
conjugating the lattice matrix by $e^{c\operatorname{dist}(\cdot,y)}$
changes the denominator in norm by at most
$C(|\operatorname{Im}\theta|+e^c-1)$. Indeed the stencil
has uniformly bounded degree with horizontal displacement
at most one. This keeps the conjugated inverse bounded by
choosing both widths small. Compress at $x,y$ and shift
the Fourier contour to the appropriate side of the strip.
This proves (3) without a Dirichlet gap.

Use one index $i$ for each integer frequency and matrix
entry, with $h_i=|l|+\operatorname{dist}(x,y)$. Let
$\eta_i=\eta e^{-c h_i/2}$ for a sufficiently small constant
$\eta>0$. For a fixed reference half $A_0$ perturb its
multiplication symbol by replacing each coefficient by
$(P_{A_0})_i+\eta_i t_i$ for independent complex $|t_i|<1$.
The multiplication operator perturbation has norm at most
$C\eta$, by the absolute row and column sums. In fact at
either fixed site and label the number of entries in a shell
of size $h$ is at most $C(1+h)^3$ by spatial counting and
the frequency. As in sign §3 form
$$
 Z(t)= E_+(2P(t)-1)Q_{\rm H}|_{E_+\mathcal H},\qquad
 M(t,u)=\left[\tfrac12(Z(t)+Z(u))\right]^{-1}.
$$
The compression by $E_+$ allows arbitrary complex coefficients.
At the reference $Z(0)=\widehat Z_{A_0}$ is unitary. Choose
$\eta$ so that all changes in $Z$ have norm below $1/4$.
Then $\|M(t,u)\|\le2$, with norm convergence from the
finite restrictions and holomorphy by the Neumann series.

We can partition the halves into at most $\exp(C N^3)$
classes such that in each one, relative to any member $A_0$,
$$
 \widehat Z_A=Z(t(A)),\qquad
 |t_i(A)|\le r_i\le1/2,\qquad
                   \sum_{\substack{i\\\mathrm{coefficients}}}
                                     \sqrt{r_i}\le C N^3 .           \tag{4}
$$
Indeed (3) divided by $\eta_i$ bounds the difference of
two values by $C'\eta^{-1}e^{-c h_i/2}$. For the finitely
many shell numbers where this exceeds $1/2$, partition
each coefficient disk into cells of diameter at most
$\eta_i/2$. The number per entry is bounded by a constant,
and there are at most $C N^3$ entries in these shells.
Take $r_i$ the lesser of the two bounds for every entry.
Summing the square roots with the same shell count gives
(4). Equal coefficients at different positions are not
required. In particular the number of analytic variables
is charged per **frequency difference** in the multiplication
symbol, independently of the depth of any Fourier projection.

## 2. Recovering the actual relative determinant

On a class in (4), take
$$
 \Delta_A=(\widehat R_A-\widehat Z_A)/2
          =-\mathrm i X_{A+} W_A Z_A X_{A+}^\dagger,\qquad
                        \|\Delta_A\|_1\le K .
$$
Here the $Z_A$ on the right is in the $P_A$ frame of sign §2.
For any admitted pair the relative weight is the square
root of the modulus of
$$
             F^{\rm full}_{AB}=\det[1+(\Delta_A+\Delta_B)M_{AB}],
                  \qquad M_{AB}=M(t(A),t(B)),                       \tag{5}
$$
by sign (4) and finite cycling. On a diagonal the modulus is
one because $\widehat R_A,\widehat Z_A$ are unitary. No
individual infinite determinant is taken. In this section
$M_{AB}$ denotes the inverse in (5) only.

For $j=\lceil V T^2\rceil$ let $P$ be the projection on
$E_+P_j\mathcal H$. The Fourier projection commutes with
$E_+$ since it includes both signs of each half-integer
frequency and the weight of the coordinate is even.
Its rank $D$ on this space is at most $C N^7 T^2$.
By [rows §1](overlap_boundary_rows_dec20.md), on any half
of finite slice cost,
$$
 \|(1-P)\Delta_A\|
 \le C\sqrt V\,16^{12V}(8/9)^j \le e^{-c' V T^2}.
$$
Indeed $X_{A+}=\sqrt2 E_+$ on the range, $W_A$ has norm
at most one and range in $T_A^\dagger F_A^{-1/2}$, and
the pole estimate there holds for all $j$. Since
$\operatorname{rank}\Delta_A\le6V$, the same bound with
smaller $c'$ holds in trace norm. The finite determinant
$F_{AB}$ of [relative volume (1)](overlap_relative_volume_dec20.md)
at **573cd1a622bef524649753d74f64d84d5298833e**
is also the determinant of $1+P(\Delta_A+\Delta_B)M_{AB}$
on the full space by triangularity. Consequently
$$
                  |F_{AB}-F^{\rm full}_{AB}|\le e^{-c'' V T^2}.
                                                                    \tag{6}
$$
For clarity, for finite ranks the determinant change between
$1+G$ and $1+G+E$ is at most
$e^{\|G\|_1}(e^{\|E\|_1}-1)$. Expand both additions in
singular rank-one terms and cycle to the matrix on their
labels. Every principal minor there is bounded by the
product of the selected singular values by the two unit
column volumes. Retain only subsets meeting $E$. This gives
the displayed bound, sufficient here because $K\le6V$.
There is no division by either mixed determinant.

On any subset of the class where **all** pairs are admitted
and with positive $\mu$ mass, normalize $\mu$ to probability.
The hypotheses of relative volume (1) follow from (4)–(6).
Since $1+\log(1+D)\le C T$, the error after taking square
roots is at most $e^{-c'' V T^2/2}$, absorbed by the lower
bound $\exp[-C(N^3+K)T]$. Thus on this subset
$$
 \iint \frac{p_{AB}}{\sqrt{p_{AA}p_{BB}}}\,d\mu(A)d\mu(B)
                    \ge \exp[-C(N^3+K)T]\,\mu(1)^2.                \tag{7}
$$
The diagonal weights are positive by link (3).

## 3. All crossing plaquettes

Write $m=6N^3$ for their number and $W_\beta$ for the
[gauge weight](gauge_weight.md). After the endpoint gauge
rotation each crossing factor has argument $U V^{-1}$ up
to inversion and conjugation, for the corresponding end
links $U,V$ of the two halves. Uniformly in $\beta\ge0$,
$$
 \frac{W_\beta(UV^{-1})}{W_\beta(1)}
      \le e^{-\beta\|U-V\|^2/2},\qquad
 \frac{W_\beta(UV^{-1})}{W_\beta(1)}
      \ge c_0\quad
           \big(\|U-V\|\le 2\rho,\quad \rho=c_1/\sqrt{1+\beta}\big).
$$
Use Cauchy–Schwarz and continuity of the positive convolution
at one, $2-\operatorname{Tr}(UV^{-1})=\|U-V\|^2$, and take
$c_1>0$ sufficiently small.

Partition each end link into nearest-center cells of a
maximal $\rho$-separated net, resolving ties in a fixed
order. The net is finite by compactness. For a fixed cell,
the sum over partner cells of the supremum of the normalized
crossing factor is at most $C$. Indeed for centers at
distance in $[k\rho,(k+1)\rho)$ there are at most
$C(k+2)^4$ choices by packing balls of radius $\rho/2$
in the ambient real quaternion coordinates, where the chord
is Euclidean. The distance between points is at least
$(k-2)_+\rho$. For $\beta\ge1$ sum the resulting Gaussian
series. For $0\le\beta<1$ the total number of cells is
bounded. The same estimate holds on columns.

Refine the end-link product cells by (4). Use labels $i$
for the resulting sets, $\mu_i$ for their masses.
Let $c_{ij}$ be the supremum of $w_{AB}/W_\beta(1)^m$ on
the two sets, with zero for empty pairs. It follows that
$$
 \sum_{\substack{j\\\mathrm{classes}}}c_{ij}\le C^m e^{C N^3},
 \qquad
 \iint w_{AB}\,d\mu(A)d\mu(B)
       \le W_\beta(1)^m e^{C N^3}
                            \sum_{\substack{i\\\mathrm{classes}}}\mu_i^2 .
$$
For the second estimate use $2\mu_i\mu_j\le\mu_i^2+\mu_j^2$
and symmetry. On each equal class the crossing product is
at least $W_\beta(1)^m c_0^m$, so every pair is admitted.
Using (7) there and summing the positive contributions
proves (1). The upper integral in (1) required no restriction
to equal classes. This argument does not assert reflection
positivity of the coupled weight.

The [exact checks](check_overlap_crossing_weight_dec20.py)
test the spatial and frequency costs, compression with no
input truncation, complex coefficients and the comparison
of all crossing classes.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
