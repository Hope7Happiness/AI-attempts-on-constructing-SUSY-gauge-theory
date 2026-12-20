# Independent technical review of compact time tests

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issues: #270, #16, #305
Original commit: `858171f873e518eeec7923bf3fbcb52b41380b9a`
Revised commit: `1762643dc11f4397736af7666f29a9ab983d23ec`
Proof blob (original): `39eda45ba88c8cad693514f6fbee809e72375a96`
Proof blob (revised): `6ad1b813a6c2a1a2e7947728d30bd7a76081ea08`
Checker blob: `2e87a8507b47c6547accee99c9184493b52e2c35`
Packet: `../time_tests_packet.md`
Date: 20 December 2026 UTC

## Exact replay

```text
git show 1762643dc11f4397736af7666f29a9ab983d23ec:n1/research/joint65_20261211/physical_1212/charges/check_time_tests.py | /opt/homebrew/bin/python3 -I -B
```

Output:

```text
{'spherical coefficient': 153, 'positive energy': 340,
 'unit integral': 68, 'opposite orientation': 340,
 'hyperbolic': 204, 'causal support': 1, 'one-sided': 155,
 'six convolutions': 155, 'shell identity': 216,
 'shell ratio': 216, 'UV': 216, 'small word': 11,
 'vacuum witness': 11, 'reflected partner': 40962,
 'Pauli': 40962}
PASS 84010
```

## Smearing normalization and signs

The temporal factor is normalized correctly. Each complex spherical measure has total mass one because its bilinear exponent vector is $(b^2,0,\mathrm{i}b^2)$ and its bilinear square is $b^4-b^4=0$. Its pushforward by $n_3/12$ has support in $[-1/12,1/12]$; six convolutions with the initial support $[-1/2,1/2]$ therefore remain in $[-1,1]$.

With the convention used in the packet, $\widehat h(-bE)$ contributes $+\mathrm{i}bE n_3/12$. Thus the spherical exponent is

$$
b^2n_1+\mathrm{i}(b^2+q)n_3,
\qquad q=\frac{bE}{12},
$$

and its bilinear square is $-q(2b^2+q)$. The resulting factor

$$
\frac{\sin\sqrt{q(2b^2+q)}}{\sqrt{q(2b^2+q)}}
$$

has the sign and orientation displayed in the proof. The checker verifies the spherical Taylor coefficients, positive-energy series, unit value at $E=0$, opposite orientation, and hyperbolic sign. The $b^3E/6$ lower bound on the squared argument is also correct.

The finite-adjoint prescription is correctly separated: the adjoint of the finite smear uses $\bar h$, while the same normalized complex $h$ may be used in the ket construction. Equation (7) depends only on $\int h=1$, so the complex profile does not change the local graded contact.

## Infrared estimate and its actual scope

Given the packet's positive joint spectral measure, support $E\ge|p|$, and bounded spatial density domination, the estimate

$$
\mu_\xi(E\le r)\le C r^3
$$

is sufficient for the stated $b^{-3}$ bound on the squared vacuum norm (equivalently, an $O(b^{-3/2})$ norm bound). The dyadic shell calculation, the six-convolution decay, and the high-energy $b^{-12}$ estimate are arithmetically consistent. The checker verifies these finite inequalities, not the spectral-measure construction.

The revised proof supplies the missing domination argument. For a real compact spacetime smear $g$, set $A=J^0_\xi(g)$. Graded locality makes

$$
\omega(A(\mathbf x)^\dagger A)+\omega(A A(\mathbf x)^\dagger)
$$

compactly supported in $\mathbf x$; the packet's current energy bounds make it smooth. Its Fourier transform is therefore a bounded density. The two terms are positive spatial spectral measures, so the first is dominated by their sum. The first is exactly the spatial projection of $|\widehat g(-E,p)|^2d\mu_\xi(E,p)$, with the second carrying reversed momentum. Since $\widehat g$ is close to one on a sufficiently small cone $|p|\le E\le r$, integrating the bounded projected density over the momentum ball gives $\mu_\xi(E\le r)\le Cr^3$.

Under the stated reconstruction hypotheses, this does derive the domination; it is no longer an unproved extra assertion. The conclusion remains conditional on the explicitly assumed smooth compact current anticommutator and the positive spectral measure for arbitrary current linear combinations. No specific mathematical error remains in this revised domination step. If those hypotheses were weakened to locality and energy bounds without the positive-form/current regularity assumptions, the derivation would fail.

## Local graph and product claims

For a fixed local word $A$ with support radius $r$, the conservation/locality argument gives an exact commutator for sufficiently large $b$:

$$
Q_{\xi,b}A-(-1)^{|A|}AQ_{\xi,b}=\delta_\xi A.
$$

The sign is consistent with the displayed graded ordering. Combining this identity with $Q_{\xi,b}\Omega\to0$ gives

$$
Q_{\xi,b}A\Omega\longrightarrow(\delta_\xi A)\Omega,
$$

with the stated graph-norm rate under the packet's assumption that smeared local fields and their products extend continuously on the smooth energy space with finite graph-index loss.

That extension is stronger than the finite checker. It must be assumed or proved uniformly for the growing-support vectors $Q_{\xi,b}\Omega$; continuity only on the original algebraic core would not justify applying $A$ to the limit estimate. The proof correctly does not claim a bound uniform in $b$ on the whole smooth energy space, but its product estimate still needs the stated finite-loss graph continuity.

The boundary-flux and translation estimates likewise follow conditionally from the energy-norm estimate and conservation. The tilted-plane argument is a valid local conserved-distribution argument under the packet's Poincare-invariant reconstruction assumptions; it is not supplied by lattice symmetry.

## Closability and adjoint caveats

The sufficiency direction of (9) is correct on the specified core, provided $K_{R\bar\xi}=K_\xi$ and the positive-form inequality hold for the reflected polarization. For $B,A\in\mathcal D$,

$$
\langle B\Omega,Q_\xi A\Omega\rangle
=\langle Q_{R\bar\xi}B\Omega,A\Omega\rangle
$$

puts the dense set $\mathcal D$ in the adjoint domain and proves closability. This identifies the core adjoint action; it does not identify the closure domain with the domain of a finite smeared adjoint, and the proof explicitly preserves that distinction.

The necessity direction is also valid under its stated hypotheses. If $K_\xi>0$, the spatially averaged local word $A_b$ has norm tending to zero by the bounded spatial-density estimate, while its image tends to the zero-momentum projection of $(\delta_\xi A)\Omega$, whose vacuum component is $K_\xi$. This violates the graph criterion for closability. It does not require uniqueness of the translation-invariant vector.

The equivalence is not an unconditional statement about every possible extension of the formal charge. It applies to the operator defined on the stated local-word domain containing $\Omega$, with the common reflected-domain and positive-form assumptions. A larger domain can be closable only if it agrees with this action on the core and therefore inherits the same obstruction; a different operator or a domain excluding the witness words is outside the claim. The proof should retain these domain qualifications whenever (9) is cited.

## Finding

`PASS 84010`. The compact complex time-test normalization, Fourier orientation, graded sign, shell powers, and finite CAR witness checks are correct. The local graph convergence and closability criterion are mathematically coherent at the conditional level stated by the packet. The substantive dependencies are analytic: the $r^3$ infrared measure domination, continuity of arbitrary local products on all graph-norm vectors produced by the smears, reflected positive-form identities, and the exact common core/domain. The checker cannot establish those inputs. No concrete finite normalization or sign defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
