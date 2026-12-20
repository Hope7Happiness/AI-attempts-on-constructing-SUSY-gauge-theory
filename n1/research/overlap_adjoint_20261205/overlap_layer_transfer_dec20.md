# Centered coefficients at independently chosen times and the full slice weight

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14, C18 and D07. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Use
[electric (1)](overlap_layer_electric_dec20.md) at
**dde78c088fcf4d1e55fa04aa63f41d1b5c722813**, the
[site transfer (1)–(4)](overlap_site_quotient_dec19.md)
and [ordered insertion (1)–(5)](overlap_site_sources_dec19.md).
Keep the original massless thermal Majorana, the
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64),
$N=32b$, $b=3^i$, $V=N^4$, $1\le\beta\le N$.
The additional scalar in this note will be explicit throughout.

## 1. An exact comparison at every even layer count

For even $L\ge2$ put
$$
 d\nu_L=e^{-L\Delta}d\mu_\beta,\qquad
 Z(L)=\int p_0\,d\nu_L,\qquad
 \Delta=N^{-1}\sum_{j\ {\rm times}}\mathcal S(U^{(j)})
                               -\mathcal S(U).
$$
Here $U^{(j)}$ repeats the spatial links at $j$ with identity
temporal links, $\mathcal S=\operatorname{Tr}\log(8+|H|)/2$,
and $p_0=\operatorname{Pf}(CD)$. Let $A_J$ denote the
[centered coefficient](coherent_time_slice_sources.md)
for $q$ chiral lines. Each line has two unit spin partners
of fixed chirality on one slice. The times may differ arbitrarily
between lines. Each line's actual frame is allowed to depend
measurably on **all spatial links of its own slice**.

Allow also nonorthogonal lists. In that case take the alternating
centered Wick reading on the ordered rows, with contact subtractions
on all row pairs including across different lines. Divide by
the product of the individual unit-frame charge factors.
Equivalently on invertible fields this is the Pfaffian with
centered covariance $-(D^{-1}-1)C^{-1}$ times $p_0$ and
the indicated divisors. Define it on every field by expanding
the contacts and the complementary undivided minors. This
gives the original reading for orthogonal lists and permits
dependent rows in the comparison.

Use $I_{J,L}$ of site sources §3. Then
$$
 \boxed{\begin{aligned}
 0\le\int A_J\,d\nu_L
 &\le\int e^{-L\mathcal S}I_{J,L}\,d\nu_L\\
 &\le 2^q\int e^{-L\mathcal S}I_{\varnothing,L}\,d\nu_L .
 \end{aligned}}                                                      \tag{1}
$$
The first comparison follows pointwise by
[layer spectrum (1)–(2)](overlap_layer_spectrum_dec20.md).
For a nonorthogonal list, apply orthogonalization in pairs
separately within the two chiralities. The isometry taking the
first partner to its second is antiunitary and squares to minus
one. Orthogonal projection off earlier complete lines commutes
with this operation. Subtracting earlier rows leaves the
alternating reading unchanged, and normalization extracts
a factor equal to the squared norm of each remaining first
partner. The individual charge phases are unchanged for unit
pairs of the same chirality by the fixed charge convention.
A dependent list gives zero. This proves the same pointwise
comparison without changing the source order. It also gives
$0\le A_J\le1$ since the orthogonal coefficient is an
occupation probability. The assertion extends separately
to the finite layers with their positive scalar.
The frames after orthogonalization need not be used in
the transfer below.

For the second comparison the two scalar factors give
exactly
$$
           e^{-L\mathcal S}e^{-L\Delta}
              =\prod_{j\ {\rm times}}
                         \exp[-L\mathcal S(U^{(j)})/N].              \tag{2}
$$
On square-integrable functions of spatial links with values
in the full auxiliary exterior algebra let $P$ be the
orthogonal projection by joint site rotations on links
and coherent modes. Let $K$ be convolution by the temporal
plaquette factors, tensored with the Fock identity.
The [positive-type calculation §§2–3](gauge_weight.md) gives
$K\ge0$, trace class, commuting with $P$. Let $B$ multiply
by the spatial plaquette product, times the one-slice factor
of (2), times the positive matrix $F_1$ of site transfer (2).
Set it to zero outside positive spatial support. The static
comparison is admitted there. All factors are bounded at
each fixed $N,L$ and the composite is covariant, so $B$
commutes with $P$. The positive trace-class operator is
$$
                        T=B^{1/2}K P B^{1/2}.
$$
Its $N$th power trace is the last integral of (1) before
the factor $2^q$. Indeed every $P$ integrates the corresponding
array of temporal links with original Haar measure. Its
rotation of the incoming spatial links in $K$ inserts the
mixed faces, while the action on the coherent modes gives
the forward temporal transports. The ordinary trace gives
the thermal minus sign as in site transfer (3).

In the ordered reading replace $B$ on slice $j$ by
$B^{1/2}M_j B^{1/2}$. The multiplication $M_j$ has norm
at most $2^{q_j}$ for $q_j$ lines by site sources (2),
and is identity on unoccupied slices. This uses both contacts
and the common slice dependence. The charge divisors have
modulus one. The resulting trace, up to the fixed row sorting
sign, is the trace of the ordered product of $M_j T$.
It needs no commutation of the source with $P$. Schatten
Hölder gives
$$
 \left|\operatorname{Tr}\prod_{j\ {\rm times}}(M_j T)\right|
 \le\prod_{j\ {\rm times}}\|M_j T\|_N
 \le2^q\operatorname{Tr} T^N .
$$
This proves (1). The centered contact makes the whole
product alternating also on coincident slices.

## 2. Removing the auxiliary excitations in the same units

Let $L\ge C_0 V\log N$ be even, with $C_0$ sufficiently
large. Then for some absolute $c>0$,
$$
 \boxed{\displaystyle
       \frac1{Z(L)}\int A_J\,d\nu_L\le2^q(1+e^{-c L}).}           \tag{3}
$$
The denominator here is the exact **physical** zero-mass
Pfaffian with the extra weight, without layer excitations.
Use shifted gauge factors $e^{-\beta}W_\beta$ only for the
following estimates. They cancel in the ratios. Denote the
shifted $Z(L)$ by $\widehat Z(L)$. Then
$$
                    \widehat Z(L)\ge e^{-C V\log L}.              \tag{4}
$$
In fact put every link within chord $1/L$ of identity.
Each link contributes Haar mass at least $c/L^3$, each
shifted face a fixed positive lower bound by continuity
and $\beta/L^2\le1$. The Wilson matrix and each static
comparison differ from the free Wilson matrix by $C/L$
in norm. Thus $L\Delta\le C V$ by the Lipschitz scalar
bound in electric §3. The Wilson gap and the separated
sign contours bound the change in $D$ by $C/L$.
The [free thermal bound §1](free_anchor.md) gives
$\sigma_{\min}(D)\ge c/N$ before perturbation, so the
Pfaffian on this ball is at least $(c'/N)^{6V}$.
This proves (4).

Every excitation probability in layer spectrum (2) is
at most one and every excitation frequency is at least
$\kappa=\log[(8+1/\sqrt2)/(8-1/\sqrt2)]$. The shifted
gauge density and $e^{-L\Delta}$ are at most one. Thus
the excess in the vacuum integral of (1), divided by
$Z(L)$, is at most
$$
        e^{C V\log L}\big[(1+e^{-\kappa L})^{6V}-1\big]
                                   \le e^{-\kappa L/2}
$$
by choosing $C_0$ large and $N$ sufficiently large.
Here $L/\log L$ is increasing in the indicated range.
This establishes (3). The same argument bounds the excess
for any fixed ordered list of chiral lines, including frames
depending on the full history, by the pointwise comparison.
The trace estimate in (1) still requires the indicated
slice dependence. The original hierarchical paths will
be treated separately.

[Exact tests](check_overlap_layer_transfer_dec20.py) check
the common Haar projection, ordered multiplication, scalar
separation, singular slice factors and the mixed-row contacts.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
