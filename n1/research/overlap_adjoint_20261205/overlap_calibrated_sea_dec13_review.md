# Independent review of the calibrated positive-sea overlap estimate

## Verdict

Conditional acceptance. The calibrated-sea estimate is internally consistent at finite cutoff under the pinned susceptibility, exterior, quartet, mass-insertion, pressure, and terminal-normalization inputs. The complex quartet quotient, projected-row bound, contact conversion, calibration scale, and denominator change have the claimed powers. No P0 or P1 contradiction was found.

The result is an absolute finite-cutoff comparison for the stated terminal words. It does not prove a cutoff-uniform bound for the positive observable in equation (7), a positive physical limiting mass, or the continuum normalization criterion.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | 314133a4247e187e32cd9b7b7a84310961c4528b |
| Reviewed tree | 5aab0f7e782d0a557855ad8291011ab3656bb623 |
| Reviewed parent | ff3389f4d36da2b25c70f2e2769b2c53a4c66992 |
| Base input | 2082233b05a2929de465b934b5455ffeccfe7989 |
| Base tree | 016003abd122e1b2336b89ffd132aa17c27adba5 |
| Proof blob | 59bf085ff794429fb746a0aa82717348afa39556 |
| Checker blob | f281ba3ac26f53a3416d8f29ad68d43cf175e1ee |

## Dependency pins

| Supplier | Blob |
|---|---|
| overlap_susceptibility_gain_dec13.md | 593b04916c6f8c1c9209a09a82a5260fd583ff32 |
| overlap_exterior_marks_dec13.md | 224600591d631afdbf8ff4699f3f48db438a3905 |
| overlap_mark_covariance_dec13.md | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 |
| physical_mass_insertion_reconstruction.md | 089dfd4bbef5c87201eaccc124a3e62dc98927c6 |
| spectral_mass.md | a810a09999f758d7e4cd4db668409fff03e6bf27 |
| massive_vacuum_bulk.md | 4edc8e693b09c4f71a071c1a8e5c1aa959319a42 |
| terminal_normalization_equivalence.md | ef6705e3d242dbf45e254e813260a56b1f1575b1 |
| joint_pressure_integral_dec12.md | 06912f0508a715ed4c2645317eab7a615b5f79be |

## Checker replay

The pinned checker was replayed with:

    git --git-dir=work/susy.git show 314133a4247e187e32cd9b7b7a84310961c4528b:n1/research/overlap_adjoint_20261205/check_overlap_calibrated_sea_dec13.py | python3 -I -B -

Output:

    Overlap calibrated sea: 58992 exact assertions

The directly used algebraic suppliers also passed:

| Checker | Exact assertions |
|---|---:|
| check_overlap_exterior_marks_dec13.py | 41,034 |
| check_overlap_mark_covariance_dec13.py | 36,639 |
| check_overlap_susceptibility_gain_dec13.py | 22,007 |
| check_overlap_translated_slices_dec13.py | 141,723 |

The parent-to-reviewed git diff --check was clean.

## Independent technical checks

### 1. Calibration

The homogeneous count satisfies

$$
m\frac{d}{dm}\log Z_m=\mathbb E_m S,
$$

and its derivative with respect to $\log m$ is $\operatorname{Var}_m S$. Since $Z_0>0$ and a positive coefficient exists, the derivative is strictly positive for positive mass. The intermediate quartet band supplies a mass at $m_0=x_b$ with mean count greater than one for sufficiently large cutoff, while the count is zero at mass zero. Hence the unique $u$ with $\mathbb E_{u,u}S=1$ exists and $u\le x_b\le64/N$.

At the calibration point, evenness gives

$$
\mathbb P_{u,u}(S>0)\le\frac12,\qquad
1\le\frac{Z_{x_bu}}{Z_0}\le2.
$$

For every positive even degree, $S u^S\le2u^2$. Therefore

$$
1\le2u^2\frac{Z_{x_b}}{Z_0}.
$$

The pinned pressure theorem and the free inverse-square sum give the stated lower bound

$$
u\ge2^{-1/2}\exp\!\left(-C V\beta^{-221/220}\right).
$$

No lower polynomial bound on $u$ is used later.

### 2. Terminal share and projected rows

For $S=2j>0$, the exterior supplier gives a trace-one positive matrix $A_j$, independent of the terminal frame, and the terminal projection $P_{b,0}=Q_{b,0}^TQ_{b,0}$. The fixed-field terminal fraction is

$$
\operatorname{Tr}(A_jP_{b,0}).
$$

The translated-frame identity, including the antiperiodic seam sign, is written explicitly in the proof. Gauge translation invariance then permits replacement by the averaged projection. The translated-slice estimate and the small/large count split give

$$
\mathbb E_{u,u}A\le C\delta.
$$

For the physical mass $m_0=x_bu$,

$$
\mathbb E_{m_0}\left\|m_0Q_bD_{m_0}^{-1}\right\|_{\rm HS}^{2}
=r m_0^2+2(1-m_0^2)\mathbb E_{u,u}A
\le C_r\delta.
$$

The identity follows by diagonalizing $D^\dagger D$ and using

$$
D_{m_0}^\dagger D_{m_0}
=D^\dagger D+m_0^2(1-D^\dagger D).
$$

The law is the exact physical law at $m_0$, including the kernel term.

### 3. Complex quartet products

Let $v=|\alpha|^2=\operatorname{Re}\alpha$, $d^2=v+m_0^2(1-v)$, and let $\ell,\ell'$ be the moduli of the two complex quartet eigenvalues of $D_z$, with $|z|\le m_0$. The exact quartet identities are

$$
|v+z^2(1-v)|=\ell\,\ell',
\qquad
\ell^2\ell'^2\le d^4,
\qquad
\max(\ell^2,\ell'^2)\le2d^2.
$$

After taking the square root of the ordered singular-value product, a quartet contributes zero, one, or two selected entries. The corresponding quotient after multiplication by the vacuum ratio is, respectively,

$$
\frac{\ell\ell'}{d^2}\le1,\qquad
\frac{\max(\ell,\ell')}{d}\le\sqrt2,\qquad
1.
$$

The two selected entries in the last case are the distinct entries $\ell^{-1}$ and $\ell'^{-1}$; no repeated same-entry case is allowed after the square root. This proves

$$
|J_z|\le p_{m_0}\left(\frac{\sqrt2\,q(U)}{m_0}\right)^h,
\qquad
q(U)=\left\|m_0Q_bD_{m_0}^{-1}\right\|_{\rm op}\le1.
$$

The argument extends to singular $D_z$ by continuity of the undivided finite polynomials. The bounds at $v=0$ and $v=1$ are included.

Expanding the noise contractions and using $m_0=x_bu$, $b x_b\ge1$, gives

$$
\sup_{|z|\le m_0}|F_z(U)|
\le C_r p_{m_0}(U)
\sum_{\substack{0\le i\le h\\\mathrm{fine\ pairs}}}q(U)^i u^{-i}.
$$

The calibrated Hilbert--Schmidt estimate bounds the integral in $Z_0$ units by $C_r u^{-h}$ for $h\le R-2$, and by $C_r\delta u^{-(R-1)}$ for $h=R-1$. Cauchy's estimate on the circle and

$$
\frac{m}{m_0}=\rho u^{R-1}\le\frac12
$$

give the nonconstant contribution at most $2m/m_0$ times the circle supremum.

### 4. Contact and normalization

With $t_b=(bc_b)^{-1}$,

$$
\frac{t_b}{1+t_b}=x_b,\qquad
\frac1{1+t_b}=1-x_b,\qquad
c_b(1+t_b)=s_b.
$$

Writing $w=m/x_b$, the terminal line mass is

$$
\frac{m+t_b}{1+t_b}=x_b+(1-x_b)m
=x_b\bigl[1+(1-x_b)w\bigr].
$$

Thus the exact contact identity is

$$
T_b(m;U)=s_b^R H_U\bigl(1+(1-x_b)w,w\bigr).
$$

All coefficients in the difference from the massless top are nonnegative. Under the calibration law, the event $A>0$ has probability at most $C\delta$. For $B=0,A>0$,

$$
(v^A-1)u^{-A}\le C_r w u^{-R}=C_r\rho.
$$

For $A>0,B\ge1$, parity gives $A\le R-1$ when $B=1$, while

$$
(R-1)B-A\ge R-2
$$

when $B\ge2$. The contribution is therefore at most $C_r\rho$ times the $A>0$ calibration probability. For $A=0$, parity gives even $B\ge2$, and the contribution is at most $C_r\rho u^{2R-2}$. This proves the top estimate in $Z_0$ units without dividing by a fieldwise vacuum density.

The vacuum polynomial obeys

$$
0\le\frac{Z_m-Z_0}{Z_0}\le2\rho^2u^{2R-2}.
$$

The shorter-word bound is at most $C_r u^{-R}$ in $Z_0$ units. Changing from $Z_0$ to $Z_m$ therefore costs at most

$$
C_r\rho^2u^{R-2}\le C_r\rho\delta,
$$

because $u\le C/N\le C\delta$ eventually. This proves the claimed normalized estimate for every list, including the saturated top.

### 5. Positive top criterion

For $\rho=1$, the terminal normalization criterion is exactly the positive massive expectation

$$
c_b^R\,\mathbb E_m
\det\!\left(1+(bc_b)^{-1}Q_bD_m^{-1}Q_b^T\right)^{1/2}.
$$

The rectangular determinant identity and positive contact orientation give this formula. The calibrated comparison controls its massless counterpart in absolute error, but does not bound either expectation uniformly in the cutoff. The proof correctly leaves this final normalization problem open.

## Proof-local gaps

| Gap | Type | Location | Missing item | Severity |
|---|---|---|---|---|
| G1 | G-NORM | Section 3, paragraph after (5) | State explicitly that the row-dilation/noise expansion has only finitely many terms with $h\le R-1$, and that $m/m_0\le1/2$ holds eventually before using the geometric sum $2m/m_0$. | P2 |
| G2 | G-THM | Section 3, complex quartet paragraph | The skew-Pfaffian singular-value inequality is stated but not proved in this note. Cite the finite-rank supplier with its precise row-compression statement, including the singular-$D_z$ continuation. | P2 |
| G3 | G-SCOPE | Section 4, last paragraph | The bound $u\le C\delta$ is used in the denominator change; state explicitly that it follows from $u\le64/N$, $\beta/\log N$ in a fixed compact interval, and eventual large $N$. | P3 |

These are proof-local statement gaps. They do not change the finite-cutoff conclusion under the pinned suppliers.

## Limitations

The estimate controls the normalized terminal words at the calibrated mass $m=x_b\rho u^R$. The calibration mass tends to zero in physical units. The positive massive expectation in equation (7) remains unbounded by this proof. No continuum statement or cutoff-uniform terminal normalization follows.

The exact checker tests quartet products, projected-row algebra, contact identities, exponent inequalities, and an abstract positive calibration law. It does not certify the analytic pressure theorem, the intermediate spectral band, translated concentration, gauge-measure hypotheses, or the uniform positive-observable bound.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Review date: 13 December 2026, Los Angeles.
