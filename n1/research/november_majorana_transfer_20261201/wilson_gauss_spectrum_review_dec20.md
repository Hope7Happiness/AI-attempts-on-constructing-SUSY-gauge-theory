# Independent technical review: Wilson Gauss-law spectrum

Issue: #270

Repository commit: `ff4565a0223f92586dce0788ab5ae67ddd77edae`

Proof: `n1/research/november_majorana_transfer_20261201/wilson_gauss_spectrum_dec20.md`

Checker replay command:

```text
git show ff4565a0223f92586dce0788ab5ae67ddd77edae:n1/research/november_majorana_transfer_20261201/check_wilson_gauss_spectrum_dec20.py | python3 -I -B
```

Replay output:

```text
{'elimination': 1, 'low bounded inverse': 299,
 'low contraction': 299, 'power step': 299,
 'high contraction': 195, 'high bounded inverse': 195,
 'high reversal': 195, 'left eigenrow': 3,
 'polynomial': 36, 'power': 36, 'Hessian sign': 81,
 'same-bond skew': 81, 'iteration power': 5,
 'error': 5, 'radius': 43, 'iteration decay': 43,
 'last division': 43, 'path degree': 43}
PASS 1902
```

## Audit

The proof keeps the original-norm ratio alternative and uses the modified
convolution only for the consequence.  The two identities in (2) preserve
the order of the intermediate ratio `s`, final ratio `r`, and the two
centerings.  The stated Hessian

$$
H_{ij}=-2(D_jb_i+D_ib_j)
$$

has the sign required by the second bracket; the same-bond Lie-bracket
remainder is separated before the Hessian is applied.  The checker tests
the elimination identity, Hessian sign, skew cancellation, nonconstant
eigenrows, and both polynomial directions.

The support and equivariance conditions are preserved at growing degree:
each application of `H` enlarges support by at most two lattice steps,
adjoint frames transform covariantly, and the declared radius contains all
terms through degree `n=L^5`.  The total path and polynomial degree remain
below the allowed `L^100/2` window.  The uniform crude column bound is
therefore applicable to every required iterate and to its adjoint.

For `z=(1-r_*)^2/r_* <= B_0`, the recurrence coefficient is

$$
1-z^2/B_0^2\in[0,1-c/L^4],
$$

so forward iteration damps the low-ratio columns.  For `z>B_0`, the
reversed relation has multiplier `B_0/z<1`; iterating from
`P_n(H)q` or `H P_n(H)q` avoids any inverse eigenvalue near zero.  The
remaining ratio sector is discarded only after kinetic-comparison tail
control, with the bounded polynomial multipliers accounted for.  The final
factor `1-r_* >= c/L` converts the `X(Hv)` estimate to the claimed
`Y(P_n(H)q) <= C L^(-1994)` bound.

The finite checker confirms the low and high contraction directions,
bounded-inverse conditions, reversal identity, degree/radius arithmetic,
and error budgets.  No unsupported spectral gap above the ground state is
introduced.

## Scope and qualifications

No decisive sign, operator-order, equivariance, support, iteration-direction,
or polynomial-growth defect was found.  The checker is finite and does not
establish the supplied uniform kinetic-comparison tail, the all-label
trace-class extension, or the spatial lower bound explicitly identified as
a separate calculation.  The result is conditionally accepted at its stated
finite-cutoff polynomial-test scope; it does not itself establish a
continuum C14/C18 closure or any ledger grade change.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
