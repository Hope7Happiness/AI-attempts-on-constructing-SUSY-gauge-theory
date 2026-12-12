# Additional analytic review of both source estimates

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro `/root`.
Authors: `/root/majorana_proof` and `/root/overlap_proof`.
Input: `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
Date: 9 December 2026, Asia/Shanghai. Internal AI review.

## Wilson

I independently checked the full equation-source identity, its ordering sign,
the complete cubic, and the physical exponent cancellation. The restricted
coefficient has coupling `g_N^2/g_N=g_N` and the remaining site factors are
exactly `a_n^(4(l+h+1))`; there are `l+h+1` independent positions. No estimate
of an unnormalized conditional partition is used. Every variation of the
fixed gauge-dependent equation-contact prescription remains in the Ward law.

I independently derived the cubic spinor Gram by Clifford contraction. The
color contraction and exterior counting give `6/(2*16)=3/16`. The complete
direct and exchanged spin contractions give `20 I_4 +/- 4 gamma_mu`. Thus

\[
\frac3{16}(20\mathbf1_4\pm4\gamma_\mu)
=\frac{15}{4}\mathbf1_4\pm\frac34\gamma_\mu,
\qquad
4\left(\frac{15}{2}\mathbf1_4\right)=30\mathbf1_4.
\]

I checked all eight oriented identities independently in exact arithmetic.
Gauge transformations on the full tree star preserve this exterior norm and
extend the equality to every incident-link configuration. The physical dual
collision therefore has coefficient `30 g_N I_4`; independent test positions
must still be kept at their actual neighboring sites. This is a nonzero
contact control, with zero current reading on this test family. It supplies
default-partial E07 only; it is not unrestricted supersymmetry restoration.

## Overlap

I independently derived the reciprocal-density Jensen bounds and both exact
tail inequalities. The terminal remainder is precisely `r log(2/eta)`: one
term comes from the partition lower bound and one from the omitted capped
logarithms. The pressure and sorted-spectrum bounds imply the stated endpoint
because `eta^4=beta^(-2/15)` and `eta^(-1)beta^(-1/6)=beta^(-2/15)`.
The capped difference plus the two nonnegative tails proves the stronger
matched ordered-log estimate. Vacuum-zero saturated terminal sectors remain.

I checked the original `Z_0` denominator in the exceptional-source bound and
requested the explicit ceiling threshold now provided in (25a). The complete
replay passed 10,738 exact assertions, including all eleven immutable source
blobs. Its receipt is `overlap_root_replay.json`. The finite-rank control is an
algebraic nonimplication example, not an actual gauge-field counterexample.
The fixed physical low-mode cofactor ratio remains open. C14 and C18 keep
their existing partial status and receive no extra credit.

These are analytic scope checks with exact finite replays, not external human
refereeing or formal proof verification. Inherited pressure constants are used
at their fixed regulator, fixed coupling-family constant and fixed terminal
resolution; no numerical values or stronger uniformities are invented.
