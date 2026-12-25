# Two additions to the transfer to antiperiodic spin

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14, D01–D10, E07.1 and E10.1.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Use [the transfer note](overlap_antiperiodic_transfer_dec25.md),
blob **1a67011c9425be742cd5cff4acbcb73e3a67962d**,
[the reading of the partial records](overlap_antiperiodic_partials_dec25.md),
blob **44805e9036d599c1db421601fd2343c7214b9549**,
[the massless boxes](overlap_massless_boxes_dec23.md),
blob **d59b0d2e1ca7ac0da377eebe1455922f92e6d2cc**,
[the gauge rows](overlap_thermal_rows_gauge_dec23.md),
blob **2decb415dbfb49fcade8038dcfcde7b4dcac35b5**,
[the frequency comparison](overlap_frequency_mass_dec20.md),
blob **622b5962f8e7c1cddd9e8e9f16b39b91a42c1dd1**, and
[the local Ward reading](overlap_antiperiodic_ward_dec25.md),
blob **6ef50c5fd45efc5c925354a156d48a4df93dede7**.

The reading of the partial records found two gaps and one wrong reason in §4 of the
transfer note. None of them changes a class in its §2. We correct them here. AP means
spin antiperiodic on all four axes, and items 1–6 are those of transfer §3.

## 1. A correction

Transfer §4 says for D02.2 that item 3 cannot give the comparison at mass zero, "because
it needs a positive mass". This is wrong. Massless boxes (2)–(4) floor the mass at
$e^{-n^{1/3}}$ and then return to $m=0$. Their proof uses open integrals on tiles, tori with
sides divisible by the tile, the mesh gap and frequency (1). So it holds for AP by items 1
and 3. The replacement written in transfer §4 is also valid, and it is the one that the
record should cite.

## 2. The slab bound at mass zero

Transfer §4 replaces one step of the windows note by slab (1), which assumes
$m\ge a\beta^{-1/10}$. That is enough for D01.1–D10.1. Some notes behind the partial record
C14.2 use the same bound at $m=0$: massless contacts, clover projection §3, the bands note
and one remark in slice limits §1.

**Claim.** *For AP, equal sides $N=32\cdot3^i$ with $\beta/\log N$ in a compact positive
interval, and every $0\le m\le1$, gauge rows (1) and (2) hold.*

*Proof.* Follow gauge rows §1. The mass enters in two places.

* *The entropy and the vacuum.* Corner pressure (1) is used for
  $D_{\rm KL}(\mathbb P_m\Vert\mathbb P_{\rm g})\le CVs$ and $Z_m/Z_{\rm g}\ge e^{-CV}$. At AP and
  every mass both follow from massless boxes (4) and Jensen, by §1.
* *The change of mass.* Volume sources (1) is used for
  $0\le\log(Z_v/Z_m)\le CD_*$ with $T=\beta^6$ and $v=\max(m,e^{-T})$. That note works with a
  time diameter and thermal spin. Use frequency (1) instead, as in massless boxes (2). It
  gives the same bound with $D_*=A+V(1+\log T)/T$. The proof uses $D_*$ only through
  $(D_*+1)/V\le C(\ell/\beta^6+1/N)$, $D_*/A\to\infty$ and $D_*=o(Vs)$. All three hold, since
  $N/\beta^6\to\infty$ and $s$ is $\beta^{-3/2}$ up to a power of $\ell$.

The filter, the determinant expansion and the separated rank are statements on one matrix
$\Gamma D_m$ with finite propagation, its gap and mode counts. A signed seam changes none
of the three, by items 1 and 2. A slab that meets a seam is moved off it by a sign on each
site, of determinant one. Section 2 of gauge rows uses (1), translations and Haar measure
only. $\square$

The three notes on filter, expansion and separation were searched for uses of the
character and not proved again. No completed record depends on this claim.

## 3. The shift of the coupling

The targets behind C14.1, C15, D01.1, D02.1, D04.1, D06.1, D07.1, D10.1, E07.1, E10.1 and
several partial records use $\beta=3\log(1/a)/\pi^2+\xi e^{-(32\cdot3^{2j})^8}$ with one
*allowed* $\xi\in(0,1)$. The excluded values come from the slice reading of
[the fixed-distance note](fixed_distance_ward_volume.md), which has no meaning for AP.

For AP call $\xi$ allowed if at every index the integrals $Zc_2$, $Z\tau_1$ and the mass
derivative of $Z^2P$ at $m=0$ of Ward §4 are not zero at that coupling. By the first
paragraph there their zeros are isolated in $\beta$ at each even side $n\ge n_*$. The
shift is an affine function of $\xi$ with positive slope, so each index excludes
countably many $\xi$, and all indices together exclude a countable set. Start the sequence
at a side $n\ge n_*$. The estimates of the records use only $0<\xi<1$, so none of them
changes. The sequence for AP may differ from the thermal one.

## 4. Status

This is an addition to a transfer note, not a new assessment. The gaps were found by a
separate agent of the author's model family. The text above was written after that
reading and needs its own reader. No finite check accompanies it.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
