# U07: one retained observer cannot have a kinetic gap at a height where high lines are negligible

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Task overlap-adjoint-20261205, U1 research, atom U07.
Li Botao, operator. Claude Opus 5.6 (Anthropic), an AI, author. 29 December 2026 UTC. Input main `c71cc3783`.

**Status.** An AI-written argument that no one else has checked yet. It is conditional on the cited notes and their November 2026 inputs. It proposes no grade and changes no score. The Xu-gap score stays at 92 of 100.

## 1. Result

The [U07 criterion note](../mass_gap_u1_post_map140_actual_sources_20261229/notes/U07-positive-sea-actual-uncut-observer-source-criterion-dec30.md) looks for a kinetic lower bound on the fine modes that a retained observer does not see. It fixes a physical height $b>0$ and asks that the exceptional gauge fields carry vanishing source weight. Its inequality and its sufficient criterion are correct. This note shows that the criterion fails if one observer has to serve sources of every degree and stage.

**Notation.** Fix a selected period $d$ and a positive sea mass $m=a\rho$ as in [Start (1)](../mass_gap_d01_vanishing_sea_mass_20261229/start.md). $\mathbb E_m$ is the probability with the vacuum Pfaffian $p_m$. $B_{\sigma}=B_{\sigma,N}$ is the actual observer at the fixed stage $\sigma$, $P_\sigma$ is the projection onto $\operatorname{ran}B_\sigma^\dagger$, and
$$
 r_\sigma=\operatorname{rank}B_\sigma\le 12\,(d/a_\sigma)^4 ,\qquad
 E_h=\mathbf 1_{c<ah},\qquad
 \gamma_{N}(h)=\lambda_{\min}\big(E_hP_\sigma E_h|_{\operatorname{ran}E_h}\big).
$$
The heights $c$ are the singular values of the massless overlap $D$, and $H=D^\dagger D$. For a list $R$ of rows, $W_R$ is the centered coefficient divided by $p_m$, a Pfaffian. $W_R^{<h}$ is the same coefficient with every ordinary line restricted to $c<ah$.

**Theorem.** *Assume the inputs of §3. Fix a sufficiently large selected period $d$, the stage $\sigma$ and an integer $j\ge1$. There are a stage $t>\sigma$, an even $n\ge r_\sigma+j$, a finite source $\sum_Rc_RX_R$ whose lists $R$ each have $n$ rows of $B_{t,N}$ and whose coefficients $c_R$ are uniformly bounded gauge functions, and $g>0$, such that along the selected cutoffs*
$$
 \boxed{\displaystyle
 \liminf_{N}\ \mathbb E_m\Big[\sum_R|c_R|\,|W_R|\ ;\
      \dim\big(\ker B_\sigma\cap\operatorname{ran}E_{\kappa_N}\big)\ge j\Big]\ \ge\ g>0,
 \qquad \kappa_N=(1+N)^{-\delta/2}\to0 .}                                   \tag{1}
$$

On the event in (1) there is a unit vector $v$ with $B_\sigma v=0$ and $a^{-2}\langle v,Hv\rangle\le\kappa_N^2$. So for this source:

* $\gamma_N(b)=0$ there for every fixed $b>0$ once $\kappa_N\le b$. The source weight of $\{\gamma_N(b)<\gamma\}$ is at least $g-o(1)$ for every $\gamma>0$. It is neither $o(1)$ nor tight at zero.
* No fixed constant $q>0$ gives $a^{-2}\langle v,Hv\rangle\ge q^2\|v\|^2$ on $\ker B_\sigma$ outside a set of vanishing source weight.

The cause is general, and §2 states it without the interacting inputs. A small high part means that the low window carries the whole word. A word with $n$ slots then needs at least $n$ low modes, and an observer of rank $r_\sigma<n$ misses some of them.

## 2. The finite argument

**Lemma.** *Let $x_1,\dots,x_n$ be rows and $A^{<h}_{ij}=x_iE_hK_mC^{-1}x_j^T$.*

1. *If $\dim\operatorname{ran}E_h<n$, then $\operatorname{Pf}A^{<h}=0$.*
2. *$\dim(\ker B_\sigma\cap\operatorname{ran}E_h)\ge\dim\operatorname{ran}E_h-r_\sigma$. If this intersection is not zero, then $\gamma_N(h')=0$ for all $h'\ge h$, and each unit $v$ in it has $\langle v,Hv\rangle\le a^2h^2$.*

*Proof.* By [Source §§1–2](../mass_gap_d01_vanishing_sea_mass_20261229/source.md), $E_h$ commutes with $K_m$ and $E_hC^{-1}=C^{-1}E_h^T$. So $A^{<h}=(xE_h)K_mC^{-1}(xE_h)^T$ has rank at most $\dim\operatorname{ran}E_h$, and a skew matrix of size $n$ and smaller rank has Pfaffian zero. The dimension bound is the rank theorem for $B_\sigma$ restricted to $\operatorname{ran}E_h$. For $v$ in the intersection, $P_\sigma v=0$ and $E_{h'}v=v$, so $\langle v,E_{h'}P_\sigma E_{h'}v\rangle=0$. $\square$

**Proposition.** *Let $h_N>0$ be any heights, and let $\sum_Rc_RX_R$ be a finite source whose lists all have $n\ge r_\sigma+j$ rows. Suppose*
$$
 \mathbb E_m\sum_R|c_R|\,|W_R-W_R^{<h_N}|\to0 ,\qquad
 \liminf_N\Big|\mathbb E_m\sum_Rc_RW_R\Big|\ge g .                        \tag{2}
$$
*Then (1) holds with $h_N$ in place of $\kappa_N$.*

*Proof.* Put $\mathcal A_N=\{\dim\operatorname{ran}E_{h_N}<n\}$. By part 1 of the lemma $W_R^{<h_N}=0$ on $\mathcal A_N$, so
$$
 \mathbb E_m\Big[\sum_R|c_R||W_R|;\mathcal A_N\Big]
   =\mathbb E_m\Big[\sum_R|c_R||W_R-W_R^{<h_N}|;\mathcal A_N\Big]\to0 .
$$
The total weight has lower limit at least $g$. So the weight of the complement of $\mathcal A_N$ has lower limit at least $g$, and there part 2 gives the dimension $j$. $\square$

The first condition in (2) says that the high lines are negligible at $h_N$. The conclusion says that a kinetic gap of the observer complement at $h_N$ fails with positive source weight. **For one observer and a source of larger degree, the two properties exclude each other at every height**, not only at fixed $b$.

## 3. The two conditions for the actual sources

The inputs are the following notes, with their own hypotheses.

* [Short distance](../overlap_adjoint_20261205/overlap_short_distance_dec25.md), Theorem 1, blob `d15ad761d9ce7ffdf0b246d21c0c47e56441c27b`.
* [Matching §1, (2)–(3) and (6)](../overlap_adjoint_20261205/overlap_current_comparison_matching_dec26.md), blob `9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1`.
* [Products (3)–(6) and §4](../overlap_adjoint_20261205/overlap_schedule_products_dec26.md), blob `6e9b4c707fe61b3e652d119cd70eb058fc749b41`.
* [Start §1](../mass_gap_d01_vanishing_sea_mass_20261229/start.md), [Selection (1)](../mass_gap_d01_vanishing_sea_mass_20261229/selection.md) and [Sharp §2](../mass_gap_d01_vanishing_sea_mass_20261229/sharp.md), blobs `3cc9e9851f44921a7fe34230080840151579639c`, `34cdf9a4d347f7fbaf7b17aa69fb7e13fa238ae0` and `ea7fb6bb5871b683f5a3a603c3a2602d8e0e20d4`.

**A non-zero free value at every degree.** Let $\Phi_\pm=\sum_aX^a_1X^a_2$ be the two charged color-singlet bilinears of the free adjoint Majorana field, one for each chirality. Equal chiralities do not contract. By Matching (3) the pair $\Phi_+\Phi_-$ at distance $r$ has absolute value $3/(\pi^4r^6)$. Place $k/2$ such pairs of size $\varepsilon$ at fixed distinct centers. The Wick terms with all lines inside the pairs give the product of the pair values, of order $\varepsilon^{-3k}$. In any other term, each pair joined to another loses at least one inner line. There are at least two such pairs, so the relative size of these terms is $O(\varepsilon^6)$. For small $\varepsilon$ the free value is therefore not zero. By continuity this remains true for smooth profiles with small disjoint supports.

**The same for the interacting limit at the fixed period.** The rank $r_\sigma$ depends on $d$, so $d$ has to be chosen before the degree. Theorem 1 of Short distance is stated for the four-space functional, but its proof gives the same bound for the limit $\omega_d$ of the cutoffs at each selected period: (7) there is stated for every $d\ge3$, and the errors in (19) and §6 there do not depend on $d$. So fix the profiles and take its level $q$ large. The product of the $k$ bilinears, at the scale $a_q$, then has a non-zero value in $\omega_d$. At finite cutoff, Matching (2) rewrites each label exactly in the increasing schedule. By Matching (6) this map and its inverse stay bounded for large $d$, and it preserves the charge modulo four. A limit of these maps gives the same non-zero value $G$ there. By Start §1 the trajectory $m=a\rho$ has the same limit.

**Its coefficients at a retained stage.** Insert the bilinears at a retained start $t$ in place of the microscopic start. By Products (6), and by Selection (1) for the positive mass, the value changes by an amount that tends to zero as $N\to\infty$ and then $t\to\infty$. This is the choice of the retained level in [Fixed limit §2](../overlap_adjoint_20261205/overlap_joint_schedule_limits_dec26.md), blob `61cffc261002b5877ff8a6035100c614e8fbff8b`. Fix $t>\sigma$ with $\liminf_N|\cdot|\ge|G|/2=:g$. At weight three the starting stencil is one two-slot form at a site, with a mask. Multi-label counterterms sit at one common position, so they vanish on disjoint supports. The scalar subtraction of a single charged label is zero by its charge (Matching §1). The insertion is thus $\sum_Rc_RX_R$, with exactly $n=2k$ rows of $B_{t,N}$ in each $R$ and bounded $c_R$. At fixed $t$ and $d$ there are finitely many $R$. This is the second condition in (2).

The order of the choices is $d,\sigma,j$, then $k$ with $2k\ge r_\sigma+j$, the profiles, $q$, and last $t$.

**High lines are negligible at $\kappa_N$.** Sharp §2 gives, for a fixed source at a fixed stage, an absolute integral that tends to zero for every pattern with at least one high line and the other choices grouped. Its last part allows the inner height $\kappa_N=(1+N)^{-\delta/2}$ in place of $b$, also along the selected cutoffs. Expanding $W_R^{<\kappa_N}$ in the high pairs gives finitely many such patterns. A separately marked fine unit contact costs $aP_N$. This is the first condition in (2), and the proposition proves the theorem. $\square$

## 4. What follows and what does not

1. **The fixed-height form of U07 needs a different target.** For one observer $B_\sigma$ and all sources, no bound on $\gamma_N(b)$ under the source weight can hold at a fixed $b>0$. An inverse determinant moment for $E_bP_\sigma E_b$, as proposed in the criterion note, cannot be uniform under that weight either.
2. **A slowly decreasing height does not help by itself.** The proposition also applies at $\kappa_N$ and at every $h_N$ for which the high lines are negligible. A kinetic gap on $\ker B_\sigma$ is therefore possible only at heights where the high part of the word is not negligible. That part would have to be kept, for example in the effective action between the stages.
3. **Interpretation.** Heights are measured in the bare unit $a$, with no wave factor. By Sharp §2 all fixed words live at $c/a\le\kappa_N\to0$, so a fixed $b$ in this unit lies far above the heights that carry the words. This is a reading of the estimates, not a further theorem.
4. **An observer of the same stage as the source is not excluded.** A list of rows of $B_\sigma$ has at most $r_\sigma$ independent rows, so the proposition is empty for it. There the lemma gives a necessary condition. On the surviving weight of a source of the full degree $r_\sigma$, a positive $\gamma_N(b)$ forces $\dim E_b=\dim E_{\kappa_N}=r_\sigma$. So there would be exactly $r_\sigma$ modes below $ab$, all of them below $a\kappa_N$, and no height in between. This note neither proves nor excludes that.
5. **Probability instead of source weight.** Let the coefficients of one source in the theorem be uniformly integrable under $\mathbb E_m$. Then the event in (1) also has probability bounded below. The cited notes bound the first absolute moment only, so this is not claimed.

The result says nothing about the energy gap of the continuum theory. It is not an objection to Sharp, to the inequality in the criterion note, or to the separate treatment of sources at each height there. The absence of a kinetic gap here comes from modes that the fixed observer is too small to see.

## 5. Check

[`check_fixed_height.py`](check_fixed_height.py) (NumPy, 2,411 checks) tests the finite statements only. It uses random charge-symmetric Ginsparg–Wilson matrices with prescribed heights for the lemma, and for the inequality of the criterion note when the observer is large enough. It also evaluates the free bilinears: the pair value $3/(\pi^4r^6)$, the vanishing of equal charges, and the $\varepsilon^6$ factorization for two pairs. It does not sample the interacting theory, and it does not test the inputs of §3.

```
python -I -B check_fixed_height.py
```

A reader should check three points first: the use of Theorem 1 of Short distance at a fixed period, the claim that the retained insertion has only lists of exactly $2k$ rows, and the use of the inner height in Sharp §2.
