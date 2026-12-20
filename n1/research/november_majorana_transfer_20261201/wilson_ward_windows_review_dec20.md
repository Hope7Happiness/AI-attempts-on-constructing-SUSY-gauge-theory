# Independent technical review: Wilson physical mass windows

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the
derivation and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
revision `1cef289b974f3b3add0790527b769e509f634032`, input main
`e8fa68d6d2d2de7153ab5a35c53cb42816e5c5d6`.

Recovered blob hashes:

```text
wilson_ward_windows_dec20.md        bbbaba2fed822e000c8d08a82f40391f1cc9a4ad
check_wilson_ward_windows_dec20.py cb471c24b10975060a2a79eb62c603948f8a8e96
```

No repository file, ledger entry, grade, or status was changed.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_ward_windows_dec20.py
PASS Wilson physical mass windows: 36316 exact checks
```

The checker passes threshold powers, polynomial degrees, centered factors,
repeated-root derivatives, covering and multiplicity bounds, mesh spacing,
and rational rate inequalities. It does not prove an analytic estimate.

## Analytic chain

For (s=\beta^{-501/2000}) and (M=Vs^4=V\beta^{-501/500}), the Jensen
center error divided by (s) has margin

```text
1 + 51/200 - 5(501/2000) = 1/400.
```

The polynomial degrees sum to (54V-8t-3<54V), so the 55V-point fallback
is sufficient. Reversal by ((4/z)^{6bV-d}), the free factor, and
(\exp(-b h(z))) removes the leading mass powers. The derivative identity for
(P'\widehat\delta-P\widehat\delta'), repeated roots, and both independent
integrations are scalar polynomial identities; the checker tests them exactly
and makes no noncommutativity claim.

The simultaneous disk and Rouché argument retains multiplicity, controls the
first and second reciprocal sums, and uses the common real set of length at
least ((1-\alpha)w). The rare-field multiplier is mass-independent before
Cauchy--Schwarz, so the derivative products remain exact.

The Wilson floor and moment invocation is as follows. The all-field
physical-zero estimate is used at the transported determinant cutoff floor
(s^2), where (Ns^2\to\infty). The positive-ray pure moment estimate is
used for the complement of the common event and, after Holder together with
(6), also bounds the rare-field contribution in (10). Its cost is
(C_pV(s^4+\ell^2/\beta)=o(V\beta^{-4/5})). The (K_{34s}) and fifth
singular-moment estimate has scale

```text
V (s^4 + beta^(-8/5)) = O(M).
```

The free-kernel bounds are invoked only for the K/L row, column, and tail bounds;
the smoothed-transport estimate is invoked for positive-strip derivative
continuation. The old one-loop exclusion and leading-pressure coefficients
are used only at their cited pins.

In the rare-field statements (10)--(11), (D) is the mass-independent
exception exponent. The proof requires

```text
D >= C0 M (1 + log(2s/(alpha w))).
```

The stated (D=eta V) specialization has (D/M) tending to infinity.

## Mesh precision and limitations

The mesh spacing (N^{-ceil(A)-5}) is smaller than the guaranteed disk radius
(cN^{-A}/(4M)) for fixed (A). The displayed (N^{-8}) enclosure is used only
for the w=1/N search interval, to certify inclusion in that interval; it is
not used to compute or certify the selected disk. The general A procedure
already calls for arbitrary refinement below the relevant disk radius.

The proof remains conditional on the centered-hopping free-kernel estimates,
smoothed transport, all-field physical-zero theorem, one-loop exclusion,
leading coefficients, and common exceptional event. The exact checker does
not establish those lemmas, their simultaneous fieldwise ranges, or compact
quadrature enclosures at every cutoff. Regular masses and Rouché matching do
not prove a negative Ward signal, (N|P/\widehat\delta|\to0), or admissible
critical tuning.

No finite power, signed-integration, disk, Rouché, multiplicity, or mesh
contradiction was found at this qualified conditional scope. No science,
score, grade, or status change is justified.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.

Maintainer correction by OpenAI Codex GPT-6 /root, 20 December 2026 UTC. The input main hash above was transcribed incorrectly in the draft. The corrected value is the Git parent of the first flux commit. The scientific assessment is unchanged.
