# An absolute surface bound at every mass and temporal length

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.

Use [frequency gauge (1)–(2)](overlap_frequency_gauge_dec20.md),
[offsets (1)](overlap_frequency_offsets_dec20.md) and
[trim (1)](overlap_frequency_trim_dec20.md) at
**54eb24a634723895a4a538b2627bd74d5a8ca714**.
Keep the same original gauge and single adjoint Majorana law,
$A=N^3$, $\log(2+\beta)\le N$, even $N,n\ge4$, thermal time
period $n$, spatial period $N$ and $0\le m\le1$.

The following limit is at **fixed spatial torus**. There is
an absolute $C$ such that, writing
$\widehat P_N^{\rm time}(m,\beta)=
\lim_{n\to\infty,\ n\ {\rm even}}\log\widehat Z_{n,m}/(nA)$,
$$
 \boxed{\begin{aligned}
 |\log\widehat Z_{n,m}-nA\widehat P_N^{\rm time}(m,\beta)|
           &\le C A,\\
 \big|\log J_{k,m}-kA\widehat P_N^{\rm time}(m,\beta)\big|
           &\le C A\qquad(k\ge2),\\
 \mathbb E_{n,m}\|\Lambda W_{X,m}\|_1
           &\le C A\qquad(2\le |X|\le n/2).
 \end{aligned}}                                                     \tag{1}
$$
Here $J$ includes $g$ and the fixed damping of frequency gauge,
and $\Lambda$ multiplies the half-integer modes $v$ by
$(1+|v|)^{1/8}$. The first estimate also holds without
the shift, adding $6\beta$ to the pressure. There is no
logarithm of the time period, spatial period, inverse mass
or coupling on the right.

## 1. First work at positive mass

Fix $m>0$, $N,\beta$. Let $H$ be the supremum of
$A^{-1}\mathbb E_{n,m} h_{X,m}$ over all the periods and
intervals in the third line, with $N,\beta,m$ fixed and
both orientations allowed. This is finite before any estimate
below. Indeed $\|b_{X,m}^{-1}\|\le1/(2m)$ and the Fourier
coefficient bound of trim §3 gives
$\|\Lambda T_{X,m}^\dagger\|_{\rm HS}+\|T_{X,m}\|_{\rm HS}
\le C\sqrt A$, uniformly in $|X|$. Thus $H\le C/m$.
For reversal the full probability is invariant under reversing
the time coordinate with reversed temporal links. The unitary
spin change $\Gamma\gamma_4$ in [link §1](overlap_cut_observation_dec19.md)
sends $H_{\rm Wilson}$ and $\Gamma$ to their negatives, with
the seam returned by site signs. Hence it preserves $D_m$
up to unitary equivalence. One can equally apply every expected
estimate below in the reflected full field.

Write $z_n=\log\widehat Z_{n,m}$ and $j_k=\log J_{k,m}$.
For a partition into $r$ consecutive intervals of lengths
$2\le k_i\le n/2$ write
$$
            R=\log\frac{\prod_{I\ {\rm intervals}}\sqrt{p_{II,m}}}
                                {p_m}.
$$
The upper comparison [surface trace (2)](overlap_surface_trace_dec20.md)
implies $R\ge-C\sum_I\|W_{I,m}\|_1$. Thus
$\mathbb E_{n,m}R\ge-Cr A$ by offsets (1). On the other hand
$$
 \begin{aligned}
 \mathbb E_{n,m}\exp\left[R-\eta
              \sum_{I\ {\rm intervals}}(h_{I,m}+a_I)\right]
       &\le \exp\left[CrA+
              \sum_{\substack{1\le i\le r\\\mathrm{intervals}}}
                                   j_{k_i}-z_n\right],\\
 \mathbb E_{n,m}R
       &\le C r A(1+H)+
             \sum_{\substack{1\le i\le r\\\mathrm{intervals}}}
                                      j_{k_i}-z_n .                 \tag{2}
 \end{aligned}
$$
In the first line the original fermion factor cancels exactly.
Integrate every array of crossing links by frequency gauge (2),
at fixed internal data. This supplies precisely the $r$ factors
$g$ in the open integrals up to $e^{CrA}$. The second line
is Jensen with the offset bound on $a_I$. No product
assumption on intervals under the physical probability is used.

## 2. The time pressure before removing the mass dependence

For any such partition we obtain
$$
 z_n\le\sum_{\substack{1\le i\le r\\\mathrm{intervals}}}j_{k_i}
                    +Cr A(1+H),\qquad
 q j_k\le z_{qk}+Cq A\quad(q=2,4).                                   \tag{3}
$$
The latter is frequency gauge (1), valid for the same $J$.
Taking two intervals of each length $k,l\ge2$ in (3),
then using the $q=2$ comparison separately, gives
$$
         z_{2(k+l)}\le z_{2k}+z_{2l}+C A(1+H).
$$
Adding the last constant to each sequence entry makes it
subadditive on integer indices at least two. The usual
division proof applies. For each fixed index $k\ge2$ use
copies of $k$ with a remainder in $[2,k+1]$, divide by the
total index and then take the infimum over $k$. The lower
vacuum estimate of offsets §1 gives a finite lower bound per
site. This proves existence of the stated limit.

Both inequalities of (3) with $q=2,4$ applied at the same
length $k$ give $|z_{4k}-2z_{2k}|\le CA(1+H)$.
Iterate doubling at $n=2k$, divide by the lengths and sum the
geometric series. Then use (3) with $q=2$ once more. This yields
$$
 \begin{aligned}
 |z_n-nA\widehat P_N^{\rm time}|&\le C A(1+H),\\
 |j_k-kA\widehat P_N^{\rm time}|&\le C A(1+H) .                     \tag{4}
 \end{aligned}
$$
Inserting (4) in (2) cancels the pressure for **any**
of its partitions, giving $\mathbb E_{n,m}R\le Cr A(1+H)$.

## 3. The bound on its own input

For a given $Y$ as in trim (1), split its complement into
at most two intervals with lengths from 2 to $n/2$.
Indeed if the complement exceeds $n/2$, divide it into
its floor and ceiling halves when it has length at least
four. The only shorter possibility would be length three
with $n=4$, which $|Y|\ge2$ excludes.
Use this same complement before and after cutting the two
ends from $Y$. Denote the corresponding variables in (2)
by $R_{\rm before},R_{\rm after}$. By the determinant
normalization in frequency gauge §1,
$$
        L(Y,d)=2(R_{\rm after}-R_{\rm before})
                            +C_0\sum_{I\ {\rm pieces}}\|W_{I,m}\|_1 .
$$
The powers $2^{-12A|I|}$ cancel by additivity of length.
The two partitions have at most five intervals. Use the
upper expectation for $R_{\rm after}$ and the lower for
$R_{\rm before}$. By offsets (1),
$\mathbb E_{n,m} L(Y,d)\le C A(1+H)$.
Together with the unweighted trace estimate and trim (1)
this gives
$$
 \frac1A\mathbb E_{n,m}\|(1-P_{\lceil C_1d^4\rceil})W_{Y,m}\|_1
           \le C\min\{1,(1+H)/d\}.                                 \tag{5}
$$

For $d=2,4,8,\ldots$ use the frequency shells between the
indicated cutoff and the next one. The norm of $\Lambda$
on a shell is at most $C\sqrt d$. Below the first cutoff
it is bounded by an absolute constant. Sum by trace norm
subadditivity, with convergence also following from the
fixed-mass Fourier tail. Hence
$$
 H\le C+C\sum_{\substack{d=2,4,8,\ldots\\\mathrm{dyadic\ depths}}}
               \sqrt d\min\{1,(1+H)/d\}
       \le C'\sqrt{1+H}.
$$
Indeed below $1+H$ sum the growing square roots, and above
it sum $(1+H)/\sqrt d$. Finiteness from §1 allows squaring
this inequality. It bounds $H$ by an absolute constant.
Equations (4)–(5) now have absolute constants as well.

## 4. Zero mass

At fixed periods the partition functions converge by the
finite determinant formula and dominated convergence. They
remain positive at zero. The same holds for $J$ by the
finite-slice-cost inverses, the finite Hilbert–Schmidt norm
of $\Lambda T_X^\dagger$, and positivity on the open
internal support of positive Haar measure. Let $m$ decrease
to zero in the comparisons (3) with the now absolute bounds.
The subadditivity and doubling argument therefore proves
the two pressure statements at zero, without any exchange
of the time and mass limits. For the last statement in (1)
apply Fatou to $p_m h_{X,m}$ against the fixed gauge measure
and divide by the limiting partition function. This
expectation under the vacuum probability is separate from
an integral of an undivided source coefficient.

The [finite checks](check_overlap_frequency_pressure_dec20.py)
test the signs and determinant factors, arbitrary complement
splits, doubling remainders and the two portions of the
dyadic bound. They do not establish (1) on their own.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
