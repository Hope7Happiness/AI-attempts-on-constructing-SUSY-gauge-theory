# One susceptibility for boundedness and convergence through each fourth degree

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact checks. 14 December 2026, Los Angeles.
Input main **6fd28f3af25777c433c325f7bbaa1538a0fc91b9**.
[Degree four and site weights](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7696908649)
were proposed by Li Botao and ChatGPT GPT-6.2. We reduce
the finite list of coefficient bounds to its last member
and prove a two-sided absolute error test using that same
coefficient.

## 1. Fine source at zero mass

Keep [massless exterior §§1–4](overlap_massless_exterior_dec13.md)
**7ea31675f758fb8adeeb19253ff631513f9a35c9**.
Use the thermal adjoint half overlap $D$, periodic links
and spatial spin, antiperiodic time, smooth gauge collar
$d\mu_\beta$, $N=32\cdot3^i$, $V=N^4$ and $\beta/\log N$
in a fixed compact positive interval. Let $C$ be the
charge matrix. The $24V$ independent fine tags $\eta,\zeta$
at common weight $w$ give

$$
 \Phi=\int\frac{d\lambda\,d\chi}{\operatorname{Pf}(-C)}
   \exp\left(\tfrac12\lambda^T CD\lambda-\tfrac12\chi^T C\chi
                      +w\eta^T\lambda+w\zeta^T\chi\right).
$$

Use the Hilbert norm $\|F\|_1^2=\sum_{I\ {\rm increasing\ tag\ sets}}|F_I|^2$.
Write $[F]_k$ for tag degree $k$ and $[F]_{\le k}$
for all degrees through $k$. The comparator of that source
is $p_0\exp B'$ with
$B'=w^2(\eta^T K\,\mathrm{chir}\, C^{-1}\eta-\zeta^T C^{-1}\zeta)/2$,
spin chirality $\mathrm{chir}$ and the same geometric
transport $K=F A_{\rm f}^{-1}F^\dagger$ of its free
massless Hermitian thermal inverse.

With $v_i$ the squared singular values of $D$ once per
quartet, the [mass product (8)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
is

$$
 \operatorname{Pf}(C[D+m(1-D)])
   =\prod_{i\ {\rm quartets}}(v_i+m^2(1-v_i))
   =\sum_{\substack{0\le j\le3V\\{\rm quartet\ counts}}}p_{2j}m^{2j}.
$$

Here subscripts $2j$ denote coefficients throughout.
Set $P_{2j}=\int p_{2j}\,d\mu_\beta$, $Z_0=P_0>0$,
$R_j=P_{2j}/(V^j Z_0)$ and
$\alpha_N=V^{-1}\sum_{i\ {\rm free\ quartets}}(1-v_{i,\rm f})/v_{i,\rm f}$
at the same seam. Take a fixed integer $j\ge1$ and
$w=V^{-1/4}$. For all sufficiently large $N$,

$$
 \boxed{\displaystyle
 R_j\le\frac1{Z_0}\int\|[\Phi]_{4j}\|_1\,d\mu_\beta
 \le\frac1{Z_0}\int\|[\Phi]_{\le4j}\|_1\,d\mu_\beta
 \le C_j R_j .}                                                       \tag{1}
$$

For the error write $E_k=Z_0^{-1}\int\|[\Phi-p_0 e^{B'}]_k\|_1\,d\mu_\beta$
and similarly $E_{\le k}$. Given $j$ marks, use
[threshold erasure §1](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**.
A subset $S$ of size $j$ and a field have joint density
$\prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i/P_{2j}$
against counting and $d\mu_\beta$. Let $b_{0,j}$ be
the probability that all marked $v_i$ exceed $1/\beta$,
$L_j=R_j(1-b_{0,j})$, $q=(\log\beta)/\sqrt\beta$.
We prove

$$
 \boxed{\begin{aligned}
 R_j-L_j&=\alpha_N^j/j!+O_j(q^2),\\
 L_j-C_j q&\le E_{4j}\le E_{\le4j}
                         \le C_j\left[q+\sqrt{R_j(L_j+q^2)}\right].
 \end{aligned}}                                                       \tag{2}
$$

Thus boundedness through degree $4j$ is equivalent to
$\liminf b_{0,j}>0$. Vanishing error in degree $4j$ alone,
vanishing error through that degree, $b_{0,j}\to1$ and
$R_j-\alpha_N^j/j!\to0$ are all equivalent, since
$0<c\le\alpha_N\le C$ by
[narrow mark (1)](overlap_narrow_mark_dec13.md)
**da31433a12b5ad56f579bb48db40773a2e69ab41**.

## 2. Norm coefficients and the first susceptibility

Use $u=w^4$. The [November polar identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
make $2D-1$ unitary. Thus each quartet supplies
$v_i+u$ to the unsquared norm and the auxiliary list
supplies $(1+u)^{3V}$ by massless exterior (3), including
its undivided continuation at exact zeros. Put

$$
 Q(u)=(1+u)^{3V}\prod_{i\ {\rm quartets}}(v_i+u)
     =\sum_{i\ {\rm counts}}p_{2i}u^i(1+u)^{6V-i},
              \qquad a_i=[u^i]Q(u).
$$

Orthogonality of degrees and homogeneity give at every weight

$$
 \|[\Phi]_{2h}\|_1^2
 =w^{4h}[u^h]Q(u)^2
 =w^{4h}\sum_{\substack{i+k\le h\\{\rm quartet\ counts}}}
              \binom{12V-i-k}{h-i-k}p_{2i}p_{2k}.                  \tag{3}
$$

Use zero extension of all finite coefficient lists.
At $h=1,2$ the two coefficients of $Q^2$ are

$$
 \begin{aligned}
  &12V p_0^2+2p_0p_2,\\
  &\binom{12V}{2}p_0^2+2(12V-1)p_0p_2+p_2^2+2p_0p_4 .
 \end{aligned}
$$

For positive $v_i$ the odds expansion gives $2p_0p_4\le p_2^2$
by omitting repeated indices in a square. At a zero this
holds directly. Since $(12V-1)^2\le2\binom{12V}2$, at
$w=V^{-1/4}$ Cauchy–Schwarz with factor $p_0$ for degree
two and the Euclidean triangle inequality for degree four
give

$$
 \begin{aligned}
  \frac1{Z_0}\int\|[\Phi]_2\|_1\,d\mu_\beta
                 &\le\sqrt{12+2R_1},\\
  \sqrt{\binom{12V}{2}/V^2+R_1^2}
    \le\frac1{Z_0}\int\|[\Phi]_4\|_1\,d\mu_\beta
                 &\le\sqrt{\binom{12V}{2}}/V+\sqrt2 R_1 .
 \end{aligned}
$$

At exactly one vanishing quartet and all others positive,
degree two is zero while degree four has norm $p_2/V$.

## 3. Extending any lower count on the original field

By [the hard band (2) and its count](massive_vacuum_bulk.md)
**4edc8e693b09c4f71a071c1a8e5c1aa959319a42**,
at least $3V/64$ quartets lie in $[1/256,255/256]$
on every admitted field. From a nonzero term of $p_{2i}$
for $i<j$ choose $j-i$ more marks there. Each additional
factor costs a ratio at least $1/255$. A target term
has at most $\binom ji$ preimages. Hence

$$
 p_{2j}\ge
 \frac{\binom{\lceil3V/64\rceil-i}{j-i}}{255^{j-i}\binom ji}
      p_{2i}\ge c_j V^{j-i} p_{2i}.                                 \tag{4}
$$

The same inequality holds for the portions $\ell_j,\ell_i$
of these coefficients with **at least one** low mark,
where low means $v_i\le1/\beta$. Here $\ell_0=0$.
In particular $Z_0^{-1}\int \ell_j\,d\mu_\beta=V^j L_j$.
Equation (4) and the expansion of $Q$ show
$p_{2j}\le a_j\le C_j p_{2j}$.

The coefficients of $Q$ are nonnegative, log-concave
and have consecutive support. This follows by successive
multiplication by positive linear factors or monomials,
as in exterior marks §3. Thus
$a_j^2\le [u^{2j}]Q^2\le(2j+1)a_j^2$ by ordering the
successive ratios. For $0\le h<2j$,

$$
           V^{-h}[u^h]Q^2\le C_j V^{-2j}[u^{2j}]Q^2 .               \tag{5}
$$

Indeed $Q^2$ has a factor $(1+u)^{6V}$ with nonnegative
cofactor. On a cofactor term of degree $i\le h$ the ratio
$\binom{6V}{2j-i}/\binom{6V}{h-i}$ is at least
$c_j V^{2j-h}$. Taking square roots at $u=1/V$ proves
(1), including the constant term.

## 4. An estimate for differences of the squared norm coefficients

Let $\Phi_>$ be the orthogonal projection retaining no
low physical slot, leaving all auxiliary slots. This is
the intermediate comparison of massless exterior (4).
The spectral projection acts on an orthonormal basis and
preserves degree. Let $d$ count low quartets. The norm
of the projected polynomial and its coefficients are

$$
 \begin{aligned}
 Q_>(u)
  &=(1+u)^{3V}\prod_{i\ {\rm low}}v_i
                      \prod_{i\ {\rm high}}(v_i+u)\\
  &=\sum_{\substack{0\le i\le 3V-d\\{\rm high\ counts}}}
          (p_{2i}-\ell_i)u^i(1+u)^{6V-d-i},\\
 d_i&=[u^i](Q-Q_>).
 \end{aligned}
$$

In particular $d_i$ counts terms using $u$ from at least
one low factor of $Q$. By (3) and orthogonality,
$\|[\Phi-\Phi_>]_{2h}\|_1^2=V^{-h}[u^h](Q^2-Q_>^2)$.
The latter polynomial still contains the auxiliary
factor of (5) with nonnegative cofactor. We claim

$$
       d_j^2\le [u^{2j}](Q^2-Q_>^2)
                 \le 4j(2j+1)a_j d_j .                              \tag{6}
$$

The lower bound uses $a_j^2-(a_j-d_j)^2\ge d_j^2$
and nonnegativity at every other splitting. For the upper
bound delete one low factor $v_l+u$ and denote the
remaining coefficients by $b_i^{(l)}$. Counting a chosen
low contribution once per occurrence gives

$$
 d_n\le\sum_{l\ {\rm low}} b_{n-1}^{(l)}\le n d_n.
$$

For $1\le n\le2j$ suppress the label $l$ in $b$.
Log-concavity of the remaining product gives

$$
 \begin{aligned}
 b_{n-1}a_{2j-n}
  &=v_l b_{n-1}b_{2j-n}+b_{n-1}b_{2j-n-1}\\
  &\le v_l b_{j-1}b_j+b_{j-1}^2=b_{j-1}a_j .
 \end{aligned}
$$

This centers separately the two different total degrees
$2j-1,2j-2$. The bound is valid with forced zeros and
at either end of the support. Sum over $l$ and $n$,
using $Q^2-Q_>^2=(Q-Q_>)(Q+Q_>)$ and $Q+Q_>\le2Q$
coefficient by coefficient. This proves (6).

## 5. Absolute comparison at the same last count

We first bound the integrated difference $d_j$.
From the expansions in §§2 and 4,

$$
 \ell_j\le d_j\le C_j\ell_j+
      C_j\frac dV
       \sum_{\substack{0\le i<j\\{\rm high\ counts}}}
                      V^{j-i}(p_{2i}-\ell_i).                        \tag{7}
$$

Indeed (4) bounds all contributions containing $\ell_i$.
In the other terms the binomial difference counts choices
of $j-i$ factors among $6V-i$ hitting at least one of
$d$ designated factors. A union bound gives at most
$d\binom{6V-i-1}{j-i-1}$. An unavailable high count has
coefficient zero.

On the common event of threshold erasure §§2–3,
$d/V\le C(\log\beta/\beta)^2$. With the high odds
$w_i=(1-v_i)/v_i$ for $v_i>1/\beta$,

$$
 \left|V^{-1}\sum_{i\ {\rm high}}w_i-\alpha_N\right|\le C q^2,
 \qquad\sum_{i\ {\rm high}}w_i^2\le CV(\log\beta)^2 .
$$

The high coefficient $p_{2i}-\ell_i$ equals $p_0$
times the elementary symmetric polynomial of order $i$
in these odds, also on singular fields. Relative to
the ordered power of their sum, the absolute cost of
repetitions for $i\ge2$ is at most
$\binom i2(\sum w_l^2)(\sum w_l)^{i-2}$, both sums
over high quartets. Dividing by $i! V^i$ therefore gives
on this event for each $0\le i\le j$

$$
 V^{-i}(p_{2i}-\ell_i)=p_0\,[\alpha_N^i/i!+O_j(q^2)] .
$$

On the complement the left side is at most
$p_0(3\beta)^i/i!$, and the vacuum probability is
at most $e^{-V/[\beta(\log\beta)^2]}$. Integrating at
$i=j$ proves the first line of (2). The same calculation
in (7) gives

$$
 L_j\le\frac1{V^j Z_0}\int d_j\,d\mu_\beta
                           \le C_j(L_j+q^2).
$$

Apply (5) to the difference as in §4 and (6) to its
highest required degree. Cauchy–Schwarz on
$\int\sqrt{a_j d_j}\,d\mu_\beta$, with (4), bounds
$Z_0^{-1}\int\|[\Phi-\Phi_>]_{\le4j}\|_1\,d\mu_\beta$
by $C_j\sqrt{R_j(L_j+q^2)}$. Its degree $4j$ alone
has integrated norm in the same units at least $L_j$.
Finally massless exterior (5) gives
$Z_0^{-1}\int\|\Phi_>-p_0 e^{B'}\|_1\,d\mu_\beta\le Cq$
since $Vw^4=1$. The triangle inequalities prove (2).

## 6. Local changes of weight without a product over sites

Return to arbitrary $w\ge0$. At each site $x$ multiply
the squared weights on all its tags by $W_x\ge1$ to
obtain $\Phi_W$. Put $B_h=Z_0^{-1}\int\|[\Phi]_{2h}\|_1\,d\mu_\beta$
and let $s$ count sites where $W_x>1$. For $h\ge1$
and $s>0$ set $k=\min(h,12s)$. Then

$$
 \boxed{\displaystyle
 \frac1{Z_0}\int\|[\Phi_W-\Phi]_{2h}\|_1\,d\mu_\beta
 \le B_h\left[\frac{h}{kV}
                \sum_{x\ {\rm sites}}(W_x^k-1)^2\right]^{1/2}.}     \tag{8}
$$

A coefficient with $n_x$ tags at $x$ is multiplied by
$\prod_x W_x^{n_x/2}$. On changed sites the sum of $n_x$
is at most $2k$ by degree and the $24$ distinct available
tags there. Apply weighted arithmetic-geometric means to
$W_x^k$ with weights $n_x/(2k)$ on those sites and assign
the remaining weight to one. Since the product is at least
one, squaring its increment and using convexity gives
the bound $\sum_x n_x(W_x^k-1)^2/(2k)$. Under translation
of the full link field the seam acts by signed permutations
of the tags as in [pair weights §3](overlap_anisotropic_contact_dec14.md)
**7ac6ec6911be3de60ba77d1da3eceb2aa2de8f05**.
Each coefficient thus has translation mean count $2h/V$
at every site, with its squared modulus unchanged along
that orbit. Sum the translated bounds against all squared
coefficients. Jensen on this average before gauge integration
proves (8). The proof always allows $k=h$, giving the
proposal. For arbitrary nonnegative $W_x$ the same
argument with $k=h$ and without subtraction gives
$B_h(V^{-1}\sum_{x\ {\rm sites}} W_x^{2h})^{1/2}$
as an upper bound for the changed integrated norm.
For $s=0$ the increment vanishes.

[Exact checks](check_overlap_fine_susceptibility_dec14.py)
test the two coefficient products, removal of low
factors, central inequalities, count extension and
translated weights. These estimates give neither a
uniform lower bound for $b_{0,j}$ nor the absolute
terminal normalization with transported rows. The
degrees and weights in (1)–(2) are those of the
independent fine lists.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
