# Deletions, full terminal sources and the endpoint singular logarithm

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.

Use [frequency mass (1)](overlap_frequency_mass_dec20.md)
at **41e5fd68c309a0ca3ecf790238e91fbf9a3b59d4**. Return to
$N=32b$, $b=3^i$, $V=N^4$, $A=N^3$, $0\le\beta\le N$,
periodic gauge and spatial spin and antiperiodic time, at
$0\le m\le1$. Use the original unshifted $d\mu_\beta$ and
$Z_m=\int p_m\,d\mu_\beta$ with
$p_m=|\det D_m|^{1/2}$, $D_m=m+(1-m)D$ and the
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64).
No independent gauge average is used for the sources.

## 1. Every deletion rank

Order the complex singular slots increasingly, counting
multiplicities, and delete the first $r$ in $p_m$ to form
$p_m^{[r]}$. For $1\le r\le12V$,
$$
 \boxed{\displaystyle
   0\le\log\frac{\int p_m^{[r]}\,d\mu_\beta}{Z_m}
       \le C\left[A+
            \sqrt{Vr\big(1+\log(2+V/r)\big)}\right].}               \tag{1}
$$
For rank zero the log ratio is zero. Indeed put
$h=1+\log(2+V/r)$, $t=\max(1,\sqrt{Vh/r})$ and
$m'=\max(m,e^{-t})$. The overlap circle at each slot
gives $p_m\le p_m^{[r]}\le e^{rt/2}p_{m'}$ including zeros.
If $m'>m$, the log of $Z_{m'}/Z_m$ is at most that of
$Z_{e^{-t}}/Z_0$. Apply frequency mass (1). Since
$1+\log t\le C h$, $rt\le C\sqrt{Vrh}$ and
$V h/t\le\sqrt{Vrh}$, (1) follows.

Keep the original $b^{-1/2}Q_b$ tree means, charge $C$,
contact $-c_b C_{\rm terminal}^{-1}$ with
$c_b=(1-b^{-1})/2$ and fixed $r=12\cdot32^4$. For $b\ge3$
the top density is
$$
 T_b=c_b^{r/2}\operatorname{Pf}
                 \left(C[D+(bc_b)^{-1}Q_b^T Q_b]\right).
$$
For ordered terminal readings $I$ of at most $r$ unit rows,
including the empty reading and all gauge spectators bounded
by one, we obtain
$$
 \boxed{\begin{aligned}
  0&\le\log\frac{\int\sup|I|\,d\mu_\beta}{Z_0}\le C_r A,\\
  -\tfrac r2\log2&\le\log\frac{\int T_b\,d\mu_\beta}{Z_0}
                                                   \le C_r A .
 \end{aligned}}                                                       \tag{2}
$$
Indeed the term with $a$ noise rows and $2k$ remaining
mean rows has absolute value at most
$c_b^{a/2} b^{-k}p_0^{[2k]}$ by the complete skew-minor
expansion in [thermal descent §3](overlap_thermal_descent_dec20.md).
There are at most $2^r$ subsets, and $p_0^{[2k]}\le p_0^{[r]}$.
This argument is prior to division, retains every saturated
kernel and is uniform also in the tree origin. Use (1),
$\sqrt{Vr(1+\log(2+V/r))}\le C_r A$, the empty reading and
the lower bound in [terminal spectral probability](terminal_spectral_probability.md).
The log price per site is at most $C_r/N$. A uniform
constant upper bound on the unscaled ratio in the second
line is still required by [the terminal criterion](terminal_normalization_equivalence.md).

## 2. All four periods

For the full fixed-coupling pressure $P(m,\beta)$ with
its previous infimum prescription at zero and
$P_N(m,\beta)=V^{-1}\log Z_m$, the estimates are
$$
 \boxed{\begin{aligned}
 0\le P(e^{-t},\beta)-P(0,\beta)
        &\le C(1+\log t)/t \quad(t\ge1,\ \beta\ge0),\\
 \sup_{\substack{0\le m\le1,\ 0\le\beta\le N\\
                    \mathrm{physical\ torus}}}
             |P_N(m,\beta)-P(m,\beta)|
           &\le C\sqrt{(1+\log N)/N} .
 \end{aligned}}                                                       \tag{3}
$$
For $0<v\le e^{-t}$ use frequency mass (1) on the physical
tori to bound $P_N(e^{-t},\beta)-P_N(v,\beta)$ by
$C[N^{-1}+(1+\log t)/t]$. At fixed $\beta,v,t$ the
positive-mass limit is [surface pressure (1)](overlap_surface_pressure_dec20.md).
Send $N$ to infinity first, then take the infimum in $v$
on the subtracted pressure. This proves the first line.
For the second use $t=\sqrt{N(1+\log N)}$. At
$m\ge e^{-t}$ the same massive estimate costs
$C[\log(2+\beta)+t]/N$. At smaller masses compare to
$e^{-t}$ using monotonicity and (1) of frequency mass at
finite volume and the first line of (3) at infinite volume.
The bound in (3) is summable along the ternary sequence at
the specified simultaneous couplings.

## 3. A bounded endpoint moment at the one-Majorana power

For fixed $r,B$, take every complex addition of rank at
most $r$ and norm at most $B$ and write $D'=D_m+E$.
Put $x_j=\log^+(1/\sigma_j(D'))$, evaluating the following
weighted tests as zero on a kernel of $D'$. For $z\ge0$,
except on readings of total weight at most $e^{-z}Z_m$
even with the pointwise supremum of $|\det D'|^{1/2}$
times the exceptional indicator over these additions,
$$
 \boxed{\displaystyle
       \frac1V\sum_{j\ {\rm slots}}|\log\sigma_j(D')|^{4/3}
                     \le C_{r,B}\left[1+(z/A)^{4/3}\right].}       \tag{4}
$$
To see this, at $s\ge1$ use [logarithm tail (3)](overlap_logarithm_tail_dec20.md):
$$
  |\det D'|^{1/2}
      \exp\!\left[\tfrac12\sum_{j\ {\rm slots}}(x_j-s)_+\right]
         \le (1+B)^{r/2} e^{rs/2}p_{\max(m,e^{-s})}.
$$
The inequality is pointwise for every invertible reading.
The right side does not depend on $E$. Take dyadic $s$ from
one up to the first at least $N(1+\log N)$. The rank term
$rs$ is then at most $C_r A$. Frequency mass (1) and the
exponential Markov bound at these tests give
$$
         \sum_{j\ {\rm slots}}(x_j-s)_+
           \le C_{r,B}\,[A+z+V(1+\log s)/s]\quad(s\ge1)
$$
with the stated weight of exceptions. In detail the number
of dyadic tests has logarithm bounded by $C A$, absorbed in
the threshold. For intermediate $s$ use the preceding test
and for larger $s$ the last test, whose volume term is at
most $C A$. Strict violations are measurable by the finite
tests and compact matrix domain as in logarithm tail §1.
The last test also gives $\max_j x_j\le C_{r,B}(A+z)$.
For $v\ge2$ the count above $v$ is at most
$C_{r,B}[(A+z)/v+V(1+\log v)/v^2]$ by taking $s=v/2$.
Integrating with $(4/3)v^{1/3}\,dv$ up to the maximum
costs $C_{r,B}[(A+z)^{4/3}+V]$, since
$\int_2^\infty v^{-5/3}(1+\log v)\,dv$ is finite.
Positive logarithms are bounded by $\log(1+B)$ and
$A^{4/3}=V$, proving (4).

As in logarithm tail §3 this implies uniform bounds on all
fixed positive moments of the empirical quantity in (4)
under the vacuum, fixed-rank deletion and true terminal
probabilities. For the latter use the shift in (2), its
bounded norm, and the lower bound there. This estimate alone
does not imply convergence at the endpoint power or a lower
bound on the least terminal Schur value.

The [finite checks](check_overlap_frequency_sources_dec20.py)
retain exact zero slots and the physical contact coefficients,
and test the ranks, endpoint powers and tail summation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
