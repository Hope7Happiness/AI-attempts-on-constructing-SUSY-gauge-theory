# How many opposite-charge placements can give one neutral gauge field?

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use the [fixed cluster and sector conventions](overlap_cluster_opening_dec19.md)
and the [finite charge replacement (1)–(3)](overlap_charge_template_dec19.md)
at **c4cd340f0ab828e829b77c364d64798d3c8e83ef**.
We count the actual neutral images of a change of variables.
The input is charged. No gap is assumed on the output.

## 1. The marks and the conclusion

Let the charged index have magnitude $2h=4k$ with $k\ge1$ fixed.
Let $P$ be the incoming separated spectral window, of complex
dimension $4q+2h$ for fixed $q\ge0$. Write $Q=1-P$ only for
its complement in this calculation, and $D_h^{-1}$ for the
incoming inverse on $Q$, extended by zero. Keep the hard
lower bound $g/(2N)$, total deficit and trace bounds of (1)
of the cluster opening. All link variations below concern the
actual thermal half overlap. Keep $V=N^4$.

Use $k$ disjoint translates of the fixed opposite-charge
replacement from the template proof. At each of $d$ additional
centers, $d$ fixed and possibly zero, allow small real left
multiplications at a fixed pair of links as in
[the cluster opening, §§2–3](overlap_cluster_opening_dec19.md).
Call the $k+d$ supports marks. Require their centers $z$ to have
mutual distances at least $N^{1/2}$. We use the following
conditions at the incoming marks.

* In a local site and spin frame with the seam removed, all
  incoming links at fixed offsets tend to identity. For instance
  one may use clean boxes and rooted gauges as in
  [the real openings, §3](overlap_quartet_masks_dec19.md).
  The finite replacements are made in those frames, allowing
  constant color conjugations. Equivalently the frames used
  for multiplication may tend locally to these ones up to a
  constant rotation on the support.
* For $P_x$ the twelve-coordinate projection at site $x$, impose
  for one fixed $A$
  $$
      \sum_{\substack{x\\\mathrm{sites}}}(1+d_N(x,z))^{-6}
      \big(V\operatorname{Tr}(P_x P)+\|D_h^{-1}P_x\|_{\rm HS}^2\big)
        \le A                                                         \tag{1}
  $$
  at each mark. Here $d_N$ is periodic graph distance.
* Use $B_z$ for multiplication by $e^{-\kappa d_N(\cdot,z)}$
  with a sufficiently small fixed positive exponent. At distinct
  marks impose $\|B_zD_h^{-1}B_y\|_{\rm HS}\le N^{-1}$
  for every ordered pair. All these tests are on the incoming
  field.

The first condition is used uniformly over the allowed placements,
as supplied for example by the clean boxes below. All changed
links stay in the positive plaquette collar. Each charge
replacement changes index by the intended amount by the local
trace proof. The additional small changes do not change index.
Denote the outgoing neutral overlap by $D'$.

For all large $N$, for **each one neutral field** the number
of ordered lists of its $k$ possible charge centers arising
this way is at most a constant independent of $N$. We count
distinct lists over all qualifying incoming fields, allowing
the $d$ additional small marks even to vary in position in
this count. In the change of variables those $d$ positions
will be summed separately. This distinction supplies a full
factor $V^{-k}$ in the integral.

## 2. Local limits and a finite number of low output slots

Use $B$ from the direct sum of one copy of the site space per
mark to the fine space, with columns $B_z$. In the local frames
the change has the exact representation
$$
       E=D'-D=B H B^*,\qquad \|H\|\le C,\quad
       \|B\|_{\rm HS}+\|D_h^{-1} B\|_{\rm HS}\le C,\quad
       \|B^*P\|_{\rm HS}\le C/\sqrt V .                              \tag{2}
$$
The last estimates follow from (1). For the first one, put
the changed Wilson stencil between the two endpoint Wilson
resolvents in the contour difference. Each changed hop is
finite rank at its two endpoints. Sum separately over the
hops of each mark and divide its two exterior kernels by
the corresponding exponential weights. This gives a block
diagonal choice of $H$, with each block exponentially
localized at both ends, uniformly also for the fixed
nonperturbative charge replacements. In particular
$\|D_h^{-1} E\|_1\le C$ by two Hilbert–Schmidt factors.
The off-diagonal interaction between marks enters through
the full resolvents in these blocks.

After translation to the centers, embed each copy in
$\ell^2(\mathbb Z^4)$ by zero extension in centered boxes.
Pass to subsequences for the constant frames and small real
marks. Then
$$
    1+B^*D_h^{-1} B H\ \longrightarrow\
       \bigoplus_{\substack{z\\\mathrm{marks}}}
                          (1+B_z G_f B_z H_z)                         \tag{3}
$$
in the norm of trace-class differences, extending by identity
on unused coordinates. On the right $B_z$ is now the fixed
exponential about zero in that copy, $G_f$ is the free inverse
kernel and $B_z H_z B_z$ the overlap change for **just that
one** mark on the infinite identity field. For $H$ this follows
by convergence of fixed Wilson resolvent entries and the
uniform exponential tails after division. Fixed entries converge
by finite-range polynomial approximation on the gapped bands,
since all other marks recede. For the diagonal blocks of
$B^*D_h^{-1}B$ use $D D_h^{-1}=1-P$. Each fixed column has a
weak square-summable limit by (1). Its equation is the free
inverse equation by (1), locality and convergence of the
undisturbed links, so it is the unique free column. Exponential
weights at **both** ends and (1) give a summable majorant for
the matrix units, since the unweighted entries grow at most
polynomially in the source offset. This gives trace norm
convergence, also upgrading the off-diagonal norm test to
trace norm convergence to zero by the same truncation.
This proves (3). The small two-link factors are invertible
by the Neumann series for sufficiently small fixed changes.
Each of the other factors has kernel of complex dimension four
by (3) of the template proof. The direct sum kernel has
dimension $4k=2h$.

Fix $0<\alpha<g/4$. The spectral projection
$P'=1_{\{|D'|\le\alpha/N\}}$ has rank at most a fixed constant.
Indeed if $v\in\operatorname{ran}P'$ is orthogonal to $P$,
$$
   \|(1+D_h^{-1} E)v\|=\|D_h^{-1}D'v\|
                            \le(2\alpha/g)\|v\| .
$$
Thus $D_h^{-1}E$ has singular norm at least $1/2$ on this
intersection. Its trace norm bound gives dimension at most
$2\|D_h^{-1}E\|_1$ there by min–max, and the discarded
codimension is at most $4q+2h$.

## 3. The forced modes of the complementary compression

Write $\gamma=\mathrm{chir}$ and $\varepsilon'=\gamma(2D'-1)$
for the self-adjoint sign involution. The projection $P$ reduces
both the incoming $D$ and $\gamma$. Thus (2) gives
$$
 \|P\varepsilon' Q\|\le C/\sqrt V,\qquad
          \|P\varepsilon' P+\gamma P\|\le C/N .
$$
On $Q$ the square of $Q\varepsilon' Q$ differs from identity by
$-Q\varepsilon' P\varepsilon' Q$ of norm at most $C/V$.
The same holds on $P$. The block-diagonal truncation of
$\varepsilon'$ differs from it by $O(V^{-1/2})$ in norm.
Consequently the signs of the two compressed blocks together
have the same trace as $\varepsilon'$ by the straight line
gapped homotopy. The first compressed sign is homotopic to
$-\gamma P$ on $P$. Let $\nu$ be the signed incoming index.
All paired planes have zero chiral trace, so
$\operatorname{Tr}(\gamma P)=\nu$. The outgoing index is zero,
so $\operatorname{Tr}\varepsilon'=0$. Therefore on $Q$,
$$
 \operatorname{Tr}(\gamma Q)=-\nu,\qquad
 \operatorname{Tr}\operatorname{sign}(Q\varepsilon' Q)=\nu .
$$
The half overlap on $Q$ formed with these two involutions
has index $-\nu$, hence at least $2h$ complex zero modes.
Indeed for two involutions the difference of their traces
divided by two is the difference of the dimensions of the
opposite joint eigenspaces. This follows by pairing nonreal
product eigenvalues through the first involution and taking
the trace on the two real eigenspaces. Only product eigenvalue
minus one contributes.

Choose an orthonormal $2h$-frame in this kernel. For every
vector $v$ in its span,
$$
       \|Q D'Qv\|\le C V^{-1}\|v\|,\qquad
       \|D'v\|\le C V^{-1/2}\|v\| .                                  \tag{4}
$$
The first uses the scalar sign correction of the compression,
bounded by $C/V$ since its square differs from one by this
amount. The second adds the small off-diagonal block. No
physical determinant has been changed by this auxiliary
counting argument.

## 4. Detection at each inserted charge

Put $x=B^*v$ on the frame in §3. From (4) and (2),
$$
     v=-D_h^{-1}B H x+O(N/V)\|v\|,\qquad
     (1+B^*D_h^{-1}B H)x=O(N/V)\|v\| .                              \tag{5}
$$
Thus $\|x\|\ge c\|v\|$ on its entire span for large $N$.
In (3) the limiting operator is identity plus compact.
By (5) all $2h$ image columns are precompact along this
subsequence, and their limits span its entire kernel by
the lower bound and the exact dimension. Each charge mark
therefore detects at least one unit vector of the frame
span with $\|B_z v\|\ge c>0$ in the original site notation.
Otherwise a subsequence would miss the four-dimensional
kernel of that one summand. This yields uniform constants
by the same subsequence argument, including all allowed
small marks and color rotations.

By (4), $\|(1-P')v\|\le CN/(\alpha\sqrt V)$ on unit vectors
of this span. It follows for every inserted charge center that
$$
                    \operatorname{Tr}(B_z^2P')\ge c'>0 .
$$
This last inequality depends **only on the neutral field**
and the center. Summing over all $V$ possible centers costs
at most $C\operatorname{rank}P'$ since the squared exponential
weights sum to a bounded scalar at each site. There are at
most a fixed number of possible centers, hence at most a fixed
number of ordered lists for fixed $k$. This proves the claim
without an inverse bound on the output or a division by its
vacuum density.

Signed by OpenAI Codex GPT-6 /root.
