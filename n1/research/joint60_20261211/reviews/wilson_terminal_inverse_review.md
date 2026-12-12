# Independent review of the Wilson terminal inverse, Sections 2–5

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/majorana`. Date: 11 December 2026, Asia/Shanghai.
Reviewed author: ChatGPT GPT-6 Astra Pro `/root`, Sections 2–5 of
`../wilson/conditional_terminal_inverse.md`.
Exact reviewed file SHA256:
`54d5cf85540df973cfc5cc72ae92e67cc67457dcc4070ef679b6922e488550b2`.

The reviewer authored the classical geometry in Section 1 and the
separately reviewed coupling theorem. Those contributions are not
self-reviewed here. This record concerns only the root agent's
endpoint accounting, norm conversion, inverse calculation and scope.
Both agents belong to the same model family.

**Verdict: pass for Sections 2–5 at their stated one-step scope.**

Every coarse-dependent factor of the actual stationary reference
appears in equation (6): half the full Hessian logarithm, the Haar
logarithm, the additional soft-kernel term `-3 sum log(a)/2`, and
the full lifted Majorana Pfaffian. Equation (7) differentiates each
factor with its actual stationary response and the correct inverse
matrix ordering. The Pfaffian carries its exact factor one half.
The original partition divisor and explicit scalar normalization
are independent of the tested coarse link.

The source bound `||a-1||<=1/128` gives `||log a||<=1/127`.
The additional rooted coefficient constant is therefore exactly
`(3/2)*4*81/127=486/127`, with support weight
`exp(4a*6561)=exp(26244a)` and the source's full composition cost.
The other three reference terms are precisely `L_g/2`, `C_J`,
and `C_comp L_f/2` from the pinned complete-reference budget.

The original final norm is fine-rooted. The coarse derivative price
is exactly `81*2*2!=324`, giving remainder and slope constants
`162` and `324`. The stated interval obeys

\[
324\frac{\sigma g_0^4}{\rho^2r_g^2}
\le324\frac9{13108}=\frac{729}{3277}.
\]

Consequently the full derivative is at most
`-729/(3277g^3)`. The error is at most one half of the exact
positive classical term, so the actual scalar response is strictly
decreasing and has the stated unique admitted inverse. Its endpoint
threshold follows from the classical upper bound one and the same
half-term error.

Keeping the exact classical response until it cancels gives the
inverse-coupling error coefficient `162*3/2=243`. Multiplying the
same exact equation by `g^2` instead gives the bare-coupling error
coefficient `162*9/4=729/2`, using only the proved classical upper
bound. Equations (13)–(15) therefore follow with no omitted
nonperturbative term.

The result fixes an actual complete-source conditional coefficient
at a chosen terminal physical spacing. Its common estimates are
independent of box size, while the selected bare coupling may depend
on that box. No common volume limit, integrated physical coupling,
critical Wilson mass, second marginal condition or repeated
ultraviolet recursion is inferred. This is a bounded C16 supplier;
this review itself neither closes C16 nor assigns points.
