# A uniform fourth-power bound on the integrated overlap counting function

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

The [logarithmic estimate by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7677606743)
at input **2e304602a1040db9a389b5f5fcf8d2ed04d8318c**
uses a quadratic cost in the probe and retains the
saturation surplus. We verify that argument in §2 and
obtain a single exponential estimate over **all** probes
with fourth-power cost. It includes the massive singular
values on the marked labels and the massless ones on
every unmarked label.

## 1. Original gauge and count laws

Use [coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
and [the joint experiment of mark erasure §1](overlap_mark_erasure_dec13.md)
**7cd28252c95d233481f6ab1f811c5da79653c96b**.
Take $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a
fixed compact positive interval, $s=\beta^{-221/220}$.
Keep periodic gauge and spatial spin fields, antiperiodic
spin time, the entire smooth gauge collar $d\mu_\beta$,
positive Majorana exponent and the adjoint half overlap $D$.
The [November sign and overlap, lines 14–20 and 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
give a self-adjoint involution on the safe kernel, so
$2D-1$ is unitary. Thus $D$ is normal and $D+D^\dagger=2D^\dagger D$.
With one squared singular value $v_i$ per quartet of $D$
and the original charge $C$, the full polynomial is

$$
 \begin{aligned}
 D_m&=D+m(1-D),\qquad D_m^\dagger D_m
                =D^\dagger D+m^2(1-D^\dagger D),\\
 p(m1)&=\operatorname{Pf}(C D_m)
      =\prod_{i\ {\rm quartets}}[v_i+m^2(1-v_i)],\qquad
 Z_m=\int p(m1)\,d\mu_\beta,\qquad P_{2j}=[m^{2j}]Z_m .
 \end{aligned}
$$

Take either of the following joint distributions of
links and a set $S$ of marks among all $3V$ labels.

* At sea mass $0\le m\le1$ use the full gauge probability
  $p(m1)d\mu_\beta/Z_m$, with independent marks of
  probabilities $m^2(1-v_i)/(v_i+m^2(1-v_i))$ given
  the links. At $m=0$ take the empty set.
* For $0\le j\le j_{\rm f}(1/2)$ use the joint law
  $\pi_j$ at exactly $j$ marks, with probability element

$$
 \frac{d\mu_\beta}{P_{2j}}
      \prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i .
$$

  Here $j_{\rm f}(m)$ is the free mean count at the same
  mass and spin seam. Use $m$ with $j_{\rm f}(m)=j$
  including $m=0$ at $j=0$. The gauge laws under these
  two choices at matching mass can be different.

Write $\log^+ x=\max(\log x,0)$ for $x>0$, and for
$0<h\le1$ use the proposed unmarked sum and its extension

$$
 \begin{aligned}
    L_h&=\sum_{i\notin S\ {\rm unmarked\ quartets}}
                              \log^+(h/\sqrt{v_i}),\\
    L_h^{\rm all}&=L_h+
     \sum_{i\in S\ {\rm marked\ quartets}}
            \log^+\!\left(\frac{h}{\max(m,\sqrt{v_i})}\right).
 \end{aligned}
$$

Every zero is marked almost surely and no mark occurs
when $m=0$. For either probability, uniformly in all
the indicated parameters, there are fixed constants
$C_0,C_1$ such that

$$
 \boxed{\displaystyle
   \log\mathbb E\exp\left(
      \sup_{0<h\le1}\{2 L_h^{\rm all}-C_0 V h^4\}
                                \right)\le C_1 V s .}                \tag{1}
$$

In particular the entire sum of positive logarithms
of $h$ divided by the singular values of $D_m$, counted
once per quartet, is bounded by $L_h^{\rm all}$.
At $m=0$ all singular values in the expectation are
those of the actual massless vacuum. At $h=s^{1/4}$
the right side and the deterministic cost in (1)
are both of order $V s$.

## 2. Enlarging the polynomial without losing saturation

For the original product
$R_h=\prod_{i\notin S}[1+h^2(1-v_i)/v_i]$, the
proposed identity before division is

$$
 \begin{aligned}
 \int\sum_{\substack{|S|=j\\{\rm mark\ sets}}}
          \prod_{i\in S}(1-v_i)
          \prod_{i\notin S}[v_i+h^2(1-v_i)]\,d\mu_\beta
   &=\sum_{\substack{j\le l\le3V\\{\rm final\ counts}}}
                       \binom lj h^{2(l-j)}P_{2l}\\
   &\ge P_{2j}\mathbb E_{\pi_j}R_h .
 \end{aligned}                                                       \tag{2}
$$

A final set of $l$ has exactly $\binom lj$ possible
initial subsets. The difference in the inequality is
precisely the enlarged integrand summed on initial
sets with an unmarked zero. A marked unit value kills
both contributions. In particular a vacuum zero need
not kill the first line. Multiplying by $m^{2j}$,
the sum is at most $Z_{\sqrt{m^2+h^2}}$ by the binomial
theorem, with $0^0=1$ at $j=0$. For $h\le1/2$, the
coefficient probability in the cited (1) loses at
most $e^{CVs}$ in the denominator. The free logarithm
increases by at most $C Vh^2$ by the full free sum
of odds, and the first pressure correction changes
by at most $CVh/\beta$ by its Lipschitz bound.
The two remainders cost $CVs$. Hence

$$
      \log\mathbb E_{\pi_j} e^{2 L_h}
        \le\log\mathbb E_{\pi_j} R_h
                      \le C V(h^2+h/\beta+s).                       \tag{3}
$$

The first inequality uses $v_i+h^2(1-v_i)\ge\max(v_i,h^2)$.

For the stronger estimate put $u=\beta^{-1}$. We
need the following version with any nonnegative
measurable function $f$ of the links. Write $\mathbb E_{m'}$
for expectation in the original sea gauge marginal at
a mass $m'$ specified below. Then

$$
         \mathbb E[f e^{2 L_u^{\rm all}}]
                      \le e^{C V s}\mathbb E_{m'} f .                \tag{4}
$$

Indeed at $m>0$ enlarge an unmarked weight $v_i$
to $v_i+u^2(1-v_i)$, and a marked weight $m^2(1-v_i)$
to $(m^2+u^2)(1-v_i)$. The latter dominates the
original times $\max(1,u^2/\max(m^2,v_i))$. For a
fixed count multiply numerator and denominator by
$m^{2j}$ first. At $m=0$ the initial set is empty
and its original denominator is $Z_0$. Sum the
enlarged weights over **all** initial sets for an
upper bound, including every surplus in (2). The
resulting density is exactly the polynomial evaluated
at squared mass $m^2+2u^2$ before division. For
$m\le1/2$ take $m'=\sqrt{m^2+2u^2}$ and use the
pressure and count bounds of (3), since
$u^2+u/\beta\le 2s$. For a sea mass $m>1/2$ use
$m'=m$ instead. The ratio on each label is at
most $1+8u^2$ directly. This proves (4).

## 3. From one probe to all larger probes

Write $d(t)$ for the number of complex singular
coordinates of the original massless $D$ at most $t$,
including all zeros. For $h>u$,

$$
  2(L_h^{\rm all}-L_u^{\rm all})
               \le\frac12\int_u^h d(t)\,\frac{dt}{t}.               \tag{5}
$$

Each logarithmic increment integrates a threshold
indicator, and the marked threshold is at least
$\sqrt{v_i}$. For $h\le u$ use monotonicity.
By [geometric transport (1)](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**
for $q=(\log\beta)/\sqrt\beta$ outside an event of
pure probability at most $e^{-B V q^2}$,

$$
       d(t)\le C_B V(t^4+q^4)\qquad(t\ge0).
$$

Here $B$ can be any sufficiently large fixed constant.
The right side of (5) is then at most
$C_B V(h^4+q^4\log\beta)$ and $q^4\log\beta=o(s)$.

We treat the exceptional event at the full exponent
in (1). Put $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$
for the fundamental plaquette deficit and
$E=\sum_{f\ {\rm faces}}E_f$. The [fieldwise curvature count (1)](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**
gives on the entire support

$$
           d(t)\le C(Vt^4+1+E).
$$

Indeed $W(x)^2$ there is bounded by a fixed multiple
of the sum of the deficits in a fixed neighborhood
by the adjoint chord bound. Each face has bounded
multiplicity. Thus the cost in (5) is bounded by
$C Vh^4+C(1+E)\log\beta$ with this $C$ independent
of $B$.

For every fixed $D_*>0$ the pure probability satisfies

$$
        \log\mathbb E_{\rm g} e^{D_* E\log\beta}
                            \le C_{D_*} V q^2 .                     \tag{6}
$$

Use the [original smooth weight §1](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**.
In a ratio cancel the common $e^{6V\beta}$ from
the original plaquette factors. On the remaining
density $e^{-\beta E}\prod_f w(U_f)$, the denominator
is at least $e^{-CV\log\beta}$. Indeed a fundamental
chord ball of radius $\beta^{-1/2}$ at identity has
Haar probability at least $c\beta^{-3/2}$ by the
three-dimensional smooth density there. Putting each
of the $4V$ links there bounds $E\le48 V/\beta$ and
keeps every $w(U_f)\ge w(1)/2>0$ eventually. In the
numerator for the moment at $\beta/2$, use
$w(U_f)\le w(1)$ by Cauchy–Schwarz. Hence the log
moment at $\beta/2$ costs $CV\log\beta$. Apply
Hölder with power $2D_*\log\beta/\beta$ to get (6).

Let $\mathcal B$ denote the exceptional gauge event.
By the original sea second moment in coefficient laws
(3), (6) and Hölder with exponents $2,4,4$ on the
sea density, exponential and indicator respectively,

$$
 \mathbb E_{m'}[e^{C(1+E)\log\beta}\mathbf1_{\mathcal B}]
   \le\exp(C' V s +C''Vq^2-BVq^2/4)\le1
$$

for large $B$ chosen after the fieldwise constant.
Choose $C_0$ in (1) after $B$ to cover both fourth
powers. The supremum after subtracting $2L_u^{\rm all}$
is bounded above by $C_B Vs$ on the good event,
and by $C(1+E)\log\beta$ on its complement.
Both are functions of the links once the event is
specified, so (4) gives (1) without splitting the
exponent of $L_u^{\rm all}$. Continuity in $h>0$
allows a countable dense set for the supremum.

## 4. Simultaneous counting consequence

With probability at least $1-e^{-2y}$, $y\ge0$,
for all $0<\delta<h\le1$ the number of singular
coordinates of $D_m$ at most $\delta$ is at most

$$
         \frac{2C_0 Vh^4+2C_1 Vs+4y}{\log(h/\delta)} .              \tag{7}
$$

Indeed each such quartet adds at least
$\log(h/\delta)$ in (1) before the factor two.
For the massless $D$ the same bound holds with
$4|S|$ added, since only unmarked labels are
then guaranteed to contribute. In particular on
$\pi_j$ this uses the actual $4j$. Taking
$h=s^{1/4}$ extends the logarithmic range, and at
$\delta=N^{-c}$ for fixed $c>0$ the mean unmarked
count per volume is at most $C_c\beta^{-441/220}$
by (1) and Jensen. At $j=0$ this counts every mode.

An exponential moment of a sum of logarithms with
an extensive allowance does not give a uniform bound
on the first marked inverse scale or on $P_2/(VP_0)$.
No zero-mass terminal normalization is asserted.

[Exact checks](check_overlap_logarithmic_cost_dec13.py)
test the enlarged and original laws including strict
surplus, marked weights, simultaneous thresholds and
the fourth-power comparison.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
