# A local nonnegative decomposition of the complete compact Wilson energy

**24 November 2026. New deterministic C07/C12 input; no normalized contour theorem.**

Use exactly the identity-coarse-edge fiber and forest coordinates in
[`compact_coercivity.md`](compact_coercivity.md). The group variables are
all 240 free SU(2) links per coarse cell. Every forest and solved last
link is identity. The action is

\[
 S_W=2\sum_p\|1-U_p\|_{\rm fund}^2.
 \tag{1}
\]

## 1. A sharper exact incidence bound

For each free link, let `n_e` be the actual number of plaquette factors
in its certified non-Abelian word filling, and let `m_ep` count how
often the plaquette `p` occurs in that filling, with inversion or
conjugation allowed. Thus `sum_p m_ep=n_e`. These are actual
nonnegative factor counts; no cancellation of an Abelian chain is
used.

The rowwise group-word and Cauchy--Schwarz estimate gives

\[
 \|1-U_e\|^2\le n_e\sum_p m_{ep}\|1-U_p\|^2.
 \tag{2}
\]

The earlier bound used the product of the maximum row length and
the maximum unweighted column count, namely `18*36=648`. Recording
the row length on every actual column contribution instead gives
the sharper exact count

\[
 \boxed{\max_p\sum_e n_e m_{ep}=192.}
 \tag{3}
\]

This additional count is checked by
[`verify_nonabelian_fillings.py`](verify_nonabelian_fillings.py) and
recorded in the updated
[`nonabelian_fillings_certificate.json`](nonabelian_fillings_certificate.json).
All 240 noncommutative word identities are still checked before the
new count is used. Translation and periodization are counted with
multiplicity.

Consequently the complete compact action obeys

\[
 \boxed{
 \sum_e\|1-U_e\|^2\le192\sum_p\|1-U_p\|^2,
 \qquad
 S_W\ge\frac1{96}\sum_e\|1-U_e\|^2
      \ge\frac1{96\pi^2}\sum_e|u_e|^2.}
 \tag{4}
\]

The constrained quadratic Hessian at the vacuum is at least
`1/192`. The previous `1/648` and `1/(324 pi^2)` bounds remain
valid conservative bounds; none of the earlier moment or quartic
estimates relies on changing its constants.

## 2. Exact local decomposition into nonnegative functions

Insert (2) into the following identity:

\[
\begin{split}
 S_W={}&\frac1{96}\sum_e\|1-U_e\|^2\\
 &+\frac1{96}\sum_e
   \left[n_e\sum_p m_{ep}\|1-U_p\|^2-\|1-U_e\|^2\right]\\
 &+\sum_p\left[2-\frac1{96}\sum_e n_e m_{ep}\right]
                      \|1-U_p\|^2.
\end{split}
 \tag{5}
\]

The equality follows by cancellation of the repeated link terms
and collection of each plaquette coefficient. Every summand is
nonnegative on the whole compact fiber:

- the first line is an explicit one-link confining function;
- the bracket in the second line is nonnegative by its individual
  exact group-word inequality (2);
- every coefficient in the third line is nonnegative by (3).

The second-line function depends only on its free link and the
plaquettes used in its filling. Their lower corners are within
eight fine lattice links of the free-link anchor. Including all
plaquette vertices and link coefficients gives support within
distance ten. A connected support may be chosen by retaining the
original finite filling paths; those paths have uniformly bounded
length. Thus (5) is a finite-range decomposition with no hidden
volume dependence and no assumption that a nonlocal group
conjugator itself is small.

Each nonnegative function in (5) remains nonnegative when evaluated
on any other assignment of the free compact links in its support,
with the same identity forest and coarse constraints. Different
summands may even be evaluated on different such assignments and
retain their separate nonnegativity. This is a stronger local
stability property than a single global lower bound.

## 3. What this supplies to a possible contour argument

The decomposition supplies an explicit compact one-link cost and
finite-range stable remainder functions. It can pay a large-link
energy without assuming global logarithmic convexity. It also
identifies which constraints must be preserved in any interpolation:
the individual group-word inequality uses the same fixed identity
coarse paths and forest links.

It does not make the remaining quadratic couplings weak. Their
coefficients remain of order one after `u=g phi`, independently of
how small `g` becomes. Nor does positivity by itself bound the ratio
of an interior partition function to its partition function with
its actual exterior gauge field. Those two facts are the reason
that (5), by itself, is not a full C12 contour theorem or the C07
separated covariance estimate.

An applicable construction must retain the complete massive
quadratic covariance and combine (5) with a relative connected
partition estimate, including the fine Pfaffian and complete source
envelope. The finite-support fine-inverse expansion provides a way
to assign those dependencies to actual connected sets, but their
normalized integration is still a separate analytic step.
