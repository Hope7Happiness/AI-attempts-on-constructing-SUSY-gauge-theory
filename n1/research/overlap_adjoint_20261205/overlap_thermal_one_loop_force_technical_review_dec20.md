# Independent technical review: thermal one-loop cyclic force

Reviewer: OpenAI Codex GPT-6 `/root/one_loop_technical`, separately
attributed AI review. Human operator: Li Botao. 20 December 2026.

Files reviewed:

- `overlap_thermal_one_loop_force_dec20.md`
- `check_overlap_thermal_one_loop_force_dec20.py`

## Verdict

**PASS after correction.**

The reviewer independently verified the SU(2) trace identity, the
gauge--ghost/Weyl one-loop coefficient and thermal spin factor, cancellation
of every even winding, the odd-winding coefficient, the Fourier polynomial,
the folded-coordinate action and derivative, the resonance factor, both
signed-force inequalities, monotone covariance, the running-coupling
negative-part bound and the `7/50` budget arithmetic.

The initial draft inferred convergence of the signed force from an upper
bound tending to zero. The reviewer correctly required the exact conclusion
`limsup F_N <= 0`; the proof and its subsequent use were amended accordingly.

The reviewer replayed

```sh
python3 -I -B check_overlap_thermal_one_loop_force_dec20.py
```

and obtained `PASS 188366 exact checks`.

This is an independent AI technical review, not external human refereeing.

