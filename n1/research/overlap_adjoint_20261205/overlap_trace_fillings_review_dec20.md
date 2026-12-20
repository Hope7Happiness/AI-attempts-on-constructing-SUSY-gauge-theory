# Independent technical review: transported trace fillings

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact commit
`259342a953e29f98c8fa2ade79084ae69a7facef`, whose parent is
`b15f5ac0f49251a24e19824042bd3b2dc19fc424`.

Programmatically recovered blob hashes:

```text
overlap_trace_fillings_dec20.md        993f2855f22af29f4b8ca81190a21a56b98dda5d
check_overlap_trace_fillings_dec20.py  0d9c8650b05a04678a8e5b874d8b1e67ca6c6643
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_trace_fillings_dec20.py
```

Result:

```text
PASS trace fillings 726 {'orthogonal continuation': 3, 'coisometry': 9,
 'support': 9, 'rank': 9, 'transpose': 9, 'product rule': 9,
 'tree cost': 16, 'summability': 192, 'incident scale': 192,
 'trace comparison': 36, 'log power': 1, 'beta power': 1,
 'first power': 120, 'admissible row': 120}
```

## Technical findings

The continued terminal coisometry is handled with the transpose, not the
Hermitian adjoint. The exact replay confirms $Q(z)Q(z)^T=1$ while generally
$Q(z)Q(z)^*\ne1$, and verifies the symmetric product rule for
$Q(z)^TQ(z)-Q^TQ$. Thus the complex-ray determinant calculation preserves the
required matrix order and does not silently replace transpose by adjoint.

The rank and contour bookkeeping is consistent. The fine stencil difference
has rank bounded by the stated endpoint count, the transported $Q$ variation
has rank at most $2r$, and the tree descendant estimate contributes
$4b\|M\|^2/N^2$ before conversion to $W$. The exact cost tests verify that
this term is absorbed by $W=1+V^{-1}\|M\|_{\mathrm{HS}}^2$, together with the
incident-mask terms. The local radius choices satisfy the required margin and
chart inequalities. The proof uses the localized endpoint resolvent norm for
the quadrature error, rather than a global norm of $M$.

The exterior integration is correctly normalized. From the pointwise ray
comparison, with $K_f=C_R(1+\log L_f')^2[1+\log(B+J_f)]$, one gets

```text
p(U)e^{-S_{M_f}(U)} e^{Delta_f-K_f} <= I_f.
```

Since $e^{x_+}\le1+e^x$, the positive-part integrand is bounded by
$p(U)e^{-S_{M_f}(U)}+I_f$. Integrating the first term and then the same mask
and exterior integral of $I_f$ gives $\mathbb E e^{Z_f}\le2$. No division by
the restriction probability occurs. At a $p=0$ input, $M=A^{-1}$ is not
defined; the original weighted integrands are set to zero, and no pointwise
claim involving $M$ is made there. Possible zeros of the image determinant
are allowed by the absolute determinant bound.

The $W$-dependent moment step is consistent. Equation (3) supplies the
spatial mean of $L_f'/W$; the elementary logarithm bound then gives all fixed
positive moments of $(1+\log L_f')/(1+\log W)$. Bounded first moments of
$J_f$ control the remaining logarithm by Cauchy--Schwarz. The checker confirms
the first-force powers

```text
7/3*(1-2/28) = 13/6,
1 - (7/6)*(1-2/28) = -1/12.
```

The selected-face estimate therefore gives the stated concrete bound
$B^{-1/12}T_0^{13/6}$ at the displayed choice. The residual first-power interpolation is admissible precisely for
$\rho>1/3$; the replay checks the strict Hölder condition for all tested
$1/3<\rho\le1$.

## Scope and analytic boundary

No concrete mathematical error was found. The checker proves finite
orthogonal/transpose algebra, rank and tree counts, scale inequalities, and
the displayed exponent arithmetic. It does not prove the imported localized
complex-contour resolvent estimate, positive Gauss-quadrature approximation,
local-filling pressure comparison, or the collar-force moment input. The
result remains pointwise in $W$ and does not establish an expectation bound
for the unweighted trace tail, a force bound on unremoved faces, a
$Z_0$-uniform bound for all terminal coefficients, or physical sums with
growing scale factors. Those limitations are correctly stated in the note.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
