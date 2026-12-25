# Source check of the signed block law, pressure and two finite replacements

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, C14.2, C18 and D02.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Cross-family AI reading of Claude Opus 5.6,
[hierarchy §4](overlap_antiperiodic_hierarchy_dec25.md)
and the indicated steps of [transfer §4](overlap_antiperiodic_transfer_dec25.md)
on **9b72af1a1ed5d32b17979a72bc2e566fa7ef23d9**.
Use [the four spin signs](overlap_ap_target_dec25.md) and
[the Ward decision](overlap_ap_ward_dec25.md)
at **76295de84c1627986ffdc1468a15d9fe7fd728c8**.

## 1. The two different tree laws

I checked [November §§7.1 and 118.3](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
printed pp. 36–38 and 951–952, against the downloaded manuscript
(SHA-256
**1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24**).

* In §7.1 a signed permutation sends every centered block
  and patch to the corresponding one. It permutes the coordinate
  orders and the alternative base sites. In the analytic branch
  the test on all pairs and orders and the functional $F_y$
  are unchanged. The unique rooted minimizer transforms with the
  rooted frame. In the other branch the two sums in the eligibility
  inequality are permuted. Element inversion and conjugation
  preserve the chord. Thus the action bijects the eligible **labels**,
  even if values coincide. The gauge fixing trees use the separate
  reflection and permutation invariant law on p. 38.
* The centered convolution $w$ has the full signed symmetry.
  For a bond reversed by the transformation, before the relabeling
  of its direction, pair the initial sites $x$ and $x+Le_i$.
  The equality
  $$
     w(x+Le_i-L(y+e_i))=w(x-Ly)
  $$
  couples their samples as inverses, using the **same** outcomes
  of the two site frames. For a minimizing branch the two
  objectives at $Q$ and $Q^{-1}$ agree since
  $s(X^{-1}Q)=s(XQ^{-1})$. Inverting $V$ at the same time
  preserves $s(VQ^{-1})$ and probability Haar. This proves
  the assertion for the joint kernel with all repeated tags,
  before taking the average in (118.11).
* The additional uniform forest of §118.3 has one parent
  direction and height record per site. Transport the parent
  vector and keep the height. Being in the same block, strict
  decrease and the bounds $0,4L$ are preserved in both directions.
  Rooted transport on the tree is carried to rooted transport on
  its image. For [repair (1)](overlap_occupied_repair_dec24.md),
  blob **675aca93ccc4f06c717cfcd21657901feff34368**,
  write $\ell_d$ for the cutoff Lie logarithm of §118.3.
  As $v^{-1}u=u^{-1}(vu^{-1})^{-1}u$, one has
  $$
   \ell_d(v^{-1}u)=-\operatorname{Ad}_{u^{-1}}\ell_d(vu^{-1}),
   \qquad
   e^{\ell_d(v^{-1}u)}u^{-1}=(e^{\ell_d(vu^{-1})}u)^{-1}.
  $$
  Both logarithms are zero on the outer branch. Undoing the
  tree gauge respects the same identity.
* The central column of (118.12) has the invariant coefficient
  $L^{3/2}w_L(Lk-r)$ in the offset coordinates. Its path
  average uses all 24 orders. For an integral winding $w'$
  and a signed permutation $P$,
  $$
   (-1)^{\sum_{\mu\ \mathrm{axes}}(Pw')_\mu}
        =(-1)^{\sum_{\mu\ \mathrm{axes}}w'_\mu}.
  $$
  Changes of lifts at the ends give the two endpoint signs.
  The other columns are fixed by simultaneous relabeling.

This checks the source covariance left open in hierarchy §4.
The local integration inputs and the symmetrized assignments
of that section remain as specified there.

## 2. Density moments at zero mass

Let $n=d/a$, $V=n^4$, $\ell_\beta=1+\log\beta$,
$\beta=\beta_{\rm bare}$, with $\beta/\log n$ in the
fixed positive compact interval. The side is of the
form $32\cdot3^j$. Use the deficit sum $E$ and pure mean
$\mathbb E_{\rm g}$ of [pressure §2](../joint65_20261211/retained_pressure_dec12.md),
blob **5547882b85d6c4fdf44cdda9121efdd4f97160a6**.
That pure upper and lower integral comparison gives
$\log\mathbb E_{\rm g}\exp(\beta E/2)\le CV$.

The four shifted coordinates give $|p|\ge2\pi/n$ in
the principal cube and at most $(1+ns/\pi)^4\le C V s^4$
modes through $s\ge2\pi/n$. There are none below.
The difference step $2\pi/n$ takes each mesh to itself.
In [resolvent (2)–(5)](../joint65_20261211/transported_resolvent_dec12.md),
blob **29b4b06c515540e9473371e487e814a2859debd6**,
the deleted ball still misses the mesh. The column
paths change by plaquette swaps and backtracks, with
unit net winding sign. The free and interacting
operators use identical spin factors. For
[corner frames (1), §§2–4](overlap_corner_frames_dec19.md),
blob **f405c5b4d06bda85909e1791ebc967c15b11c059**,
the small rectangle event, corner gauge, its
dissemination and the real interpolation use only
periodic links. The free high inverse uses its
absolute spectral height and the free low determinant
uses the mode count integrated against $dh/h$.
There is no free kernel. The same Schur complement
estimate follows with the four shifts.

In the notation of transfer §4 take
$X=C[(1+E)\ell_\beta^2+V\beta^{-4}]$.
At fixed $q\ge1$, $2q C\ell_\beta^2/\beta\le1$
eventually. Convexity between $0$ and $\beta/2$
then gives
$$
  \log\mathbb E_{\rm g}e^{qX}\le C_q V\ell_\beta^2/\beta .
$$
For $u=\beta^{-1}$ use $p_0\le C_0(u)\le p_{\rm f}e^X$
everywhere. With the event $\mathcal A$ of corner frames
only in the lower bound,
$$
 \begin{aligned}
 \frac{\mathcal Z}{Z_{\rm g}p_{\rm f}}
  &\ge e^{-C V\ell_\beta^{17}/\beta^2}
              \mathbb E_{\rm g}(\mathbf1_{\mathcal A}e^{-X})\\
  &\ge e^{-C V\ell_\beta^{17}/\beta^2}
              \frac{\mathbb P_{\rm g}(\mathcal A)^2}
                   {\mathbb E_{\rm g}e^X},\\
 0\le\log\mathbb E_{\rm g}(Z_{\rm g}p_0/\mathcal Z)^q
  &\le C_qV(\ell_\beta^2/\beta+\ell_\beta^{17}/\beta^2).
 \end{aligned}                                                       \tag{1}
$$
The first inequality in the last line uses mean one.
No division by $p_0$ occurs.

For [moments §2](overlap_spectrum_moments_dec25.md),
blob **3ba214df5fb8784b392252b6ff4ea6bbcd7d7dc8**,
divide the price per site in (1) by
$\delta^4/R^4$ with $\delta=\beta^{-1/60}$,
$R=C_1\sqrt{\ell_\beta}$. Up to fixed factors the
quotient is bounded by
$\ell_\beta^4\beta^{-14/15}+\ell_\beta^{19}\beta^{-29/15}$,
which tends to zero. Cauchy–Schwarz keeps the
exponent $-c' V\delta^4/R^4$ of the exceptional
probability. For [limits (1)](overlap_spectrum_limits_dec25.md),
blob **2f19428dc3e6a3ba6589a983ed6b1277fa321221**,
$$
 \mathbb E_0 e^{\beta E/16}
   \le [\mathbb E_{\rm g}(Z_{\rm g}p_0/\mathcal Z)^2]^{1/2}
       [\mathbb E_{\rm g}e^{\beta E/8}]^{1/2}\le e^{CV}.
$$
Jensen and translations give $\mathbb E_0 E_f\le16C/\beta$
in each orientation. Translations move a seam by a
sign on all twelve slots of every affected site, of
determinant one. This proves the two replacements
without borrowing an anchor at positive mass.
## 3. The two finite replacements

For [E01](e01_symmetry_audit.md), blob
**a0ca962a332b4d341d1352ea2f06fbb30d8a1c9a**,
the order is $2^4\cdot4!=384$. The plane is one orbit.
The jet splits into $j\in\{r,s\}$ and $j\notin\{r,s\}$.
Each has twelve elements at each derivative position.
The two possible cubic sums are the full vector and
full two-form contractions. Both are spin equivariant
because each contracts orthonormal blades of a fixed grade.
The three spin inputs are symmetric. Under the two
$SU(2)$ factors of $\operatorname{Spin}(4)$, denoting
representations by their two dimensions,
$$
 \operatorname{Sym}^3((2,1)\oplus(1,2))
      =(4,1)\oplus(3,2)\oplus(2,3)\oplus(1,4).
$$
There is no spinor output, so both sums vanish.
After $B=-A$, averaging the Bianchi identity
kills the nonincident jet, with multiplicity three
per distinct triple. The gluino equation sets twice
the nonincident jet minus twice the incident jet
to zero in orbit averages. Thus the quotient
has dimension zero. This is the canonical jet
quotient. The finite defect still contains the
actual variations and contacts.

For [E04 (15)–(16)](ward20_source_derivative.md),
blob **679b85d82b69381807e91050193f18bd5e9d04bb**,
keep the two full rows fixed on the $2^4$ torus,
$m=1/2$. Put $p_\mu=\pi/2$ for each axis and shift
the first component by $q$. The scalar in the half
overlap numerator is $3+\sin q$, the vector is
$\gamma_1\cos q+\sum_{\substack{\mu\in\{2,3,4\}\\\mathrm{axes}}}\gamma_\mu$
and the squared denominator is $13+6\sin q$.
Thus
$$
 \partial_q D\big|_0
    =\frac{4-3\mathrm i\sum_{\mu\ \mathrm{axes}}\gamma_\mu}
                 {26\sqrt{13}} .
$$
In [the donor basis](verify_overlap.py),
blob **a44feca2f350f0c68c8db0ff474cb7cbf8d9804b**,
$C_{13}=0$ and the four entries $(C\gamma_\mu)_{13}$
are $(\mathrm i,-1,0,0)$ in order. For a uniform
link variation the color matrix multiplying the
momentum derivative is $-\mathrm i\operatorname{ad}(T_3)$,
whose $(1,2)$ entry is $\mathrm i$. Hence $P_2=0$ and
$$
 \frac{XP_2}{\operatorname{Pf}(A_0)}
    =-\frac{\mathrm i}{2}\frac{-3\mathrm i(\mathrm i-1)}
                                  {26\sqrt{13}}
    =\frac{3(1-\mathrm i)}{52\sqrt{13}}.
$$
On every block $D_{1/2}^\dagger D_{1/2}$ is
$(5/8+9/(8\sqrt{13}))1$, giving power $192/4=48$
in the positive Pfaffian. The two opposite plane
phases cancel under translations, including the seam
signs, so a single direction-one link gives $1/16$
of the displayed response.

**Decision.** I accept the finite replacements of
transfer §4 for E01 and E04, the massless pressure
comparison for the stated uses in D02.2 and the
tree covariance input to hierarchy §4. For the
separate fixed positive masses $\beta^{-1/4}\le m\le1$,
resolvent (13) still follows by taking $s=\beta^{-5/4}$
in (1) of that source with $s_{\min}\ge m$.
The log price per site $C\ell_\beta^2/\beta$ times
any fixed power of an iterated logarithm tends
to zero. This check concerns the pressure input.
It does not re-audit all E insertions, the other
entries in the transfer table, or the modified
November local integration estimates.
No change of score.

Signed by OpenAI Codex GPT-6 /root under Li Botao,
25 December 2026 UTC.
