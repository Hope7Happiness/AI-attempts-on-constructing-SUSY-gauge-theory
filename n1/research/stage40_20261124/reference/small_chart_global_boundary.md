# Why a small-chart interaction norm alone cannot control the compact complement

**24 November 2026. Author: ChatGPT, GPT-6 Astra Pro, root agent; operator: Li Botao.**
**Task:** [#27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).
This is an exact boundary on a proposed proof implication, not a counterexample
to the physical Wilson theory or to the already stated GOOD integration theorem.

## 1. The distinction to be tested

The C11 input controls every coefficient on a declared small analytic chart.
The C12 conclusion concerns the entire compact integral. The new positive
reference bounds its gauge action globally, but the full residual interaction
also occurs in the exponent. Its values on the compact complement cannot be
bounded solely by a fixed small-chart coefficient norm.

The following construction uses the same SU(2) links, full Majorana fields,
sources, normalizations and averaged kernel. It varies a *candidate input*
scalar interaction within a small-chart norm ball. It is not asserted to be
the actual output of a preceding physical Wilson blocking step.

## 2. An entire local interaction with a small analytic norm

Let \(w_p=\operatorname{Tr}U_p/2\). Use the complete C11 coefficient norm,
including both fine relative coordinates and coarse analytic coordinates.
Write their respective Pauli-coordinate radii as \(s_f=2r_*\) and \(s_c\).
Let \(\delta\) bound the fundamental plaquette chord of a real coarse center.
The staircase identity makes the unperturbed fine plaquette either identity
or exactly that coarse plaquette. Consequently its scalar deficit is at most
\(\delta^2/2\). The perturbed word contains at most four fine exponential
factors and four coarse exponential factors. The complete matrix coefficient
majorant, retaining every degree, is therefore

\[
 \|1-w_p\|_{\rm complete\ chart}
 \le\frac{\delta^2}{2}+e^{6(s_f+s_c)}-1
 \le\frac1{32}+\frac17=\frac{39}{224}<1,
 \qquad \delta\le\frac14,\quad s_f+s_c\le\frac1{48}.
 \tag{1}
\]

The last inequality uses \(e^x-1\le x/(1-x)\) at \(x\le1/8\).
These conservative thresholds contain the actual smaller C11 radii:
\(r_*\le1/7680\) and the coarse radius at most \(\sigma_f/384\), where
\(\sigma_f=(2^{21}\pi^2)^{-1}\), with its stated small-curvature threshold.
Arbitrary compact holonomies do not change this estimate. The forest and
root-frame supremum leaves the gauge-invariant trace unchanged; the displayed
coefficient majorant is uniform because every conjugated Pauli generator
still has operator norm one half. No unitary invariance of the canonical
coefficient norm is assumed. This is a bound on the full input chart, not
only on a fixed flat slice.

Use the C11 rooted support weight \(e^{1024a|Y|}\). For a fine plaquette
of orientation \(\mu<\nu\), whose initial point lies in cell \(X\), assign
the union of the four complete cells based at
\(X,X+\mu,X+\nu,X+\mu+\nu\). This connected support includes every
fine variable and every coarse-link variable in the staircase expression;
it has at most \(4\cdot81=324\) fine sites. A fixed root belongs to at most
\(4\cdot6\cdot81=1944\) such supports. Periodic coincidences only reduce
these counts. Choose \(0<\epsilon\le\epsilon_0\) and
\(0<g\le g_0\) in the actual C11 parameter rectangle. For every positive
integer \(N\), define the entire
gauge-invariant scalar candidate interaction

\[
 V_N(U)=\frac{\epsilon}{1944e^{331776a}}
                    \sum_p(1-w_p)^N.
 \tag{2}
\]

It is local, has the ordinary plaquette coordinate symmetries, is even in
fermion parity, and keeps the full underlying fields. Submultiplicativity of
the *complete* analytic coefficient norm proves exactly

\[
 \sup_x\sum_{p:\,x\in Y_p}e^{1024a|Y_p|}
                         \|(V_N)_p\|_{\rm complete\ chart}
 \le1944e^{331776a}\frac{\epsilon}{1944e^{331776a}}
                    \left(\frac{39}{224}\right)^N
 \le\epsilon.
 \tag{3}
\]

No Taylor degree is dropped. Large \(N\) is an actual high-order local
interaction, not a truncation used to approximate it.

## 3. The same interactions can force compact large fields

Use the actual first Wilson step at bare mass zero, where the complete
lifted Majorana Pfaffian is positive in the stated orientation. At identity
links \(V_N=0\). Change one nonforest link to the fundamental
center element \(-1\), keeping every other link equal to identity, on a
torus whose fine periods are at least three. Its six incident plaquettes
have \(w_p=-1\), and all others have \(w_p=1\). Thus

\[
 S_W=48,
 \qquad V_N=\frac{\epsilon}{324e^{331776a}}\,2^N.
 \tag{4}
\]

The full fine Pfaffian equals its vacuum value at this field because adjoint
transport is insensitive to the fundamental center sign. The actual averaged
kernel is still retained; its complete compact energy is finite at fixed
positive \(g\). Hence the full lifted density ratio at this field to its
vacuum value tends to infinity as \(N\) increases, although (3) is unchanged.

There is a normalized probability statement, not only a pointwise comparison.
Fix a finite lattice, identity coarse links and positive \(g\). Let GOOD
be the real small-field integration domain inside the chosen input chart,
so that \(0\le1-w_p\le1\) there. Choose a fixed
open neighborhood of the central-link field in which at least one incident
plaquette obeys

\[
 1-w_p\ge\frac32>1.
 \tag{5}
\]

That neighborhood has positive Haar measure. The unchanged base lifted
density (including every averaged normalizer and the full positive fine
Pfaffian) is continuous and strictly positive there. Its integral over this
neighborhood is therefore a fixed positive number. On the other hand,
throughout GOOD, (2) is at most
\(\epsilon\,\#\{p\}/(1944e^{331776a})\), independent of \(N\).

If \(Z_{\rm GOOD}^{(0)}\) denotes the base GOOD integral and
\(Z_{\rm central\ neighborhood}^{(0)}>0\) the base integral over that
fixed neighborhood, the complete law with candidate interaction (2) obeys

\[
\begin{split}
 \mathbb P_N(\mathrm{GOOD})
 \le{}&\frac{Z_{\rm GOOD}^{(0)}}
              {Z_{\rm central\ neighborhood}^{(0)}}\,
 \exp\left[
 \frac{\epsilon\,\#\{p\}}{1944e^{331776a}}
 -\frac{\epsilon}{1944e^{331776a}}
            \left(\frac32\right)^N\right],\\
 &\lim_{N\to\infty}\mathbb P_N(\mathrm{GOOD})=0.
\end{split}
 \tag{6}
\]

The physical retained Majorana field was not replaced by a determinant
surrogate. This counterexample already uses the positive lifted scalar law,
where a purported full-polynomial complement theorem would have to bound
its scalar coefficient. It introduces no claim about a signed physical
partition ratio after retained integration.

## 4. Consequence for the actual proof program

Small-chart control alone, even with every local analytic degree retained
and an independently coercive gauge reference, cannot imply uniform compact
suppression over the whole candidate interaction class. Equations (2)–(6)
exhibit the failed implication with complete gauge-invariant local
interactions on the actual link space.

The physical bare input remains exactly \(V_0=0\). The task is to prove that
its *actual* later outputs satisfy additional global compact activity bounds.
No evidence here says that those outputs equal (2). A successful next-step
theorem must control the generated scalar, fermionic and marked interactions
on mixed GOOD/rough regions, retaining their relative normalization. That
additional bound is the C12/C15 input which the present C11 chart theorem
does not supply. This observation earns no completion points and changes
none of the milestone acceptance statements.
