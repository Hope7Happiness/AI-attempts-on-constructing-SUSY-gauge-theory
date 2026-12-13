# Technical review of Wilson winding at the residual edge

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(6) and the real-center normalized comparisons. No blocking, major or minor error found.** I use exterior restoration as an explicit input under separate review. The common annulus concerns the shifted operator. The unshifted comparison includes singular configurations.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `e5ee1838c405d909faaca2b7bbe1d19eccd61a8a` | `ec67403df117d096e0056082352993438bd7087d` |
| Direct parent | `7efabc8662d27c0da529a20ea65fe548fc796686` | `724e5e357b176839b9fb1b77395adce7ab4479b1` |
| [Reviewed proof commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/be701412769ae0cdfe982778ccf561abfa936d68) | `be701412769ae0cdfe982778ccf561abfa936d68` | `8eb3de5666bbd6bee70268021e9d4f6e52cc2d95` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_residual_winding_dec13.md` | `fce50a0781c00b6744b5cc14fec820e9b6c51dbe` |
| `check_wilson_residual_winding_dec13.py` | `c1b0077e1908ea29f57cf31e0b36a873944e2ac4` |
| `wilson_defect_exterior_dec13.md` | `0c714bb29691da2bb622e73988fe60d271efcd0e` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` |
| `wilson_exterior_edge_dec13.md` | `f3d78af4382a42ef9dcbe48d0dbc83b989024a2d` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |

All four pinned local references in the proof and the eleven pinned local Markdown references in the four suppliers match both the parent and reviewed trees. The direct diff adds only the proof and its checker.

## Common closed annulus

Use the periodic gauge torus of side $N$ with product Haar $dU$, $d\mu_{\rm g}=e^{-S_W/g^2}dU$ and $\beta=4/g^2$ in the fixed positive window for $\beta/\log N$. Keep $0<c<c'<\alpha_*$ fixed below the Wilson one-loop coefficient, with the residual parameter $\rho$ and real mass $m\le m_1=\min(1/2592,1/(24\rho))$. Write

$$
 b=m+cg^2>0,\quad a=\log(1+b),\quad q=e^{-aN},\quad
 d=(c'-c)g^2,\quad D=2/d,\quad |z-m|\le d/4,\quad N^3q\le1/1000 .
$$

On the event $\Omega_S$ of exact bad set $S$, use the same projection $P_S$ onto its $n_S$ sites and the same shift $h_0P_S$, $h_0=c'g^2$, for every sign and every mass. The boxes are unchanged under flat scalar seam phases. Write $G=\Omega_\varnothing$. At a real spin sign choice $\nu$, the vacuum is $p_{\nu,S}(z)=\operatorname{Pf}(-C[D_W^\nu(z)+h_0P_S])/\operatorname{Pf}(C)$ for the original charge $C$, and $p_\nu(z)=p_{\nu,\varnothing}(z)$.

For a single changed axis take $M(w)$ with forward seam factor $w$ and inverse backward factor. For $q\le|w|\le q^{-1}$ a diagonal similarity distributes the modulus by factors $e^{\pm(\log|w|)/N}$. The remaining seam phase is unitary. The two hops use complementary orthogonal spin projections, hence their perturbation has norm at most $e^a-1=b$. The mass displacement costs at most $d/4$. This fits residual inverse (1) including both circles, uniformly in the stated mass disk. The similarity commutes with $P_S$. The original rational inverse is holomorphic on a neighborhood of the closed annulus at each fixed field and mass. The modulus-dependent similarity is used only in estimates.

## Reciprocal polynomial and sign choice in (3)

The complex mass and site shift are unchanged by transpose. Thus $M(w)^TC=CM(w^{-1})$, with all unchanged axes carrying real signs. Each seam coefficient has rank at most $2\cdot3N^3=6N^3$ by its spin projection and color multiplicity. Multilinearity in columns gives that Laurent degree bound for $\det M(w)$ in both directions. Multiplying by $w^l$ for actual Laurent degree $l$ gives a polynomial of degree $2l$ with nonzero constant. Reciprocity pairs roots $u,1/u$ outside the closed annulus. Each inner root satisfies $|u|<q$. Degree zero gives the empty product.

At opposite real seam signs $\eta,\xi$, the square of the shifted Pfaffian ratio is the product of $[(1-u)/(1+u)]^2$ over the inner roots or its inverse. General complex seam factors enter only the determinant. For the indicated unsquared product the sum of the power-series logarithms has modulus at most

$$
 6N^3\log\frac{1+q}{1-q}\le24N^3q .
$$

Thus one square root is within $e^{24N^3q}-1\le24N^3q/(1-24N^3q)\le48N^3q$ of one. The other is the negative of that root. The two closed disks about $1,-1$ are disjoint since $48N^3q\le 48/1000$. The ratio of the actual Pfaffians is a continuous nonzero function of $z$ on the connected mass disk. At its real center both shifted Pfaffians are positive by defect cost. Hence the ratio stays in the disk about one everywhere, without requiring a labeling of roots across masses. The same applies to the reverse ratio. Up to four sign changes cost at most $(1+48/1000)^4<2$ in modulus.

## Shift removal in the vacuum

For the restoration parameter $|t|\le2$ use the compressed determinant $\Delta(w,t)=\det_{\operatorname{ran}P_S}(1-t h_0P_SM(w)^{-1}P_S)$. The similarity above restricts to a similarity on the projected space. By residual inverse (2) on the transformed inverse the log modulus is bounded above by $2h_0 C_1' n_S$, including the zero case by the determinant bound. Thus $|\Delta|\le e^M$ with $M=C_1g n_S$, enlarging $C_1$ to include the one-sided trace costs of exterior restoration. No bound on the condition number of the similarity is needed.

Cauchy on the outer circle for positive powers and inner circle for negative powers bounds the Laurent coefficient of order $j\ne0$ by $q^{|j|}e^M$. Subtracting at $w=\pm1$ keeps only the odd indices. Hence

$$
 |\Delta(1,t)-\Delta(-1,t)|\le\frac{4q e^M}{1-q^2}
                              \le\frac{4q e^M}{1-q}.
$$

Write $\Delta_\nu(t)$ for the corresponding sign value and, in the restoration argument only, $p_\nu(t)$ for the vacuum at mass $z$ with remaining shift $(1-t)h_0P_S$. In particular $p_\nu(0)=p_{\nu,S}(z)\ne0$. Determinant compression gives $p_\nu(t)^2=p_\nu(0)^2\Delta_\nu(t)$. Using (3),

$$
 \begin{aligned}
 \frac{|p_\eta(t)^2-p_\xi(t)^2|}{|p_\xi(0)|^2}
 &\le \left[(2+48N^3q)48N^3q+\frac{4q}{1-q}\right] e^M\\
 &\le104N^3q e^M .
 \end{aligned}
$$

This proves (5). The sum at zero has modulus at least $(2-48N^3q)|p_\xi(0)|$. For $\Gamma(t)=(p_\eta(t)+p_\xi(t))/(p_\eta(0)+p_\xi(0))$, therefore,

$$
 \Gamma(0)=1,\qquad |\Gamma(t)|\le 2e^{M/2},\qquad
 |\Gamma(t)(p_\eta(t)-p_\xi(t))|
 \le 104N^3q e^M |p_\xi(0)| .
$$

Exterior restoration (2) with one divisor and log bound $\log2+M/2$ gives a vacuum difference at $t=1$ bounded by $832N^3q e^{5M/2}|p_\xi(0)|$. It preserves the first power of $q$ even if the sum or one of the restored Pfaffians vanishes.

## Common frames and the resolvent difference in (6)

Use the same $2h$ ordered complex unit rows for both signs, in common frames on the support product, $0\le h\le 6N^4$. In a changed axis write the selected cyclic interval as $0,\ldots,r$ after translation. Its span along this arc is $r\le s\le N-3$ bonds. Put the seam after $r+\lfloor(N-r-1)/2\rfloor$. Both endpoint layers have cyclic distance from the interval at least $\lfloor(N-r-1)/2\rfloor$, and

$$
 2\lfloor(N-r-1)/2\rfloor\ge N-r-2\ge N-s-2 .
$$

Moving the seam in the complement acts by site signs equal to one on support, with determinant one from twelve components at each site. This preserves rows, Berezin orientation and shifts.

Away from zeros of $\Delta_\nu(t)$, write $G_{\nu,t}$ for the contraction, the inverse of the restored Dirac matrix times $C^{-1}$ on the right. Exterior restoration (4) bounds every weighted exterior norm of order $k$ by $Q_\nu D^k$ with $Q_\nu=e^M/|\Delta_\nu(t)|\ge1$. The inverse difference inserts the changed seam hops between two inverses. These hops have norm at most two, with both arguments on the two endpoint layers. For each leg use the real weight $a$ times distance from its input support, measured along this axis. Each bond increment has modulus at most $a$. The unitary site charge commutes with the weights. On compression to the support the two weighted estimates give

$$
 \|G_{\eta,t}-G_{\xi,t}\|_{\rm compressed}
 \le2Q_\eta Q_\xi D^2 e^{-a(N-s-2)} .
$$

The linear interpolation of the two compressed skew matrices is an isometric compression of their direct sum. Splitting the exterior power by the two degrees gives norm at most $Q_\eta Q_\xi D^k$ throughout. The row exterior volume is at most one. For the Wick Pfaffians $W_{\nu,t}$, differentiating the interpolation once leaves $2h-2$ rows in each of $\binom{2h}2$ terms. The remaining Pfaffian is bounded by $(Q_\eta Q_\xi)^{1/2}D^{h-1}$, so

$$
 |W_{\eta,t}-W_{\xi,t}|\le
 2\binom{2h}2 (Q_\eta Q_\xi)^{3/2}D^{h+1}e^{-a(N-s-2)} .
$$

For $h=0$ the Wick difference is zero. Separately $|W_{\eta,t}|\le Q_\eta^{1/2}D^h$.

## Singular fields and restoration at unchanged degree

Let $f(t)$ be the undivided ordered source difference. With the rows fixed it is polynomial, and wherever the contractions exist it equals
$(p_\eta(t)-p_\xi(t))W_{\eta,t}+p_\xi(t)(W_{\eta,t}-W_{\xi,t})$.
The multiplier $B(t)=\Gamma(t)\Delta_\eta(t)^2\Delta_\xi(t)^2$ has $B(0)=1$ and $|B|\le2 e^{5M}$. For its two terms use respectively

$$
 \begin{aligned}
 |\Delta_\eta\Delta_\xi|^2 Q_\eta^{1/2}
 &=e^{M/2}|\Delta_\eta|^{3/2}|\Delta_\xi|^2\le e^{4M},\\
 |\Delta_\eta\Delta_\xi|^2 (Q_\eta Q_\xi)^{3/2}
 &=e^{3M}|\Delta_\eta\Delta_\xi|^{1/2}\le e^{4M}.
 \end{aligned}
$$

The vacuum product estimate and $|\Gamma p_\xi(t)|\le2e^M|p_\xi(0)|$ suffice for the claimed $e^{6M}$ bound. The remaining exceptional $t$ form a finite set since $\Delta_\nu(0)=1$. Polynomial continuity extends the bound there. Applying exterior restoration (2) with log bound $\log2+5M$ costs at most $8e^{15M}$, so the combined exponential is bounded by $e^{21M}$ up to a fixed factor independent of $h$. There is no division at a zero of the multiplier.

As an endpoint check take identity links and $m=z=0$. Every box is bad by its constant trial field. The periodic Dirac matrix has exactly twelve constant zero modes, while changing one spin sign removes the zero momentum. Thus the periodic $\Delta_\nu(t)$ has a zero of order twelve at $t=1$. Inserting the twelve coordinate rows at one site can saturate the periodic kernel. Their restriction to an orthonormal constant basis has determinant of modulus $(N^4)^{-6}$ and the complementary Pfaffian is nonzero. This verifies the need to restore the undivided coefficient even when its vacuum is zero.

## Integration, real normalization and replay

The pointwise estimates hold uniformly in the lists. Telescoping at most four changes compares every intermediate shifted vacuum to the last by a factor below two. On $G$ the exponential equals one. On nonempty sectors defect cost (1) with fixed $A\ge21C_1$ absorbs it against $\int_G|p_\xi(z)|\,d\mu_{\rm g}$. This proves (1) and (2) with the full distance factor. At real mass let $Z_\nu=\int p_\nu(m)\,d\mu_{\rm g}$ in the original notation. Defect cost (2) gives $Z_\xi\ge(1-\varepsilon)\int_G p_\xi(m)\,d\mu_{\rm g}>0$ with $\varepsilon\to0$. For the original coefficients $J_{2h}^\nu$,

$$
 \frac{J_{2h}^\eta}{Z_\eta}-\frac{J_{2h}^\xi}{Z_\xi}
 =\frac{J_{2h}^\eta-J_{2h}^\xi}{Z_\xi}
 +\frac{Z_\xi-Z_\eta}{Z_\xi}\frac{J_{2h}^\eta}{Z_\eta}.
$$

The second term costs at most $2D^h|Z_\eta-Z_\xi|/Z_\xi$ after the supremum and integration. Bound the numerator by (1). This also gives the normalized vacuum estimate at $h=0$.

The checker passed 225 annulus checks, 1,872 division checks and 10,504 arc checks. Its real examples of reciprocal factors test algebra. The connected-disk sign selection and the bounds for complex roots are analytic arguments.

```sh
set -eo pipefail
base=e5ee1838c405d909faaca2b7bbe1d19eccd61a8a
rev=be701412769ae0cdfe982778ccf561abfa936d68
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_wilson_residual_winding_dec13.py" | python3 -I -B -
```

```text
Wilson residual winding: 12601 exact checks
```

The comparison does not give a lower bound on odd thermal probabilities or control the normalization by complex partition functions. The support condition uses the chosen interval span in bonds and common seam-free frames on that product.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
