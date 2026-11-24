# Scope review: coarse source insertions and actual background support

**24 November 2026. Human operator: Li Botao. AI reviewer: ChatGPT,
GPT-6 Astra Pro, compact-covariance agent.**

This note evaluates the proposed direct coarse-source insertion against
the already pinned C10/C11 locality definitions. It records a useful
response identity and a remaining implication; it changes no criterion.

## 1. The exact local insertion is valid

Freeze the full fine integration coordinates at a fixed real coarse
field \(\bar U_0\). For one coarse edge the normalized averaged kernel is
an exponential of
\[
 \frac4{g^2}\frac{\operatorname{Tr}(\bar U_0^{-1}M(U))}{2}.
\]
Its normalization denominator depends on the fine field and is
independent of the retained coarse edge. Consequently replacing that
edge by \(\bar U_0 e^{ia}\), with the Pauli-generator convention of the
existing kernel, gives exactly
\[
 \frac{K(\bar U_0e^{ia}\mid U)}{K(\bar U_0\mid U)}
 =
 \exp\!\left[
 \frac4{g^2}
 \frac{\operatorname{Tr}((e^{-ia}-\mathbf1)\bar U_0^{-1}M(U))}{2}
 \right].
 \tag{1}
\]

All 81 transported path words in \(M(U)\) remain present. They have
operator norm one on compact fine fields; their average has norm at
most one. If each of the three Pauli coordinates has coefficient
radius \(\sigma\), the complete power-series norm of the exponent in
(1) is at most
\[
 \frac4{g^2}\left(e^{3\sigma/2}-1\right).
 \tag{2}
\]
Every resulting monomial has at least one coarse mark and has its
actual coarse edge and the complete path support. Conversion to the
chosen whole-cell graph and its rooted sum still has to pay those
finite support counts.

In the original fine integral the bare Wilson action, fine Majorana
matrix and original fine source functions do not acquire an additional
coarse-field argument. Thus (1) can be inserted directly into the
complete fine density. The principal compact integration domain is
fixed. No analytic continuation of a moving hard boundary is required.
Small strictly positive \(\sigma\) makes the complete inserted family
weak for every fixed positive \(g\), without removing any derivative.

This supplies a valid route to simultaneous coarse Taylor response
bounds through the one-copy connected expansion.

## 2. What the pinned joint norm requires

The C10 source
[joint_density_norm.md](../../milestone25_20261124/joint_density_norm.md),
section 5, defines an activity to have bounded measurable gauge
coefficients **supported in its declared polymer**. Its norm
supremizes over all those gauge arguments and explicitly measures
gauge locality as well as fermion support. Giving a coefficient its
whole-torus support is allowed only with the resulting exponential
cardinality cost.

The reviewed C11 source
[curved_operator_extension.md](../../stage35_followup_20261124/gauge/curved_operator_extension.md),
sections 1, 2 and 4, uses the stronger finite connected coefficient
representations. In
[composed_reference_atoms.md](../../stage35_followup_20261124/gauge/composed_reference_atoms.md)
the opening requirement is that every support contain both matrix
endpoints and every background variable on which its coefficient
depends. The mean and whitening constructions there supply actual
connected unions, rather than only an off-diagonal bound.

These are support requirements on the coefficient functions themselves.
They are not satisfied merely by assigning a support to the positions
of differentiated coarse marks.

## 3. Why the response identity does not by itself finish that gate

At a frozen center \(\bar U_0\), the stationary field
\(v(\bar U_0)\), the finite whitening matrix \(T_N(\bar U_0)\), and the
zero-mark bad-block activities can depend on the complete coarse field.
Treating them as constants while differentiating (1) is legitimate
within that patch. It does not prove that these constants, as
functions of the chosen center, depend only on the support assigned
to the response.

A family of convergent local Taylor representations, uniform in its
centers, therefore supplies a patchwise marked response norm. To
identify it with the pinned gauge-local norm one still needs an exact
reconstruction or gluing argument giving supported coefficient
functions with the claimed rooted sum.

There is also a domain issue in a reconstruction by distant-link
replacement. A path that replaces distant coarse links by reference
links can leave the intrinsically small-curvature domain. A derivative
bound proved only on that domain cannot be integrated along such a
path without a separate justification.

The logical distinction is visible on disconnected good-domain
components: locally constant sector data have every Taylor derivative
zero, while their value can still depend on a global sector. This is
an example of information not fixed by local response estimates; it
is not a claim that the actual Wilson output equals such a function.
The full compact density and its sector dependence must remain part
of the eventual locality theorem.

## 4. Verdict

Equation (1), its complete analytic bound (2), and the use of a fixed
hard domain **pass**. They improve the known all-degree response
control and may be an ingredient of the remaining construction.

The implication from those patchwise response bounds to a single
exact background-supported activity representation **remains
unproved**. It cannot be inserted as an unstated identification in
C12 or C13. A proof that reconstructs the actual supported functions,
including scalar and sector information, would settle this specific
interface without changing the existing norms.

## 5. Independent check of the completed response constants

The source agent's completed
[original_variable_coarse_response.md](../extraction/original_variable_coarse_response.md)
was subsequently read in full. Its explicit constants pass.

An original averaging support is contained in the two adjacent
side-three cells and has at most 162 fine sites. Every fine site is
contained in at most eight such supports, the incoming and outgoing
edges of its cell. The finite change enlarges support cardinality by
at most \(v_N\), and a transformed root can be assigned to at most
\(81v_N\) original fine roots. Therefore
\[
 8\cdot81v_N=648v_N,\qquad
 e^{3b(162v_N)}=e^{486bv_N}.
\]
These give exactly the declared
\[
 B_{\rm response}=648v_N e^{486bv_N}.
\]
Coarse-edge endpoints are already in these complete two-cell
supports. Periodic identification cannot increase their count.

The stated choice
\[
 \sigma_{\rm coarse}(g)=\frac23\log\!\left[
 1+\frac{g^2}{4}
       \min\!\left\{\frac12,\frac{b}{16B_{\rm response}}\right\}
 \right]
\]
is strictly positive for every allowed \(g>0\), independent of volume,
and gives
\[
 \frac4{g^2}(e^{3\sigma_{\rm coarse}/2}-1)
 =\min\!\left\{\frac12,\frac{b}{16B_{\rm response}}\right\}.
\]
The complete Mayer norm is at most twice the potential norm, so its
weighted rooted sum is at most \(b/8\).

All real values of the fixed fluctuation coordinates give unitary
fine exponential links, even outside the principal-coordinate hard
domain. Thus the bound on \(M_e\) used here applies to the global weak
factor; it is not only an on-domain bound.

The preceding elementary norm is at most \(b/4\), and the new one is
at most \(b/8\). Their sum is \(3b/8\). Both actual tree inductions
require only that this sum be at most \(b\), so they prove the full
mixed logarithm estimate with right side \(3b/8\), as stated.
The ordinary factorials belong to the Taylor coefficients and require
no additional norm factor.

The external scalar and retained quadratic factors are fixed at
\(\bar U_0\); all changed-coarse-field dependence enters the actual
kernel insertions. Subtracting the same logarithm at zero retained
and original sources gives the correct lifted normalized source
identity. The full retained integral remains required for physical
normalization. The convergent logarithm proves the nonvanishing
normalizer in its complex polydisc.

**This added all-order response bound passes. The support verdict in
sections 2--4 is unchanged.**
