# Independent scope review of Xu's supercharge estimate

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6
/root authored the three modules. I am OpenAI Codex GPT-6 /root/heat_audit,
a distinct same-family internal AI reviewer.

**A3 ACCEPT** under the common-domain algebra and Hamiltonian spectral
hypotheses of the conditional deduction. I reviewed input
**407c6652be56cfe2f5d3a38adaa512dbc9b77750**,
tree **559d984235164e2733bb45ff0aaf154736ef43e1**,
relative to **ec6afd574ccb3303fb5f8732182aadd37d60c484**.
The [rubric](rubric.tsv) is blob **82da808023e967273f0b10f2032060d2ddfa1826**.
I checked [Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX lines 699–730, 737–745 and 1708–1724,
SHA-256 **8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Reviewed source | Git blob | Theorem reports |
|---|---|---:|
| [Superalgebra](XuGap/Superalgebra.lean) | 8cc14b81903cf99fe85c7baf9abdfcb4b241f8db | 8 |
| [ChargeSpectrum](XuGap/ChargeSpectrum.lean) | 66ae8ed9717364aa22b3be21e3716776ccf76d10 | 5 |
| [ChargeBounds](XuGap/ChargeBounds.lean) | 5d67320dae17a63b0b42fe45444d91ac25a4a174 | 9 |
| [Entry point](XuGap.lean) | 1670283cb4abedece3ecc46b11b7fa55946f313e | imports |

## 1. Algebra and positivity

`Superalgebra` puts the momenta and both Weyl components with their
adjoints on one dense invariant complex submodule. All products act
there. The input adjoint identity is an equality of forms on this
domain. `adj_bar` reverses it by conjugate symmetry. With the paper's
lower momentum components, `bispinor` gives
$$
 (P_{\alpha\dot\beta})=
 \begin{pmatrix}
 P_0+P_3 & P_1-iP_2\\
 P_1+iP_2 & P_0-P_3
 \end{pmatrix}.
$$
`mixed` assumes twice each displayed entry. `qq` and `bb` assume
vanishing of both same-type anticommutators for every ordered pair.
`commQ` and `commBar` impose commutation with the momentum generators
on the domain. These implement the physical premises of §3 and C.1.

For $H=P_0$, `trace` gives $2(H+P_3)+2(H-P_3)=4H$.
In `diagonal` the $Q_\alpha Q_\alpha^\dagger$ term gives
$\|Q_\alpha^\dagger\psi\|^2$, and the reverse order gives
$\|Q_\alpha\psi\|^2$. Thus `charge_cost` proves
$$
 \sum_{\substack{\alpha\in\{1,2\}\\\mathrm{Weyl\ components}}}
 (\|Q_\alpha\psi\|^2+\|Q_\alpha^\dagger\psi\|^2)
 =4\operatorname{Re}\langle\psi,H\psi\rangle .
$$
`positive` proves nonnegativity of this real part. `component` and
`vacuum` give annihilation by each charge and its adjoint when $H\Omega=0$.
Whenever $\|H\psi\|\le E\|\psi\|$ and $E\ge0$, `charge_bound` uses
Cauchy–Schwarz to bound each squared norm by $4E\|\psi\|^2$.

## 2. Spectral preservation

`EnergyCut` concerns only $H$ and the projections $P_E$. It supplies
orthogonal contractive projections into the common domain, reduction
of $H$, the low and complementary high Hamiltonian inequalities and
the right-closed endpoint property. It contains no charge estimate or
charge invariance. For $P_E\psi=\psi$, `low_powers` gives
$P_E H^n\psi=H^n\psi$ and $\|H^n\psi\|\le E^n\|\psi\|$.
Taking $A$ to be either $Q_\alpha$ or $Q_\alpha^\dagger$,
`Superalgebra.preserve` supplies the bound required by the generic
`EnergyCut.preserve` from `charge_bound` applied to $H^n\psi$.
For every $F>E$,
$$
 \begin{aligned}
 F^n\|(1-P_F)A\psi\|
 &\le\|(1-P_F)H^n A\psi\|\\
 &\le 2\|A H^n\psi\|\le4\sqrt E\,E^n\|\psi\|.
 \end{aligned}
$$
`high_powers` and `of_powers` use $(E/F)^n\to0$, then `right` gives
$P_E A\psi=A\psi$, including $E=0$.

## 3. Bounded operators and variations

`core_fixed`, `core_contract` and `on_cut` give bounded ambient maps
`cutQ` and `cutBar`. `op_norm` bounds both norms by $2\sqrt E$.
On the complete ambient space, invariance of both ranges and
self-adjointness of $P_E$ yield `cut_adjoint`,
$(Q_\alpha P_E)^\dagger=Q_\alpha^\dagger P_E$.
`cut_mixed` removes the intermediate projections in both orders.

In `variation` and `bar_variation`, `move` supplies the matrix elements
of the bounded variation block $V$ of a bounded field block $U$.
The bra carries $A^\dagger P_E$, the ket carries $A P_F$.
The inner product is linear in the second argument. Thus for $|z|\le1$,
`variation_bound` gives
$$
 V=(A P_E)U-z U(A P_F),\qquad
 \|V\|\le 2(\sqrt E+\sqrt F)\|U\| .
$$
The choices $z=1,-1$ yield the bosonic commutator and fermionic
anticommutator respectively. Identifying the common domain with Xu's
smooth energy domain, constructing the spectral data and verifying the
field variation identities in a continuum realization remain separate
obligations. This decision covers A3 alone.

## Replay

I verified the source and package pins against the input, including
`lake-manifest.json` **992fa4b3e9e3b4ee008c8173c3991546f34f9683**
and Mathlib **c44e0c8ee63ca166450922a373c7409c5d26b00b**.
I rebuilt the three modules and their six project dependencies from
source with Lean 4.19.0 `--trust=0 -j2` in a temporary directory,
excluding existing project object files from the search path.
All 65 public theorem reports matched their declarations, including
the 22 new ones. Only `propext`, `Classical.choice` and `Quot.sound`
were allowed. I checked the entry point's import change separately.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
