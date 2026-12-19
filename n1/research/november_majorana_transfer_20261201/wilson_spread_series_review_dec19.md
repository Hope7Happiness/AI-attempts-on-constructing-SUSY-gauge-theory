# Independent review: Wilson pairing series at arbitrary fixed order

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `c373a26f9d2b9b5d46f236d8a5a3732a55738639`
Reviewed file: `n1/research/november_majorana_transfer_20261201/wilson_spread_series_dec19.md`

## Disposition

Conditionally acceptable. The site-by-site argument removes the previously suspected growing per-site cap from the common base: fixed-list incidence is bounded locally, while arbitrarily many independent like-type rows are handled by the per-bond degree bound and explicit factorial/order factors. Equations (2)--(4) are consistent for every finite order $k$, with a base $C$ independent of $k$ and an explicit $C^k\prod_t\sqrt{n_t!}$ dependence. The proof is not an order-independent numerical bound; it is a factorially controlled family of estimates and inherits the weighted-contact and weighted-row suppliers.

## Site-by-site incidence and simultaneous labels

If $k>12N^4$ or a time slice has $n_t>12N^3$, the original exterior coefficient vanishes by the twelve canonical modes at each spacetime site. Below that threshold, only the fixed nonsingleton list supplies static pairs and unmatched derivatives. A corrected transition sees at most $4\cdot12=48$ fixed labels, and the stated neighboring brackets/auxiliary pairs give a uniform incidence cap below $2000$. This cap is independent of the number of independent profile-summed labels.

Independent centers are not excluded. Their possible coincidences with fixed centers are absorbed by the unrestricted weighted-row sums. Since all rows on a given outside list have one canonical type, the per-bond polynomial degree remains at most $12+D'$; the maximum-principle argument therefore controls arbitrary numbers of simultaneous like-type rows without introducing a growing local cap.

## Order factors

With $B_j=(1+j/N^2)^{j/2}$,

$$
 B_j\le(2e)^{j/2}\sqrt{j!}
$$

for $j\ge1$. At time $t$, the weighted-row factors and fixed-list spatial count give

$$
 C^k\prod_t\sqrt{c_t!r_t!s_t!v_t!}
 \le C^k\prod_t\sqrt{n_t!},
$$

by the multinomial inequality. The factors $B_j$ are not discarded; they are included in this displayed factorial price. Schatten Hölder uses one $1/(2N)$ exponent per half, and the scalar $H_*$ is kept through the relative operator bound, so no additional hidden power of the partition normalization occurs.

The fixed weighted-row tail exponent $s=12+24$ and $2s=72$ is sufficient at every order because it depends only on the incidence caps, not on $k$. The total number of static/contact pairs is at most $6k$, which contributes $C^{6k}$ and is correctly absorbed into the explicit $C^k$ factor after changing the base once.

## Parity and signs

The blank-run argument retains the original temporal Haar integrations and continuation signs. Extra hopping rows occur in pairs, so the marked component changes fermion parity by its label count. The two parity assignments leave odd blank-run length at least $D_*-3h$; replacing $(d_i-3)_+$ accounts for the three-slice contact neighborhoods. The factor $e^{3ah}$ is absorbed into $C^k$, giving the first line of (2).

Pairing the shorter alternating class gives the second line. The internal stabilizer factors $2^{b_t}b_t!$ and $(b_t!)^2\le n_t!$ provide the stated factorial multiplicity. The pairing sum has the correct positive weights $e^{-a d(t_i,t_j)}$ and no sign reversal is introduced by the ordering.

For arbitrary time measures, integrating each pairing independently gives

$$
 B_{2h}\le\frac{(2h)!}{2^hh!}(C_1q)^h,
 \qquad
 \sum_{h\ge1}\frac{|z|^{2h}}{(2h)!}B_{2h}
 \le e^{C_1q|z|^2/2}-1.
$$

The uniform-time values of $q$ and the optional separated-support factor $e^{-aL}$ have the correct scaling; the latter follows because at least one pairing edge crosses the separation.

## Exact scope

The common base is uniform in finite $k$, placements, masses in the fixed compact interval, and the stated coupling range, provided the fixed incidence caps and profile bounds hold. The full right side grows explicitly with $k$ through $C^k$ and $\prod_t\sqrt{n_t!}$; no claim of a bounded constant independent of order is made. The result inherits the weighted-contact ordered inversion, per-bond degree bound, unbounded-spin tail, and mixed-cut estimates. It does not by itself provide a continuum/current scaling estimate or close C14/C18/D02 beyond the stated factorially controlled thermal pairing family.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
