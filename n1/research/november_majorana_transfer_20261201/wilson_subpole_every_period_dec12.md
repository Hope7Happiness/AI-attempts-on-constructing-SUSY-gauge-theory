# The full Wilson subpole estimate at every integer period

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Signed marks (1)–(5)](wilson_signed_marks_dec12.md)
**dba644d43ede4b45db8f708db4bcf5fcb4c98733**.
[Original restricted theorem](../team_20261124/c14/canonical_source_metric_20261125/continuation/strict_subpole_mass_derivatives/input/critical_mass_subpole_signed_chessboard.md)
at **154e3f550b563977d207c7684456a7356dab35a7**.
[Contact proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_contact_accretivity.md),
[bordered contraction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_contractive_cofactors.md)
and [seam comparison](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_gapped_comparison_seams.md)
at **5884e998493c44981587568f31c21cfe000da252**.

## 1. No divisibility assumptions

Use the original Wilson–Majorana law of the signed
marks proof with periodic $SU(2)$ gauge variables,
$\beta=4\log N/K$, fixed $K>0$, all sufficiently large
integers $N$ and $V=N^4$. Use all sixteen spin choices
$\eta$, in particular the physical antiperiodic time
and periodic space. Write $D_m$ for the Wilson matrix,
$p_m^\eta=\operatorname{Pf}(-CD_m)/\operatorname{Pf}(C)$
for the oriented vacuum and $Z_\eta=\int p_m^\eta\,d\mu_\beta$
for the original signed partition, where $d\mu_\beta$
includes the complete plaquette factor. For $k$ pairs
let $F_k(m,\eta)$ be the maximum absolute undivided
coefficient on $2k$ unit rows, including $F_0=|p_m^\eta|$.
For singular values $\sigma_i$ in increasing order
once per skew pair the [exact formula](../joint65_20261211/physical_1212/signed_radius.md)
is $F_k=\prod_{i>k}\sigma_i$, including at kernels.

For any fixed $0<b<b_{\rm pole}$, with the
[original coefficient](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_dirac_maxwell_edge.md)
and any fixed $m_1>0$, uniformly over
$-b/\beta\le m\le m_1$ and every spin choice,
$Z_\eta>0$ and

$$
 \boxed{\displaystyle
 1\le \frac{1}{Z_\eta}\int
       \max_{0\le k\le6V}(c/\beta)^k F_k(m,\eta)\,d\mu_\beta
                           \le1+C e^{-c'\beta^2}.}                  \tag{1}
$$

There is one event independent of $m,\eta$ on whose
complement the original vacuum is positive and
$\sigma_1\ge c/\beta$. The entire numerator in (1)
on the event alone is at most $C e^{-c'\beta^2}Z_\eta$.
The original partitions also satisfy

$$
            |Z_\eta/Z_{\eta'}-1|\le C e^{-c'\beta^2}.               \tag{2}
$$

The constants can depend on $b,K,m_1$. The previous
strict subpole proof required an even number of equal
mesoscopic boxes in each axis. The small negative band
of [the tile proof](../joint65_20261211/seventy_1212/wilson/README.md)
used a smaller absolute coefficient and even periods.
The argument here combines arbitrary disjoint marks
and their signed expansion with the original contact
method. It does not take $b$ up to the endpoint.

## 2. A positive comparison for every covering set of marks

Use the constrained parameter $\lambda>0$ and
$b<b_1<b_2<b_3$ of [the disjoint-box proof](wilson_disjoint_marks_dec12.md).
Let $L=\lceil\sqrt\beta\rceil$. Partition each axis
into $\lfloor N/L\rfloor$ pieces, starting with lengths
$L$ and distributing the remainder by adding one to
distinct lengths. The four-dimensional boxes $T$ have
all sides in $[\sqrt\beta,2\sqrt\beta]$ eventually.
Take any subset of boxes containing all those with
$\gamma_T\le b_1/\beta$. Additional boxes may be included.
Write $P$ for the projection onto all sites of the
selected boxes with every spin and color, and $M$ for
their number of **sites**. Put

$$
 A=\frac{a_0}{\beta}P,\quad a_0/4>b_1,\qquad H=(1+\lambda A)^{-1}A,
 \quad R=1+\lambda D_m,\qquad D'=D_m R^{-1}.
$$

Here $R$ has Hermitian part at least $1-\lambda b/\beta$,
so $R$ and its inverse have uniform norm bounds.
With the Wilson half-Laplacian $W$,

$$
 R^\dagger(\operatorname{Re}D')R=W+m1+\lambda D_m^\dagger D_m,
 \qquad
 D_m^\dagger D_m=D_0^\dagger D_0+2mW+m^2 1.
$$

Here and below the matrix real part is Hermitian.
Use $\|PRu\|^2\ge\|Pu\|^2/2-\lambda^2\|D_m u\|^2$ and
drop the omitted nonnegative squares between rectangles.
Then

$$
 \begin{aligned}
 R^\dagger\operatorname{Re}(D'+A/2)R
   &\ge (1-C/\beta)(W+\lambda D_0^\dagger D_0)
              - (b/\beta)1 + (a_0/(4\beta))P\\
   &\ge (1-C/\beta)(b_1/\beta)(1-P)
              - (b/\beta)1 + (a_0/(4\beta))P \ge (c_0/\beta)1 .
 \end{aligned}
$$

Thus, for some $t=c_1/\beta>0$ with fixed $c_1$,

$$
        G=D'+A,\qquad 2\operatorname{Re}G\ge A+2t1,\qquad
        G R=(1+\lambda A)(D_m+H).                                   \tag{3}
$$

These identities hold at every real spin seam.
In particular $\|(D_m+H)^{-1}\|\le C\beta$.
The real oriented Pfaffian of the lifted operator
is positive by increasing $m$ with the marks fixed
to a strictly positive mass and then using strict
accretivity. Its positive comparison density is

$$
     L^\eta(U,P)=(1+\lambda a_0/\beta)^{6M}
       \frac{\operatorname{Pf}(-C(D_m+H))}{\operatorname{Pf}(C)}
            =|\det R\,\det G|^{1/2}.                                \tag{4}
$$

The last equality follows from (3) and the full rank
$12M$ of $P$.

## 3. Simultaneous control of every cofactor

Here is a direct check of the contact and the scale
in this application. On the direct sum of two copies
of the fine space use the block row
$E=[A^{1/2},\sqrt{2t}\,1]$. By (3)

$$
  S=1-E^\dagger G^{-1}E,\quad
  1-S^\dagger S=
   E^\dagger G^{-\dagger}(2\operatorname{Re}G-EE^\dagger)G^{-1}E
   \ge0 .
$$

Assume first that $D_m$ is invertible. The first
diagonal block satisfies
$\det S_{11}=\det D'/\det G$. Its Schur complement
in $S$ equals $1-2t(D')^{-1}$ by the finite inverse
identity for $D'=G-A$. Keep the entire first block
and restrict the second domain and range to the
leading $2j$ right and left singular vectors of this
Schur complement. The resulting square cross-compression
of $S$ has determinant of modulus at most one.
Taking the determinant by its first block gives

$$
  \left|\frac{\det D'}{\det G}\right|^{1/2}
       \prod_{i=1}^j s_{2i}(1-2t(D')^{-1})\le1 ,                    \tag{5}
$$

where $s_i$ counts **all** singular slots in decreasing
order. They occur twice per skew pair, since multiplication
by the unitary charge gives a skew matrix for this
real rational function of $D_m$.

Now $2tD_m^{-1}=(1-2\lambda t)1-[1-2t(D')^{-1}]$.
Each decreasing singular slot on the left is bounded
by one plus the corresponding slot of the bracket,
since $|1-2\lambda t|\le1$ eventually. Multiply the
first $k$ paired estimates and expand. Each product
of $j$ bracket amplitudes is bounded by the first
$j$ in (5). Since $D_m=D'R$ we obtain

$$
               t^k F_k(m,\eta)\le L^\eta(U,P)
                         \quad(0\le k\le6V).                       \tag{6}
$$

Indeed the binomial sum contributes $2^k$, canceling
the $2^k$ in $(2t)^k$. An arbitrarily small upward
mass shift with the selection fixed stays in (3),
with fixed constants chosen also up to $m_1+1$.
Continuity of the singular products proves (6)
on singular fields. This includes every topological
or accidental saturation. With $P=0$ the same argument
and (3) give positivity of the original $p_m^\eta$
and $\sigma_1\ge c/\beta$.

## 4. An exact average over auxiliary marks

Conditionally at fixed original $U$, select each
box independently with probability $y_T(U)$ from
(5) of the disjoint-box proof. By that formula
every required low box is selected almost surely.
Use $\mathbb E_y$ only for this conditional
finite average. Thus (4) and (6) apply throughout.
No field in the original integral is removed.

Use $Y_i$ from [the signed expansion §5](wilson_signed_marks_dec12.md),
with its scalar shift on each selected box. At
fixed gauge links the insertion
$\prod_{T\ \mathrm{boxes}} (1+Y_1(T)-Y_0(T))$ in the original
fermion integral gives exactly $\mathbb E_y L^\eta$.
Indeed a selected box uses its lifted mass and
scalar with coefficient $y_T$, and an unselected
one uses the original action with coefficient
$1-y_T$. The local shifts are even and commute.
If the selection of one given box is required,
replace just its factor by $Y_1(T)$. Put
$q=e^{-c'\beta^2}$ for the one-box price in (5)
there, decreasing $c'$ as needed, and let $p$ be
the number of partition boxes. Writing
$\mathcal Z_\eta=\int\mathbb E_y L^\eta\,d\mu_\beta$,
the expansion over subsets gives

$$
 \begin{aligned}
  |\mathcal Z_\eta-Z_\eta|
         &\le Z_4\big[(1+2q)^p-1\big],\\
  \int\mathbb E_y[L^\eta\mathbf1_{M>0}]\,d\mu_\beta
         &\le Z_4\,p q(1+2q)^{p-1}.
 \end{aligned}                                                       \tag{7}
$$

For the second inequality take the union over
prescribed selected boxes under the **positive**
comparison. Both upper bounds divided by $Z_4$ are
at most $C e^{-c''\beta^2}$ since $p\le V=e^{K\beta}$.
The same expansion at all-antiperiodic spin gives
$\mathcal Z_4/Z_4$ within this error of one.

## 5. The original denominators

At fixed $U,P$ compare (4) for any two real seams.
The common scalar cancels. As in
[the original seam estimate (4)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_gapped_comparison_seams.md),
the positive matrix $(D_m+H)^\dagger(D_m+H)$ has
spectrum in $[d^2,B^2]$ with $d=c_2/\beta$ by (3)
and fixed $B$. The traces of its powers through
$j=\lfloor(N-1)/2\rfloor$ coincide between seams:
all paths use fewer than $N$ hops and have zero winding.
In $\log x$ on this interval use
$x=(B+d)^2|1+\rho e^{i\theta}|^2/4$ with
$\rho=(B-d)/(B+d)$. The first $j$ cosine terms
are polynomials of degree at most $j$ in $x$.
The uniform remainder is bounded by
$2\rho^{j+1}/((j+1)(1-\rho))$. Taking one quarter
of the trace gives

$$
            |\log(L^\eta/L^{\eta'})|
                   \le C V\beta N^{-1}e^{-c N/\beta}.                \tag{8}
$$

The selection probabilities use seam-independent
box data. Integrating (8) and applying (7) proves
positivity of every $Z_\eta$ for sufficiently large
$N$ and proves (2). By (6) the maximum in (1) is
bounded by $\mathbb E_y L^\eta$ for $c\le c_1$.
Its lower integral follows from $F_0\ge p_m^\eta$.
On the event of at least one $\gamma_T\le b_1/\beta$
the comparison necessarily has $M>0$, so (7)
proves the exceptional statement. On the complement
one may take $P=0$ fieldwise for the physical gap
assertion. This completes (1).

The mark cost also permits, for any fixed $u\ge0$,

$$
    \frac1{Z_\eta}\int\mathbb E_y
           [L^\eta(e^{u M/\beta}-1)]\,d\mu_\beta
                               \le C_u e^{-c_u\beta^2}.              \tag{9}
$$

Expand again with $e^{u |T|/\beta}Y_1(T)$ in
place of $Y_1(T)$. This multiplies the per-box
price by at most $e^{16u\beta}$, absorbed into $q$
with its exponent reduced. Subtract the unweighted
expansion, whose empty term agrees.

[Exact checks](check_wilson_subpole_every_period_dec12.py)
test the two-channel contraction, contact recovery,
randomized signs, nonuniform partitions and seam
polynomials. While the result holds on the entire
sequence of periods, [the physical endpoint condition](wilson_critical_endpoint_supplier_audit_dec12.md)
excludes every fixed strict subpole band as the
nontrivial supersymmetric trajectory under its stated
physical-word hypotheses. Neither (1) nor (9) is
uniform as $b$ increases to $b_{\rm pole}$.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
