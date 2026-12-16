# The finite term for a sharp spectral threshold

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap, C14 and C18. Li Botao (李博滔), operator. OpenAI Codex GPT-6
/root/response_review, proof, following a proposal by /root/scope.
Input `26b129885a391399e506eb9781f6badb5f4d6e26`, 16 December 2026.

Retain the full thermal half overlap, collar, conventions and common event of
[the smooth split §§1–2](README.md). Take $d=1/N$, $V=N^4$,
$u_0=\sqrt{\log\beta/\beta}$ and $u_0\le h\le h_0$ with $h_0$ fixed small.
Use $v$ once per quartet, $w=1-v$ and $b_v=d^4w^2/(v+d^2w)$.
On this event, uniformly over all thresholds in the stated interval,

$$
 \boxed{\begin{aligned}
 \left|\sum_{\sqrt v>h}\frac{b_v}{v}-
  \left[\frac6{\pi^2}\log(1/h)+3B(0)-\frac3{\pi^2}(\gamma-1)\right]\right|
     &\le C\left[u_0/h+h^2\log(2/h)\right],\\
 \sum_{\sqrt v>h}(b_v/v)^2&\le C(d/h)^4 .
 \end{aligned}}                                                     \tag{1}
$$

The sum excludes a quartet exactly at the threshold.
The second line follows from the count $CVt^4$ through $2t$ for $t\ge h$
and $b_v/v\le d^4/t^4$ on the band $t<\sqrt v\le 2t$.
Summing the bounds $CVd^8/t^4$ over $t=2^j h$ gives the claim.

## 1. Comparing the difference of two traces

Write $K(t)=V^{-1}\#\{v:\sqrt v\le t\}$ for $0\le t\le1$.
By [spectral windows (2)](../../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md)
the complex rank is four times the count. Therefore

$$
 \left|K(t)-\frac{3}{2\pi^2}t^4\right|\le
 C\left[u_0^4+u_0t^3+t^6\right].
$$

Use monotonicity up to $u_0$, $d\le u_0$ in the spectral window,
and $K(t)\le3$ above its fixed upper endpoint.
For $w=1-t^2$ put

$$
 g(t)=\mathbf1_{\{t>h\}}\frac{w^2}{t^2(t^2+d^2w)}
          -\frac{w^2}{(t^2+h^2w)(t^2+2h^2w)} ,
$$

with the first term defined as zero at zero. Since $Vd^4=1$,
the difference between the sharp sum and $\sum_v a_v$ in (4) of the
smooth split is $\int_{[0,1]}g\,dK$.

For $0\le t\le h$, $|g|\le C h^{-4}$ and $|g'|\le C t h^{-6}$
using the left derivative at $h$. For $t>h$ the cancellation reads

$$
 g(t)=\frac{w^2[(3h^2-d^2)wt^2+2h^4w^2]}
  {t^2(t^2+d^2 w)(t^2+h^2 w)(t^2+2h^2 w)}.
$$

Here the numerator and its derivative are bounded by $C h^2t^2$
and $C h^2t$. Each denominator factor is at least $t^2$ with
derivative bounded by $2t$. Thus $|g|\le C h^2t^{-6}$ and
$|g'|\le C h^2t^{-7}$. Integrate by parts on $[0,h]$ and $(h,1]$,
starting the counting function at $0^-$ so the atom at zero stays.
The jump uses $K(h)$ and $g(1)=0$. Hence

$$
 \begin{aligned}
 \left|\int_{[0,1]}g\,dK-\frac6{\pi^2}\int_0^1 t^3g(t)\,dt\right|
 &\le C h^{-4}(u_0^4+u_0h^3+h^6)\\
 &\quad + C\left[\int_0^h\frac{t}{h^6}(u_0^4+u_0t^3+t^6)\,dt
        +\int_h^1\frac{h^2}{t^7}(u_0^4+u_0t^3+t^6)\,dt\right]\\
 &\le C'\left[u_0/h+h^2\log(2/h)\right].
 \end{aligned}
$$

## 2. The finite correction

In the scalar integral only, setting $d=0$ in the sharp term costs at
most $d^2\int_h^1t^{-3}\,dt\le d^2/(2h^2)$.
Replace $w$ by one in the **difference**. Below $h$ the derivative
in $w$ of the smooth term costs at most $C h^{-4}$, since
$1-h^2\le w\le1$ there. Above $h$ the displayed combined fraction
has derivative in $w$ bounded by $C h^2t^{-6}$ for $0\le w\le1$.
Indeed a numerator derivative retains the factor $h^2t^2$ in the bound
and each logarithmic denominator derivative is at most $2h^2/t^2$.
The cost against $t^3dt$ is at most

$$
 C\left(h^{-4}\int_0^h t^5\,dt+h^2\int_h^1\frac{dt}{t}\right)
 \le C' h^2\log(2/h).
$$

The remaining elementary integral is

$$
 \begin{aligned}
 \int_h^1\frac{dt}t -\frac12\int_0^1
              \frac{r\,dr}{(r+h^2)(r+2h^2)}
 &=\log(1/h)-\frac12[2\log(r+2h^2)-\log(r+h^2)]_0^1\\
 &=\log 2-\log(1+2h^2)+\tfrac12\log(1+h^2).
 \end{aligned}
$$

Its difference from $\log 2$ costs at most $5h^2/2$.
Thus the correction to (4) is $+(6/\pi^2)\log 2$ within the stated
error, canceling its $-6\log 2/\pi^2$. Since $(Nh)^{-1}\le u_0/h$
and $u_0/h\le1$, this proves (1). This comparison uses the same
$B(0)$ and the same quartet convention throughout. It leaves open
the contribution below the threshold, including every forced zero.
