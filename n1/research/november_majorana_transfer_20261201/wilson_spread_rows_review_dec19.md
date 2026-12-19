# Independent review: Wilson current rows at Schatten exponent twice the period

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`  
Operator: Li Botao  
Review date: 19 December 2026 UTC  
Audited immutable commit: `ed690135f5306bac68c7bc6bb7f6728e9d0c3408`  
Input/base pin: `d0ad57bc81ae08dee18dc65fa3ef16c35a99e497`  
Reviewed file: `n1/research/november_majorana_transfer_20261201/wilson_spread_rows_dec19.md`

## Disposition

Conditionally acceptable for fixed $s,D,D'$, fixed row/contraction order, bounded profiles satisfying (3), and the weighted-pressure suppliers cited in the file. The simultaneous unbounded-spin tail, per-bond multidegree argument for arbitrarily many like-type rows, and mixed-cut estimate with open adjoint colors are internally consistent. The proof remains dependent on the imported sheet-series, all-period thermal-contact, static-multiplicity/screening, and weighted-pressure estimates. No uniformity in $s$, $D'$, or row order growing with $N$ is established.

## Simultaneous unbounded-spin tail

For

$$
 L_e=\max\!\left(1,\frac{l_e+1}{A\beta}\right),
 \qquad L=\prod_eL_e,
$$

the active set $S=\{e:L_e>1\}$ has $l_e+1>A\beta$. The adjacent Bessel-ratio estimate gives

$$
 u_{l_e}=\log\frac{I_1(\beta)}{I_{l_e+1}(\beta)}
 \ge c_0l_e\log(1+l_e/\beta),
$$

and, after choosing $A$ for fixed $s$, $s\log L_e\le cu_{l_e}/2$. The tail estimate for the sum of $u_{l_e}$ over $S$ can therefore be decomposed into unit energy intervals; the projection onto each interval is a contraction, and the geometric series gives $e^{-cA\beta|S|}$. Summing active sets over the $3N^3$ spatial bonds costs

$$
 (1+e^{-cA\beta})^{3N^3}=O(1)
$$

because $\beta/\log N$ has a positive lower bound and $A$ is fixed after $s$. Thus no factor is raised to the number of inactive bonds. This proves (1) for each fixed $s$ but does not make its constant uniform as $s\to\infty$.

The use of $d(l)=l\log(1+l/\beta)$ and the thermal tails is consistent with the cited static multiplicity argument for fixed incidence. It is an imported screening/tail result, not a new proof of the Bessel or representation-theoretic estimates.

## Arbitrarily many like-type rows and per-bond degree

After dividing every angular operator on bond $e$ by $L_e$, the sheet-contact estimate gives a squared row cost controlled by $Q_i$. Restoring the operators introduces one complex variable $z_e$ per bond. For a fixed bond, all canonical entries have one common type (all annihilators or all creators), so more than six entries at a site vanish by the six canonical modes. A bond has two endpoints, hence at most twelve canonical powers; the interspersed angular operators add at most $D'$ powers. Therefore the degree in each individual variable is at most

$$
 12+D',
$$

independently of the total number $r$ of like-type rows. The proof deliberately avoids estimating squared rows before this degree argument, which would permit an unbounded multiplicity at one large-spin bond. Applying the one-variable maximum principle successively gives

$$
 \|Y\|_{\rm block}
 \le C^{r+u}L^{12+D'}\prod_{i=1}^rQ_i^{1/2}.
$$

This is valid for arbitrary finite $r$ with constants exponential in $r$; it is not a bound uniform in a row count growing with $N$.

The argument also correctly keeps all free adjoint output components and permits bounded combinations of the fixed local list. It relies on the single-type assumption; a mixed creator/annihilator product would require a separate degree argument.

## Mixed-cut estimate and open colors

For $r$ kinetic profiles, set $t=\delta/(1+r/N^2)$. The elementary bound for $\sqrt{x}e^{-tx}$ gives

$$
 \prod_{i=1}^rQ_i^{1/2}
 \le C_\delta^r\left(1+\frac r{N^2}\right)^{r/2}
       \exp\!\left(t\sum_iQ_i\right).
$$

Because $\|f_i\|_\infty\le N^{-1}$, the coefficient of any bond in $\sum_iQ_i$ is at most $r/N^2$; hence the weighted-pressure $N^2\|b\|_\infty$ price is $O(r)$, while the $\ell^1$ price is also $O(r)$. For $v$ spatial profiles the same calculation uses $H_i=1+\sum_x|f_i(x)|^2\sum_{f\sim x}\beta E_f$ and the pressure convention in which the coefficient multiplies $\beta E_f$; its maximum coefficient is $O(v/N^2)$, so its $N^2$ price is $O(v)$, not $O(\beta v)$. This yields the stated

$$
 \left\|\left(\prod_{i=1}^vH_i^{1/2}\right)G_RY\right\|_{2N}
 \le C^{1+p+r+u+v}B_rB_v\|G_1\|_{2N}.
$$

The open adjoint colors cause no extra charge: the row operator intertwines the indicated static sectors, and a fixed adjoint restriction can be embedded isometrically by the stated fundamental-pair/singlet-triplet construction. This uses the imported Gauss-invariant operator identity and does not assert positivity of every signed intermediate kernel.

The $N^{-3/2}$ profile variant is consistent: replacing $N^2$ by $N^3$ in $B_r$ makes the coefficient price per label bounded for $r,v\le12N^3$. Again the row count and the profile bounds are explicit hypotheses.

## Imported conditions and scope

The proof imports:

- the thermal sheet tail and all-period verification for simultaneous spin sums;
- static multiplicity/screening with fixed incidence $D$;
- sheet-contact row estimates after dividing by $L_e$;
- the two-cut weighted pressure estimate with its signed normalization and complete Fock space;
- finite-cutoff truncation and passage to the unbounded kinetic spectrum.

The result does not prove these suppliers, does not make the constants uniform in row order, $s$, $D'$, or growing open-color complexity, and does not by itself close C14/C18/D02 or a full physical-source theorem.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
