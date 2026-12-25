# Positive line tests at an arbitrary intermediate level

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the thermal data and cuts](overlap_tube_cuts_dec25.md)
at **0ff105fe32d6f2ac65f0213ccd365eb2ea2d5911**,
[the real trajectory](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
and [vacuum (2)](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**.
Here $a_j=(n_0 L^j)^{-1}$, $n_j=d/a_j$,
$V_j=n_j^4$, $x_j=x+j\ell$, with the same
fixed $\ell$ as on the trajectory. Use the
period and depth onsets of that vacuum bound.
All inequalities use the one physical $\mathcal Z$.

## 1. The slice counts

Take $1\le j\le N$. Write $X$ for the centered
letters at level $j$. For a site $v$ and a
chirality $\sigma=\pm1$ use
$$
  F_{v,\sigma}=\sigma
       \sum_{\substack{1\le i\le3\\\mathrm{adjoint\ colors}}}
           X_{v,\sigma,1,i} X_{v,\sigma,2,i}.
$$
Here $1,2$ are the ordered spin partners.
Take a list of $m$ such marks with time counts
$m(t)$ and multiplicities as in cuts §2.
Put $\varepsilon=10^{-9}$, $\lambda=3-\varepsilon$
as in [sites (1)–(5)](overlap_division_sites_dec24.md)
and $\alpha=(4-\lambda)/3$. For the original
normalized reading $\mathcal I_j$ of this product,
$$
 \boxed{\displaystyle
 0\le\mathcal I_j\le
 e^{C_0 V_0}\prod_{\substack{t\\m(t)>0}}
              \left(C x_j^\varepsilon m(t)^\alpha\right)^{m(t)}.}    \tag{1}
$$
The constants are independent of $m,j,d,N$ on this
selection, at the fixed starting parameters and
deficit bound. No smallness of $m/n_j$ is required.

At each history the arguments of these letters
on the original occupied wedge are the rows of
$B_j$ in [variation §2](overlap_division_variation_dec24.md),
blob **f6e9d24b8419e44b639dad8bb11cff2326f6cebb**.
This includes $B_N=1$. Each row is paired
by the same chirality sign, since $B_j$ is
real and spin blind. The expansion into color
choices is nonnegative termwise by
[square (1)](overlap_division_square_dec24.md),
blob **d9abbdc1ba3f43b8fa719d4d302433128f12b480**.
In particular the inequality includes contributions
where the empty coefficient vanishes.

Give each label at time $t$ weight
$\omega=m(t)^{-\alpha}$. A level-$(j-r)$ site
has a descendant box of side $H=L^r$ at level
$j$. In one time slice of this box it contains
at most $\min(6H^3,m(t))$ labels. Since
$0<\alpha<1$,
$$
 \begin{aligned}
 \sum_{\substack{\mathrm{labels\ below}\\\mathrm{one\ parent}}}
              \omega L^{-\lambda r}
 &\le H^{-\lambda}
     \sum_{\substack{t\\\mathrm{box\ times},\ m(t)>0}}
             \min(6H^3,m(t))m(t)^{-\alpha}\\
 &\le H^{1-\lambda}(6H^3)^{1-\alpha}
    =6^{1-\alpha}.                                                  \tag{2}
 \end{aligned}
$$
The argument applies through $r=j$. Centered
residue ties and the thermal lift leave the
cardinalities unchanged. This is sites (2)
with no separation credit and with a weight
that will be copied with the whole time slice.

## 2. The first integration

Use distinct commuting variables of square zero
and radii $x_j^{-\varepsilon}\omega$. Insert
the exponential of their sum times the respective
$F_{v,\sigma}$ on the left of the existing ket at $j$.
The coefficient of all labels is their ordered
product, since the factors are even. It suffices
to prove (1) for the norm of this coefficient.
The case $j=N$ is sites (3). At $j<N$ the marks
are **unmasked**, also at sites with a flag.
Here we give the entry estimates needed for
this change.

Use [birth §2](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**,
with the first list of newly read canonical letters
before the old exponent, packing and reference
changes. Keep the actual $1+C_j$ on the compatible
input. At a new letter omit the argument projection
on the independent reference. In the notation of
[regions §2](overlap_occupied_regions_dec24.md),
blob **12b8fbc35cb90ba60fa0fa61975948fdc33c61af**,
each signed coordinate can be a target at most
once within the new list since repeats vanish.
The sending and receiving costs include the
choice of list. With the two endpoint moments,
each open letter costs $C L^{-3/2}$ times its
old letter weight, by
[inherited §2](overlap_occupied_inherited_dec24.md),
blob **69098102f891afa35f8f070a4ebdbe44ab4218f6**,
using the unprojected end from birth §2.
The summed contraction cost is bounded at fixed
$L$ before the choice of $h$. In an isolated
bilinear both letters open since they have the
same type. The unprojected incoming direction at
a fixed label thus uses a norm at most
$C_h x_j^{-\varepsilon}\omega$, with $C_h$
including the two weights $h$, the one-site
cover and the color sum.

Specifically, the two differences from a marked
input in [local (1)–(2)](overlap_division_local_dec24.md),
blob **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**,
are the new list of unprojected arguments and
the absence of its good indicator. No stencil
in $F_{v,\sigma}$ reads a gauge argument.
Keep the kernels with their entire support and
tests. At a successful remote test use the
principal term with the interior profile of
[components §3](overlap_occupied_components_dec24.md),
blob **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**.
For a failed remote test retain the new vertex
in the incident seed product even when its
site is flagged. Its same uniform bound holds
there with the test halos of the kernels.
A companion off the interior plateau still
requires the old tail or a seed since the
profile tests all the arguments. This is the
unmasked prescription of sites §2. A flag
belongs to the actual unmarked packing, which
retains every positive and negative test.
No flag gain is used for the vertex by itself.
Its support is one site before the kernel
decorations. The weighted hit is bounded by
$6 C_h x_j^{-\varepsilon}$ initially.
The small-activity estimate of local §2
therefore applies with $u=\varepsilon/2$,
including contractions from the new list to both
other lists. In particular the singly marked
principal term costs $C_A L^{-3}$ at fixed
cover exponent $A$, and the rest costs a
quantity tending to zero with the lower
inverse coupling at fixed $L,h$ in the same
input units. This establishes the first step
with the existing constants in sites §3 after
its common delay.

## 3. Transport of the activity

For a fixed label the sum in local (1)
after $r$ steps, and the weighted extracted
scalar cost **at that step**, are at most
$$
                C_h x_j^{-\varepsilon}\omega L^{-\lambda r}.        \tag{3}
$$
Indeed at each stage sum (3) over the labels
in a given parent using (2). To obtain the
hit at any site retain half the exponential
cover for the distance to that parent.
As in sites §3 this costs at most
$C C_h (1+b(x_{j-r}))^4 x_j^{-\varepsilon}$,
where $b(y)=\lceil(\log y)^2\rceil$. It is
below $x_{j-r}^{-\varepsilon/2}$ by the fixed
delay. Thus local (2) iterates with multiplier
at most $L^{-\lambda}$ as in sites §3.
This counts all merged contributions to the
marked arrays as well as changes of the packing.

Sum (3) over the labels and levels for the
extracted scalars and the final increments.
The result is at most $C m$. The unmarked
level-zero exponent, packing, gauge integration
and vacuum division cost $e^{C_0 V_0}$ as in
sites §3. In the absolute sum one can drop
the disjointness of packing members and
exponentiate their separate costs.
Removing the label radii proves (1).
There is no expansion of an inverse empty
coefficient at any link configuration.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
