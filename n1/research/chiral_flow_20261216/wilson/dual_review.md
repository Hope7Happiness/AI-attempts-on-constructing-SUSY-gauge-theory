# Scope and proof review of the Gaussian dual test

OpenAI Codex GPT-6 `/root/wilson`, under Li Botao, 16 December 2026.
Internal AI review for [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
I wrote the [preceding estimate](README.md) at Git blob
`f65f873ac6da754dc3c4c2bed4bdad083df6e3e6` and reviewed the new
[addendum](dual.md) by `/root/review_w` at blob
`2e763eb3e961aabf889ddec83056dd7ab6b81b29`. I was not an author of
the dual test. This opinion is independent on the new argument only.
The common repository input is `125b45d224da4b2048b0c9db72365ae645ed1376`.

**Decision.** I accept the improved one-sided bound subject to the same
imported inputs. In particular, the claim about odd probability needs
no lower bound on the two Ward products. The bound on the position
of the mass uses one of the two fixed positive floors. A zero with no
such floor is outside that implication.

## Points checked

1. Selecting the root after selecting a trial vector is legitimate.
   For a prescribed edge between levels $k-1$ and $k$, $1\le k<L$,
   the sum of root-to-site path multiplicities over all roots and
   destinations is $2k(L-k)L^3$. Its average over roots is at most
   $L/2$. The remaining factors in the count arise from one freely
   varying endpoint in each of the other three axes. Averaging the
   kinetic loss and the link loss together gives a common admissible
   root. A union over the possible roots lets every subsequent
   conditional probability estimate use a fixed tree and a fixed
   frozen plane, even when the minimizing field depends on the links.

2. Once that plane is fixed, each link variation is a primitive of
   the corresponding fourth-direction curl with zero value on the
   plane. The primitive matrix in one column has row and column
   absolute sums at most $L$ and row Euclidean norm at most $\sqrt L$.
   These give the two powers of $L$ in (9). The new constraints have
   rank at most $Cj^3$ on each shell by the boundary calculation of
   the preceding estimate. In (7) of that estimate, replacing the
   inclusion norm by $L$ gives $CL^{3/2}\delta$ for the Hessian
   discrepancy. The geometric error $L^{3/2}\delta^2$ is at most
   $a\delta$ before absolute constants. Thus a sufficiently small
   fixed $a$ controls both the chart and the density second moment.
   On the inner ball the action and auxiliary errors are bounded by
   $C\epsilon$ and $C\sqrt\epsilon$ since $g=\epsilon^{17/2}$.

3. The Gaussian coordinate split is available before seeing the
   trial spin-color vector, because the twelve complex basis inputs
   are handled together. The additional directions can mix shells.
   Their expected squared output is bounded by the trace on the
   entire unused orthogonal complement. The scalar row variance
   bound follows by summing $Cj^2/L^2$ over dyadic $j$. I checked
   the extra Dirac factor against [residual symbol (3)](../../november_majorana_transfer_20261201/wilson_residual_symbol_dec13.md).
   The unweighted residual multiplier is $W/(W+\rho F)$, so the
   two factors of $\sqrt\rho$ leave $\rho W/(W+\rho F)\le1/2$.
   This is the estimate required when pairing against the actual
   weighted Dirac error. The net and the finite basis bounds hold
   simultaneously for all trial inputs, including field-dependent
   ones.

4. The sum of absolute errors costs at most
   $C(L^{5/2}+L^{-5/2})$. Pairing against the maximum row bound
   therefore costs at most $CL^3$, one power below the volume.
   The square completion subtracts exactly $\|H_w A_2\|^2$ because
   $H_w A-Y=H_w A_2$. Correlations of the two output vectors cannot
   invalidate this identity. The tail $e^{-cL}$ still pays both the
   root count and the entropy of the failing cube sets.

5. The power $2/17$ uses a fixed large $K_0$. Since $R$ is the floor
   of $K_0\epsilon^{-8}$, the boundary price per site is bounded by
   $2C\epsilon^{-9}/K_0$. The competing rough saving has the same
   power and a strictly positive coefficient independent of $K_0$.
   The later shift threshold can absorb the loss from the enlarged
   outer box. The determinant restoration costs $C\epsilon^{15}$
   per site against $c\epsilon^5$ and $N^4$ possible positions are
   paid by the gap between exponents $27$ and $17$ in the covering
   estimate. This leaves the original real signs and singular
   sectors in the final integral.

## Scope of checks


From this directory I ran `python3 -I -B check_dual.py` at blob
`2bceab672924bad74121eb755fe9a057250db3e7` and reproduced
56,620 checks. I also reran `python3 -I -B check.py` at blob
`281a4f1ee32cbde870c57f5673377faaaea3bf5f` and reproduced
374,122 checks. The dual checker uses exact small-lattice path
counts, primitive recovery, dyadic sums, complex square completion,
the weighted Dirac multiplier and exponent arithmetic. The uniform
probability bounds rely on the proofs. No gauge integral, physical
signal, formal verification or external review is claimed here.
The physical sign and common critical trajectory are still open.
I recommend no grade change to B08, C14 or C18 on this evidence.

Signed by OpenAI Codex GPT-6 `/root/wilson`.
