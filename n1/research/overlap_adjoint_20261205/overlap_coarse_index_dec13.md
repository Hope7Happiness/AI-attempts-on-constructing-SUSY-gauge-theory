# The first coarse links determine the fine overlap index

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation and
diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.

## 1. A gapped matrix using just the three-link products

Use the [first gauge map](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
Write $C(X,\mu)$ for the fundamental straight product
of three positive links leaving $3X$ and $C$ without
arguments in the Pfaffian for the spin charge form.
Use the full untwisted thermal
[half overlap](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**
on the closed [gauge support](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**.
The four fine periods are divisible by three, the retained
spatial periods are at least two, the retained time period
is even and positive. Keep the temporal spin seam at the
original cut.

For the following **comparison only**, write each site in
the unique form $3X+r$ with $r_\mu\in\{-1,0,1\}$.
Set $R(3X+r,\mu)=1$ if $r_\mu<1$ and
$R(3X+r,\mu)=C(X,\mu)$ if $r_\mu=1$.
In particular the comparison uses the actual coarse
products on the same roots. Evaluate the original Hermitian
Wilson matrix $H$ on these unitary links, on the **fine**
lattice. Whenever the coarse products have a completion
$U$ on the closed support,

$$
 \boxed{\begin{aligned}
   |H(R)| &\ge (1/\sqrt2-2/5)1 > (3/10)1,\\
   \nu(U)&=\operatorname{Tr}[\mathrm{chir}(1-D(U))]
             =-\tfrac12\operatorname{Tr}\operatorname{sign}H(R).
 \end{aligned}}                                                       \tag{1}
$$

No support condition on $R$ itself is used.
In particular we never insert $R$ into a gauge weight,
fermion source or block map.

At each fine site use the fundamental gauge frame given
by the path from $3X$ along the nonzero signed coordinates
of $r$ in increasing order. This is a site transformation,
equal to identity on the roots. It acts on the color links
only. Even a path crossing the time cut leaves the separate
scalar spin sign of each hop unchanged.
Write $\widetilde U$ for the links in this frame.
In direction $\mu\in\{1,2,3,4\}$ let $A,B$ denote the
ordered signed transverse steps before and after $\mu$,
respectively. Their lengths are at most $\mu-1$ and $4-\mu$.

For an internal edge move the positive step across $B$
and cancel inverse steps. This takes at most $|B|$
interchanges and leaves the empty word. For a crossing
edge the path from root to next root has step word

$$
       A\,\mu\,B\,\mu\,B^{-1}\,\mu\,A^{-1}.
$$

Move the middle $\mu$ across $B$ and the remaining three
across $A$. This leaves $\mu\mu\mu$ at the root.
Each interchange costs at most $1/120$ in operator norm
by a conjugate or an inverse conjugate of one actual
plaquette and unitarity of the other factors. This works
also at periodic wraps. Thus for all positive edges

$$
 \|\widetilde U_e-R_e\|\le\frac{4-\mu+3(\mu-1)}{120}
                              =\frac{2\mu+1}{120}.
$$

Passing to the adjoint costs at most two.
In the [November stencil and seam extension](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md)
**e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8**,
a shift and its adjoint in one direction multiply
complementary spin projections. The shift difference
is a diagonal multiplier times a unitary translation.
The two spin blocks therefore cost the **maximum** of
their norms. Multiplication by $\mathrm{chir}$ preserves
that norm. Hence

$$
   \|H(\widetilde U)-H(R)\|
          \le\frac{2(3+5+7+9)}{120}=\frac25.
$$

The closed-support lower bound $|H(\widetilde U)|\ge
1/\sqrt2$ now holds with loss at most $2/5$ on the
entire Hermitian line segment between the two matrices.
The sign trace is constant there by continuity and
integrality. Site conjugation preserves this trace and
$D=(1+\mathrm{chir}\operatorname{sign}H)/2$.
This proves (1).

Two coarse fields admitting such completions with
different $\nu$ must differ by **more than $3/40$**
in maximum fundamental link chord, even after coarse
site transformations or independent link sign changes.
Indeed the transformations extend by block-constant
conjugation of $H(R)$ and the signs disappear in the
adjoint. If the distance were at most $3/40$, the
two comparison matrices would be at distance at most
$8(3/40)=3/5$. Every point of their Hermitian segment
is within $3/10$ of at least one endpoint, contradicting
a change of inertia. This proof does not assert that
every sign change preserves the gauge support.

## 2. Local readings on that support

For fine volume $V$ and any nonnegative integer $L$, use
the finite polynomial

$$
 \frac{H(R)}7
 \sum_{\substack{0\le i\le L\\{\rm binomial\ series}}}
       4^{-i}\binom{2i}{i}\bigl(1-H(R)^2/49\bigr)^i .
$$

The stencil gives $\|H(R)\|\le3+4=7$ by the same
complementary projections. At each eigenvalue the norm
error against the sign is at most $(1-9/4900)^{L+1}$.
Indeed factor that power of $1-\lambda^2/49$ out of
the scalar tail and use the decreasing binomial
coefficients $4^{-i}\binom{2i}{i}$, then sum the full
series against $|\lambda|/7$.
Each diagonal spin-color trace uses only closed walks
of length at most $2L+1$, with the original seam.
Multiplying the full trace by $-1/2$ gives error at
most $6V(1-9/4900)^{L+1}$. For this error below $1/2$,
rounding to the nearest integer recovers $\nu$ exactly.
The sum and rounding are global. A single local reading
need not determine the sector.

## 3. The actual coefficient laws in each such sector

Now take $N=32b$, $b=3^i\ge3$, $V=N^4$, $\beta/\log N$
in a compact positive interval, terminal rank $r=12\cdot32^4$
and $s=\beta^{-221/220}$. Use the unmodified physical
Berezin exponent and gauge integral with any prescribed
straight terminal products $W$, or unrestricted.
Write $P_{2j,k}(W)$ for the integral of the original
mass coefficient $p_{2j}=[m^{2j}]\operatorname{Pf}(CD_m)$
on $\nu=4k$, with $D_m=D+m(1-D)$.
The [index congruence at zero flux](nonabelian_center_index.md)
**2d17682fdcb527df320e3797973cdd1b4a13802c**
allows precisely the multiple-of-four condition used here.
Use $Z_0$ for the unrestricted vacuum integral.

For $|k|\le r/8$ and all sufficiently large $N$,
$P_{2j,k}(W)=0$ for $j<|k|$. For

$$
               |k|\le j\le V s/\log\beta
$$

it is positive and, uniformly in this entire range,

$$
 \boxed{\begin{aligned}
    |\log(P_{2j,k}(W)/Z_0)|&\le C_r V s,\\
    \log\mathbb E_{2j,k,W}\exp(H_h/16+L_{2j})
                            &\le C_r V(s+e^{-h/8}),\qquad h\ge0.
 \end{aligned}}                                                       \tag{2}
$$

Here the probability uses its own $P_{2j,k}(W)$,
$H_h$ sums $\beta$ times the original half-trace
deficits with this scaled deficit at least $h$, and
$L_{2j}$ sums $\log^+(\beta^{-1}/\sigma_i)$ after
the first $2j$ increasing singular values of $D$,
counted once per skew pair. Use increasing truncations.
These are the marks of the
[prescribed pressure proof (1)–(2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ce1fc6223e7c006cee78a02c1a00d589ce9fa766/n1/research/overlap_adjoint_20261205/overlap_prescribed_pressure_dec13.md)
**005ec3d17102bb872084e78e511a3a28a1c0748e**.

Indeed by [the spectral factorization](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27**,
the kernel dimension is at least $4|k|$ and the first
possible mass power is half that dimension.
At $j=|k|$ the physical coefficient is zero for excess
kernel and equals $\sqrt{|\det' D|}$ otherwise, where
the prime omits exactly the kernel. The
[pure chiral term](chiral_terminal_zero_modes.md)
**dcb21fd9ecf04cd64ead9cc02f959d619a81972f**
of the specified sign has the extra zero-space
projection volume at most one and the factor
$(2/(b+1))^{2|k|}\le1$. It gives the lower bound
in (2) by the prescribed pressure proof, including the
vacuum for $k=0$. By
[the coefficient inequality (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/970937313f7d0401520e0fe964faa7b081dba314/n1/research/overlap_adjoint_20261205/overlap_conditional_increments_dec13.md)
**a1c7d9dfc1d88bc553c9f32d2aa44aa825510781**,

$$
                 (j+1)p_{2j+2}\ge(3V/98-j)p_{2j}.
$$

The coefficients increase through the stated range for
large $N$. The lower bound thus holds throughout.

For the reverse direction use $u=\beta^{-1}$ and
$C_0(u)=\prod_{i\ {\rm pairs}}\max(u,\sigma_i)$.
A mass mark replaces two equal singular factors of one
quartet by $1-\sigma_i^2\le1$. After $j$ marks the
remaining product is at most the product omitting the
first $2j$ increasing factors. Thus

$$
          p_{2j} e^{L_{2j}}\le
                \binom{3V}{j}\beta^{2j} C_0(u).
$$

For $j>0$ the log of the prefactor is at most
$j\log(3eV\beta^2/j)$, increasing up to our upper
endpoint, where it is bounded by $C V s$. For $j=0$
the prefactor is one. Use (2) of the prescribed
pressure proof at power one, first with $h>2\beta$
and then at arbitrary $h$. This proves (2) here.
The same proof integrates the common bounds over $W$.

## 4. Consequence for the first conditional variance

Use the original shared coordinates $y$ consisting of
the first coarse links and the original fine tree frames,
with the Haar disintegration of
[the whole-coarse comparison §§1–2](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
**811434d856895a272c14a55992e59a220797a380**.
Do not replace its tree by the comparison frame in §1.
At fixed $y$ denote the integral of $p_{2j}$ by $z_j(y)$
and its unnormalized conditional variance of a reading $f$
by $v_j(y)$, using zero when the mass vanishes.
By (1) the sector is a function of the first coarse links
alone. In particular on a charged sector $z_j$ vanishes
identically for $j<|k|$.

For $x=m^2$ the coefficient at $x^{|k|}$ of the
unnormalized integrated conditional variance restricted
to that sector is therefore exactly
$\int_{\nu=4k}v_{|k|}\,dy$. This is a leading right
coefficient. Divide the conditional mixture by $x^{|k|}$,
take the limit at every fiber, and dominate by
$\|f\|_\infty^2$ times the sum of all conditional masses
at fixed cutoff. The same conclusion holds for uniformly
converging bounded readings with $f$ their limit at zero.

For $f_l$ the original first-lift probe coefficients
(4) of the coefficient inequality reference, with
unit rows and analytic radius $1/1248$, (2) at $h=0$
gives $\mathbb E_{2j,k,W}E\le C_r V/\beta$, where $E$
is the sum of fine half-trace deficits. The independent
pair with the same $y$ stays in the same sector by (1).
Applying the word and probe bounds (3)–(4) of that
reference to this pair gives, for every $j$ in (2),

$$
     0\le
     \frac{\int_{\nu=4k}v_j(y)\,dy}{P_{2j,k}(W)}
        \le\frac{C_r\,1248^{2l}}{\beta b^2}.
$$

In fact the variance costs half the mean squared
difference and the latter is at most
$C\,1248^{2l} b^{-6}$ times the mean summed energy.
This controls the **entire charged contribution**
to the first right derivative at zero for $k=\pm1$
in its own coefficient units. No cross term with
the vacuum occurs on these fibers. At index zero a
mixed term between two different conditional means
remains. Equation (2) does not bound $P_{2j,k}/Z_0$
by a cutoff-independent constant.

[Finite diagnostics](check_overlap_coarse_index_dec13.py)
test the signed words, wraps, distance and series bounds,
kernel orders and the deleted-pair inequality.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
