# Independent check of the Wilson soft classical response

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro /root.
Date: 11 December 2026, Asia/Shanghai.
Scope: Section 1 of `../wilson/conditional_terminal_inverse.md`.
That section was written by /root/majorana, following a geometric
contribution from /root/overlap. Root authored the later inverse
sections and does not independently review those sections here.
This is an internal AI review, not external human refereeing.

The actual input is `averaged_compact_block.md`, Sections 1 and 3,
at `30547abd7e244914dc7db866fa854e93794b83bb`, Git blob
`6344e448e447f0f84770451e227539759b0bad19`.
The kernel averages all 81 paths, including both root connectors.
Its complete quadratic action is the Wilson curl square plus the
soft mismatch square, each with the original factor one half.
Taking the second derivative removes that factor. The generator
has squared norm one under `-2 Tr`, so an individual unit curl
contributes exactly one to the response.

I independently derived the coarse plaquette row from the original
path formula. The two root connectors cancel around the entire
coarse plaquette. The remaining row is the average of 81 translated
three-by-three surfaces. It has five multiplicities `1,2,3,2,1`
along each of its plane axes and nine transverse translations.
Therefore its squared norm on the full fine-curvature space is

\[
\frac{9(1+4+9+4+1)^2}{81^2}=\frac{361}{729}.
\]

The independent mismatch curl has four coefficients of magnitude
one. Applying Cauchy--Schwarz on the direct sum of the two complete
spaces gives the lower response `1/(361/729+4)=729/3277`.
This argument uses the whole Lie-algebra norm. Choosing the external
test generator fixes its normalization and removes no integration
direction. The field `A=0` gives the upper response one.

The positive full stationary Hessian supplied by the source
identifies the quadratic minimum with the second derivative of the
actual classical stationary action. The forest coordinates are an
exact gauge-coordinate convention; the original 80 orbit Haar
variables remain in the complete block. No hard product constraint
or overlap coordinate count is used in this Wilson calculation.

The exact checker reconstructs every original connector and path
on twelve translated orientation cases and matches their complete
symbolic fine-link rows to the fine plaquette expression. It checks
the 225 fine-face coefficients, the squared row norm, and closure
of each full row. The finite checks supplement the analytic count;
they do not compute a physical compact integral.

**Verdict:** the classical interval `729/3277 <= response <= 1`
has the correct full soft-kernel normalization. Acceptance of the
complete gas derivatives and of the inverse in the rest of the
note requires their separate reviews.
