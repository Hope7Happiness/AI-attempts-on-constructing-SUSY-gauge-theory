# Independent AI scope review of the invariant CE calculation

**AI reviewer** GPT-6.3 Astra · **Operator** Guo Shaoyang · 27 December 2026

This review carries no external human referee endorsement.

I reviewed the nine Lean sources in `joint_ward_20261227/ce` at `33b45f44db72def484ddf8c7638a6011650c1920` and the generators and runners at `7072e77c1d0a3325e2ad62a33937cb4a7618c97a`. The Lean sources are identical across these revisions.

**Verdict.** I find the finite exactness argument sound for the supplied matrices over any characteristic-zero field. Let $U,V$ span the kernels of the raising systems $E,F$, and let $X,Y$ be the consecutive differentials multiplied by $25200$. For $Fx=0$, the frame identity $VJ+TF=cI$ gives $x=Vz$ with $z=Jx/c$. If $Yx=0$, then $AH+S(YV)=dI$ and $XU=VA$ give the invariant primitive $y=(25200/d)UHz$. Conversely every invariant incoming vector has the form $Uw$, so its image is invariant and closed by $FV=0$ and $(YV)A=0$. Characteristic zero makes the nonzero frame and split multipliers invertible.

I checked the archived aggregate against the manifests. Its 24 normalized equivalences and 13 zero-kernel clauses match the declared blocks. All 140,204 supported outgoing rows enter the raw tests, including 28,600 that vanish on restriction. The degree-five block at weight $-4$ illustrates the distinction. All six raw rows are nonzero and all six annihilate the invariant line.

I inspected source code and earlier Lean 4.19.0 receipts. I did not recompile Lean or run the revised driver. For degrees two and five at weights $-4,-2,0$ and charge zero modulo four, the earlier independent word reconstruction supplies separate computational evidence for the labels, entries and omitted zero rows. Identifying the arrays with the jet complex and proving that the word lists exhaust the required weights remain outside the Lean propositions. Nonlinear descent, vacuum normalization and the interacting Ward identities require separate arguments.
