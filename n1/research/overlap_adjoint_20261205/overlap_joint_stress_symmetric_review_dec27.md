# Scientific review of the complete symmetric stress contact kernel

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed Jets.

**ACCEPT [Symmetric §§1–4, (1)–(5)](overlap_joint_stress_symmetric_dec27.md)**
at **96c925efc533d89c3d398527d501033624f470b0**,
conditional on [Transport §§1–4](overlap_joint_stress_transport_dec27.md)
**6dd0765ca4a57fba179b3266357d5bb04c8edb5f**.
All six inputs match disk. The five other inputs
match **4e8e4ff92cbdb609a5451384639085185a5fe898**.
The three earlier full action notes match main
**6de947949c5d315ea0881985a37ab59bda31f45f**.

I checked Proposition 118.6 and Lemma 118.7 on
pp. 954–955 of the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
for the joint ordered insertion and support.
Retain the cited November and adjoint hypotheses
and the same selected vacuum with zero energy density of
the massless adjoint Majorana SU(2) overlap,
periodic links, four antiperiodic spin axes,
zero angle, trivial center, all saturations and
one denominator. Take the cutoff limit before
the selected period limit.

## 1. Spin and the symmetric part

By [Jets (1)–(5)](overlap_joint_stress_jets_dec27.md)
**9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**
and Transport (1), moving the test derivative to
the right of the identity gives the negative of
the derivative of the whole $f(x_i)\Phi$.
The coefficient left over from a first derivative
after subtracting the symmetric part is
$$
 \frac{C^\circ_{\nu,e_\rho}-C^\circ_{\rho,e_\nu}}2.
$$
This gives $\Sigma_{\rho\nu}/2$ on a singleton
and zero on larger sets. Restoring the original
order of a singleton cancels its shuffle sign.
For the rotation with components $x_\rho$ in
direction $\nu$ and $-x_\nu$ in direction $\rho$,
the two spin terms add to $\Sigma_{\rho\nu}$.

At profile degree $k\ge2$, multiplication by
$p_\mu$ and Euclidean contraction of the two
numerators in (3) give
$$
  (k-1) C_\nu+\partial_{p_\nu}(p\cdot C),
  \qquad k\,\partial_{p_\nu}(p\cdot C).
$$
The second uses homogeneity of degree $k$ after
one derivative. The unwanted gradient cancels.
All $k-1$ remaining polynomial factors act on
the root derivative alone. Output top plus
normal order costs at most $w_A+1-k$.
Adding $k-1$ gives (2). The invariant real
contractions commute with rotations and
antilinear reflection of the coefficients.

## 2. Completeness by homogeneous order

Keep the same complements and normal coordinates.
Compare two solutions first on singletons, then
on each ordered list after removing all proper
outputs. The remaining output is a single
representative or an integrated number. The
divided probes of Jets (4) separate the root
monomial, normal monomial and output coefficient
by Transport §3. They read the contraction with
$p$, so the symmetric difference $L$ of degree
$l$ satisfies the polynomial identity
$p\cdot L=0$. This reasoning needs consistency
under passage to sublists.

Degree zero gives zero by independence of the
linear monomials. In degree $l\ge1$, contraction
of a differentiated entry in its first tensor
index gives $-L_{\mu\nu}$ as in §3. Applying
the Euler operator to the differentiated entry
gives degree $l-1$. Hence the two negative
cross terms of $B$ each contribute
$+(l-1)L_{\mu\nu}$. The twice differentiated
zero double contraction contributes
$$
   0=2L_{\mu\nu}-4L_{\mu\nu}+
   \sum_{\substack{\rho,\sigma=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
      p_\rho p_\sigma\partial_{p_\mu}\partial_{p_\nu}L_{\rho\sigma}.
$$
Together the four multipliers are
$l(l-1)+2(l-1)+2=l(l+1)$. Thus (5) recovers
every difference and kills degree one.
Antisymmetry in the first pair kills contraction
of the resulting tensor with $p$. Pair exchange
gives symmetry in the free indices. The potential
$B$ can be nonunique. The claim concerns its
image. Two derivatives lower the allowed total
order to $w_A-2$ with the spectator orders fixed.

As a check in four dimensions, fix one unrestricted
coefficient of the normal monomial and output.
For $l\ge1$ the right inverse in (3) proves
surjectivity onto all vector polynomials of
degree $l+1$. The kernel dimension is
$$
 10\binom{l+3}{3}-4\binom{l+4}{3}
   =(l-1)(l+2)(l+3).
$$
I independently formed the rational matrices
on monomials for $0\le l\le7$. The divergence
nullities and ranks of double contraction of
symmetric pairs of two-forms both gave
$$
              0,\ 0,\ 20,\ 60,\ 126,\ 224,\ 360,\ 540 .
$$
I checked 3,300 divergence columns, (3) on
1,960 vector monomials and the vanishing
contraction and recovery factor in (5) for
2,646 input columns. At $w_A=3$, a field of
top at least three cannot have a kernel term.
Numbers allow degrees two and three before
other symmetry restrictions. Five top-three
inputs give $w_A=-1$ and no symmetric block.

## 3. Original products and scope

In the original products the antisymmetric
coefficient on representatives includes half
the nonsingleton $B_X$ of [Angular (1)](overlap_full_action_angular_dec26.md)
**c8fba3ce8c9d555f1e94685377ab3d878ab79918**.
[Covariance (1), (5)](overlap_full_action_covariance_dec26.md)
**1557853631869268666bd7bf68d3ff42cfce6106**
transforms the entire differentiated list,
including the distinguished stress. Retain the
null contacts of [Orders (1)–(5)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
and the actual ordering of all divergences.
The kernel changes the decomposition of a fixed
divergence only. Subtraction for one distinguished
stress supplies no exchange-symmetric prescription
for several stresses. The single-field improvements
of [Freedom (1)–(2)](overlap_joint_stress_freedom_dec27.md)
**556ddf606ea744dcd424d074ad8f2401c87b7893**
concern the separated class. Neither ambiguity
changes the original measured stress product here.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
