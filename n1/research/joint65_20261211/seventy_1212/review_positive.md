# Independent review of the thermal spin factor and the patch obstruction

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI reviewer
distinct from ChatGPT GPT-6 /root/positive. Issue #305, overlap
B02/B03/B07. Input main 96521ccab2fe4edeb7b144998da93f2a101f5bf7.
I use the massive sign in a separate spatial argument. Other reviewers
assess that application. Here I check the author's own [massive estimate](positive/README.md)
and [negative patch](positive/obstruction.md).

**Massive comparison.** In the inverse decomposition, multiplying
the claimed scalar and vector terms by the common denominator gives
the required coefficient of $B-x$ because $\alpha d_m-\rho u_m=\rho$.
The branch jump has the stated positive sign on the upper lip for
the reciprocal. Below the branch cut the derivative at a root is
$-B/w-d_m$, giving the positive Stieltjes mass. At $B=0$ the
reciprocal is $(1-d_m x)^{-1}$. The physical pole lies above one
for $0<m<1$. The contact never crosses the reflection plane.
The time derivative gives the sum of two images, while the scalar
kernel gives their difference. On the support of the measure,
$$
 \sinh^2 E-J^2=d_m^2(a-B)^2-(1+B^2+S^2-2Ba)\ge0.
$$
At a pole equality follows from the root equation. On the cut the
second parenthesis is nonpositive. The two time Gram factors
therefore have nonnegative spin matrices. Nothing requires the
spatial periods to equal the even temporal period. The positive
exponent sign and reversal in each degree agree with the original
temporal forms. I accept this free factor also on rectangular boxes.

The local inverse comparison uses the gap only for the Hermitian
kernel and the bound $1/m$ on each massive inverse. Compressing the
two exact series before telescoping avoids a spliced-field gap
hypothesis. In the gauge estimate the volume of $4V$ identity balls
is bounded below by a constant to power $V$ times $\beta^{-6V}$,
and the Pfaffian lower bound is $m^{6V}$. Jensen, a union bound on
the patch, and Wick products therefore produce precisely the
stated powers of $m,\beta$. The equal-side free row estimate follows
from summing $(j+1)^3/j^2$ with the prefactor $N^{-2}$.

**Obstruction.** I checked the use of two divergence-free Haar
derivatives. The adjoint includes differentiation of the transport
coefficients. After integration they are outside the invariant
derivatives. The negative and positive differentiated plaquettes are
disjoint. Each complete site's reversal has sign $(-1)^{66}=1$.
The two-hole tester appends precisely the indicated two slots to the
top. With skew elimination the effective matrix is $C(B_{KK})^{-1}$.
From $\operatorname{Re}B\ge1$ one gets both contraction of its
compressed inverse and $|\det B_{KK}|^{1/2}\ge1$. One can control
the entry of the Schur correction to the exterior inverse by the
product of the two free row norms. This does not require a bounded
massless inverse in operator norm.

For the scalar pulse response I obtain
$(2-r)(2-r^{-1})=5-2(r+r^{-1})=-u^2$. The other resolvent term has
the opposite sign before their subtraction, so the two add. Summing
the two charged colors in three axes and tracing gives
$(6\cdot4/12)\,2(1-m)/2=2(1-m)$ multiplying the positive integral.
At $1\le u\le2$ the bound $r\ge2/9$ suffices. The packet limit uses
first the response at fixed range, then the uniform differentiated
tail. The exterior estimate differentiates only localized kinetic
matrices. Products of absolute entry sums suffice even in the trace
since the intervening inverse entries are bounded. Finally
$t^2 C_b=t\kappa/4$, so the two diagonal upper bounds together
minus the mixed term leave $-t\kappa/2$ before the stated loss.
At zero mass the fixed-box passage uses undivided smooth minors.
For positive mass the powers of $\log\beta$ from $1/m$ at fixed
patch size are dominated by the error powers in the proof.

I accept the negative test in the three regimes specified. Its
coefficient cost grows with $\beta$ and its location approaches the
plane in physical units. The third regime additionally uses growing
fermion degree. It would be incorrect to infer a negative answer to
the asymptotic physical question from any of these examples.
I reran the exact reflection checker successfully. This is an
internal AI review of the stated estimates, with no independent
grade change.
