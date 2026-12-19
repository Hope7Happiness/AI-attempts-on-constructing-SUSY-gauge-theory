# The Wilson product bound at logarithmic distance from the mass scale $1/\beta$

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
Use the five estimates through
**93c0958820949ac7401d76b8465c1a7f736cc54d** cited below.
Keep the same $N,\beta$, actions, twelve coordinates per site,
couplings and charge normalization. Put $\ell=1+\log\beta$.
For fixed data of [plane cuts §1](wilson_plane_cuts_dec19.md)
there exists a sufficiently large fixed $K$ such that its
original signed product bound (2) holds throughout
$$
              K\ell^6/\beta\le |m|=u\le1/\sqrt\beta .               \tag{1}
$$
The mesh parameters of that note stay unchanged. Its auxiliary
site polynomial is specified below. This extension requires two
changes to the estimates, one to the list of exceptional events
and one to the spectral count used for comparing the two masses.

## 1. The projected errors at a smaller rank threshold

For **both** pure actions, (1) and (2) of
[plane spectrum](wilson_plane_spectrum_dec19.md) hold with
$$
                    q=\ell^4/\sqrt\beta                            \tag{2}
$$
in place of $\ell^5/\sqrt\beta$ and $\ell^{16}/\beta^2$ in
place of $\ell^{20}/\beta^2$. The same substitution holds
for the full positive overlap law in §5 there.
Indeed retain the same dyadic construction, cutoff
$T=\sqrt\beta/\ell^4$, pure probability allowance $B Vq_0^2$
with $q_0=\ell^2/\sqrt\beta$ and estimates (3)–(4) there.
For every $q\le v\le4$ the residual estimate before (5) uses
$$
 \ell^3\ell(v+q_0)\le2\ell^4v,\qquad
 T^{-2}=\ell^8/\beta\le\ell^4v/\sqrt\beta .
$$
Thus (5) holds. For the rank $Vv^4$ of the spectral projection
through height $t$, either $v<q$ or $v^2\le Ctv+C_B q v$.
In the low part of the resolvent trace use
$\ell^8 q^2/\beta=q^4$. The upper bands each cost at most
$C_B V\ell^8 v/\beta$ as before. The probability transfer
in §5 depends only on $q_0$, so it applies unchanged.

## 2. Lower thresholds and the plane energy

Take a fixed $T_0\ge1$, chosen in §4 below, and $K_1$ fixed
sufficiently large for the error fraction $\sigma$ in plane cuts.
In [plane form](wilson_plane_form_dec19.md) take
$$
 r=\lceil u^{-1/2}\rceil,\qquad
 s=2^{\lceil\log_2(K_1\sqrt{T_0}\ell/(u\sqrt\beta))\rceil},
 \qquad A=2\sqrt{T_0}\ell/\sqrt\beta .
$$
Here $A$ refers only to the curvature threshold. For the scalar
filters in (5) there use
$$
 Q_{Y_I}(h)=\Pr\{\operatorname{Bin}(\lceil2\beta\rceil,Y_I/4)
                                   \ge3h T_0\ell^2/4\},
 \quad Y_I=|1-U_I|^2/a_I,\quad X_I=\beta Y_I ,
$$
with $a_I$ the face count. Use all the same trees and all the
same site lists. Thus at a site the scalar remains one minus
the product of $1-Q_{Y_I}(2)$ over its list. Use thresholds
$h T_0\ell^2$ and $2h T_0\ell^2$ in the two conclusions of
that (5). Its binomial error $e^{-h T_0\ell^2/100}$ beats
every fixed inverse power of $\beta$. A node now fails at
$X_I>4T_0\ell^2$.

With $L_a$ the least power of two at least $16r$,
$$
 \frac{s}{r}\le\frac{2K_1\sqrt{T_0}\ell}{\sqrt{\beta u}},
 \qquad \frac{2s\ell^4}{\sqrt\beta}
                \le\frac{4K_1\sqrt{T_0}\ell^5}{\beta u} .
$$
Both tend to zero, so $16s\mid L_a$ eventually and all loops
fit [the rectangle theorem §1](wilson_plane_rectangles_dec19.md).
For the stopping and merging in plane form §§1–2 check
$$
 \frac A s\le\frac{2u}{K_1},\qquad
 A s\ell^3\le\frac{4K_1 T_0\ell^5}{\beta u}\longrightarrow0,
 \qquad
 \frac{A^2\ell^4}{u}\le\frac{4T_0}{K}.                              \tag{3}
$$
In particular the accumulated energy errors
$C(A s\ell^3+A^2s^2\ell^6)$ tend to zero. After choosing the
Young inequality constants and $K_1$ for the prescribed form
fraction, take $K$ large enough to absorb the **bounded** last
term of (3) with its fixed constants. All terms of order $A^2$
also satisfy this bound. The cost $C A d$ at an anchor of a
failed descendant is still summable with the stated $C\ell$
overlap. This gives both versions of (6) there and its
regular-cell projection estimate (7) with
$$
 W(B)=\sum_{\substack{I:X_I>4T_0\ell^2\\
                    \mathrm{reflected\ cell\ trees}}}Y_I,\qquad
                      h_B=\lfloor C_1\ell^2 W(B)\rfloor .
$$
Indeed the squared weights of each charged passing child still
sum to at most $C A^2$ and the paying failed node has $Y_I>A^2$.
The closed-cell inverse square bound uses only $L_a\ge16r$.
Fixed marking and reference-field constants are independent of $K$.

## 3. The rank exponent and opposite pressures

In plane form §4 there are at most $C\ell$ face-disjoint classes
by depth, orientation and reflection, including a fixed coloring
at grid walls. The subset expansion of rectangles (5) there
uses a cost $C e^{-c T_0\ell^2}$ per listed rectangle at the new
threshold. For $j$ cells, Hölder therefore gives
$$
 \log E\exp\left(\frac{c\beta}{\ell}
                   \sum_{B\ \mathrm{listed}} W(B)\right)
               \le C j L_a^4\ell e^{-c' T_0\ell^2}
$$
under either pure Wilson or positive four-antiperiodic mass law.
Requiring $h_B\ge j_B\ge1$ in all listed cells costs at most
$$
           \exp\left(-\frac{c''\beta}{\ell^3}
                         \sum_{B\ \mathrm{listed}}j_B\right).        \tag{4}
$$
This follows because $W(B)\ge j_B/(C_1\ell^2)$, retaining the
full power from the moment. The passage conclusions of (10)
there use just (7), marking and $b\ge u$, so remain valid.

In [plane phase §§2–6](wilson_plane_phase_dec19.md) replace
$\beta/\ell^6$ in the failure exponents by $\beta/\ell^3$.
Indeed
$$
 L_a^4\beta^{-221/220}\le C\beta^{219/220}
                     =o(\beta/\ell^3),\qquad
 \frac{\ell^3/u}{\beta/\ell^3}\le K^{-1}.                            \tag{5}
$$
The first absorbs the clipped second moment. For the second
choose $K$ large enough to leave at least half the negative
coefficient in (4) after Hölder and the phase expansion. All
path gap, rank, approximation and coefficient estimates there
use only $u\ge1/\beta$, $cu>1/\beta$ eventually, $L_a$ bounded
by a fixed power and (7) of plane form, now already verified.
In particular the absolute estimate (3) of plane phase holds
with the new failure exponent even at original singular fields.

For the two Wilson pressures take
$$
                  \rho=u\ell^8/\beta+\ell^{17}/\beta^2 .
$$
The proof of (6) in plane spectrum §4 now uses (2) here.
The vertical cost $q^4\log(\beta u)$ is bounded by $\ell^{17}/\beta^2$.
At gap $u/2$ the inverse square sum per volume need no longer
be bounded by a constant. The actual cost per volume of deleting
the height $1/\beta$ is at most
$$
 \frac C{\beta^2}\left(1+\frac{\ell^{16}}{(\beta u)^2}
                       +\frac1{N u^2}\right)
        \le \frac{C'(1+\ell^4)}{\beta^2}\le C''\rho .
$$
In particular this step holds at $+u$ on the pure event.
The exceptional-event comparison uses unchanged $q_0$.
For the lower pressure use (4)–(5), so that the loss
per passing cell is at most $e^{-c\beta/\ell^3}$.
All density comparisons of order $1/N$ are still $o(\rho)$.
This proves the two statements of plane spectrum (6) and
$$
 (16s)^4\rho\le C_{T_0,K_1}\left(
         \frac{\ell^{12}}{(\beta u)^3}+\frac{\ell^{21}}{(\beta u)^4}
                        \right)\le C'(\ell^{-6}+\ell^{-3}).         \tag{6}
$$

## 4. The lists used by the products

For the extension we only require (2) of
[plane cells](wilson_plane_cells_dec19.md) for lists that split
into $C_2\ell$ face-disjoint classes. Arbitrary lists of face
multiplicity $C_0\ell$ there may require more classes. We
verify the stronger property for the products of plane cuts.

On the original torus give the node occurrences one class per
orientation and depth and a bounded additional label for the
number of times a node is assigned. At a given depth, within
each plane the rectangles form a disjoint family of faces,
even when the last top lengths differ. Different parallel
planes have disjoint faces. The extra label is bounded because
an assigned node lies in the radius-$4R$ cube of its selected
factor or is attached at the center of an explicit potential.
For the extra radius-five singleton lists use the bounded
relative position, face orientation and the same multiplicity
rule. There are at most $C\ell$ depths and the constants are
independent of $T_0,K_1,K$ once $s\le\sqrt\beta$ and $s/R$
is sufficiently small.

On preliminary folds delete hits and keep these labels on both
copies of a retained interior. The interiors have disjoint face
sets. At the final grid discard the expanded factors and keep
all remaining labels. On alternating repetition of a chosen
cell, add its four binary position parities to the labels.
Since the repeat counts are even, two different cells of the
same parities cannot share a face of their closures. Within
one cell the same bijective reflection acts on all labels.
Each subdivision of rectangles preserves the disjointness of
the pieces' face sets. There are only a fixed number of these
repetition stages, including repetition at $L,L_a,16s$.
The same argument holds for arbitrary sublists. Thus $C_2$
can be fixed independently of $T_0,K_1,K$ for every list on
which a probability estimate is made.

In (3) of plane cells use indicators of $X_J>T_0\ell^2/4$.
For $j'$ of these tests use the largest disjoint class,
of size $j''\ge j'/(C_2\ell)$. Under either pure Wilson or
positive mass, rectangles (1) gives the probability bound
$$
       e^{C j''-c T_0\ell^2 j''/4}\le e^{-c' T_0\ell j'/C_2}.
$$
For the signed small cells apply it to $j_0 M'$ occurrences
as in plane cells §3, with $M'=V/(16s)^4$. After the square
root, comparison and cell root the bound is
$$
                   \exp(C(16s)^4\rho-c'T_0\ell j_0/(2C_2)).
$$
Use (6) and take $T_0$ sufficiently large for the fixed power
$D_1$ of plane cells (4). The pure fourth moment and the signed
triangle then give (5)–(6) there by the same subset expansion
and (4)–(5) here. This proves its large-cell estimate for
the specified lists, hence (2) of plane cuts on every integer
period. In its selected tests replace $2\ell^6$ by $2T_0\ell^2$,
the chord bound by $C\sqrt{T_0}\ell/\sqrt\beta$, and use
$s/R\le C_{T_0,K_1}/\sqrt\beta$. The polynomial degrees and
supremum, the volume bound (3) there and the two folding costs
satisfy the same inequalities.

For clarity the constants can be fixed in the following order.
Fix the mesh, selection overlap, explicit multiplicity and word
classes. Take $D=100$, $D_2=200$ in plane cells, since
$L\le2\beta^{20}$ and $3(L/L_a)^4\beta^{-200}\le\beta^{-100}$
eventually. Choose $D_1,D_0>200+4a+10$ there with $a$ forty
times the inverse parameter $A$ of plane cuts. Choose $T_0$ for
the last two probability bounds. Fix the form constants and
$K_1$, then $K$ for (3) and (5), and finally the lower threshold
on $N$. No condition uses the total number of factors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
