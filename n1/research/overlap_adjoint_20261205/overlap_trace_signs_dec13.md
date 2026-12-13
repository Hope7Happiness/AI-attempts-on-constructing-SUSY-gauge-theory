# A trace bound for gauge-dependent subspaces in the overlap sign estimate

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. A uniform test against the original words

Apply the [centered sign estimate (1)–(5)](overlap_sign_variance_dec13.md)
**e6f834fd697e2ae401ebe5343cc22cca387a9234**.
Use its three probability classes for the original thermal
adjoint half overlap, including the homogeneous coefficient
laws in [coefficient estimates (1), (7)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.
Keep periodic gauge and spatial spin fields, antiperiodic
time spin, positive Majorana exponent and the original
smooth gauge collar. Put $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a compact positive interval,
$s=\beta^{-221/220}$, $\eta=\beta s$.

Use the $M\le Vs$ words with $L\ge C\beta$ selected
links each as in that estimate. All selected links
are distinct, no two share a plaquette, and each
occurs once in just its designated word. At fixed
unselected links $\mathcal F$, each real $G_j$ has
modulus at most one and is centered in normalized
Haar measure on its own word. Put
$k_0=\lceil A V\eta/L\rceil$ for the sufficiently large
fixed $A$ in that estimate.

Let $A_j$ be Hermitian matrices on the fine space
depending only on $\mathcal F$, with trace norms at
most fixed numbers $c_j\ge0$. The trace norm is the
sum of singular values. For any real $K\ge1$ and
positive contraction $F$ of trace at most $K$, write
$a_j(F)=\operatorname{Tr}(F A_j)$. Then for either
sign, all $\theta>0$ and $1\le q\le V$,

$$
 \boxed{\begin{aligned}
 &\left\|\sup_{\substack{0\le F\le1\\\operatorname{Tr}F\le K}}
     \left[\ \pm\sum_{j\ {\rm words}}G_j a_j(F)
                    -\theta\sum_{j\ {\rm words}}a_j(F)^2\right]
                                                 \right\|_{L^q}\\
 &\quad\le C\left(\sqrt{K\sum_{j\ {\rm words}}c_j^2}
                            +\frac{k_0+q}{\theta}\right)
                 +e^{-Vs/q}\sum_{j\ {\rm words}}c_j .
 \end{aligned}}                                                       \tag{1}
$$

The supremum includes zero. It is **inside** the
probability norm. In particular $F$ may depend on
the full Dirac spectrum and all selected links.
The degree cost $k_0/\theta$ occurs just once,
independently of the trace allowed for $F$.
Keeping the sum of the squared traces available
before averaging over origins will give a bound
for many singular directions simultaneously.

## 2. A localized estimate with fair signs

Work first at fixed exterior. For real vectors $a(F)$
with $\sum_{j\ {\rm words}}a_j(F)^2\le v^2$, let
$f_v(x)$ be the supremum of $x\cdot a(F)$ over the
indicated contractions with this restriction, using
the Euclidean product. Its Lipschitz constant is at
most $v$ and it is convex and positively homogeneous.
For a vector $g$ of independent standard real Gaussians,

$$
 \mathbb E_g f_v(g)
  \le\sqrt K\,\mathbb E_g
          \left\|\sum_{j\ {\rm words}}g_j A_j\right\|_{\rm HS}
  \le\sqrt{K\sum_{j\ {\rm words}} c_j^2}.
$$

Indeed $\|F\|_{\rm HS}^2=\operatorname{Tr}F^2\le K$
and the expected squared Hilbert–Schmidt norm in
the middle is the sum of the individual squared norms.
For completeness the Gaussian exponential estimate
used below follows by taking an independent copy $g'$
and rotating $g'\cos t+g\sin t$, $0\le t\le\pi/2$.
For a smooth $v$-Lipschitz function $f$, Jensen first
in $g'$ and then in the uniform measure on the arc gives

$$
 \begin{aligned}
 \mathbb E_g e^{\lambda(f(g)-\mathbb E_g f(g))}
 &\le\mathbb E_{g,g'}e^{\lambda(f(g)-f(g'))}\\
 &\le \frac2\pi\int_0^{\pi/2}
  \mathbb E_{g,g'}\exp\left(
      \tfrac{\pi\lambda}2\nabla f(g'\cos t+g\sin t)
                           \cdot(g\cos t-g'\sin t)\right)dt\\
 &\le e^{\pi^2\lambda^2v^2/8}.
 \end{aligned}
$$

At each $t$ the two rotated vectors are independent
standard Gaussians. Smooth by convolution with a Gaussian
of decreasing variance and pass to the limit using
linear growth. This proves the same bound for $f_v$.

For independent fair signs $\epsilon_j$ the conditional
Gaussian mean given the signs equals
$\sqrt{2/\pi}\,\epsilon$. Apply conditional Jensen to
$\exp(\lambda f_v)$ with $\lambda>0$ and use homogeneity.
Optimizing the resulting exponential Markov bound yields,
for $u\ge1$ and an absolute constant $C_1$,

$$
  \Pr_{\rm fair}\left(f_v(\epsilon)>
       C_1\left[\sqrt{K\sum_{j\ {\rm words}}c_j^2}
                           +v\sqrt u\right]\right)\le e^{-u}.        \tag{2}
$$

All estimates hold also for $-A_j$. For $v=0$ the test
is identically zero.

## 3. Summing radii before returning to the gauge field

Fix $u\ge1$ and in (2) take the radii
$v_l=2^l\sqrt u/\theta$, $l=0,1,\ldots$, with tail
parameters $u+l$. Outside a single event of fair
probability at most $2e^{-u}$, the region up to $v_0$
costs at most $C_1 u/\theta$ in addition to the common
square root term. For $v_{l-1}<\|a(F)\|\le v_l$,
subtracting the quadratic penalty leaves at most

$$
       \frac u\theta\left[C_1 2^l\sqrt{1+l}-4^{l-1}\right]
       \le C_2 u/\theta
$$

in addition to that term. The supremum of the brackets
is finite by exponential decay of $2^{-l}\sqrt{1+l}$.
Thus the entire penalized supremum on the sign cube
has the fair tail bound with no count of matrix entries
or possible subspaces.

Use signs $\xi_j$ conditionally independent given the
links, with mean $G_j$. The comparison (5) of the
centered sign estimate bounds the probability of this
same exterior-dependent exceptional event by
$2\sqrt2\,3^{k_0}e^{-u/2}+e^{-Vs}$.
The sets are measurable by compactness and continuity
in $F$ for the penalized supremum. Equivalently use
a fixed countable dense family there. Choose
$u=C_3(k_0+y)$ for $y\ge0$, increasing $C_3$ to
make the first term at most $e^{-y}$. The supremum
is bounded above by $\sum_{j\ {\rm words}}c_j$.
Integrating the tail, using
$\Gamma(1+q)^{1/q}\le C q$ by rounding up and
bounding the integer factorial, gives (1) for $\xi$.
Conditional Jensen recovers (1) for $G$, since the
supremum of affine functions is convex. This proves
the assertion under the original indicated laws.

[Exact checks](check_overlap_trace_signs_dec13.py)
test the trace constraint, conditional sign passage,
rank dependence and radius penalty. Estimate (1)
still requires the many-line input. It makes no
independence assumption on the actual marked fields.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
