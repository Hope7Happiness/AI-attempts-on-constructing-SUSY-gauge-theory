# A uniform trace bound for the high overlap matrix at growing terminal rank

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. Spectral and resolvent estimates

Use [sparse carry (1)](overlap_sparse_carry_dec13.md)
**3294ac35bc172805bd4b5e6725e3c7c528970d4a** on the full thermal
adjoint half overlap $D$ with smooth gauge collar,
periodic links and spatial spin, antiperiodic time
spin, positive Majorana exponent and original
doubled auxiliary division. Let $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a compact positive
interval and $N$ sufficiently large. Use the full
grid of prescribed rows $Q_b$ at any ternary
width $1\le b\le N/32$, any origin,
$2R=12V/b^4$ and

$$
   s=\beta^{-221/220},\qquad
   q=(\log\beta)/\sqrt\beta,\qquad
   \rho=b^{-1}+\beta^{-441/1100}.
$$

For every fixed $B>0$, outside a common set of
pure gauge probability at most $\exp(-BVs)$,
simultaneously in these parameters and $0<m,h\le1$,
with $D_m=m+(1-m)D$, $\Pi_h=\mathbf1_{\{|D|\le h\}}$,

$$
 \boxed{\begin{aligned}
 \frac{\|m Q_b D_m^{-1}Q_b^T-1\|_{\rm tr}}{2R}
                      &\le C_B\min(1,\rho/m),\\
 \frac{\operatorname{Tr}Q_b(1-\Pi_h)Q_b^T}{2R}
                      &\le C_B\min(1,\rho/h).
 \end{aligned}}                                                       \tag{1}
$$

Here $\|\cdot\|_{\rm tr}$ sums singular values.
The high compression
$K_{\rm hi}=Q_b(D^{-1}-1)(1-\Pi_h)Q_b^T$
uses only the positive high space. In particular

$$
 \boxed{\displaystyle
 \|K_{\rm hi}\|_{\rm tr}\le \frac{C_B R}h\min(1,\rho/h),\qquad
 \|K_{\rm hi}\|_{\rm HS}^2\le \frac{C_B R}{h^2}\min(1,\rho/h).}       \tag{2}
$$

The estimates apply at all masses as probes on
the same gauge field. We prove them with constants
independent of rank by retaining both endpoints
of [the decreasing mass argument §§2–4](overlap_two_ended_decay_dec13.md)
**6a866324a375f8ae6569917aa83042b810381fd7**
and averaging a different family of transports.

## 2. Average over fine endpoints on the same field

For the original adjoint forward shifts $T_\mu$
including the thermal seam put $\nabla_\mu=T_\mu-1$.
For a site matrix $v(x)$ with twelve rows use

$$
  \|v\|_{p,V}^p=\frac1V\sum_{x\ {\rm sites}}\|v(x)\|_{\rm HS}^p
                         \quad(p=1,2),\qquad
  \|v\|_{\infty,V}=\max_x\|v(x)\|_{\rm HS}.
$$

Take $v=(b^2/\sqrt{12})Q_b^T$. Thus $\|v(x)\|_{\rm HS}=1$
everywhere. By sparse carry (1) on its event
with $B+1$, $\|\nabla_\mu v\|_{1,V}\le C_B\rho$.
The same holds for inverse shifts by translation.
If $P(x,y)$ is the single adjoint transport by
ordered shortest coordinate runs on a fixed
displacement $x-y$, then

$$
       \|P(\cdot,y)v(y)-v(\cdot)\|_{1,V}
                           \le C_B\operatorname{dist}(x,y)\rho .     \tag{3}
$$

In (3) $y$ moves with $x$ at the fixed displacement.
Indeed telescope the ordered shifts and use their
isometry on site norms.

Use the averaged paths $Q_y(x)$ of OpenAI Codex
/root/overlap_review in
[geometric transport §2](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**.
Include the same flat spin sign on $Q_y(x)$
and $P(x,y)$. For $r=1+\operatorname{dist}(x,y)\le1/q$
on a second common pure overlap event of failure
probability at most $e^{-(B+1)Vq^2}$,

$$
 \begin{aligned}
  \|Q_y(x)-P(x,y)\|_{2,V}&\le C_B r/\sqrt\beta,\\
  \|P(x,x')Q_y(x')-Q_y(x)\|_{2,V}&\le C_B q
                                     \quad(x'=x+\hat\mu).
 \end{aligned}                                                       \tag{4}
$$

The norms in (4) average over translates of the
displayed pattern. For the first use the path
removal just before geometric transport (6),
$C_B(\sqrt{Wr/\beta}+Wr q/\sqrt\beta)$ with $W=r$.
For the second use (5) there at threshold one.
Multiplicities from spin are fixed. On these
short displacements the paths lie in the same
lift up to the common spin sign, including after
appending the unit hop. Both pure events concern
the original overlap collar. Their intersection
has the claimed probability since $q^2\ge s$.

Assume $m>\rho$, put $L=\lceil1/m\rceil$ and
let $p_L(z)$ be the normalized product tent on
the four coordinates of $z$, with one-dimensional
factor $(1-|z_\mu|/L)_+/L$ using centered integer
representatives and the positive part. All needed
distances have $r\le4L+3\le1/q$ eventually since
$q/\rho\to0$. Put

$$
      w(x)=\sum_{y\ {\rm sites}}p_L(x-y)Q_y(x)v(y).
$$

Every matrix $Q_y(x)$ is a contraction. At each
of the fixed displacements, (3)–(4) give first
norm at most $C_B L\rho$ for $Q_y(x)v(y)-v(x)$
and squared second norm at most twice this by
the supremum bound. Jensen gives
$\|v-w\|_{2,V}^2\le C_B L\rho$ and $\|w\|_{\infty,V}\le1$.

In $\nabla_\mu w$ first use the weights at $x'$
on the hop defect in (4). This costs $C_B q$ in
either norm. The other term uses the weight
difference. Subtract $v(x)$ from $Q_y(x)v(y)$
there, since the differences sum to zero. Their
absolute sum is at most $2/L$ by telescoping the
two monotone halves of the tent. Hence

$$
   \|\nabla_\mu w\|_{1,V}\le C_B(\rho+q),\qquad
   \|\nabla_\mu w\|_{2,V}\le C_B(\sqrt{\rho/L}+q).
$$

Since $L\le2/\rho$ and $q\le\rho$, the squared
second bound costs at most $C'_B\rho/L$.

## 3. Retaining both endpoints

Let $Y=Q_b^T$ and $Z=(\sqrt{12}/b^2)w$. The last
bounds give, writing $\|\cdot\|_{\rm HS}$ for the
ordinary total matrix Hilbert–Schmidt norm,

$$
 \frac{\|Y-Z\|_{\rm HS}^2}{2R}\le C_B L\rho,\qquad
 \frac{\|\nabla_\mu Z\|_{\rm HS}^2}{2R}\le C_B\rho/L,\qquad
 \frac{\|Z^\dagger\nabla_\mu Z\|_{\rm tr}}{2R}\le C_B\rho .
$$

For the third inequality sum the site bounds
$\|Z(x)\|_{\rm HS}\|(\nabla_\mu Z)(x)\|_{\rm HS}$
before using the first norm of the difference.
These arguments include backward differences and
bounded spin factors multiplying either factor.

Use [the polar comparison (2)](two_sided_low_mode_count.md)
**d99972aa42c991a3c4990bc64b7ed5df99848bba**,
$H_0=(2D-1)S$, $S=(H_0^\dagger H_0)^{1/2}$.
Both $H_0+1$ and $H_0^\dagger+1$ are fixed sums
of shifts minus identity with spin projections.
By the comparison and normality of $D$,

$$
    \|(1-S)Z\|_{\rm HS}^2+\|DZ\|_{\rm HS}^2+
       \|D^\dagger Z\|_{\rm HS}^2\le C_B R\rho/L.
$$

In the trace norm, $\|Z^\dagger(H_0+1)Z\|_{\rm tr}
\le C_B R\rho$. From
$2(1-S)=(H_0+1)+(H_0^\dagger+1)
          -(H_0+1)^\dagger(H_0+1)+(1-S)^2$
the same bound holds for $Z^\dagger(1-S)Z$.
Use $2D=1+H_0+(2D-1)(1-S)$, bounding the product
$Z^\dagger D(1-S)Z$ by the two Hilbert–Schmidt
norms, to conclude

$$
                        \|Z^\dagger DZ\|_{\rm tr}\le C_B R\rho .
$$

Write $a=(1-m)/m$ and $J=mD_m^{-1}-1$. The overlap
circle implies $\|J\|_{\rm op},\|(1+aD)^{-1}\|_{\rm op}\le1$.
The identity $J=-aD+a^2 D(1+aD)^{-1}D$ therefore gives

$$
      \|Z^\dagger J Z\|_{\rm tr}
          \le C_B R(a\rho+a^2\rho/L)\le C'_B R\rho/m.
$$

Also $\|JZ\|_{\rm HS},\|J^\dagger Z\|_{\rm HS}
\le C_B a\sqrt{R\rho/L}$. Insert $Y=Z+(Y-Z)$ on
both sides of $J$ and apply the Hilbert–Schmidt
product inequality to the three remaining terms.
Their cost is at most $C_B R(a+L)\rho$.
This proves (1) for the inverse, including $m\le\rho$
by contraction alone.

## 4. Return to the high projection

At squared singular value $v$ the Hermitian part
of $-J$ has value

$$
                \frac{(1-m)v}{m^2+(1-m^2)v}.
$$

At $m=h/2$ this is at least $2/5$ when $v>h^2$
and nonnegative everywhere. Take the trace of
the compression and use (1) for the inverse.
This proves its spectral assertion. Finally the
centered inverse on the high subspace has norm
at most $1/h$ and is supported there on both sides.
The squared Hilbert–Schmidt norm of $(1-\Pi_h)Y$
is the second numerator in (1). Factor the two
copies around the high inverse to prove the trace
bound in (2). Multiply by the operator bound
$1/h$ for the squared Hilbert–Schmidt estimate.
The same unnormalized bounds hold for every
subset of these rows, retaining $R$ of the whole grid.

[Exact checks](check_overlap_high_row_trace_dec13.py)
test the tent estimates, trace scaling with rank,
the two-ended inverse expansion and all spectral
factors. No massless gauge normalization changes.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
