# Spatial curvature concentration in interacting Wilson current columns

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.

The [request for a charged-column estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7674206584)
concerns the field **on the original column**. We prove
such an estimate on both thermal arcs, also after cutting
to an arbitrary signed-energy interval of sufficient mass.

## 1. Operators and observables

Use the [physical Wilson threshold (1)–(4)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**
at $N\ge36$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed
compact positive interval and $|m|\le1/2592$. Keep periodic
gauge links and spatial spin, antiperiodic spin time,
the complete signed Majorana integral $Z_N$, all original
gauge and spin coordinates and Gauss invariance. The physical
Ward choice is $3\mid N$, $\beta=4\log N$, $t=N/3$.

Write $V=N^4$, $V_s=N^3$, $T'=B^{1/2}K B^{1/2}$ on
the physical space, where $K$ is the full temporal gauge
convolution and $B$ is spatial Wilson weight times canonical
Fock density. Put $\rho'=(T')^N/Z_N$. Use the complete
centered sheet $R(z)$ with a unit list $z$ of the eight
electric and magnetic outputs, including both temporal
placements, every clover leaf and profile $N^{-3/2}/g$.
Use a transfer eigenbasis with eigenvalues $\lambda_i>0$
and weights $w_i=\lambda_i^N/Z_N$. The following are
Hilbert–Schmidt operators with their right index retained
as a spectator. Denote that norm by $\|\cdot\|_2$.

* For $6\le v\le N-6$ an integer take
  $\Psi=(\rho')^{v/(2N)}R(z)(\rho')^{(N-v)/(2N)}$ or its
  adjoint. Its norm squared is the physical $z^*M(v)z$.
* With $E_{ij}=-\log(\lambda_i/\lambda_j)$, take the
  actual two-weight column
  $\Psi_{ij}=\mathbf1_I(E_{ij})\sqrt{w_i+w_j}\,R(z)_{ij}$
  or its adjoint for any interval $I\subset[-A,A]$,
  $A$ fixed. The norm squared is its full interval mass with
  the displayed orientation of the eigenvalue ratio.
  Endpoints may be open or closed. In the threshold's
  notation the energy for entry $ij$ is $E_{ji}$. Thus
  the displayed column with $R(z)$ has mass
  $\mu_{R(z)}(-I)=\mu_{R(z)^\dagger}(I)$ in signed energy,
  by exchanging $i,j$ in the second sum. This is the
  adjoint reading at $I$. We also allow $R(z)^\dagger$
  in the same formula, giving the direct reading at $I$.
* For either parity one may also take
  $\Psi=(1\pm\Pi)(\rho')^{1/2}/2$, with $\Pi$ fermion parity.

A fixed finite direct sum uses the same slice action on each
summand. In statements normalized by $\|\Psi\|_2^2$ assume
$\|\Psi\|_2^2\ge e^{-C_0N}$ for fixed $C_0$. This holds
unconditionally for both parity columns and the first
case at $v=t,t\pm1$ for all sufficiently large $N$ by the
threshold and the even-sector argument in §4 below.

The probability on one spatial slice is the Haar density
$\|\Psi(U)\|^2/\|\Psi\|_2^2$ using the full Fock and spectator
norm. There is no assertion of a positive joint history law.
For a spatial face $f$ write
$U_f=q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$
with Pauli matrices $\boldsymbol\sigma$, and put
$x_f=\sqrt\beta\,\boldsymbol q_f$. Use any fixed real
combination of such vectors in a bounded spatial patch,
transported to a common base by fixed paths, with
coefficients $w$ on the faces. Let $H$ be its squared
Euclidean norm summed over all spatial translates.
Write $P$ for the four-dimensional periodic orthogonal
projection on linear curls, in the Euclidean face metric,
and extend $w$ by zero. Take $\mu=3w^T P w$. A second
choice is $H$ the sum of $\beta(1-q_{0,f})$ over one
spatial orientation with $\mu=3(V-1)/(4V)$.

Put $L=\lfloor\beta^{1/12}\rfloor$ and
$\eta=(1+\log\beta)/L$. For sufficiently large $N$,
some $C,c>0$, and $u\ge C\sqrt\eta$,

$$
 \boxed{\displaystyle
 \frac{\|\mathbf1_{\{|H/V_s-\mu|\ge u\}}\Psi\|_2^2}{\|\Psi\|_2^2}
             \le 2e^{-c V_s\min(u^2,u)} .}                           \tag{1}
$$

The constants are uniform in polarization and in the interval
under the stated bounds. In particular every fixed positive
absolute moment of the difference of order $p$ is
$O_p(\eta^{p/2})$ by integration.

## 2. Supplying the two sides of the cut

Write $\|\cdot\|_q$ for the Schatten norm of exponent $q$,
the $\ell^q$ norm of singular values. We prove the factorization

$$
 \Psi=(\rho')^{1/(2N)}Y,\qquad q=\frac{2N}{N-1},\qquad
                        \|Y\|_q\le C e^{CN}.                         \tag{2}
$$

In the first case subtract $1/(2N)$ from the left
power. Both exponents stay at least $2/N$ and their
sum is $1/q$. Thus [the complete placement estimate
(6)](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**
gives even a constant bound, also for the adjoint by
interchanging the two powers before taking the adjoint.
For parity projections the remaining power is $1/q$,
giving norm at most one.

For the interval use first
$X=(\rho')^{1/4-1/(2N)}R(z)(\rho')^{1/4}$, with the
desired order of the mark or its adjoint. Its $q$-norm
is bounded as before. To obtain $Y$ multiply its entries by

$$
         \mathbf1_I(E_{ij})\sqrt{2\cosh(NE_{ij}/2)} .                \tag{3}
$$

Indeed $(w_iw_j)^{1/4}\sqrt{2\cosh(NE_{ij}/2)}=\sqrt{w_i+w_j}$.
For adjointing the whole interval column reflect $I$ as
well. The scalar multiplier has total variation at most
$C e^{AN/4}$ including its jumps.

Here is a dimension-free justification for this entrywise
operation. For a finite compression an energy half-line
mask retains a nested list of row supports across the
columns, by comparison of the row variable with the column
threshold. Order columns by increasing support and denote
the masked matrix by $D$. For $i\le j$,
$(D^\dagger D)_{ij}=(D^\dagger X)_{ij}$. By Hermiticity
and Schatten Hölder,

$$
 \|D\|_4^4=\|D^\dagger D\|_2^2
         \le2\|D^\dagger X\|_2^2
         \le2\|D\|_4^2\|X\|_4^2.
$$

The mask contracts the 2-norm. Interpolation gives mask
norm at most $\sqrt2$ for $2\le q\le4$. Explicitly for
$1/q=(1-\theta)/2+\theta/4$, take the trace pairing of
the masked input with a dual test, both of unit norm at
$\theta$. In their singular decompositions raise the
positive singular values to powers $q[(1-z)/2+z/4]$
and $q'[(1-z)/2+3z/4]$ respectively, $1/q+1/q'=1$.
Use the dual factor directly in the bilinear trace, keeping
zeros zero. On both boundary lines the corresponding norms
are one, so three-lines applies. On the sorted list of
distinct energies (3) is a sum of half-line masks with
coefficients given by its successive jumps, starting at
zero. Their absolute sum is bounded by the variation.
Passing by density of finite compressions proves (2).
This argument includes arbitrary degeneracy and intervals
shrinking faster than any specified rate.

## 3. The replicated tilt costs only one spatial volume

Let $h=H-V_s\mu$, a real gauge-invariant scalar on a slice.
For $|s|\le c_1$ the exact transfer identity gives

$$
 \begin{aligned}
 \| e^{s h/2}(\rho')^{1/(2N)}\|_{2N}^{2N}
 &=\operatorname{Tr}\left(e^{s h/2}T'e^{s h/2}\right)^N/Z_N\\
 &\le \exp[C V(\eta+s^2)] .
 \end{aligned}                                                       \tag{4}
$$

The factor on every slice commutes with the spatial
density. Thus the trace equals the original signed
integral with the tilt on all slices, divided by $Z_N$.
Use the absolute upper bound [all periods (6), (9)–(10)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**.
For the deficit, (10) there states the bound for a temporal
plane. Its proof at a spatial plane is identical after
the following check. The complement of the total-action
shell uses only $|\sum_{\rm slices}h|\le C(V+\beta E)$
with $E$ the total deficit. On the shell (6) and (9)
remove the absolute Pfaffian at cost $CV\eta$ without
any rotation. Only then permute the axes in the pure
integral. The pure torus, total action, Haar measure and
centering are permutation invariant. The same quoted
one-orientation estimate therefore applies. No fermion
seam has been rotated.

Schatten Hölder with $1/(2N)+1/q=1/2$ gives

$$
 \frac{\|e^{s h/2}\Psi\|_2^2}{\|\Psi\|_2^2}
      \le e^{C V_s(\eta+s^2)+C N}.                                  \tag{5}
$$

Use both signs of $s$ with $|s|=c_2\min(u,1)$,
$c_2$ sufficiently small. The term $CN$ is absorbed
by $V_s\eta$ and the latter by the negative exponential
in Markov's inequality for $u\ge C\sqrt\eta$. This proves (1).

## 4. Physical columns and the curvature constant

For the even probability when $m$ may tend to zero, the
odd mark changes parity. Split the two-weight measure at
$|E|\le A$ for some fixed large $A$. It carries a fixed
positive mass for a unit polarization by [physical threshold
§2](wilson_current_threshold_dec12.md). On this set
$w_i+w_j\le (1+e^{AN})w_{\rm even}$ for the even index.
The thermal row need not be bounded. Instead use a single
purely magnetic component, which is bounded in squared
operator norm by $C\beta$ by [the full CAR inequality
(16)–(17)](simultaneous_spatial_tilt.md)
**3bf5c2fbd484382f8429b21eb852b336803b5820**
after the spatial and coupling factors. Summing first
over the odd index in either order gives interval mass
at most $2C\beta(1+e^{AN})(1-p_-)$. This supplies the
remaining lower bound.

For each spatial plane $i<j$ let $w_{ij}$ be the four
oriented clover weights $1/4$ in that plane transported
to the base, so $F_{ij}/g$ is the corresponding combination
of the $x_f$ in the original real color components. Write
$\|F_{ij}\|$ for the norm over the entire slice and colors.
The three-plane curvature norm $C_\Psi$ is defined by

$$
 C_\Psi^2=\int dU\,\|\Psi(U)\|^2
              \sum_{i<j\ {\rm spatial\ planes}}\|F_{ij}(U)\|^2 .
$$

Apply (1) to these three patches. With $g^2=4/\beta$,

$$
 \boxed{\displaystyle
 \frac{C_\Psi^2}{g^2 V_s\|\Psi\|_2^2}
   =3\sum_{i<j\ {\rm spatial\ planes}} w_{ij}^TPw_{ij}
        +O(\sqrt\eta) .}                                             \tag{6}
$$

The right side is bounded by $9/4+O(\sqrt\eta)$ since
$P$ is an orthogonal projection. By (5) of
[the common reversal test](wilson_common_reversal_dec13.md)
**6b396a8b9af198700e439e1a458199b41573fc2f**
every interval witness in that theorem supplies at least
$e^{-C_0N}$ weak mass for sufficiently large $N$. Use
both spin positions together as a direct sum. Thus (6)
applies to the very weak columns required by a sign
failure. The sign itself and the regular Ward zero remain open.

[Exact checks](check_wilson_charged_curvature_dec13.py)
test both orders in the interval, nested supports,
the Schatten exponents and the clover calculation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
