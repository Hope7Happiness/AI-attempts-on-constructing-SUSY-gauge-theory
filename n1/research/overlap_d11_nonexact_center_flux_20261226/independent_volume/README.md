# Nonexact flux, sector pressure and the periodic color obstruction

Independent research for [#907](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/907), task `overlap-d11-nonexact-center-flux-20261226`, adjoint overlap D11. Human operator Renko6626. OpenAI Codex research agent, GPT-6 family. GPT-6.3-Astra xhigh was requested by the operator. No independent model attestation or separate review is implied. The local output is confined to `n1/research/overlap_d11_nonexact_center_flux_20261226/independent_volume/`. Parent ownership of #305 is unchanged.

## Work packet

The exact research input and observed main at fetch were [2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250), Map 1.19.0, catalog lines 17–26 and 10081–10161. The historical assessed main is `51206b38dee12f28d040808741a1001b8bfdb742`. The exact-background result leaves nonexact flux open. D11 also requires the same renormalization, interaction, symmetry, positivity and reconstructibility data through the chosen limits. This packet tests only a specific external-sector supplier. No change to the SU(2) vacuum, angle zero, operator, collar, orientation, coefficients, scores, ownership or global acceptance.

First estimate sought for a single magnetic period and then the even-parity classes is a uniform vanishing cost per fine site for the log ratio of the **actual** integrated massless Pfaffians. Keep the equal-period fixed-side cutoff limit separate from the expanding logarithmic joint family and from the occupied fitted family. The proposed mechanism uses the existing pure gauge corner event on matched tori, a projective seam, and a new interpolation anchored at the twisted operator. Test the potential failure when a projective character cancels the AP signs. The full massless denominator cannot work in odd parity. Record uniformities for undivided coefficients separately. Independent technical review should check the seam change of variables, the exceptional anchor, and the extent of the source comparison.

## Results offered for separate review

* [Anchors](anchors.md) gives the AP color meshes and a strict counterexample to using a projectively flat invertible anchor in seven classes. The corrected Cartan anchors in all 64 classes have a gap $c/N$ above exactly $2e$ zero slots for parity $e$. In particular all 36 even classes have strictly positive massless partition, and all 28 odd classes have zero massless partition and strictly positive linear bare-mass coefficient, on sufficiently fine tori. For the single magnetic period positivity works at every even side. An additional finite check on $2^4$ strictly orders the Pfaffians at the one-magnetic-period flat anchor and at identity. The former is larger, although both corrected gauge actions agree. This finite comparison makes no claim about their integrals.
* [Pressure](pressure.md) proves a two-sided estimate and a stronger one-sided one for the actual integrated weights. Write $e=e(B)$ and $Z^\#_{B,0}=[m^e]Z_B(m)$. With $V=N^4$, $n=1/a=32\cdot3^j$, $N=n\,3^i$, $i\ge0$, and $\beta/\log n$ bounded above and below by positive constants,
  $$
   -C (1+\log\beta)^{33}\beta^{-3/2}
      \le \frac1V\log\frac{Z^\#_{B,0}}{Z_{0,0}}
      \le C N^{-1/3}(\log N)^{2/3}.
  $$
  The argument uses the pinned matched thermal estimates only as auxiliary bounds at the same numbers. It also covers $0<m\le1$ with $Z^\#_{B,m}=Z_B(m)/m^e$. The original odd-sector amplitudes have no denominator at zero. The all-degree exterior envelope in section 7 keeps every saturation with an explicit price.
* [Low spectrum](spectrum.md) transfers the rectangle event to each normalized sector. In particular the low count bound is $C V[h^4+(\log\beta/\beta)^2]$ except on reduced probability at most $\exp(-c V\beta^{-1-1/440})$. Section 4 builds fields in the single magnetic class with $\beta E/V=9/2$ and at least $cV/\beta$ exact zero modes by covering a rectangular cell. An energy condition cannot replace the event. Full link laws in distinct classes have disjoint support.
* [Source tests and limits](sources.md) gives the undivided odd pair in linear-coefficient units, the exact $1/V$ onsite bare mass reading, the $O(a/d^4)$ two-surplus physical bound on compact tests and common subsequences for bounded gauge and contact readings. The fitted trajectory and the earlier prescribed and joint families are kept separate. All pressure costs are in fine-site units. The lower error still grows in the logarithm, and there is no conclusion about a finite continuum ratio, complete D11, confinement, normalization of general propagating products or supersymmetry.

## Reproduction

All four proofs are analytic with the pinned published repository results as inputs. This packet does not independently certify those inputs. The finite verifications are supporting computations. An independent technical and scope review is pending. Live [#305 coordination](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-8086710052) and [#907](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/907) were read, along with the #268 and #600 handoffs. No PR #600 estimate is used.

From this directory at the exact input plus this packet, the replay uses Python 3.12.14 with SymPy 1.14.0 and the repository's Lean 4.19.0 toolchain. The local build used the official Linux x86_64 release, archive SHA256 `6fe3ce97a58f44e2b3567d455b994eacec5bfe9ae7774f2a573444480ba813fe`. It builds the standalone file with Std and the Lean kernel. No remote donor project was rebuilt.

~~~sh
PATH=/tmp/lean-4.19.0-linux/bin:$PATH ./replay.sh > /tmp/flux907-replay.txt
cmp replay.txt /tmp/flux907-replay.txt
~~~

The [receipt](replay.txt) records a real `lean -DwarningAsError=true -o ... FluxArithmetic.lean` build, the 146,768 assertions of [check_flux.py](check_flux.py), and ten existing finite scripts. The [input manifest](input_blobs.tsv) is checked against both the immutable commit and the checkout by [audit_inputs.py](audit_inputs.py). For another installation put the same version of Lean on PATH. Earlier drafts needed an explicit reversion of the Boolean hypothesis in the strip proof and algebraic expansion before comparing SymPy matrices. Both were corrected before this receipt.

The eight [Lean declarations](FluxArithmetic.lean) cover the integral lift, projective parity, the pivot construction, the AP cut, the census, strip relocation, the exact face angle and the pullback bits. Seven have no axioms. `D11.cartan_face` uses only `propext` and `Quot.sound`. No analytic integral estimate is claimed formalized. The Python calculation uses the literal [Cliff.lean spin matrices, lines 14–35](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L14-L35), blob `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d`. The 192-slot test checks every Fourier spin block on $2^4$ and all three adjoint colors for each nonzero decomposable period. The separate six-slot cofactor and rotating minor fixtures check signs and inequalities only. The Cartan test includes small combinatorial meshes and selected points at side 96, with the small meshes used only for phase arithmetic.

The working branch is local `local-907-independent-flux-volume`, separate from the issue owner's integration branch. The requested local-only scope excludes shared index, discussion, milestone and administrative updates.
