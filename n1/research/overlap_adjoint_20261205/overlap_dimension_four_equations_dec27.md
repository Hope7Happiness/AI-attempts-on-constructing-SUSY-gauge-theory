# A finite Ward identity with a small error for the logarithm of the source functional

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E13.2, E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Planes](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Equations §§2–4, (7)–(18a)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Products (1)–(10) and §§2–5](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Limits §§1–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Translations (1)–(6) and §§2–3](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Null operators (1)–(22) and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Rows (1)–(7) and §§1–4](overlap_full_action_rows_dec26.md)
  **7806c08a6dffa6b42b490cb3f493af8e09f7590b**.
* [Projection §§1–4](overlap_full_action_projection_dec26.md)
  **477ac56aa43fbedf84ab6a8dc4b367103c7b766b**.
* [Averaging (1)–(3) and §4](overlap_full_action_averaging_dec26.md)
  **e10906b305aa1300233302096970da6d07cef745**.
* [Contacts §§1–4, (1)–(7)](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Orders (1)–(5) and §§1–4](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.

## 1. Which coefficients can be used before taking the limit

Write $Z^2_N[\eta]$ for the source polynomial of
the second integration, with its actual numerical
subtractions and constant term one after
integration. Use the individual physical columns of
Contacts §1 of dimensions $3,7/2,4$. Each source
has the parity of its column. Work to any fixed
degree, using distinct square-zero labels and
polarization as in Null operators (2)–(3).
Put $M=M_{0,N}=a_0/a_N$ in this integration
and let $K_N[\eta]=\log Z^2_N[\eta]$. Here
$K_N$ denotes the logarithm throughout this note.
The bound for a product of profiles below is in
a fixed compact box at each fixed period $d$,
for all $N\ge N_0(d)$ on the selected sequence.
All dimensions and the number of positions are
fixed before the cutoff limit.

Use $\pi_{d,N}$ of Planes (2). Fix a basis of the
forty limiting null directions and apply $\pi_{d,N}$
to its vectors. This gives a basis of
$\mathcal N_{d,N}$ with bounded matrix and bounded
inverse on its image by Planes §2. For
$v\in\mathcal N_{d,N}$ and a smooth compact
profile $f$ use $\xi_{v,f}$ of Null operators (3)
in the finite column coordinates. All these
directions are even. They include the directions
with one derivative on $f$.

**Lemma.** There is a local vector field
$X_{v,f;N}[\eta]$ starting in degree one in $\eta$
and a local number $b_{v,f;N}[\eta]$ starting in
degree zero such that
$$
 \boxed{\displaystyle
   \partial_{\xi_{v,f}-X_{v,f;N}[\eta]} K_N[\eta]
           = b_{v,f;N}[\eta]+\mathcal E_{v,f;N}[\eta].}             \tag{1}
$$
Use the directional derivative at the displayed
argument. Do not differentiate the direction.
Each of $X,b,\mathcal E$ is linear in $v$ and
$f$. For bounded $v$ the constant coefficients
of $X,b$ are bounded, and they converge in both
limits on the projected basis. A term incident
on $\eta$ at the positions in $I$ has
$$
 \begin{aligned}
   \text{output dimension}+\text{total test order}
                &\le 4+\sum_{\substack{i\in I\\\mathrm{positions}}}
                                      (\Delta_i-4),\\
   |(\mathcal E_{v,f;N})_I|
                &\le C_{I,d}|v| M^{-1/20}
                   \|f\|_{C^m}
                   \prod_{\substack{i\in I\\\mathrm{positions}}}
                                   \|\eta_i\|_{C^m} .              \tag{2}
 \end{aligned}
$$
The first line refers to $X,b$ only, with zero
output dimension for a number. The finite order
$m$ can depend on the list. Norms are on the
ordinary profile coefficients of the indicated
source variables. In particular a field output
belongs to the same three spaces. The numerical
terms use continuum diagonal integrals in (1).
The estimate is at fixed $d$. It is not a rate
for the convergence of the coefficients.

## 2. Proof for the exponential

It is important to use a **finite** null direction.
Substituting a limiting one with a large coefficient
would require its rate of approach. Use the argument
of Contacts §§2–4 on each of the forty projected
basis vectors, retaining the finite coefficients in
that proof. The change of reference to Equations
is made at this same cutoff. We give the details
that justify (1)–(2).

* At the distinguished singleton the bare field
  part is exactly the lifted column in Projection
  (3) before the split into the complement and
  the equations. Indeed the column is already
  in the range of the diagonal lift, including
  its profile derivative. In Projection §2 the
  residual array after reading it is zero, and
  all later forcing from that residual is zero.
  In the reference coordinates of Projection
  the vector is in Equations (12) by construction.
  Thus $c_{0,N}=0$ **exactly** on the singleton.
  Equations (13), with its actual scalar, gives
  the same split directly. The uniform bounds
  (13)–(14) there apply to this sequence of unit
  vectors. The separated contribution of the
  equation row is exponentially small by Rows
  (7). The renormalized remainder costs
  $C_d M^{-1/20}$ by Equations (14a). The
  singleton scalar is retained as in Contacts
  (5). Its boundedness and convergence follow
  by the identity test, (14b) and the convergence
  of the projected basis vectors.
* On a nonempty incident set use precisely
  Contacts (4). The unused factors form the
  common exponential. Project the pending
  stencil on this set using Projection (3)–(4).
  The signed number is the pending number
  minus the completing singleton numbers and
  minus the extracted $H_A$ of Averaging (2).
  Replace its mesh samples by the integrals as
  in Averaging §4, through its true derivative
  order. This uses polynomial bounds **before**
  the convergence of the coefficients, hence
  gives error at most $C_d M^{-1/20}$ by
  choosing enough test derivatives. It removes
  only tangential derivatives of **numbers**.
* In the larger word, the field on this set
  contributes its completed common insertion
  minus precisely the missing exponent terms
  of Equations (18a). Every missing term joins
  at least one unused label. Apply the exact
  identity Equations (17) to the new equation
  rows before bounding. Rows (4) retains both
  first and second letters differentiated in
  the exponential and the link derivative,
  with the signed coefficient convention there.
  New incident sets strictly enlarge the old
  one. For the remaining array, Averaging (2)
  yields the negative of the new subtraction
  terms plus $C_d M^{-1/20}$ in the expectation
  of the **whole** word. The coefficient bound
  needed here is Projection (10), at the bare
  weights. No product of unrenormalized errors
  is estimated. This is the three-part return
  to larger sets in Contacts §3 with its scalar
  rule. It uses one equation at a time.
* At each step the finite coefficients of the
  proper subsets have already been bounded
  and shown to converge. At the next set the
  testing column of Contacts (6) converges by
  the convergence of the ordinary completed
  products on a fixed basis and by the two
  limits of the projected input. The right
  side of (6) is bounded by
  $C_d M^{-1/20}(1+|v_{A,d,N}|)$, with
  $v_{A,d,N}$ the vector of **all** new field
  and scalar coefficients in that formula.
  The detection estimate (3) there permits
  absorption of the last term for sufficiently
  large $N$ at each $d$. Thus (7) there
  applies. This proves the required bounds
  and convergence at every set. A zero
  coefficient space retains just the error
  estimate. All operations before testing
  are linear in the distinguished vector, so
  use linear combinations on the projected
  basis for all $v$. The basis inverse gives
  the factor $|v|$ in (2).

Use the finite **uncentered** form at the
start of Contacts §4. For the distinguished
position $x$ take $u_i=x_i-x$ on the incident
labels. On product profiles the normal derivative
test in Projection (2) reads
$$
              g_\beta(x)=
                   f(x)\prod_{\substack{i\in I\\\mathrm{positions}}}
                                    \partial^{\beta_i}\eta_i(x) .
$$
A coordinate $(w,\gamma)$ of the projected
output acts on $\partial^\gamma g_\beta$.
Thus the first line of (2) is exactly the
weight bound in Projection (2)–(3) and
Contacts (2). Such a field contributes to
$\partial_X Z^2_N$ by Null operators (3).
All numbers multiply $Z^2_N$. There is no
constant field part of $X$ by the first step.
The graded signs are those of moving the
incident fields past the unused fields, as
in Contacts (1). Coefficients are taken on
ordered labelled sets. To form a source
polynomial one can average over their
permutations with the graded signs, since the
left side has this symmetry. This preserves
the error estimate and the weight bound.
Averaging at one set and applying its
permutations to the unused labels gives the
same prescription for that set in any larger
list. Equivalently symmetrize the whole
identity at each degree. The induced average
on any selected ordered subset is uniform.

In sum, with $\mathcal R_{v,f;N}$ the collected
error,
$$
     \partial_{\xi_{v,f}-X_{v,f;N}[\eta]} Z^2_N[\eta]
          = b_{v,f;N}[\eta] Z^2_N[\eta]
                            +\mathcal R_{v,f;N}[\eta] .            \tag{3}
$$
The estimate in the second line of (2) holds
for $\mathcal R$. Indeed the error terms of
the finite recursion above have bounds on a
finite number of derivatives by Averaging §4,
Rows §4 and Contacts §4. There are only
finitely many at any fixed degree. One can
also obtain a finite seminorm from the bound
on each joint test by uniform boundedness on
the smooth functions supported in a fixed
compact set, applied to $M^{1/20}$ times
these continuous error distributions at the
fixed period. Restriction to product profiles
gives the displayed form.

## 3. Logarithm and substitution

The inverse of $Z^2_N$ to degree $l$ is the
finite sum of $(-1)^j(Z^2_N-1)^j$ for
$0\le j\le l$. At each fixed degree all
coefficients have bounded test seminorms by
Limits and Translations. Multiplying (3)
by this inverse proves (1) with
$\mathcal E=(Z^2_N)^{-1}\mathcal R$ and (2)
after a possible increase of $m$. This is an
operation on normalized coefficients after
integration. There is no inverse of a gauge
density or of a sector weight here.

One consequence will be used repeatedly.
Suppose the profile $f$ carries a positive
source degree $k$ and every substituted
ordinary source has zero constant term.
At total degree $l$ the error in (1) then
uses ordinary coefficients only through
degree $l-k$. If the coefficients of this
$f$, of $v$ and of those ordinary terms
are bounded in all required seminorms by
$C_\epsilon M^\epsilon$ for every
$\epsilon>0$, the error at degree $l$
is bounded by
$$
                 C_{\epsilon,l,d}M^{-1/20+\epsilon}.               \tag{4}
$$
Products are finite at that degree. Distribute
the desired loss over their factors. The same
bound holds under integration over a bounded
parameter interval if the hypotheses hold
uniformly there. No assertion about degrees
above $l-k$ of the ordinary substitution is
needed in this estimate.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
