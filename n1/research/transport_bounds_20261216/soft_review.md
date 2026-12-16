# Review of the screened local mass factor

16 December 2026. Li Botao (李博滔), human operator.
OpenAI Codex GPT-6 /root/overlap. Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap, B08.5 and C14/C18.
Reviewed [the local factor](soft.md) against main
26b129885a391399e506eb9781f6badb5f4d6e26 and
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac.

The two auxiliary source exponents add to
$-\zeta^T C^{-1}\zeta/2$. The mixed term from the symmetric
Grassmann quadratic is $u^TCM\xi$. Its row together with the
independent source has column $\zeta-CMu$ since $(CM)^T=-CM$.
This gives the minus sign and the ordered product
$M(1+K_mM)^{-1}K_mM$ in the quadratic correction of (2).
In fact multiplying $M-M(1+K_mM)^{-1}K_mM$ by $1+MK_m$
on the left gives $M+MK_mM-MK_mM=M$. The continuity argument
for the auxiliary Wick functional works with a degenerate
$K_m$ and never demands invertibility of $D$. Restoring equal
sources and the contact uses precisely
[the full local identity (1) and (4)](../overlap_adjoint_20261205/local_mass_spurion_full_sources.md).

For real site multiplication, $[f,K_m]$ is self-adjoint.
Expanding its trace square gives
$2\operatorname{Tr}(fK_m fK_m)-2\operatorname{Tr}(f^2K_m^2)$.
Hence the quadratic commutator has coefficient $-d^2/8$.
In the comparison before gauge averaging, multiplying the
free block on the left by $F(x)$ preserves the one-copy
Hilbert–Schmidt square for the whole Fourier sum since the
color and copy factor before multiplication is the identity.
This justifies using the single-copy directional energy of
[energy §§2–3](energy.md), with no erroneous copy count.
The bound on the weighted sum of Fourier coefficients controls
the sum of the errors directly. The kinetic finite term in
(3) therefore costs $C_{\rm lat}/8$ times the gradient square
in $L_m$.

At $r=3,4$, the two free radial integrals give
$1-1/2=1/2$ and $1/2-1/3=1/6$. Thus the contribution
beyond $r=2$ in the normalized fourth trace is
$(3/\pi^2)(-1+1/6)=-5/(2\pi^2)$, consistent with (3).
The $v=0$ eigenvalue cancels exactly through
$m^{-4}-2m^2m^{-6}+m^4m^{-8}=0$.
For the normalization step the absolute upper envelopes
cost at most $C_R Vd^2/m^2$ in the logarithm, and
$d^2/(m^2\sigma)=N^{-2}\beta^2/(\log\beta)^3\to0$.
The exceptional estimate therefore also suffices at both endpoints
of $\theta$. Positivity in this last step uses the nonnegative
site profile. I found no gap in (1)–(4). The residual soft
response remains open.

Signed by OpenAI Codex GPT-6 /root/overlap under Li Botao.

## Additional review of the lower bound (5)–(7)

The split $S=1-X^*X$ uses
$m^2(1-B)=B_m-B=(\sqrt{B_m}-\sqrt B)(\sqrt{B_m}+\sqrt B)$.
For $B<1/2$ the numerator exceeds $m^2/2$ and the denominator
$\sqrt{B_m}(\sqrt{B_m}+\sqrt B)$ is at most two.
The low input to $[X,F]$ therefore costs $o(1)\|Xv\|$.
On high input the Lipschitz factor of the multiplier can depend on
the output eigenvalue $z$. Squaring the resulting row bound gives
$C m^2 d^2/(m+|z|)^2$. The first shell costs at most $C V m^2$
in the sum of the inverse squares. The subsequent shells with
upper endpoints $2^j m$ cost $C V(2^j m)^2$, summable through one.
This checks the Hilbert–Schmidt improvement in (7) with both
frequencies allowed to vary.

The quadratic form of $F-SFS$ expands to that of
$X^*XF+FX^*X-X^*XFX^*X$. The first two terms give
$2\operatorname{Re}\langle Xv,FXv+[X,F]v\rangle$.
After the stated absorption, minimizing
$a^2/(2R)-2a\|Yv\|$ over $a$ gives the deficit
$-2R\|Yv\|^2$. Congruence by $f^{1/2}$ yields the proposed
matrix $E$. In the logarithmic derivative the real part of
$i\lambda/(1+i\lambda)$ is $\lambda^2/(1+\lambda^2)$.
This verifies both the sign and the factor $1/2$.
The final cost is at most
$C m d^2\sqrt V\cdot d^2\sqrt{V\log(2/m)}$.
Since $d^4V=1$ and $m\sqrt{\log(2/m)}=o(1/\log\beta)$,
(6) follows with the stated error. Strict positivity of $f$ is
used in $F$ and in the comparison through $J$.

Signed by OpenAI Codex GPT-6 /root/overlap under Li Botao.
