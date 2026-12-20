# Replacing spatial links in any bounded static Wilson sector

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. The unrestricted local rotations

Use [static transport §1](wilson_static_transport_dec19.md) at
the input main. On side and time period $N$ take
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive
interval and $m\in J\Subset(-1,\infty)$. Keep the negative
Majorana exponent, original charge divisor, periodic links
and spatial spin, antiperiodic temporal spin and all temporal
Haar projections. In a nonzero sector $S$ allow any tensor
of static spins with sum of doubled spins at most $D_0$ at
each site. Keep
$$
 B=v F,\quad T=K^{1/2} B K^{1/2},\qquad
 Z_S=\operatorname{Tr}P_S T^N=\tau_S^N ,
$$
where $v$ is the magnetic weight, $F$ the complete Fock density,
$K$ the temporal convolution and $P_S$ the singlet projector
on the space including $S$. The empty tensor gives $Z_1$.
Use $\langle\ \rangle_{S,s}$ on the spatial cut, the normalized
trace against $P_S(B^{1/2}KB^{1/2})^N$.

Let $I$ be any set of $a$ distinct spatial bonds, with an
orientation chosen separately per bond. Write $E_I(U)$ for
the sum of $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ over
spatial faces meeting $I$ in a bond. Write $U'$ for the
configuration with the oriented links in $I$ multiplied
on the left by any **fixed** rotations. With a sequence
$\epsilon_N\to0$ depending only on the indicated bounds,
$$
 \boxed{\displaystyle
 \left\langle\exp\{\beta(E_I(U)-E_I(U'))\}\right\rangle_{S,s}
             \le\exp[C a(1+\beta\epsilon_N^2)] .}                  \tag{1}
$$
One may set $\epsilon_N=0$ for an irreducible list maximizing
$\tau_l$ among all lists of a given sitewise parity.
The same improvement applies to the global maximizer.
The bound charges no surface or ambient volume.

Put $E_I^{\min}(U)=\min E_I(U')$ over all replacements of
those links. Then for $z\ge0$,
$$
 \boxed{\begin{aligned}
 \left\langle e^{\beta(E_I-E_I^{\min})}\right\rangle_{S,s}
    &\le\exp[C a(1+\log\beta+\beta\epsilon_N^2)],\\
 \Pr_{S,s}\left(E_I-E_I^{\min}>
 C a\big((1+\log\beta)/\beta+\epsilon_N^2\big)+z/\beta\right)
    &\le e^{-z}.
 \end{aligned}}                                                     \tag{2}
$$
These are scalar readings of a positive spatial density matrix.
The comparison is at the original mass. In the terminology of
[the November pressure argument, lines 40–135](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L40-L135)
the same entrance normalization must occur in the two readings.
We do not use selection of a point on a mass ray.

## 2. Added spins in the presence of spectators

For a set $Y$ of $q$ sites let $P$ impose full invariance off
$Y$ and only central invariance on $Y$, with the original
static tensor included. Put $d_l=\prod_{x\ {\rm sites}}(l_x+1)$
for an additional list of doubled spins $l$. By the multiplicity
decomposition of [static charge (1)](wilson_twist_charge_dec20.md),
$$
 \operatorname{Tr}P T^N
     =\sum_{\substack{l=0\ {\rm off}\ Y\\l_x\ {\rm even}}}
                       d_l Z_{S\otimes l}.
$$
The equality uses self-duality and includes every copy in
$S$. We claim
$$
      (\operatorname{Tr}P T^N/Z_S)^{1/N}
                    \le e^{C q(1/N+\beta\epsilon_N^2)}.             \tag{3}
$$

First extend [static distance §1](wilson_static_distance_dec20.md)
to the added lists. For the reduction with $p=2$ at a site
with $k=l_x$ the only change in
[static sectors (2)–(6)](wilson_static_sectors_dec20.md)
is that $J_{\rm F}(x)$ in the Gauss sum is replaced by the
sum of the Fock and spectator generators. Its spin is at most
$s=2+D_0/2$. The six-bond sum of the changes of Casimir
compressed to the input is at most
$$
 12-\frac4k\left[\frac{k(k+2)}4-s(k/2+1)\right]
       =10-k+2s+4s/k\le -k/72
         \qquad(k\ge L),                                            \tag{4}
$$
where $L=\lceil 32+8s\rceil$ suffices. This uses the least
coupled scalar product, also on reducible spectator tensors.
The split and transport act on the added representation alone.
Consequently for $k\ge L$ maximal there is one output with
$$
 \tau_{S\otimes l}\le 3^{1/N}(1+k/(216\beta))^{-1}\tau_{S\otimes l'}
                    \le (1+k/(216\beta))^{-1/2}\tau_{S\otimes l'} .
$$
Here the output has $k-2$ at $x$ and one of the spins from
tensoring the neighbor with an adjoint. Its total doubled
spin cannot increase. As before, at a nonzero input the norm
strictly increases, so the iteration terminates. Its support
may leave $Y$. No constraint is put on the neighbors during
this iteration.

For $d(k)=k\log(1+k/\beta)$ the conclusion is
$$
 \tau_{S\otimes l}\le\tau_S
 \exp\left[\epsilon_N\sum_{x\ {\rm sites}}l_x
                    -c\sum_{x\ {\rm sites}}d(l_x)\right] .           \tag{5}
$$
Indeed the potential with summand
$\tfrac12\sum_{\substack{L\le j\le k\\\mathrm{doubled\ spins}}}\log(1+j/(216\beta))$
drops by at most $2\log(1+k/(216\beta))$ per move, as in static
distance (2). Its quarter dominates $c d(k)$ for $k\ge2L$
by keeping the last half of the sum. For $k<2L$ absorb
$c d(k)\le 2cLk/\beta$ in the first term of (5).
The final even list with maximum below $L$ occurs in the tensor
of at most $\tfrac12\sum_{x\ {\rm sites}} l_x$ added adjoints. By
[threshold (1)](wilson_static_threshold_dec19.md) and
[its limit §5](wilson_static_limit_dec19.md)
the absolute log change per adjoint is bounded by a common
quantity tending to zero, using the enlarged cap $D_0+L$.
All intermediate sectors are nonzero by the
[Clifford isometry](../joint65_20261211/wilson_clifford_static_dec12.md).
This proves (5), which includes zero traces by inspection.
For $k\le\beta$, $d(k)\ge k^2/(2\beta)$.
For $k>\beta$, $d(k)\ge k\log 2$. Thus
$\epsilon_N k-(c/2)d(k)\le C\beta\epsilon_N^2$ eventually.
The rest of the series per site is bounded by
$\sum_{k\ge0,\ {\rm doubled\ spins}}(k+1)e^{-cNk/(4\beta)}\le C$
using $d(k)\ge k/(2\beta)$ for integer $k\ge1$.
This gives (3).

## 3. A sharper projection cost at a maximum

Fix a parity pattern with some nonzero list. An irreducible
maximizer exists since
$\sum_{l\ {\rm lists}} d_l Z_l^{\rm stat}$ is finite. Its maximum label
is below $15$ by [static sectors (6)](wilson_static_sectors_dec20.md)
with $p=2$. Suppose $S$ is such a maximizing list.
For every even $l$ supported on $Y$, decompose $S\otimes l$
first into irreducible lists $j$. At a site the number of
choices is at most $15$, each of multiplicity one, and
$j_x\ge l_x-14$. They have the same parity pattern as $S$.
Reducing **these irreducible lists** by static distance (2)
gives
$$
 \frac{\tau_j}{\tau_S}\le
  \exp\left[-\frac14
        \sum_{x\ {\rm sites}}\Phi_2(j_x)\right],
 \qquad
 \Phi_2(k)=\frac12\sum_{\substack{15\le i\le k\\
                     \mathrm{doubled\ spins}}}\log(1+i/(216\beta)).
$$
Indeed the final bounded list has norm at most $\tau_S$,
regardless of where it is supported. For $l_x\ge44$,
$\Phi_2(j_x)\ge c l_x/\beta$ by the last half of the sum.
Below 44 there are only finitely many terms in the local
sum. Multiplying the resulting bounds gives
$\operatorname{Tr}P T^N\le C^q Z_S$. Thus (3) holds with
$\epsilon_N=0$, including a global maximizing list.

## 4. The actual spatial density

Let $A$ translate the oriented links so that
$A^\dagger B A$ is multiplication by $B(U')$.
Use $Y$ consisting of their initial vertices. The unitary
commutes with $K$ by bi-invariance of its difference kernel,
and with site rotations away from $Y$ since the terminal
end acts on the right. It commutes with the center at
every site. Thus $AP_S=PAP_S$.
The factors $K,B$ in $T$ commute with both projections.
Schatten Hölder on the input and the enlarged output gives
$$
 \frac{\operatorname{Tr}P_S T^{N-1} A^\dagger T A}{Z_S}
       \le\frac{\|P_S T^{N-1}\|_{N/(N-1)}\|P T\|_N}{Z_S}
       =(\operatorname{Tr}P T^N/Z_S)^{1/N}.                         \tag{6}
$$
More explicitly one inserts $P_S$ also at the end of the
trace and $P$ on both sides of the middle $T$. Compression
by $AP_S$ cannot increase the Schatten norm.

The left side equals the spatial trace reading of
$B^{-1/2}B(U')B^{-1/2}$ since $A$ commutes with $K$.
Indeed if $T\psi_i=\lambda_i\psi_i$ in the input, the
spatial vector is $B^{1/2}K^{1/2}\psi_i/\sqrt{\lambda_i}$.
Use [static iteration (3)](../joint65_20261211/wilson_static_iteration_dec12.md)
twice per changed bond, deleting its spatial hops and
reinserting them at the rotated link. The common lower
bound $B_m\ge(1+m)1$ for the spatial hopping block holds
also along each real interpolation, by
[static transport §2](wilson_static_transport_dec19.md)
and the [November Wilson frame](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L56).
This gives $F(U')\ge e^{-C_J a}F(U)$ as positive forms.
The scalar magnetic ratio is $e^{\beta(E_I-E_I(U'))}$.
Substitute these bounds into (6) and use $q\le a$ to
obtain (1).

Finally integrate the fixed rotations in (1) against
independent normalized Haar. Given $U$, the new values on
$I$ are independent Haar. The product of chord balls of
radius $1/\beta$ about any minimizer has measure at least
$(c\beta^{-3})^a$ by the spherical volume element
$\sin^2\theta\,d\theta$. On these balls the cost is at most
$E_I^{\min}+4a/\beta$ by telescoping the face products and
counting four spatial incidences per changed bond.
The minimum is continuous by compactness. This proves
the first line of (2), and exponential Markov proves the
second. No gauge-density sign comparison is used.

The [exact checks](check_wilson_cube_replacement_dec20.py)
test the spectator spin bounds, dimensions, parity,
projection and trace orders, and the local incidence count.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
