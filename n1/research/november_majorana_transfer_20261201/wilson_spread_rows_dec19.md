# Wilson current rows at Schatten exponent twice the period

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **d0ad57bc81ae08dee18dc65fa3ef16c35a99e497**.
Use [weighted pressure (1)](wilson_spread_pressure_dec19.md) at
**16ad4a29fd15cfda12206fdfc309e6124213f8f2** with its signed
normalization, constants, two cuts, $p$ static pairs and fixed
incidence bound $D$. Write $\|\,\cdot\,\|_{2N}$ for the Schatten
norm and use spatial counting norms for profiles.

## 1. Keeping the unbounded angular operators

Fix a sufficiently large constant $A$ and put
$$
 L_e=\max(1,(l_e+1)/(A\beta)),\qquad
 L=\prod_{e\ {\rm spatial\ bonds}}L_e .
$$
For every fixed $s>0$, increasing $A$ after $s$,
$$
              \|G_R L^s\|_{2N}\le C\|G_R\|_{2N}.                    \tag{1}
$$
Use $u_l=\log(I_1(\beta)/I_{l+1}(\beta))$. By
[sheet series (2)](wilson_sheet_series_dec14.md) with the
[all-period verification in §4](wilson_thermal_contacts_dec19.md),
for a nonempty set $S$ of bonds,
$$
 \left\|G_R{\bf1}_{\{\sum_{e\in S\ {\rm bonds}}u_{l_e}\ge h\}}
             \right\|_{2N}
 \le C e^{-ch}\|G_R\|_{2N},\qquad h\ge A_0\beta |S|.
$$
Here the same proof uses any fixed $D$ by
[static multiplicity §2](wilson_static_multiplicity_dec14.md).
For $l+1>A\beta$ the adjacent Bessel ratios give
$u_l\ge c_0 l\log(1+l/\beta)$ as in
[static iteration §2](../joint65_20261211/wilson_static_iteration_dec12.md).
In particular we may impose $u_l\ge c_1 A\beta$ and
$s\log L_e\le c u_l/2$ throughout this range by increasing $A$.

Split into the exact set $S$ where $L_e>1$. At $S\ne\emptyset$
use successive unit intervals of the energy sum above, starting
at $\lfloor c_1 A\beta |S|\rfloor\ge A_0\beta |S|$.
The projection onto a subevent is a right contraction of the
indicated tail projection. On each interval $[j,j+1)$ the cost
of $L^s$ is at most $e^{c(j+1)/2}$. Sum the geometric series to
obtain $C e^{-c_2 A\beta |S|}$. Sum over the sets by
$(1+e^{-c_2 A\beta})^{3N^3}\le C$, choosing $A$ using the positive
lower bound on $\beta/\log N$. The empty set costs one, proving (1).
In particular no factor $C$ was raised to the total number of
unmarked bonds.

For the magnetic and kinetic weights $H,Q$ of weighted pressure,
take their coefficient bounds smaller by a factor two. Three-lines
between $e^{2H}G_R e^{2Q}$ and $G_R L^{2s}$ at the midpoint gives
$$
 \frac{\|e^H G_R e^Q L^s\|_{2N}}{\|G_1\|_{2N}}
 \le C\exp\left[C\big(p+\|a\|_1+\|b\|_1+
                N^2(\|a\|_\infty+\|b\|_\infty)\big)\right].          \tag{2}
$$
Here $Q,L$ commute on the kinetic side. Use (1) with $2s$ and
the unmarked comparison in weighted pressure §3. The factor $C$
in front will be used only for halves with insertions.

## 2. A product of freely summed angular rows

Keep the endpoint rows of
[sheet contacts (2)–(3)](../joint65_20261211/wilson_sheet_contacts_dec12.md)
with invariant derivative $D^j$ in the direction $-i\sigma_j/2$,
$\sigma_j$ the Pauli matrices. Use only annihilators on one
outside list, or only creators. A typical annihilation row is
$$
 X(f)=\sum_{x\ {\rm spatial\ sites}}f(x)
         \sum_{j\ {\rm adjoint\ metric}}
                c_{x,\alpha,j}D^j/\sqrt\beta .
$$
The link is incident at $x$ and the derivative is in its frame.
Allow bounded combinations of this fixed local list. For each
profile take
$$
                      \|f\|_2\le1,\qquad \|f\|_\infty\le1/N .        \tag{3}
$$
In an ordered product $Y$ of $r$ such rows we also allow $u$
fixed angular operators $D^j/\beta$ interspersed in any order,
with at most $D'$ of them per bond, $D'$ fixed. Keep all output
components of a free adjoint index. At each spin tuple set
$$
 Q_i=1+\sum_{x\ {\rm spatial\ sites}}|f_i(x)|^2
                 \sum_{e\ni x\ {\rm bonds}} d(l_e) .
$$
We claim the block operator bound
$$
             \|Y\|_{\rm block}
       \le C^{r+u} L^{12+D'} \prod_{i=1}^r Q_i^{1/2}.                \tag{4}
$$

On this block first divide **each** angular operator belonging
to bond $e$ by $L_e$, including those inside rows. The fixed
operators are bounded by $C_A$. For each divided row the proof
of sheet contacts (3) gives squared norm at most $C_A Q_i$,
since
$$
              (l+1)^2/(\beta L_e^2)\le C_A(1+d(l)).
$$
For $l\le A\beta$ use $\log(1+l/\beta)\ge l/((1+A)\beta)$.
For larger $l$ use $d(l)\ge A\beta\log(1+A)$.
The argument with complex multipliers of modulus at most one
on individual bonds is identical. Different centers have
anticommuting canonical lists and commuting derivatives even for
the two opposite actions on a shared link.

To restore the original rows multiply each divided operator by
a complex variable $z_e$ of its bond. The product on the block
is a polynomial with degree at most $12+D'$ **in each variable**.
Indeed all canonical entries in this product have the same type.
They commute with the angular operators. Every term with more
than six such entries at a site vanishes by anticommutation and
the six canonical modes there. A bond has two ends. This proof
makes no assertion on the degree in the joint middle matrix.
For each coordinate separately, replacing $|z_e|\le1$ by
$z_e=L_e\ge1$ costs at most $L_e^{12+D'}$, by the maximum
principle on the reversed polynomial paired with two unit vectors.
Iterate to get (4). Estimating the two squared moduli one row
at a time **before** this degree argument would allow a single
large spin to occur with unbounded multiplicity.

## 3. Combining the two cuts

At the spatial cut take $v$ more profiles satisfying (3). Write
$$
 H_i=1+\sum_{x\ {\rm spatial\ sites}}|f_i(x)|^2
                  \sum_{f\ {\rm near}\ x}\beta E_f ,
$$
where the second sum is over a fixed finite list of translated
spatial faces, for instance all those within distance two of $x$.
Allow bounded multiplicity. For $0\le r,v$ put
$$
 B_r=\left(1+r/N^2\right)^{r/2},\qquad B_0=1 .
$$
This scalar is used only for the order bound below. On a half
with insertions,
$$
 \boxed{\displaystyle
 \left\|\left(\prod_{i=1}^v H_i^{1/2}\right)G_R Y\right\|_{2N}
   \le C^{1+p+r+u+v} B_r B_v\,\|G_1\|_{2N}.}                        \tag{5}
$$
Use the adjoint for the opposite half. The input and output of
$Y$ can have different static spaces provided $Y$ intertwines
and the sector of $G_R$ is the indicated output sector. In
particular a fixed adjoint may be embedded isometrically by two
fundamental pairs on one bond, using the singlet at the other
end and the triplet at the specified site. Such a restriction
commutes with the unmarked factors and scalar weights.

For the proof choose $\delta>0$ sufficiently small. For $r>0$ put
$t=\delta/(1+r/N^2)$. The elementary maximum of
$\sqrt x e^{-tx}$ on $x\ge0$ gives
$$
 \prod_{i=1}^r Q_i^{1/2}
       \le C_\delta^r B_r
             \exp\left(t\sum_{i=1}^r Q_i\right).
$$
The exponent beyond the constant $tr$ has nonnegative coefficients
with sum at most $6tr$ and maximum at most $2tr/N^2\le2\delta$.
For the spatial factors use $v$ in place of $r$, with constants
from the finite face list. Empty products need no exponent.
On each kinetic block divide $Y$ on the output side by the
right hand side of (4) to obtain a contraction. Hence (2) with
$s=12+D'$ proves (5), since $N^2$ times either maximum is at
most a constant times $r+v$. All the angular products preserve
the tuple. One can first use finite tuple cutoffs and pass to
the limit by (1)–(2).

For profiles bounded by $C_0 N^{-3/2}$ the identical calculation
uses $N^3$ in place of $N^2$ **in the definition of $B_r$**,
with a constant depending on $C_0$. The surface term of (2)
is unchanged. Thus if $r,v\le12N^3$ the order cost in (5) is
then at most a constant per label.

In (5) the same base $C$ works for every finite $r,u,v,p,N$
with the stated incidence caps. Indeed the exponent $2s$ in
the high-spin proof is $2(12+D')$ independent of these counts.
Each one-row or fixed-angular-operator inequality has the same
constant, the maximum principle contributes no further constant,
and each factor in the elementary maximum contributes
$(2e\delta)^{-1/2}$ besides its displayed order price.
In (2) the counting and maximum-weight costs for the two
exponents are at most $C\delta(r+v)$, using **two** ends per
bond in the kinetic maximum. This is uniformity of the base,
with explicit order dependence in (5).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
