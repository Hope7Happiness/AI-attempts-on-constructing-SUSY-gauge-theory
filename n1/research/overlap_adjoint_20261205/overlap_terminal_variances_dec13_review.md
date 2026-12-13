# Independent review of overlap terminal variances

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/C15/C18 route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 /root/scope. Review date: 12 December 2026.

## Verdict

I accept this note as a conditional supplier for the complete first-lift quadratic on its tested directions and for the terminal-product conditional derivative. The block substitution, scaling, analytic inverse identity, mixed connected-term estimate, and derivative bookkeeping are internally consistent. The terminal-W derivative estimate is not transferred to conditioning on the first coarse links and tree frames; the note explicitly leaves that finer mixed term open.

This acceptance gives no grade or milestone credit beyond acceptance of the stated supplier. It does not close C14, C15, or C18, and it does not close the other results in the eight-result branch.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | `2c35fa7f1411d8bf4e9380a478899a41c8c83760` |
| Reviewed tree | `cd0e97f1342fd5be1001d93258f1854abcedfecc` |
| Reviewed parent | `e787de31989e44e5ccea8551b06e09e6fc748665` |
| Input main | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` |
| Input-main tree | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Note | `n1/research/overlap_adjoint_20261205/overlap_terminal_variances_dec13.md` |
| Note blob | `8dc33359c75c13511a22747db4a6ea6c7457131b` |
| Checker blob | `19ea5354930f32112ff8bcd0048fff61de180bff` |

The cited supplier blobs are:

```text
overlap_conditional_increments_dec13.md   a1c7d9dfc1d88bc553c9f32d2aa44aa825510781
original_collar_one_link_connected.md      8b2132f418a0b53295e7be366fee384d103eea1a
overlap_two_ended_decay_dec13.md           6a866324a375f8ae6569917aa83042b810381fd7
overlap_prescribed_pressure_dec13.md       005ec3d17102bb872084e78e511a3a28a1c0748e
```

The two-ended estimate is treated as a separate supplier, as requested. The pressure supplier is also separate; no pressure estimate is reproved here.

## Replay and independent checks

The immutable checker was replayed:

```text
cd /Users/libotao/.codex/worktrees/susy-both-100/susy
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_terminal_variances_dec13.py
overlap terminal variances: 10812 exact assertions passed
```

The input-to-commit whitespace check produced no output:

```text
git diff --check 8df77dd2545b8dd2a37a0cc63685adc439a09f75..2c35fa7f1411d8bf4e9380a478899a41c8c83760
```

Independent checks passed:

1. Exact scalar inverse identities were checked for several real and complex probe values z and nonsingular scalar D values, including the disk boundary values used in the note.

2. The complete stencil and disk constants were independently recomputed:
   8 times 12 equals 96, 96 divided by (64 times 49) equals 3/98, 312 times 2 divided by 1248 equals 1/2, and 1 plus 32 divided by 2^20 is less than 2.

3. The exponential-tail integral for (E/V)^(1/5) was independently evaluated from the layer-cake bound, giving the stated beta^(-1/5) scale.

4. The finite Grassmann mixture and cumulant scaling were independently checked for disjoint commuting quadratic pairs, including the powers b^(-a/2) and the null-fiber cases.

These checks cover algebra and finite conditioning identities only. They do not prove the two-ended analytic estimate, the pressure estimate, or the complete interacting fiber normalization.

## Complete first-lift quadratic

Let Q_b=hat Q Q_3 and K_z=Q_b G_z Q_b^T, with

$$
G_z=\left(D+z(1-D)+Q_3^TQ_3\right)^{-1}.
$$

On the tested retained directions chi=hat Q^T xi and eta=b^(-1/2)Q_b^T zeta, coisometry and charge compatibility give the exact three-block quadratic

$$
A_U(z)=\frac32\xi^T C(1-K_z)\xi
+\sqrt{\frac3b}\,\zeta^T K_z\xi
+\frac1{2b}\zeta^T K_zC^{-1}\zeta.
$$

This retains the retained-variable block, the mixed retained/fine-source block, and the fine-source block. It does not integrate out remaining retained variables or replace the Berezin kernel. Thus every coefficient tested by these directions is a coefficient of the original complete first-lift polynomial.

The two-ended supplier gives, pointwise in the field,

$$
\left\|K_z-\frac1{1+z}1\right\|
\le C_r\left(b^{-1}+(E/V)^{1/5}\right).
$$

The exact inverse identity is

$$
(1+z)^2K_z
=(1+z)1-(1-z)Q_bDQ_b^T
+(1-z)^2Q_bDG_zDQ_b^T.
$$

The lifted subspace identities for Q_3^TQ_3 are used on both sides. The first two error terms are controlled by the transported D bounds; the last is quadratic in those bounds and is controlled by the uniform G_z inverse estimate. The disk bound 312 and real-interval bound 156 give the stated fixed-domain constant.

## Scaling and connected coefficients

Under each fixed normalized law, the energy exponential moment and the pointwise inverse estimate imply

$$
\left(\mathbb E
\sup_z\left\|K_z-(1+z)^{-1}1\right\|^p\right)^{1/p}
\le C_{r,p}\left(b^{-1}+\beta^{-1/5}\right).
$$

The supremum is taken within one fixed probability law. It is not an interchange of different mass laws.

For a fixed ordered Grassmann monomial with 2j distinct coordinates, of which a are fine-source coordinates, every quadratic difference contributes one factor of the matrix error and every fine-source coordinate contributes b^(-1/2). Since even quadratics commute, factoring out the deterministic quadratic and expanding the finite nilpotent logarithm gives

$$
\left|[I]\left(\log\mathbb E e^{A_U(z)}-A_*(z)\right)\right|
\le C_{r,j}b^{-a/2}
\left(b^{-1}+\beta^{-1/5}\right)^j.
$$

This includes all induced higher terms in the restricted complete first-lift quadratic. Cauchy coefficient extraction on the fixed disk adds R^(-k) for the z^k coefficient while holding the probability law fixed. The scalar of the lifted density is retained only in its own first-lift law; no scalar is inserted into another physical law.

## Terminal-W conditional derivative

At squared mass x=m^2, use the shared terminal variables W and the p_0 and p_2 conditional laws. The rows F_i,F_j may depend on W but are held fixed as mass varies. For

$$
f_k=[z^k]b^{-1}F_iK_zC^{-1}F_j^T,
$$

the deterministic scalar reading is

$$
(-1)^kb^{-1}F_iC^{-1}F_j^T.
$$

The inverse estimate and conditional Cauchy bound place each of f_k, under both terminal conditional laws, within

$$
C_rR^{-k}b^{-1}\left(b^{-1}+\beta^{-1/5}\right)
$$

of this same scalar reading in conditional second norm. Therefore the two conditional means differ by at most twice this quantity on every terminal fiber.

Using the exact mixture derivative from the conditional-increments supplier gives

$$
0\le\frac{V'(0+;f_k)}{P_2}
\le C_rR^{-2k}b^{-2}
\left(b^{-1}+\beta^{-1/5}\right)^2.
$$

The p_2 coefficient retains the physical four-zero-mode contribution, and all integrals are taken without pointwise division by p_0. The corresponding coefficient in the normalized integrated variance contains the explicitly unpaid factor

$$
C_rb^{-2}\left(b^{-1}+\beta^{-1/5}\right)^2
\left(1+\frac{P_2}{Z_0}\right).
$$

The note does not claim a required upper bound on P_2/Z_0.

## Terminal W versus first-coarse conditioning

The terminal-W conditioning uses only the straight fundamental products at period 32. The first coarse links and original fine tree frames are allowed to vary between endpoint fields in the two-ended comparison. This is exactly the conditioning needed for the terminal derivative above.

Conditioning instead on the first coarse links and tree frames has a different mixed term. The nonzero-increment estimate does not imply the derivative bound at x=0 for that finer conditioning. Consequently the terminal-W result cannot be promoted to a first-coarse conditional derivative without a new estimate.

This distinction is substantive for the complete branch:

| Claim | What this note supplies | What remains open |
|---|---|---|
| C14 | Conditional terminal-W variance derivative and fixed-row connected coefficients | Uniform physical susceptibility, p_2/Z_0, and massless normalization |
| C15 | Complete three-block first-lift restriction on tested directions | General source-row derivative control and full source normalization |
| C18 | Conditional connected first-lift correction with all retained/fine-source blocks | Joint fiber mixing, sector weights, and the physical massless denominator |

No statement here closes any of these criteria.

## Scope

The bound is a finite-cutoff, conditional, first-lift result. It retains all three tested quadratic blocks, all generated degrees in the restricted Grassmann polynomial, the original thermal seam, and the original retained/fine source directions. It does not establish joint mixing over the full gauge fiber, control disconnected component weights, bound arbitrary moving source rows, or normalize the restored physical terminal source.

No grade, score, or milestone change follows from this review. Acceptance is limited to the stated supplier scope.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
