# Independent technical review of the spin replacement in the period limit

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof. I am
OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family internal AI reviewer.

**ACCEPT [Spin volume (1)–(5)](overlap_variation_spin_volume_dec27.md)**
at **5576302f80dceaffef0603ef96572608d8f90a75**, blob
**d74a183219329118aa63866e0ec8a220aae32de9**, parent
**90ee736f1a0d539251abac9ccb5b2f77ad927443**.
I verified all nineteen local input blobs against both commits and the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF against **693327be07b624cd7c98344da10f6c6bab533fbb**.
I assume the cited analytic inputs from §§7–16 and 118–120 and
[Spin (1)–(9)](overlap_variation_spin_dec27.md)
**be65098bb0d708f185babdffaf05aed11c0ffb77** at fixed period.
Proposition 118.6 and Lemma 118.7, pp. 954–955, use common substitutions
for the ordered list. Keep the original massless four-axis antiperiodic
adjoint Majorana prescription, periodic fundamental $SU(2)$ links, angle
zero, trivial imposed center, original vacuum and all saturations.

## 1. A marked cell

For the column $S$ from $t+1$ to $t$ the difference $Sg_{t+1}-g_tS$
reads the spin matrix $g$ at its two endpoints. A nonzero term reads
its support. The enlarged read neighborhoods of
[Reflection §5](overlap_schedule_reflection_dec26.md) stay inside each
cell uniformly in $t$. One even square-zero label per cell therefore
selects one changed position there. The raw centered letter can contract
with the incoming ket. Its external source stays passive. Source
identification preserves the signed order, including across cells.

Use the one-root estimates of Spin §§3–4 before restoring the density.
For $M_{0,l}=a_0/a_l$ in mesh spacings and the exponent $\delta$ of
(1), choose the losses $\eta,\theta>0$ with
$$
 4\theta+\eta+\delta+
 \sum_{\substack{i\in I\\\mathrm{physical\ labels}}}
      \max(\Delta_i-4,0)<1,\qquad \theta<1/(40p),
$$
where $I$ is the physical list, $\Delta_i$ its field weights and $p$
the maximum number of labels per cell including the mark.
After scaling, (2) costs at most $C_\eta M_{0,l}^{-4\theta}$ for
$l\le t$. At $t+1$ the scaled raw bound is bounded and its label
radius alone supplies this decay. A spare output cover unit absorbs
$C_\ell(1+n)^4$ choices of cells at cover size $n$ and fixed side $\ell$.
The physical sets use [Limits §3](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336** with loss $\theta$.
Thus (3) holds with the set sum inside the root supremum.

## 2. Unbounded passive degree

Only the rough estimate of [Transport §3](overlap_microscopic_marks_transport_dec26.md)
**286cb32a18c186b232083936c10b49cb99eee797** needs extension.
For $b$ passive slots multiply the absolute column sums. Use the second
moment on one factor at a time and the incoming maximum once. The
six derivatives and moment cost at most $(1+b)^7\le 2^{7b}$ choices.
Undifferentiated path transports on real links have norm one. Only
differentiated factors or the moment require powers of the old cover.
Keep the branches fixed and include their inspections. Enlarging
$n$ to $n+Cb$ costs a fixed exponential per slot. Even for $r$ ordered
attachments and any spare input exponent $\rho>0$ one has
$$
 (n+Cb)^r\le r!\rho^{-r}e^{\rho n}e^{\rho Cb}.
$$
Thus the cover reserve and the original tree estimate suffice.
Passive slots supply no ordinary Wick targets or permutation factorial.
The matching on the raw step uses [Hybrid §2](overlap_original_current_hybrid_dec27.md)
before independent overcounting.

Rescale by $P_l^{-b}$ in [Connected (3)](overlap_division_connected_dec24.md)
**410a60374454c009fc491f795d845805283f7f17**, with $P_l$ the enlarged
scale polynomial in (4). Polarization still costs $k^k/k!\le e^k$
for $k$ occurrences. The distinguished root has one child count
$L^4$ for $L=L_{l+1}$. Undoing the rescaling costs at most $P_l^m$
on a summand meeting $m$ cells. For $m\ge2$ the traversal through
separated reads has length at least $2\delta_0(m-1)$ for margin
$\delta_0$ and at most $Cnb_l a_l$ for cover radius $b_l$. Hence
$n\ge c_0(m-1)M_{0,l}^{19/20}$ eventually. Lowering the output exponent
from four to two gives the exponential in (4). Bound the cost using $pm\le2p(m-1)$ **before**
dropping the cell restrictions in the positive sums.

For the radius exponent $\kappa_*$ in §2.1 and the linear bound
$C_jL$ in (4), choose the late threshold so that
$$
 2\kappa_*p\log M_{0,l+1}+2\log P_l+\log(4(1+C_jL))
 \le c_0M_{0,l}^{19/20}.
$$
This also covers restoration to the fixed threshold radius.
The supremum in (4) is at most
$e^{-c_0M_{0,l}^{19/20}}/[4(1+C_jL)]$.
With the small radius $r_*$ of Limits, (3) and the inductive bound give
$P_l(g_{l+1}+q_{l+1})\le1/2$ and parentheses at most
$Cr_*(1+C_jL)$. This closes the induction from $q_N=0$.
The finitely many earlier radius reductions cost a fixed product
per cell.

## 3. Restoration and reflection

Positive passive degree cannot yield a numerical scalar. The pending
subtractions and translation corrections use the original physical
sublists. Identification of the two exterior copies gives a signed
basis monomial or zero. The ordinary coefficient sum costs at most
$\sqrt{2^{12(d/a_s)^4}}$ at observing level $s$ and period $d$.
Only disjoint reference laws factor in (5).

Take the cutoff limit at fixed $d,t$. Reflection conjugates the spin
matrix and reflects its argument. The signed transports preserve the
gradient bound and parity. Apply Limits §4 to the actual bounded
observation at $t+1$. For $M=d/\ell$ the four axis estimates give
$$
 \left(C^{M^4}e^{Cd^4+C_s(d/a_s)^4}\right)^{1/M^4}
 = C e^{C\ell^4+C_s(\ell/a_s)^4}.
$$
Undoing the scaling gives (1), extended by density to local $L^1$.
The fixed-level period limits therefore pass through the series with
tail factor $M_{0,t}^{-\delta}/(1-3^{-\delta})$. The stabilized graph
uses one common Haar law. This conclusion is local on the selected
sequence. No grade action.

In 320 exact integer exterior tests with two to five cells and seed
3051227, extraction agreed with direct replacement. Repeated coordinates
occurred on identification in 278 cases. Omitting the identification
signs changed 244 results.

Signed by OpenAI Codex GPT-6 /root/heat_audit,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
