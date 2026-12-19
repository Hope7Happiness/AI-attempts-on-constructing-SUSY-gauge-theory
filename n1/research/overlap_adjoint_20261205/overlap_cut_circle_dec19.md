# The thermal sign and the contraction of all slab graphs

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use the [signed permutation (1)](overlap_cut_slabs_dec19.md)
at **ce44bcae3ac34756c31c2f4cf917063196fcf4fe**.
Thus $2s$ is the number of slabs, $l$ their common length,
and $D_*$ the even graph dimension per slab. In each slab
the two ends have the same dimension in the graph target
and the same Fourier bases as in the preceding calculation.
Use any common probability distribution of a single slab
$X$ on the stated internal support and slice cost event.
Draw the $A_i,B_i$ independently with this law.
The results in §§1–2 involve only their finite graphs, so
these sections require no admission of the joined fields.

## 1. The exact trace

At a single slab choose the target basis with the left end
first and then the right end. In each end take the two
identity graph bases $(v,\pm v)/\sqrt2$ as in graph §3.
Expand the unit wedge $g_X$ in the orthonormal exterior
basis, and write its coefficients as a rectangular matrix
$g_X(I,J)$, where $I$ is a subset of left labels and $J$
a subset of right labels. Use zero unless $|I|+|J|=D_*$.
The ordering within a subset is that of the chosen basis.

Put $O=G_A^\dagger G_B$ on the joint graph domain in
slabs §3, and let the single-slab matrix $K$ be
$$
 K_{(I,I'),(J,J')}=
               \mathbb E\,\overline{g_X(I,J)}\,g_X(I',J') .
$$
Here the rows are pairs of left subsets and the columns
pairs of right subsets. Then
$$
            \boxed{\displaystyle
               \mathbb E|\det O|^2
                    =\operatorname{Tr}[(K K^\dagger)^s].}           \tag{1}
$$
In the odd-ordered target, the even wedge has the end
permutation of slabs (1), up to an overall phase from the
domain volume element. Expand its inner product with the
odd wedge. A nonzero term has at $A_i$ the subsets
$I_i,J_i$, and at $B_i$ the subsets $I_{i+1},J_i$, taking
$I_{s+1}=I_1$. It follows that all $|I_i|$ equal a single
integer $k$ and $|J_i|=D_*-k$.
The sign in changing the exterior order from
$$
            I_1,J_1,\ldots,I_s,J_s\quad\text{to}\quad
           I_2,J_1,I_3,J_2,\ldots,I_1,J_s
$$
has exponent $(s-1)k^2+2(s-1)k(D_*-k)$: $I_1$ passes
the other left blocks and $s-1$ right blocks, and each
other left block passes the preceding right block once.
The signs on the actual bonds give exponent $s(D_*-k)+k$.
Their sum is even since $D_*$ is even. This includes $s=1$
and the thermal seam. There is no parity insertion in (1).

Apart from the common phase the inner product is therefore
$$
 \sum_{\substack{I_i,J_i\\\mathrm{ordered\ end\ subsets}}}
            \prod_{\substack{1\le i\le s\\\mathrm{slab\ pairs}}}
              \overline{g_{A_i}(I_i,J_i)}\,g_{B_i}(I_{i+1},J_i).
$$
Multiplying by the conjugate and integrating each slab once
gives (1). In particular only the proof uses a squared graph
overlap. The physical Majorana weight retains its original
power.

## 2. Excluding a bad joint graph singular value

Uniformly in $s$ for sufficiently large $N$,
$$
 \boxed{\displaystyle
 \mathbb E\big[\mathbf1_{\{\sigma_{\min}(O)\ge N^{-10}\}}
                     |\det O|^2\big]
           \ge\tfrac12\operatorname{Tr}[(K K^\dagger)^s].}           \tag{2}
$$
Apply [two-cut average §1](overlap_cut_average_dec19.md)
through the contraction identity, in the joint dimension
$sD_*$. For every basis covector $x$ in the odd target
and $y$ in the permuted even target it suffices to bound
$$
   \mathbb E\,|\langle\iota_x g_A,\iota_y g_B\rangle|^2
              \le 2\operatorname{Tr}[(K K^\dagger)^s] .             \tag{3}
$$
Here the two joint wedges use the indicated permutation
and the contractions may be in different slabs or ends.

In each case the contracted vector is a product wedge
with precisely one slab degree reduced to $D_*-1$.
A contraction on a left end acts by a fixed matrix on
the left subset indices of that slab with norm at most
one. A right contraction also has the sign $(-1)^{|I|}$
on the left indices, diagonal of norm one. Passing whole
uncontracted slabs gives only a constant sign. Pulling an
even basis covector through its permutation also contributes
at most a fixed sign.

For the overlap after these contractions let $d_i,e_i$
be the prescribed resulting degrees at $A_i,B_i$.
The subset cardinalities obey
$$
    |J_i|=d_i-|I_i|,\qquad
         |I_{i+1}|=|I_i|+e_i-d_i .
$$
Thus for each parity of $|I_1|$ all block-size parities are
fixed. Every sign in the permutation of blocks and in the
seam multipliers is constant in that parity sector. Insert
the corresponding projection on the first left index.
After taking absolute squares, the sum of the two sectors
costs at most twice the sum of their squared moduli.

More explicitly, for an individual parity the squared
modulus after expectation is the trace of $2s$ alternating
factors $K$ and $K^\dagger$, with left and right
multiplications by contractions on the two-copy end spaces.
Each single-slab end operation $C$ contributes $\bar C\otimes C$
or its transpose, adjoint or conjugate, according to the
order of the two copies and ends. Use rectangular matrices
on the full subset lists, including zero entries. Combine
the two parity estimates **before** taking norms: the sum
of the diagonal-sector traces inserts the single orthogonal
projection onto equal parities of the two first left
indices. Its norm is one. All other operations are the
same for both sectors, including the right-contraction
signs. Schatten Hölder with exponent $2s$ on each occurrence
of $K$ or $K^\dagger$ and operator norm on the insertions
now gives (3). This argument is finite dimensional and
does not estimate a sum of absolute basis entries.

As in the two-cut proof the loss in (2) is bounded by
$2(2sD_*)^2 N^{-20}\operatorname{Tr}[(K K^\dagger)^s]$.
Since $sD_*\le C N^5$ the claimed estimate follows.

## 3. A lower integral for any one slab class

Fix $j$ in the range of slabs (3). For a measurable collection
$\mathcal D$ of allowed single slabs with $h_X\le h$ there,
write $w_X$ for the internal gauge product in one slab.
Then
$$
 \boxed{\displaystyle
 \left(\int_{\mathcal D}w_X\sqrt{p_{XX}}\,dX\right)^{2s}
             \le\exp[C s(N^3 j+h)\log N] Z_0 .}                     \tag{4}
$$
First take one bin of the boundary links as in
[two-cut average §3](overlap_cut_average_dec19.md).
Choose $C_1$ in the slab length large enough to keep the
two layers separate. There are at most
$\exp[C N^3(\log N)^2]$ bins. In the chosen bin take the
probability proportional to $w_X\sqrt{p_{XX}}\,dX$, omitting
bins of zero integral. In the original integral restrict
every one of the $2s$ slabs to this bin and collection.
The matching in (1) of the slab proof pairs left ends with
left ends and right with right in the same spatial frames.
Hence all crossing faces are admitted and their product costs
at most $e^{C s N^3}$ in the lower bound. The spin signs never
act on the fundamental gauge faces. The relative correction
has norm at most $N^{-50}$ by slab §1.

For the lower bound on (1), choose the left subsets with
at most $C N^3j+h$ negative occupancies and at most this
many positive vacancies, and use the same test on the right.
Let $v_L,v_R$ be the indicator vectors of the **diagonal**
pairs of qualifying subsets. By slab §3,
$$
    v_L^\dagger K v_R\ge1/2,\qquad
    \|v_L\|\|v_R\|\le\exp[C(N^3j+h)\log N] .
$$
Indeed the scalar on the left is the sum of the expected
squared wedge coefficients with both tests. Every subset
pair in the projected wedge space satisfies them.
Each norm counts choices within a basis of polynomial
dimension before taking exterior powers. Thus
$\operatorname{Tr}[(KK^\dagger)^s]\ge\|K\|^{2s}
\ge\exp[-C s(N^3j+h)\log N]$.

Use (2) in the original gauge integral with graph (6) in
the full joint dimension and $|\det O|^{1/2}\ge|\det O|^2$.
This proves (4) in one bin. Take the $2s$-th root and sum
over bins, absorbing their number since $j\ge C_5\log N$.
No lower spectral assumption is made on the joined field.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
