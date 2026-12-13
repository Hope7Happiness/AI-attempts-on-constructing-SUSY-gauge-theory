# Complete current anticommutators on the measured Wilson columns

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.


## 1. Mixed marks on the full sheet

Retain [charged tails §1](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**,
including all its shifts, and
[charged slice (1)–(7)](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**.
Thus $|m|\le1/2592$, $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval, and each potential column
$\Psi$ uses the original periodic gauge and spatial spin
fields, antiperiodic fermion time and physical Gauss space.
Write $\|\cdot\|_2$ for the Hilbert–Schmidt norm, including
the spectator indices. The spatial weight times Fock density
is $B=vF$. For any spatial odd differential row $W_x$ at
site $x$ use $R_x=B^{1/2}W_xB^{-1/2}$, with the full
electric and magnetic components of
[the sheet limit (1)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**.
Take bounded linear combinations there, including the
original factor $1/g$. The centered adjoint is allowed.

For nonnegative integers $n,j$ use $R^{(n)},Y^{(j)}$
for the respective $n,j$ operations starting from two
such rows $R,Y$ in
[odd spectrum (2)](../joint65_20261211/wilson_odd_spectrum_dec12.md)
**1636635cdf20454b26a61d527e62a8ed91c01581**.
The order at each step satisfies the requirements there
and in the sheet limit §3. The superscript zero is the
actual centered mark. For spatial profiles $f,u$ with
squared sums at most one use $R(f)=\sum_{x\ {\rm sites}} f_x R_x$
and likewise for the other rows. Let

$$
       D=\{R^{(n)}(f),Y^{(j)}(u)^\dagger\},
             \qquad \{A,B_1\}=AB_1+B_1 A .
$$

For grid momentum $p$ use
$\widehat f(p)=N^{-3/2}\sum_{x\ {\rm sites}} e^{ip\cdot x}f_x$.
The free vacuum rows $b_R,b_{Y^\dagger}$ etc. are exactly
those of the sheet limit §2, including the order of the
two coherent similarities and the negative sign on
adjointing the electric derivative. In the following integrals
$k$ ranges over the spatial principal cube with arguments
understood periodically. Write $\omega$ for the scalar
energy, $E_m$ for the free Wilson fermion energy and use
the ordinary Euclidean product of a row and the adjoint
of a row. Put

$$
\begin{aligned}
 D_{\rm f}
  &=\sum_{p\ {\rm grid\ momenta}}
       \widehat f(p)\overline{\widehat u(p)}
        \int\frac{d^3k}{(2\pi)^3}
    \Big[
     e^{-(n+j)(\omega(k)+E_m(p-k))}
                  b_R(k,p-k)b_Y(k,p-k)^\dagger\\
  &\hspace{42mm}+
     e^{(n+j)(\omega(k)+E_m(-p-k))}
                  b_{Y^\dagger}(k,-p-k)b_{R^\dagger}(k,-p-k)^\dagger
    \Big] .
\end{aligned}                                                         \tag{1}
$$

Then for every pair of these columns with common spectators,

$$
\boxed{\begin{aligned}
  \|D\Psi\|_2 &\le C_{n,j}\|\Psi\|_2,\\
  |\langle\Psi_1,(D-D_{\rm f})\Psi_2\rangle_2|
     &\le o(1)\|\Psi_1\|_2\|\Psi_2\|_2 .
\end{aligned}}                                                       \tag{2}
$$

If $\min(\max_x|f_x|,\max_x|u_x|)\to0$, in particular
for the physical constant profile on even one side, then

$$
 \boxed{\displaystyle
         \|(D-D_{\rm f})\Psi\|_2\le o(1)\|\Psi\|_2 .}                \tag{3}
$$

All limits allow varying masses, profiles, bounded coefficients
and the permitted columns. The result keeps both orders of
the current, including the electric differential factors.

## 2. Summing the exact cancellations

Work first with fixed path pieces and the uncentered
adjoint $W^\sharp=B^{-1}W^\dagger B$. Conjugating the
product by $B^{1/2}$ on the left and $B^{-1/2}$ on the
right gives $D$. The expansions of odd spectrum §2
are exponentially summable in total length, also after
$\sharp$ and each fixed number of operations. Each product
has only a fixed number of canonical rows and scaled
derivatives. A hit on a path gives at most polynomial
growth in length. For a fixed number of products of such
pieces the norm on $\Psi$ divided by $\|\Psi\|_2$ is
therefore summable in length by charged slice §2.
The bound there uses only a fixed number of differentiated
bonds and incident faces, regardless of their positions.
All remaining undifferentiated transports have bounded
matrix norms. This also proves the product bound for
the adjoints in the reversed order.

Pieces on disjoint supports anticommute exactly before
any intermediate projection. Hence at displacement $z$
the combined length must exceed $c|z|-C$, using shortest
periodic distance. If
$D_{x,z}=\{R^{(n)}_x,(Y^{(j)}_{x-z})^\dagger\}$, it follows
for each of these columns that

$$
    \|D_{x,z}\Psi\|_2 \le C e^{-c|z|}\|\Psi\|_2 .
$$

The estimate remains valid with an extra $e^{-cH}$, after
decreasing $c$, for the tail of combined length above $H$.
The same argument for two products gives the two displacement
factors, with either product adjointed. At each displacement
$\sum_{x\ {\rm sites}}|f_x u_{x-z}|\le1$. Summing gives the
first bound of (2) and uniform control of the discarded
lengths and displacements. At fixed cutoff all products
can be evaluated on smooth columns as in charged slice §2.
Individual terms of expansions use unrestricted products,
with physical restriction for the complete rows only.

## 3. The two ordered contributions

For each fixed displacement and length use charged slice
(2) in both orders. The error is uniform in the translate,
by simultaneous translation covariance. Carry out the
flat centering as in the sheet limit §§3–4. The first
order has vacuum bra on $R^{(n)}$ and has momentum phase
$e^{i(k+l)\cdot z}$, with fermion momentum $l$. Its two
matrix elements contribute respective factors
$e^{-n(\omega(k)+E_m(l))}$ and $e^{-j(\omega(k)+E_m(l))}$.
The other order has vacuum bra on $(Y^{(j)})^\dagger$,
phase $e^{-i(k+l)\cdot z}$, and factors with both exponents
reversed. This is the direct use of the centered transfer
identity (5) in that proof on the two separate matrix
elements. One takes the free factors after summing the
lengths, justified by §2. The uniform passage from the
two momentum sums to integrals uses the bounded symbols
and the two removed balls in that proof, unchanged for
different fixed $n,j$. The resulting **sum of orders**
has exponentially summable coefficients in $z$ by §2.

The periodic sum of $f_x\overline{u_{x-z}}$ is
$\sum_{p\ {\rm grid\ momenta}} e^{-ip\cdot z}
 \widehat f(p)\overline{\widehat u(p)}$. The Fourier series
in $z$ of the two orders together is continuous and gives
(1) by the changes $p=k+l$ and $p=-k-l$ in the respective
integrals. As in the sheet limit §4 the densities after
these changes are continuous by bounded convergence, so
Fourier uniqueness gives equality even at zero momentum.
The uniform displacement tail and Cauchy on the two
profiles now prove the second bound of (2).

## 4. Norm of the fluctuations

Truncate both lengths and displacements at fixed bounds.
Center each retained $D_{x,z}$ by its scalar free value
for that truncation. Write $A_{x,z}$ for this difference.
By charged slice (2) for the two patches,

$$
 \frac{\langle A_{x,z}\Psi,A_{y,w}\Psi\rangle_2}{\|\Psi\|_2^2}
                \longrightarrow0
         \quad\text{if}\quad {\rm dist}_N(x,y)\to\infty .             \tag{4}
$$

For the additional adjoint in this scalar product truncate
its new $\sharp$ walks at a second fixed length, then
remove that truncation by the product bound of §2.
Indeed the two centered words are even. All limiting
contractions between patches vanish. The CAR signs
of the two separate expectations are unchanged, and
the free value of the adjoint is the complex conjugate.
One can keep the finite-volume free Fock expectation in
each single-patch centering, since its difference from
the infinite-volume value tends uniformly to zero.
The absolute ratio in (4) is bounded also at coincident
points by §2. The supremum over distances above $L$ thus
has vanishing upper limit as first $N$ and then $L$
increase, by contradiction along sequences.

At fixed $z,w$ the absolute profile weights of all
pairs at distance at most $L$ have sum bounded by

$$
 \sum_{x\ {\rm sites}}|f_x u_{x-z}|
      \sum_{\substack{y\ {\rm sites}\\{\rm dist}_N(x,y)\le L}} |f_y u_{y-w}|
   \le (2L+1)^3\max_y|f_y|\max_y|u_y| .
$$

Thus the squared norm of the centered sum, divided by
$\|\Psi\|_2^2$, tends to zero for the stated profiles.
Remove the truncation by §2 and (1)–(2), proving (3).

In particular take the same constant-profile mark on both
sides, $j=n=0$ and any unit polarization of the eight
physical outputs. The sum of its two squared action norms
divided by $\|\Psi\|_2^2$ is $D_{\rm f}+o(1)$, with a
strict uniform lower bound by the free nonvanishing
calculation of [physical threshold §2](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
This also applies to either weak diagonal selected by the
[sign test (5)](wilson_common_reversal_dec13.md)
**6b396a8b9af198700e439e1a458199b41573fc2f**.
The estimate concerns an additional anticommutator.
It does not compare the norms of the two input columns.

[Exact checks](check_wilson_charged_contacts_dec13.py)
test two odd local supports with a noncommuting bosonic
factor, the reciprocal factors, the momentum phases and
the two-patch variance bound.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
