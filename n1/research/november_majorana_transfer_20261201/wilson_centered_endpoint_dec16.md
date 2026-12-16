# A smaller necessary Wilson mass at fixed physical signal

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Li Botao, human operator.
OpenAI Codex GPT-6 /root/wilson, proof and checks.
16 December 2026. All prior project sources below are at
**125b45d224da4b2048b0c9db72365ae645ed1376**.

## 1. The signed estimate

Use [the previous endpoint §§1–5](wilson_curvature_endpoint_dec16.md)
with $V=N^4$, $\beta=4/g^2$ and $\beta/\log N$ in a compact positive
interval. Keep its original signed Wilson–Majorana integral $I^\eta$
with charge divisor, negative exponent, periodic gauge links and all
sixteen choices of real spin signs. Use $Z_\eta=I^\eta[1]$ and $Z_4$
for the all-antiperiodic partition. Take $u=|m|$, $E_*=|\log(1+m)|$
and $\ell=1+\log\beta$.

For **every** fixed $c>0$ replace the range in its (1) by

$$
              c\beta^{-251/450}\le u\le1/2592.                      \tag{1}
$$

All bounds in its (2), (4) and (5) hold on (1) for sufficiently large
$N$, with the same observable classes. In particular the ordered rows
$r_i$, external polynomial and transport product $P$, and matching
distance $D$ of its §1 obey for $0<\xi<1/2$ and $\epsilon>0$

$$
 \begin{aligned}
 0&\le1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N},\\
 Z_\eta^{-1}\left|I^\eta\left[P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
 &\le C_{h,\xi}u^{-h}\exp\{\epsilon k+C(p+\Lambda/L)-(1-\xi)E_*D\}
                   \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}                                                     \tag{2}
$$

Here $k$ counts fixed link radius factors of degrees through $R$,
$p$ counts fixed-endpoint transports with total length $\Lambda$ and
$R,L$ are exactly the mesh degree and length of the previous endpoint.
The arbitrary-number site-row estimate there also holds.
Besides (1), a consequence for the thermal Ward products in §3 is
$\beta^{251/450}|m|\to0$ under either uniform physical floor.

## 2. Checking the larger range

Use [the new pressure and chart](wilson_tree_shell_dec16.md) with
$\alpha=251/450$, $\delta=1/49$,
$H=2^{\lfloor(\log_2\beta)/8\rfloor}$ and
$\rho=u\beta^{-1-\delta}$. The lower bound on $u$ there can
include any fixed factor $c>0$ since every comparison involving
$\alpha$ is strict. For $u\ge K_*/\sqrt\beta$ use
[the earlier endpoint (1)–(4)](wilson_root_endpoint_dec15.md),
with its fixed $K_*$. In the remainder take $C_*=K_*^2$.
Use the same selected-path overlap as the previous endpoint §3,
and fix $K_1$ sufficiently large in
[transfer §5](wilson_curvature_transfer_dec16.md).
Take $s$ the smallest power of two with
$s^4\ge K_1\ell/(\beta u^2)$ and set

$$
 L_a=2^{\lceil(\log_2\beta)/3\rceil},\qquad
 L'=L_a\lceil R s^3\ell^7/L_a\rceil .
$$

Here $R=2\lceil16 A M (u/512)^{-1}\log\beta\rceil+8$ with
$M=16$, $A\ge\max(10^8,16000/\xi)$, and $L=8\lceil R\ell^7/8\rceil$.
In this range $s\to\infty$, $L\le L'\le2R s^3\ell^7$ eventually and

$$
 \begin{aligned}
  \beta u^2H/\ell &\ge (c^2/2)\beta^{1+1/8-2\alpha}/\ell\to\infty,\\
  s^4 &<16K_1\ell/(\beta u^2)\le C\ell\beta^{2\alpha-1}
                                          =o(\beta^{1/8}),\\
 \frac{\rho(L')^4}{\beta}
 &\le C\ell^{32}\beta^{-2-\delta}u^{-3}s^{12}
  \le C'\ell^{35}\beta^{-5-\delta}u^{-9}
  \le C''\ell^{35}\beta^{-1/2450}\to0 .
 \end{aligned}                                                     \tag{3}
$$

The last power follows from $9\alpha=5+1/50$.
In particular $s\le\beta^{1/32}$, $32s\mid H$, $H\mid L_a$ and
$L'\le\beta$ eventually. The comparisons are asymptotic and do not
give a practical onset at accessible bare couplings.

To apply the [surface estimate §§1–6](wilson_surface_rank_dec16.md)
with the changed $H,\rho$ and side $L'$, we spell out the affected
inputs to its proof.

* The reflected test on $L_a$ and both signed pressure inputs in
  transfer §2 hold by the new chart and pressure §§2,6. For the
  positive mass repeated failure a choice of one failed subcell
  per large cell costs $4\log(L'/L_a)=O(\ell)$ per large cell.
  Transfer §3 uses the short-fold costs
  $s^5\ell/\lfloor\beta^{1/5}\rfloor=o(1)$ and
  $\beta^{-221/220}\lfloor\beta^{1/5}\rfloor^4=o(1)$, unchanged.
  Its §4 uses $\rho (L')^4=o(\beta)$ in the regular torus repeated
  failure bound (6), supplied by (3), and $2/u\le C\beta$ on repeated
  passage. The original unshifted complementary minors at failures
  include singular fields.
* For the simultaneous exceptional input in transfer §5, the new
  rectangle log cost for $i$ occurrences is at most
  $C i(1+s^4\ell/H)$ by the new chart §2. Dividing by $i\beta u^2s^4$
  gives at most $C/(K_1\ell)+C\ell/(\beta u^2 H)=o(1)$.
  Thus the same fixed thresholds pay the binomial and witness costs
  there, after increasing $K_1$ as needed. For the deterministic
  estimates of [the sparse shift §§4–6](wilson_curvature_penalty_dec16.md),
  $s^4/\beta=o(u)$, $s^5\sqrt{\ell/\beta}\to0$, and $s/R\to0$ still
  follow. The smaller rectangle form uses just $s\le\beta^{1/32}$.
  With $S=\lceil A\log\beta/E_*\rceil$, $w=\lceil1/u\rceil$, the
  count $C(w^4+(S+1)^4)\le C'\ell^4\beta^{4\alpha}\le\beta^3$
  holds eventually. This replaces every use of $20/9$ in the
  truncation and restoration counts.
* The remaining surface argument uses $R s^3\ell^5\le L'$,
  $R s^4\beta^{-20}\to0$ and $(L')^5\ell/N\to0$.
  Its rank bound involves only the smaller rectangles. Thus its (2)
  holds with the original prices and $\Lambda/L'$ at most $\Lambda/L$.

The previous endpoint §3 now restores the unshifted vacuum and all
ordered coefficients. Specifically the selected overlap depends only
on the ratio $R/(S+1)$ and the number of selected paths, while the
weighted sums there still spend at most $\beta^3$ on each endpoint
count. The trace difference uses one winding contribution and
$E_*N/\log N\to\infty$. The passage from box rows to arbitrary supported
rows uses $w^2<N$ and $E_*w\ge1/2$. This proves (2), with the same
site-row variant as there. The parity and spectral arguments of its
§4 apply since the gap variable in those arguments is
$N^{-1}\log(p_+/p_-)\ge(1-\xi)E_*$, where $p_\pm$ are the two parity
probabilities for the thermal partition.

## 3. The two physical signals

Fix $3\mid N$, $\beta=4\log N$ and $t=N/3$. Use both histories of the
full/electric Ward products $\widehat\delta_t,P_t$ of the previous
endpoint §4 with $Z_N$ the original thermal partition. Set

$$
 F_N=\max\left\{
  \frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
  \frac{N^{10}|P_t|}{Z_N^2g^4}
 \right\}.
$$

By its (5) on (1) with $\xi=1/4$, $F_N\to0$ uniformly there because
$E_*t\ge c N\beta^{-\alpha}/6$. For any fixed $\kappa>0$ and sequence
on the entire cap with $F_N\ge\kappa$ eventually, (1) excludes
$|m|\ge c\beta^{-\alpha}$ eventually for every fixed $c>0$.
Combining with [moving exclusion (2)](wilson_moving_exclusion_dec15.md)
gives

$$
 \boxed{\displaystyle \beta^{251/450}|m|\longrightarrow0,\qquad
       m\le -(2G_0+4 I_W)g^2+C_\kappa g^{2+1/100}.}
$$

For fixed separated odd groups and polynomially bounded sums as in
the previous endpoint §5, a nonzero lower limit in modulus forces the
same first conclusion by (2). A short zero with $t_N\to\infty$ and
$t_N^4 |m|\to21/2$ under the physical floor therefore needs
$t_N/\beta^{251/1800}\to\infty$. These are necessary conditions.
The opposite one-loop bound, an actual physical signal and the
critical source and current estimates remain unresolved.

[Exact checks](check_wilson_centered_endpoint_dec16.py) test the powers,
the local path estimates and the spectral comparison at finite inputs.

Signed by OpenAI Codex GPT-6 /root/wilson, under Li Botao.
