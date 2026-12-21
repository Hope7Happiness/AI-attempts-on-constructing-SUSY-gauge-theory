# Independent technical review: complete terminal Wilson arrays

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `a4065830a63d45ff15c18121d1506483eef66137`.
Technical commit: `e4f840541e8f48d82d9a3b469037c99d9e60c273`.
Proof blob: `5863b8dbad070902003a8e386b88117176634750`.
Checker blob: `f866292a5bf214df9de630d2239458f40dd68776`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_arrays_dec21.py
```

Receipt: `PASS 300549 exact assertions`.

## Technical audit

The proof distinguishes the density retaining every temporal link from the
old density expressed through terminal temporal products. Fine gauge
rotations away from terminal roots leave spatial terminal products invariant,
cancel mean transports at their endpoints, and reduce nonroot columns to
conjugacy classes of temporal holonomies. Root columns retain the (n)
successive root products. Under reference product Haar, the resulting
interval/circle variables are independent Haar; the interacting density is
expanded only after this disintegration. The zero-character coefficient is
therefore exactly the old density, before any conditional normalization.

At a nonroot column, the largest ternary common divisor (d) partitions all
mean time bonds into one interval of length (d). Paths in different
intervals split at a ternary place and have distance at least (2d); paths in
one interval are straight in time. The forest is resolved before character
fusion, so internal intertwiners and the one-nontrivial-incident selection
rule are preserved. Fusion gives labels in

```text
|k_x-l'| <= k_new <= k_x+l'.
```

For (d\le b/27), at most (12d) mean bonds can cancel the extra character;
for (k_x>48), every bond retains at least (k_x/2). Thus the column
receives at least (Nk_x/2) weighted damping. The polynomial splitting cost
((1+k_x)^{Cn}) is summable because (N/\beta) dominates (n\log(1+k_x))
when (b\ge\beta^4). The terminal-label and inversion costs remain those of
the forest estimate, without an absolute value inside the signed integral.

For bounded labels (1\le k_x\le48), the only unsuppressed columns have
(d=b/3) or (b/9). If (T<b/40), the first and last active time bonds in
each interval exist. Deleting active marked-line bonds leaves distinct
endpoint components. The tree/intertwiner rule forces a site in every such
component; the (d=b/9) case would require eighteen components and is
impossible with (p\le12), while (d=b/3) forces six. The six-site position
count yields the

```text
beta^(24) / b^(15)
```

cell cost. For (T\ge b/40), the full position count is absorbed by half the
exponential damping. This argument permits repeated sites, seam crossings,
and near-cancellation of original active intervals; the checker explicitly
tests these cases.

The volume factors are consistent: there are (N^3) possible extra circles,
(n^3) coarse spatial blocks, and (v=n^4) spacetime cells. Unmarked blocks
produce ((1+C_r\beta^4/b)^n); the marked-block and extra-circle sums give the
two terms in (1), with the common factor (e^{C_rv\beta^4/b}). The
fewer-than-(6n)-insertions refinement correctly forces a cell with
(T\ge b/40). Absolute Fourier summability then justifies pointwise
inversion on the finite product group and multiplication by bounded Borel
tests of the temporal array.

The checker validates column suffixes, subtree distances, ternary bins,
fusion dimensions and large-label bounds, marked-column counts and
separation, cyclic seams, six-endpoint forcing, character products and Weyl
orthogonality, component powers, six-site bounds, and marked-block volume
arithmetic. It does not independently prove the gauge disintegration,
continuity/holomorphic forest estimates, the path damping theorem, or the
physical spin comparison and critical-window conclusions imported by the
proof.

## Verdict

No finite defect was found in fixed-array gauge disintegration, nested ternary
cuts, repeated-site or seam handling, character fusion, six-endpoint forcing,
absolute Fourier summability, or growing-volume factors. The result remains
conditional on the cited forest/path analytic inputs and correctly leaves the
fine-spectrum, individual-Pfaffian-sign, and critical-window questions open.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
