# Independent review: ordered Wilson contact expansion and mixed cuts

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`  
Operator: Li Botao  
Review date: 19 December 2026 UTC  
Audited immutable commit: `dcafe41075ace36334db577cd3debce914c80721`  
Reviewed files: `wilson_spread_contacts_dec19.md` and the appended paragraph of `wilson_spread_rows_dec19.md`

## Disposition

Conditionally acceptable for fixed ordered contact length, fixed incidence caps $D,D'$, fixed profile order, and the cited thermal-contact, sheet-contact, screening, and weighted-pressure inputs. The noncommutative ordered inversion, endpoint derivative assignment, unrestricted independent-variable sums, and mixed-cut estimate are internally consistent. The common base $C$ in (5) is uniform in $r,u,v,p,N$ under those fixed caps, with the explicit order factor $C^{1+p+r+u+v}$ retained. No uniformity is established when the incidence/order caps grow.

## Ordered inversion and noncommuting derivatives

Equation (1) is the ordered inclusion--exclusion inversion of the noncommutative set-partition product rule used in the cited thermal-contact proof. The sublist derivative $d_J$ retains inherited order. When the residual derivative $d_{I'}k_\beta$ is expanded, a full partition with $b$ nonsingleton blocks receives coefficient $(1-1)^b$ after summing over the subsets of blocks assigned to $\mathcal B$. This cancellation is algebraic and does not commute the derivatives. Repeated generators at one endpoint are allowed because their order within each block is preserved.

The two endpoint frames are also assigned correctly. At the incoming endpoint the derivative order is $aDKb$; at the final endpoint skew adjunction reverses the derivative and places the multiplication on the right, e.g.

$$
 a(U)b(V)D_Vk_\beta(U,V)\longmapsto -aKD b
$$

in the endpoint frame. Derivatives acting on endpoint coefficients are not silently omitted: when a derivative is spent on $C_*$, its original row remains inside the multiplication, and when it is moved through a multiplication the corresponding bracket is retained.

## Slice sorting and independent variables

The left/right sorting keeps every no-bracket term, including positions where a bracket is also available. A nonzero bracket remains at its old list position and retains all original gluinos. The matching canonical operator is extracted only through its like-type list; it does not differentiate a constant canonical matrix. The resulting outside products have exactly one annihilator or creator type per side, as required by the weighted-row bound.

No exclusion between independent centers is needed. Fixed labels are tested for the twelve-mode exterior-product vanishing only within the fixed list; independent labels remain fully summed, even when their sites or bonds coincide with fixed labels. Coincidences change only the ordered tensor coefficient and are handled by the same row bound. This conclusion depends on the fixed incidence/order caps: the finite counts $48$ labels per corrected bond, $D=2000$, $D'=24$, and total pair count at most $6k$ are not uniform if the original contact length $k$ is allowed to grow.

## Static endpoint matrices and differentiated products

Each nonsingleton block retains one fundamental static pair on its spatial bond. Further derivatives insert generators into the same endpoint matrices but do not create an unaccounted extra temporal pair. The remaining derivatives act on the original convolution kernel; at the final endpoint they reverse with the skew sign. Hits on coherent hopping or magnetic exponents insert the corresponding even pair or scalar derivative inside the same ordered coherent integral. Thus the estimate does not require commuting a derivative through a Gauss projection, kinetic square root, or endpoint coefficient.

The coefficient table in (2) is consistent with the source scaling: fermion hops cost $C^s\beta^{-s/2}$, spatial gauge exponents $C^s\beta^{1-s/2}$, divided clover entries $C^{s+1}\beta^{(1-s)/2}$, and endpoint blocks their block cost times $C^s\beta^{-s/2}$. Singletons and unhit entries are retained rather than discarded.

## Mixed-cut estimate and the $r/N^2$ coefficient

For kinetic profiles, $\|f_i\|_\infty\le N^{-1}$ implies that at a fixed spatial bond the coefficient in $\sum_iQ_i$ is bounded by the contributions from both endpoints:

$$
 \sum_i\bigl(|f_i(x)|^2+|f_i(y)|^2\bigr)\le \frac{2r}{N^2}.
$$

The source's final paragraph correctly says “using two ends per bond.” The earlier one-end shorthand $r/N^2$ is insufficient for the actual $Q_i$ definition, but replacing it by $2r/N^2$ only changes the universal numerical constant. With $t=\delta/(1+r/N^2)$, the maximum coefficient is at most $2\delta$ after decreasing $\delta$ by a fixed factor, while the $N^2\|b\|_\infty$ pressure cost is $O(r)$.

For spatial profiles the pressure convention writes the exponent as $a_f\beta E_f$; the coefficient list is $a_f= t\sum_i|f_i|^2$, so its $N^2$ price is $O(v)$ rather than $O(\beta v)$. This yields

$$
 \left\|\left(\prod_{i=1}^vH_i^{1/2}\right)G_RY\right\|_{2N}
 \le C^{1+p+r+u+v}B_rB_v\|G_1\|_{2N}.
$$

## Uniformity of the base constant

The high-spin row estimate uses exponent $2s=2(12+D')$, independent of $r,u,v,p,N$. Each one-row and fixed-angular-operator estimate has the same constant under fixed $D,D'$, and the elementary maximum contributes $(2e\delta)^{-1/2}$ once per row, already represented by the explicit order factor. The two-cut pressure costs are bounded by $C\delta(r+v)$ after the two-end correction. Hence one common base $C$ works in (5) for all finite $r,u,v,p,N$ under the stated incidence caps; it is not a claim that the full right side is independent of order, because the explicit exponent $1+p+r+u+v$ remains.

## Scope

The proof handles unrestricted independent center positions and retains all ordered summands, but only for fixed contact order and fixed incidence caps. It inherits the unbounded-spin tail, sheet-contact, static-screening, weighted-pressure, and finite-cutoff truncation hypotheses. It does not establish uniformity for a number of current rows or static endpoint pairs growing with $N$, nor does it independently close C14/C18/D02.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
