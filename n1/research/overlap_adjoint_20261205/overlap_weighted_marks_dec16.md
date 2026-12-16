# Distinct spectral marks for the whole weighted overlap hierarchy

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. The hierarchy and the mark law

Keep the massless thermal adjoint half overlap $D$,
positive Majorana exponent with charge $C$, smooth collar
$d\mu_\beta$, periodic gauge and spatial spin, antiperiodic
time, $N=32b$, $b=3^i\ge3$, $V=N^4$, $\beta/\log N$ in
a fixed compact positive interval and $x_b=2/(b+1)$.
By [the mass polynomial §2](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27** and
[the untwisted index input](../joint65_20261211/overlap_current_hierarchy_dec12_second.md)
**8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a**
the squared singular values $v_l$ of $D$ count once
per quartet, $3V$ labels in all. For the original
mass argument $u$ put

$$
 \begin{aligned}
 \operatorname{Pf}(C[D+u(1-D)])
    &=\prod_{l\ {\rm quartets}}[v_l+u^2(1-v_l)],\\
 P_{2j}&=[u^{2j}]\int\operatorname{Pf}(C[D+u(1-D)])\,d\mu_\beta,
 \qquad P_0=Z_0.
 \end{aligned}
$$

Use [the joint mark law §1](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850** on gauge
fields and $j$-element sets $S$ of distinct labels,

$$
 d\pi_j(U,S)=\frac{1}{P_{2j}}
           \prod_{l\in S}(1-v_l)\prod_{i\notin S}v_i\,d\mu_\beta .
$$

The measure on sets is counting. The free thermal field
has $0<v_l<1$ for every quartet since the time momentum
has nonzero sine at even $N$. Hence $P_{2j}>0$ by continuity.
With the decreasing weight of
[the screened pair (1)–(7)](overlap_screened_pair_dec16.md)
**3bbc73f30fe14bd68c73f4147922c7fe9e826f87** at
**d1819ed1e56eb9059ad748068fba096aa5dbcc7d**, set

$$
 \chi(z)=\begin{cases}1,&0\le z\le1,\\
         z^{-4}(1+\log z)^2,&z>1,\end{cases}
 \qquad
 M_j=x_b^{2j}\frac{P_{2j}}{P_0}
              \mathbb E_{\pi_j}\prod_{l\in S}\chi(N\sqrt{v_l}).
                                                                    \tag{1}
$$

Thus $M_0=1$. All exact zero quartets must be marked.
Let $k_+,k_-$ be fixed counts of ordered plus and minus
centered line insertions, $k=k_++k_-\ge1$. Use
[the actual ordered measure and tree weight (1)–(5)](overlap_tree_moments_dec15.md)
**7fd558e7fbb2558c5ee66525e2478a86408f71f9**.
In particular $\mu_N$ sums the original undivided
readings of $\lambda^T C P_i\lambda/2-1$ for individual
line projections $P_i$, with $x_b^k/Z_0$ outside the
gauge integral. The minimum tree product $w_N$ uses
$t^4(1+\log(1/t))^2$ on every clipped chord $t$,
including $t=1/N$ at contact.

For odd $k$ the measure is zero. For even $k$,

$$
 \boxed{\displaystyle
  \mu_N(w_N)\le C_k\left[
     \mathbf1_{\{k_+=k_-\}}
        \left(\frac{(1+\log N)^2}{N^2}\right)^{k/2}
      +\sum_{\substack{\max(1,|k_+-k_-|/2)\le j\le k/2\\
                       {\rm mark\ counts}}} M_j\right].}              \tag{2}
$$

The constant is independent of the fine cutoff.
The bound does not posit that the right side is uniformly
bounded. We prove it without discarding the mixed
kernel terms.

## 2. Decomposing the original minor

Use [the mixed sum (1)–(3)](overlap_soft_minors_dec16.md)
**c014c05ed04e5cba4fb18c4f936c62149c9d189c** at
**81172d0b2c9c086726552e0c70bc2ec5cf4c4784**.
At each field write $h_\pm$ for the quaternionic kernel
dimensions by chirality, $h=h_++h_-$. The number of
zero quartets is $h/2$, an integer by the index input.
The selection rule is $k_+-h_+=k_--h_-=m\ge0$, so
$k=h+2m$ is even, $h\ge|k_+-k_-|$. Retain the factor
$p_{\rm red}=\prod_{v_l>0}v_l$.

With $E$ the inclusion of the whole kernel, $D^+$ the
inverse on the complement extended by zero, use
$K=D^+-(1-EE^*)$. Split its plus-from-minus block
into $A$ from $A_{\rm aux}(1/N)$ of the screened
pair (2), and $L$ from $K-A_{\rm aux}(1/N)$.
Both annihilate the minus kernel with image orthogonal
to the plus kernel. For $v_l>0$ put

$$
         a_l=x_b^2\,\frac{1-v_l}{v_l}\chi(N\sqrt{v_l}).
$$

The nonzero squared singular values $s_l$ of $L$ with
quaternionic multiplicity have $x_b^2s_l\le a_l$,
with one possible value per positive quartet.
Indeed the skew block of $K$ on $0<v_l<1$ is a
unitary between the two chiral spaces times
$\sqrt{(1-v_l)/v_l}$ by [matched chiral visibility](terminal_paired_visibility.md)
**a6935f243e4caccd35704daf009ba82e8409b710**.
The rational remainder multiplies this by
$e_{1/(2N)}(v_l)e_{1/N}(v_l)$ whose square is at
most $\chi(N\sqrt{v_l})$. The unit endpoints add zero.

The weighted sum $H$ of squared entries of $A$ in
the mixed sum (3) satisfies

$$
 H\le C\left[\frac{(1+\log N)^2}{N^2}
      +h/2+\sum_{\substack{0<v_l\le1/4\\{\rm quartets}}}
                                    \min(1,a_l)\right].              \tag{3}
$$

Indeed one squared quaternion norm is half its
complex Hilbert–Schmidt square, and screened pair
(7) bounds the full matrix. The summands there
are at most one, their sum above $1/4$ costs the
first term, and each positive term through $1/4$
is at most a constant times $a_l$. This last fact
uses $Nx_b\ge48$. Each zero contributes at most one.

## 3. Keeping the exclusion of a second pole

Write $e_j(a)$ for the elementary symmetric sum
over positive labels with weights $a_l$, and
$\delta_N=(1+\log N)^2/N^2\le1$. For $0\le p\le m$,

$$
 \begin{aligned}
 H^p\,e_{m-p}((x_b^2s_l)_l)
 \le C_k\left[
      \mathbf1_{\{h=0,\ p=m\}}\,\delta_N^m+
      \sum_{\substack{m-p\le j\le m,\ j+h/2>0\\
                       {\rm positive\ mark\ counts}}}
                         e_j(a)\right].                              \tag{4}
 \end{aligned}
$$

To see this, fix the set of $m-p$ distinct positive
labels in the elementary symmetric sum on the left.
Expand the $p$ factors in the majorant (3). Any factor
$\min(1,a_l)$ with a label already present costs at
most one. For any new positive label keep one copy
bounded by $a_l$ and bound the other copies by one.
The result is a product over $j$ distinct labels.
For any resulting set the initial subset has at most
$2^j$ choices, and each of the $p$ slots takes one
of at most $j+2$ types, including the scalar and
kernel terms. Their constants depend only on $k$
since $h\le k$. At $j=h=0$ only $p=m$ and all scalar
terms contribute. This proves (4).

After multiplication by $x_b^h p_{\rm red}$ a set
$I$ of $j$ positive labels gives exactly

$$
 \begin{aligned}
 x_b^h p_{\rm red}\prod_{l\in I}a_l
   &=x_b^{h+2j}
      \prod_{l\in S}[(1-v_l)\chi(N\sqrt{v_l})]
      \prod_{i\notin S}v_i,\\
 S&=I\cup\{l:v_l=0\}.
 \end{aligned}                                                       \tag{5}
$$

No inverse remains at a selected label. In particular
there is a single choice of the forced part of $S$.
Integrate (4) with these factors using the mixed
sum (3) and the ordered multiplicities $k_+!k_-!$.
Dropping the field restriction at fixed total count
$j+h/2$ in (5) is allowed by positivity. Each such
count lies between $|k_+-k_-|/2$ and $k/2$.
The exceptional scalar term at $h=0$ uses the original
vacuum, hence gives $\delta_N^{k/2}$ after division
by $Z_0$. This proves (2).

## 4. Consequence at the original terminal resolution

Take $r=12\cdot32^4$ complex terminal coordinates and
the prescribed transported coisometry $Q_b$.
For $c_b=(1-b^{-1})/2$ the top density is

$$
 T_b=c_b^{r/2}\operatorname{Pf}
            (C[D+(bc_b)^{-1}Q_b^*Q_b]).
$$

Tree moments (2), (4)–(7) now yield

$$
   \frac{1}{Z_0}\int T_b\,d\mu_\beta
      \le C_r\left[1+
          \sum_{\substack{1\le j\le r/4\\{\rm mark\ counts}}}M_j
             \right].                                                \tag{6}
$$

Indeed there are $r/2$ terminal lines. Every nonempty
centered subset term in the expansion with common
factor $[(1+b^{-1})/2]^{r/2}$ is bounded by the
corresponding tree moment times a fixed constant.
The empty term contributes at most one. By
[the terminal coefficient bound](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**
the same right side up to a fixed factor bounds
each ordered terminal word in vacuum units against
any gauge spectator of modulus at most one.
Uniform bounds in (1) through $r/4$ would also make
the contribution of shortest chord at most $\rho$
to the positive square-root comparison of tree
moments (2) at most $C_r/\sqrt{1+\log(1/\rho)}$
for $0<\rho<1/2$ and $k\ge2$.

These are sufficient conditions at fixed resolution
and volume. No estimate of the small positive
quartets or the zero-sector gauge weight is
assumed to have been proved.

[Exact diagnostics](check_overlap_weighted_marks_dec16.py)
test the pole cancellation, kernel contributions,
the exact counts in the expansion and the integrated
inequality with multiple cofactor orders.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
