# Analytic review of the fine overlap index from the first coarse links

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted (1), the separation and rounding criteria, (2) and the charged first-variance coefficient in its own units.** The comparison uses a fine Wilson matrix. The physical law and the original shared coordinates stay fixed.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Direct parent | `2c35fa7f1411d8bf4e9380a478899a41c8c83760` | `cd0e97f1342fd5be1001d93258f1854abcedfecc` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/c9dacb18898c6993c034909f3ce3bc4a09be67b7) | `c9dacb18898c6993c034909f3ce3bc4a09be67b7` | `6604a0936c5937c99d35002fab751f12bfaea588` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_coarse_index_dec13.md` | `5403640295debda217cb7ebfa168356eec46a8d5` |
| `check_overlap_coarse_index_dec13.py` | `cc5dea07d2bd2e4011c2d6aac5f46f0651477b1e` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `chiral_terminal_zero_modes.md` | `dcb21fd9ecf04cd64ead9cc02f959d619a81972f` |
| `overlap_prescribed_pressure_dec13.md` | `005ec3d17102bb872084e78e511a3a28a1c0748e` |
| `overlap_conditional_increments_dec13.md` | `a1c7d9dfc1d88bc553c9f32d2aa44aa825510781` |
| `../joint65_20261211/whole_coarse_haar_covariance_20261212.md` | `811434d856895a272c14a55992e59a220797a380` |

## The comparison, including the temporal cut

Use the November [WilsonFrame and gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L236), blob `db71bd3e8cf38dc64154e75552717e434acbc64d`, and [half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`. The temporal-only seam has unit plaquette product, so the generic shift commutator bound is $2/120$ and $H^2\ge1-30(2/120)=1/2$ on admitted fields.

All four fine periods are triples with retained spatial lengths at least two and positive even retained time. In centered coordinates $3X+r$, $r_\mu=-1,0,1$, take the ordered color path from the root, with signed transverse subwords $A,B$ preceding and following axis $\mu$. The spin sign stays on the original fine bond, including an internal wrap from $r_4=-1$ to $0$. For either internal step, moving the positive hop past $B$ gives immediate cancellation. A crossing reduces by

$$
 A\mu B\mu B^{-1}\mu A^{-1}\ \longrightarrow\
 A\mu\mu\mu A^{-1}\ \longrightarrow\ \mu\mu\mu .
$$

Every interchange uses a translated, possibly inverted plaquette with unitary outer factors. For the transformed link $\widetilde U_e$ and the comparison $R_e$ equal to identity internally and the actual root triple at a crossing,

$$
 \|\widetilde U_e-R_e\|\le\frac{|B|+3|A|}{120}
 \le\frac{4-\mu+3(\mu-1)}{120}.
$$

For the directional difference $\Delta$ of signed adjoint shifts, the two spin projections $(1\mp\gamma_\mu)/2$ are orthogonal. The squared modulus of their forward and backward combination, even after left multiplication by $\mathrm{chir}$, is

$$
 \frac{1-\gamma_\mu}{2}\Delta^\dagger\Delta+
 \frac{1+\gamma_\mu}{2}\Delta\Delta^\dagger .
$$

Its norm is $\|\Delta\|^2$. Conjugation on the color matrices costs twice the fundamental chord. The full Wilson difference costs at most $2(3+5+7+9)/120=2/5$. Hence throughout the Hermitian segment the smallest singular value is at least $1/\sqrt2-2/5>3/10$. Inertia is constant. Site conjugation preserves the trace and $2D=1+\mathrm{chir}\operatorname{sign}H$ gives $\nu=-\operatorname{Tr}\operatorname{sign}H(R)/2$. This requires an admitted completion of the coarse data, with no collar test on $R$.

Coarse site rotations extend constantly in each centered cell. Independent center signs disappear from the adjoint. A maximal chord at most $3/40$ after such changes puts the endpoints within $8(3/40)=3/5$ in Wilson norm. Every segment point lies within $3/10$ of one endpoint. The strict gap proves separation even at equality. The transformed links need no new completion.

For an eigenvalue $\lambda$ of $H(R)$, the same spin blocks give $|\lambda|\le3+4=7$. Put $q=1-\lambda^2/49$. The ratio of successive binomial coefficients after division by $4^i$ is $(2i+1)/(2i+2)$. The absolute sign tail is therefore at most

$$
 q^{L+1}\frac{|\lambda|}{7}(1-q)^{-1/2}
 =q^{L+1}\le(4891/4900)^{L+1}.
$$

Diagonal terms use closed walks of length at most $2L+1$. Half the full dimension gives $6V$ for fine volume $V$. Only the global trace is rounded. At $V=96^4$ integer powers give $12V\,4891^{L+1}<4900^{L+1}$ first at $L=11282$.

## Physical coefficient laws

Take $N=32b$, $b=3^i\ge3$, $V=N^4$, terminal rank $r=12\cdot32^4$, $\beta/\log N$ in a compact positive interval and $s=\beta^{-221/220}$. Work at prescribed straight terminal products $W$ or unrestricted. At zero flux $\nu=4k$. In the positive physical Pfaffian of $C[D+m(1-D)]$, with $C$ the charge form, a kernel of dimension $q$ gives first power $m^{q/2}$ and $q\ge4|k|$. Thus $p_{2j}$ vanishes for $j<|k|$. At $j=|k|$ it vanishes for excess nullity and otherwise equals $\sqrt{|\det' D|}$, omitting the kernel.

For $|k|\le r/8$ the selected pure chiral term vanishes on excess kernels and otherwise multiplies this coefficient by a projection volume at most one and $(2/(b+1))^{2|k|}$. Prescribed pressure (1) thus gives the lower bound relative to the unrestricted vacuum $Z_0$, including $k=0$. The inequality $(j+1)p_{2j+2}\ge(3V/98-j)p_{2j}$ propagates it since $2j+1\le3V/98$ through $Vs/\log\beta$ for large $N$.

Each mass mark removes two equal skew-pair factors and contributes at most one. Deleting the smallest $2j$ factors maximizes the remainder. For increasing pair singular values $\sigma_i$, clipping at $\beta^{-1}$ after these deletions gives

$$
 p_{2j}e^{L_{2j}}\le \binom{3V}{j}\beta^{2j}
 \prod_{i\ \mathrm{pairs}}\max(\sigma_i,\beta^{-1}).
$$

At zeros first truncate the logarithmic loss $L_{2j}$ as in the submission. For $j>0$ the prefactor costs at most

$$
 j\log(3eV\beta^2/j)
 \le \frac{Vs}{\log\beta}
 \left[\log(3e)+(2+221/220)\log\beta+\log\log\beta\right]
 \le C Vs.
$$

The first function increases on this range. The cost at $j=0$ is zero. Prescribed pressure (2) at power one bounds the integral divided by $Z_0$ with the additional face mark $e^{H_h/16}$. Taking $h>2\beta$ removes that mark. At any $h\ge0$ divide by the sector mass $P_{2j,k}(W)$ using the preceding lower bound. Monotone convergence gives (2), also after integration over $W$.

## Leading conditional variance

Keep the first coarse links and original fine tree frames in $y$. They determine $W$. The gapped sign trace makes the sector measurable in the first links alone. For bounded $f$ the unnormalized conditional variance of a positive measure $\mu$ is

$$
 \int |f|^2\,d\mu-\frac{|\int f\,d\mu|^2}{\int d\mu},
$$

extended by zero at zero mass. This functional is homogeneous and bounded above by $\|f\|_\infty^2\int d\mu$. At fixed cutoff divide the charged fiber law by $x^{|k|}$, $x=m^2>0$. It converges to the $p_{2|k|}$ law, possibly zero. On $0<x\le1$ the bound uses just the sum of all coefficient masses, integrable since the physical coefficients sum to one. Dominated convergence gives the leading right coefficient $\int_{\nu=4k}v_{|k|}(y)\,dy$ even for uniformly convergent bounded readings. The argument uses no uniform lower bound on individual fiber masses.

For each first-lift coefficient $f_l$ with the same fixed unit rows at both ends, a conditional independent pair stays in the sector. At $h=0$, $H_0$ in the face mark equals $\beta E$ for summed fundamental deficits $E$. Jensen gives $\mathbb E E\le C_rV/\beta$. The factor $1/2$ in the independent-pair variance cancels the two equal mean energies. Conditional increments (3)–(4) give

$$
 0\le\frac{\int_{\nu=4k}v_j(y)\,dy}{P_{2j,k}(W)}
 \le C\,1248^{2l}b^{-6}\,768\,\mathbb E_{2j,k,W}E
 \le \frac{C_r\,1248^{2l}}{\beta b^2}.
$$

Only $k=\pm1$ can contribute to the charged first derivative. Index zero still allows different vacuum and first-coefficient means. The log bound permits growth of $P_{2j,k}/Z_0$ with cutoff. Normalized retained C14 and C18 estimates remain open.

## Executed checks

```sh
base=8df77dd2545b8dd2a37a0cc63685adc439a09f75
rev=c9dacb18898c6993c034909f3ce3bc4a09be67b7
sub=n1/research/overlap_adjoint_20261205
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_overlap_{coarse_index,conditional_increments,prescribed_pressure}_dec13.py "$sub"/check_nonabelian_center_index.py
do
  git show "$rev:$file" | python3 -I -B - || exit 1
done
```

Whitespace passed. The first three programs passed **66,280**, **41,671** and **49,312** assertions. The fourth passed 24 direction orders, six orientations, gap and twelve-round threshold tests and 16 center assignments on a noncommuting strip.

Independently, direct rational quaternion products on $6^4$ gave **43,060** checks with 5,223 noncommuting outgoing pairs, 1,728 crossings and 216 internal thermal wraps. Exact spin matrices with nonnormal shifts passed **112** checks. Rational polynomial pair variances passed **2,675** checks including 305 charged fibers missing their leading mass and 75 neutral derivatives with distinct conditional means. These finite tests cover algebra and geometry. I ran no interacting simulation or Lean build.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
