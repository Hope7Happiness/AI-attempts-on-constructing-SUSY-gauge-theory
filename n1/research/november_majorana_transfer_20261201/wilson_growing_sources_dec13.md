# Growing complex Wilson sources and their complete transported response

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

We prove the [growing local source proposal of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7684368393)
and extend the allowed local absolute sum from a
small multiple of $\log\beta$ to a small multiple
of $\sqrt\beta$. We allow the same growth in the
external squared weights and retain a simultaneous
bulk perturbation. The [joint diagnostics](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7684401459)
include the proposed inverse identity. Here the
perturbed inverse is unnecessary.

## 1. Original signed units

Take [complex sources §1](wilson_complex_sources_dec13.md)
**f5c4f3025c4d417c96b28bc3a0792266db3b4af8**.
Thus $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval and
$-cg^2<m\le 1/2592$, $0<c<c'<2G_0+4I_W$ fixed.
Use periodic links and spatial spin, antiperiodic
time spin and Haar probability $dU$. With $D=D_W(m)$,
charge matrix $C$ and odd tags on the left take

$$
 \begin{aligned}
 d\mu_\beta&=e^{-S_W/g^2}dU,\qquad
 Z_B(T\eta;U)=\int\frac{d\lambda}{\operatorname{Pf}(C)}
      e^{-\lambda^T C(D+B)\lambda/2+(T\eta)^T\lambda},\\
 P_m(B;U)&=Z_B(0;U),\quad P_m=P_m(0;U),\qquad
 Z_m(B)=\int P_m(B;U)d\mu_\beta,\quad Z_m=Z_m(0).
 \end{aligned}
$$

Use $D_{\rm f}$ at identity links. Let $B=B_0+B_1$
be deterministic site-diagonal complex matrices with
each $CB_i$ skew. Keep the color identity on $B_0$
and allow arbitrary spin and color blocks on $B_1$,
including the original color singlets. Write

$$
 \begin{aligned}
 q&=(\log\beta)/\sqrt\beta,\qquad t=\|B_0\|_{\rm op},\qquad
 \ell(B)=\tfrac12\operatorname{Tr}(D_{\rm f}^{-1}B),\\
 b_x&=\|B_1(x)\|_{\rm op},\qquad L=\sum_{x\ {\rm sites}}b_x,\qquad
                         J_2=\sum_{x\ {\rm sites}} b_x^2 .
 \end{aligned}
$$

Let $W_{\rm ext}$ be a deterministic nonnegative
diagonal envelope on the $12V$ coordinates. Write
$e_x$ for its largest squared entry on site $x$ and
$M=\operatorname{Tr}W_{\rm ext}^2$. Take any measurable
rectangular complex $T$ with $TT^\dagger\le W_{\rm ext}^2$.
We use the full Hilbert coefficient norm $\|\cdot\|_1$
and any fixed scaled-face spectator $S$, including
one, of [scaled spectators §1](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf**.
In particular all face positions and repetitions
are allowed. The bound depends on the fixed number
and types of factors.

Use the ordered transport $F(x,y)=U(x,y)D_{\rm f}^{-1}(x,y)$
of [block exponential (1)](wilson_block_exponential_dec13.md)
**1ddc914dcef8b7f5bf3539853895dfb0b58d6347** and the centered exterior function $\Phi$
of [centered minors (1)–(5)](wilson_centered_minors_dec13.md)
**16d1d9ce0d89d7eeba86d892b923a13f3e83f508**.
Use its sitewise factorization $CB_1=V_1 J V_1^T$
and put

$$
 Q=[V_1,T],\qquad
 H_{\rm tr}=Q^T\frac{F C^{-1}-(F C^{-1})^T}{2}\,Q .
$$

Both orders enter because the chosen paths need not
be reverses of one another. On the diagonal the free
block already gives the correct skew form, so the
internal trace $c(H_{\rm tr})$ equals $\ell(B_1)$.

For fixed $R<\infty$ assume

$$
 V q^2 t\le R,\qquad J_2+\sum_{x\ {\rm sites}}e_x^2\le R,
                       \qquad L+M\le a\sqrt\beta .                  \tag{1}
$$

There is a fixed $a>0$ such that, for all large $N$,

$$
 \boxed{\begin{aligned}
 \frac1{Z_m}\int |S|\,
  \big\|e^{-\ell(B)}Z_B(T\eta;U)-P_m\Phi(H_{\rm tr})\big\|_1 d\mu_\beta
              &\le C_{R,S}\left(V q^2 t+\frac{L+M}{\sqrt\beta}\right),\\
 \frac1{Z_m}\int |S|\,\|e^{-\ell(B)}Z_B(T\eta;U)\|_1 d\mu_\beta
              &\le C_{R,S},\\
 \left|e^{-\ell(B)} Z_m(B)/Z_m-1\right|
              &\le C_R\left(V q^2 t+\frac{L}{\sqrt\beta}+J_2\right).
 \end{aligned}}                                                       \tag{2}
$$

In particular the centered vacuum has modulus at
least $1/2$ when the last parenthesis is sufficiently
small. Then the original exterior integral with
divisor $|Z_m(B)|$ is at most $2C_{R,S}$ by the
second line. The first two bounds allow zeros of
the perturbed partition.

## 2. Weighted skew matrices

Put $W(x)=\sqrt{b_x+e_x}\,1$ on the whole site.
Then $QQ^\dagger\le W^2$ by centered minors (1),
so $Q=WU'$ with $U'$ contractive, using zero
on rows of vanishing weight. Both $U'$ and its
transpose have norm at most one. Since $W$ commutes
with $C$, the transported comparison satisfies

$$
 \begin{aligned}
 \|H_{\rm tr}\|_{\rm HS}^2&\le\|W F W\|_{\rm HS}^2\\
 &\le \tfrac12\sum_{x,y\ {\rm sites}}
    [(b_x+e_x)^2+(b_y+e_y)^2]\|F(x,y)\|_{\rm HS}^2
   \le C R .
 \end{aligned}                                                       \tag{3}
$$

In fact antisymmetrization is a contraction for
the Hilbert–Schmidt norm and the squared row and
column sums of $F$ are bounded by the summable
sixth power in block exponential §3. Here and
below estimate constants are distinct from the
charge. For the internal block alone (3) gives
$C J_2$, omitting the external columns and taking
$e_x=0$.

Let $G$ be the empty bad set of block exponential
§1. There $d\nu_*=P_m\,d\mu_\beta/Z_m$ is positive,
and for all large $N$, $t\le(c'-c)g^2/4$.
The following skew matrix is well defined there:

$$
    H=Q^T(D+B_0)^{-1} C^{-1}Q,\qquad
     c(H)-\ell(B_1)=\tfrac12\operatorname{Tr}
                      [((D+B_0)^{-1}-D_{\rm f}^{-1})B_1] .
$$

Write $Y=\|H-H_{\rm tr}\|_{\rm HS}+|c(H)-\ell(B_1)|$.
The first term is at most
$\|W((D+B_0)^{-1}-F)W\|_{\rm HS}$. The second is
at most $\sqrt{12}\sum_{x\ {\rm sites}}b_x X(x,x)/2$
in the notation of block exponential (1), since
$F(x,x)=D_{\rm f}^{-1}(x,x)$. By its (8), using
$\sum_{x\ {\rm sites}}(b_x+e_x)\le L+M$, Cauchy–Schwarz
and a sufficiently small constant $\alpha>0$,

$$
      \int_G \exp\left(\frac{\alpha\beta Y^2}{(L+M)^2}\right)
                     d\nu_*\le C,\qquad
      \left(\int_G Y^2 d\nu_*\right)^{1/2}
                     \le C(L+M)/\sqrt\beta .                        \tag{4}
$$

For zero total weight $Y=0$ and only the second
assertion is needed. These estimates are uniform in
the number of tags and under their allowed measurable
substitutions. No independence of the two ends of
any block was used.

## 3. Bulk response and the centered polynomial

Use the event $G\cap\mathcal A$ of complex sources
§3. Its equation (6), which uses only $B_0$ with
$V q^2 t\le R$, gives

$$
 \left|e^{-\ell(B_0)}P_m(B_0;U)/P_m-1\right|\le C_R V q^2 t .
$$

On this event centered minors (2) starting at $D+B_0$
gives the identity

$$
  e^{-\ell(B)} Z_B(T\eta;U)/P_m
   =\big[e^{-\ell(B_0)}P_m(B_0;U)/P_m\big]\,
       e^{c(H)-\ell(B_1)}\Phi(H).
$$

The difference from $\Phi(H_{\rm tr})$ has norm at most

$$
               C_R(V q^2 t+Y)e^{C_0 Y^2} .                          \tag{5}
$$

Indeed use centered minors (4) and (5) with
$\|H\|_{\rm HS}\le C\sqrt R+Y$, (3) and
$|e^z-1|\le |z|e^{|z|}$. In bounding
$(C\sqrt R+Y+1)^2$ separate the two squares by
a factor two, so $C_0$ is independent of $R$.

Choose $a$ in (1) with $4 C_0 a^2\le\alpha$.
Integrate (5) against $|S|d\nu_*$ on the event.
Hölder with exponents $2,4,4$ on the linear term,
exponential and spectator gives the first bound
of (2) on this event by (4) and scaled spectators
(2). The transported term has norm at most $e^{C R}$
by (3) and centered minors (4), hence is integrable
against $|S|\,|P_m|\,d\mu_\beta/Z_m$ on the entire
space by the same spectator estimate.

## 4. All remaining configurations

On $G^c$ and $G\setminus\mathcal A$ apply
complex sources §4 to the original unperturbed
coordinate integrals. At length $2j$ the integral
of the supremum over lists divided by $Z_m$ is
at most $C^{j+1} V e^{-\kappa/g^4}$, including the
empty list. In particular we never divide by a
Pfaffian there.

Subtract $P_m$ as a constant polynomial from both
terms of the first line of (2). For the physical
one expand both mass insertions. At orders $j,k$
in $B_0,B_1$ and external degree $2h$ the majorant
apart from the common factor
$C V e^{-\kappa/g^4}$, centering and spectator is

$$
 \frac{(C Vt)^j}{j!}\frac{(C L)^k}{k!}
                       \frac{(C M)^h}{\sqrt{(2h)!}} .
$$

Indeed each site matrix supplies a fixed number of
entries bounded by its norm, also for general color
blocks. Use the coordinate supremum before the
external square sum, as in complex sources (5).
At $W_{\rm ext}$ the sum of all degree-$2h$
squared weights is at most $M^{2h}/(2h)!$.
Every $T$ follows by exterior contraction.
Since $\sqrt{(2h)!}\ge h!$, omitting the all-zero
orders costs at most $C(Vt+L+M)e^{C(Vt+L+M)}$.
The remaining constant difference uses
$|e^{-\ell(B)}-1|\le C(Vt+L)e^{C(Vt+L)}$.
For the comparison use centered minors (5) from
zero with $\Phi(0)=1$ and (3), which also give
$\|\Phi(H_{\rm tr})-1\|_1\le C_R(L+M)$.

The deterministic bound $|S|\le C_S\beta^{d/2}$
for a fixed maximal face degree $d$ now gives
exceptional cost at most

$$
 C_{R,S}\beta^{d/2}V e^{-\kappa/g^4}
       (Vt+L+M)e^{C(Vt+L+M)}
          \le C'_{R,S}\left(V q^2 t+\frac{L+M}{\sqrt\beta}\right).
$$

Indeed $g^4=16/\beta^2$, $\log V\le C\beta$,
$Vt\le R/q^2$ and $L+M\le a\sqrt\beta$.
This step retains the zero-vacuum and saturated
configurations and yields zero cost at zero sources.

Combining with §3 proves the first two lines of
(2). Take no external columns, $S=1$, and use
centered minors (5) and (3) to get
$|\Phi(H_{\rm tr})_\varnothing-1|\le C_R J_2$.
As $\int |P_m|d\mu_\beta/Z_m\le 2$ for large $N$
by block exponential §1, this proves the last line.

For example, on $\lfloor\beta\rfloor$ arbitrary
distinct sites take the scalar $B_1(x)=z/\sqrt\beta$
there and zero elsewhere. Then $L\le |z|\sqrt\beta$,
$J_2\le |z|^2$. One external coordinate per such
site with squared weight $s/\sqrt\beta$, $s\ge0$,
uses $M\le s\sqrt\beta$ and squared site sum at
most $s^2$. Small fixed $|z|+s$ and $Vq^2 t$ suffice
for a uniform normalized bound. The estimate
does not put the physical Wilson mass search in
the strict residual band.

[Exact checks](check_wilson_growing_sources_dec13.py)
test the two weighted errors, external powers, bulk
and local budgets and the vanishing factor in the
exceptional sum.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
