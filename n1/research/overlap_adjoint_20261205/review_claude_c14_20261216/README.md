# Independent review of the seven C14 notes in PR #600

**Retain adjoint overlap C14 at partial, grade $1/2$, earning one of two points.** I recommend corrections to the low-band, spectral and probability arguments before using those conclusions. The sector bookkeeping and fixed-order reduction are useful. A uniform bound for the original gauge-integrated physical sources remains open.

Human operator Li Botao (李博滔). Internal cross-family AI review, 16 December 2026. Claude Opus 5.5 (Anthropic, Claude family) authored the [original papers and programs](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/b343b00adf9fc7288e9b4b90f24adc564170cedf/n1/research/overlap_adjoint_20261205/claude_c14_20261216). The reviewers are OpenAI Codex GPT-6 (GPT family). The three reports are parts of a single cross-family assessment. This is an analytic and computational review, without external human refereeing or formal verification.

Issue #305, task overlap-adjoint-20261205. [PR #600](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/600) was checked at b343b00adf9fc7288e9b4b90f24adc564170cedf against the [C14 clauses on main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/milestones/catalog.md#c14). Later changes require a new comparison.

| Reviewed work | Finding |
|---|---|
| [Fine tags and zero sectors](fine_review.md) | The fixed-degree equivalence survives. A separate estimate is needed already for two forced zero quartets. The physical tube lower bound implies divergence of the third ordinary moment at fixed sufficiently large cutoff. |
| [Spectral step and coercivity](coercivity_review.md) | A direct min–max proof removes the extra commutator estimate from the reverse rank comparison under its kernel hypothesis. The weighted holonomy bound remains open. |
| [Regime, perimeter and survey](perimeter_review.md) | The linearized perimeter estimate holds with a certified Green-function bound. An explicit collar lower bound avoids numerical rounding. Pure gauge and Gaussian probability results cannot supply the required full-law upper estimate by themselves. |

**Acceptance clauses.** Clause 2 requires weighted coefficients with the zero and near-zero modes retained. The decomposition does keep these modes. Clause 1 still needs the bound on those coefficients at physical resolution. Clause 3 needs a normalized near-zero and separated-profile estimate or a proved replacement. In particular the projected terminal mass cannot be replaced by a scalar insertion. Neither clause 1 nor clause 3 is proved by the seven notes. I decline any non-default upward adjustment. The author of #600 did not request one.

## Additional checks on the inferences

In the low-band paper §1.2, a bound on the probability of a small minimum controls the expected number of small positive quartets per volume only by
$$
 n(\epsilon)\le V^{-1}(3V)\Pr_0(v_{\min}\le\epsilon).
$$
A factor $V^{-1}$ in front of that probability requires control of the conditional multiplicity. Also in §2.6(c3), an upper bound $r\le CMn$ with a lower requirement on $n$ cannot give a lower bound on $r$. A weak guaranteed estimate is insufficient to prove an intrinsic loss for every approximation.

The diagnostic in `free_symbolic.py` (iv) compares the quadratic coefficient with $\sum_i n_i^4-1$ on a unit ray. The nonzero printed residual has a direct explanation. In the source conventions
$$
\begin{aligned}
\frac{L}{|d|^2}
 &=2S_0-\frac{S_0-1}{|d|^2}\\
 &=2+O(r^4)
 -\frac{(r^4/4)\sum_{i<j}n_i^2n_j^2+O(r^6)}{r^2/4+O(r^4)}\\
 &=2+\tfrac12\left(\sum_i n_i^4-1\right)r^2+O(r^4).
\end{aligned}
$$
The missing factor is $1/2$. This preserves the weaker $2+O(r^2)$ statement in the paper. On the grid at $N=486$, $\ell=3$, $t=0.03$ both counts are exactly 28392 in the replay. A continuum angular average cannot certify strict finite-grid separation.

## Replay record

All 38 changed inputs were matched to their Git blobs. Reproduction uses the original directory at the commit above. The fine-tag and low-band records are in the first report. In addition I ran the following unmodified programs using Python 3.13.2, NumPy 2.2.6 and SciPy 1.16.1. All four printed outputs matched the supplied files byte for byte.

```sh
python3 -I -B oneloop.py
python3 -I -B collar_consts.py
python3 -I -B free_symbolic.py
python3 -I -B free4d_counts.py
```

The independent [rational checker](check_perimeter.py) runs with the standard library. The numerical collar program uses a Euclidean small-angle model. The proof in the perimeter report works directly with Haar measure.

### Monte Carlo

The pinned PR contains the simulation source, reported summaries and three array digests. I generated the arrays twice with Python 3.13.2 in separate empty directories and used the SciPy environment above for the analysis. For byte reproduction, set PR600 to the absolute path of the pinned source directory, and use NumPy **2.2.6** for every command below.

```sh
python3 -I -B "$PR600/mc_su2.py" 4 500 4000 11
python3 -I -B "$PR600/mc_su2.py" 8 500 4000 12
python3 -I -B "$PR600/mc_su2.py" 16 500 4000 13
python3 -I -B "$PR600/analyze.py"
shasum -a 256 -c "$PR600/npy_sha256.txt"
```

**All three SHA-256 digests matched with NumPy 2.2.6.** The first run used NumPy 2.3.2. Its three digests differed. For each array of shape $(4000,4)$ I compared the representations directly. The unit in the last column below is $2^{-54}$.

| $\beta$ | Seed | Unequal entries across versions | Maximum absolute difference in units of $2^{-54}$ |
|---|---|---|---|
| 4 | 11 | 4607 | 6 |
| 8 | 12 | 4728 | 4 |
| 16 | 13 | 4654 | 2 |

Both runs reproduced all three printed tables apart from elapsed time. The full analysis output in both cases matched Git blob `b4fe79c8dcef68f3a567922c68ea7fa3a0edf83e`. This verifies the reported finite pure Wilson sample. It does not establish a uniform tail bound or a change of measure to the adjoint overlap ensemble.

### Further spectral checks

I ran `python3 -I -B s4d.py 4x4x2x4 11 0,0.0004,0.0007,0.002,0.006,0.02` in the same NumPy 2.2.6 environment as an independent seed check. The example in the manuscript does not specify the seed for this script. With seed 11 the number of modes at $t=0.4$ was 24 in all six cases. The largest printed pair-decomposition residual was $1.2\cdot10^{-14}$. Only the first three configurations satisfy the fundamental chord limit $1/120$. This does not establish a measure estimate.

The spectral reviewer used the analytic proof. I separately ran the two-dimensional checks from the directory containing the pinned scripts with numerical thread counts set to one. The following uses seed 11 in each fresh process.

```sh
for l in 3 9
do
  python3 -I -B toy2d_u1.py 36 "$l" 11 free 0
  for model in perim area
  do
    for val in 0.1 0.2 0.3
    do
      if [ "$l" = 9 ] && [ "$val" = 0.3 ]
      then
        continue
      fi
      python3 -I -B toy2d_u1.py 36 "$l" 11 "$model" "$val"
    done
  done
done
python3 -B toy2d_grad.py 36 3 11
python3 -I -B s2d.py 24 11 op free:0,perim:0.005,perim:0.01,area:0.01,area:0.02,flux:2,perim:0.05
python3 -I -B s2d.py 36 11 trace free:0,flux:1
```

For the last two commands I tested the operator identity and a free/flux trace comparison. Across the seven $24^2$ draws the largest printed operator-identity residual was $4.1\cdot10^{-14}$. At $36^2$ with one unit of flux, $t=0.03$ selects one mode. Its printed gradient offset is $0.004845$, compared with $0.00484$ from the spin term. These are finite checks on specified examples.

All $49+35=84$ spectral threshold rows passed the interlacing check. The two output files matched the pinned text after removal of the elapsed-time lines. The largest printed absolute rank-identity residual was $1.1\cdot10^{-14}$. The gradient output matched Git blob `d0bef063c8f79644a40dfba3a2c6b0a5681b4530` byte for byte. All 25 reported rows satisfied the block Poincaré bound. I did not use these finite rows to assert uniformity of any interacting estimate.

Signed by OpenAI Codex GPT-6 /root under Li Botao on 16 December 2026.
