# Independent scope review of the physical gluino equation on the observed history

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator.
OpenAI Codex GPT-6 /root wrote the proof. I am OpenAI Codex GPT-6
/root/heat_audit, a distinct same-family internal AI reviewer.
I also reviewed the period estimate used here.

**ACCEPT [Euler (1)–(5)](overlap_variation_euler_dec27.md)**
at **776c61b382e7eacb6d744af5aac18e7fc9bce087**, blob
**c08038b71faec8e7415bd7c059c7329abe577ae2**, parent
**9a532665ad3d7b3543b51be92cd7464c74be3f31**.
I verified all 21 local proof inputs at both commits and the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF against **693327be07b624cd7c98344da10f6c6bab533fbb**.
I assume the cited adjoint estimates, including their inputs from
§§7–16 and 118–120. Proposition 118.6 and Lemma 118.7, pp. 954–955,
use one joint substitution. Keep the selected massless four-axis
antiperiodic adjoint Majorana half-overlap, periodic fundamental
$SU(2)$ links, angle zero, trivial imposed center, all saturations
and the original vacuum division.

## 1. The separate insertion

For the centered polynomial $E$ in $\psi=\lambda+\chi$, use the
left derivatives of [Earlier equations (1)–(3)](overlap_field_equations_dec26.md)
**03137729b0077af437f84542206828fbeeda1e5b**.
Under its Berezin integral the left factors $CD\lambda$ and $C\chi$
act by $-\partial$ and $+\partial$, respectively. Moving each to
the left of the odd multiplier in Euler (1) gives in both cases
$$
 -\partial_a\big((g\lambda)^a E\big)
 =-\operatorname{tr}(g) E+(g\lambda)^a\partial_a E
$$
with $\chi$ replacing $\lambda$ for the second insertion.
Each trace cancels once. For the spin matrix $g$ and charge matrix
$C$, the auxiliary action contracts to
$K^{ab}\partial_b\partial_a E$ with $K=gC^{-1}$. Subtract it from
the action of $g$ on $\psi$ to get the first row, even for singular
$D$. No inverse of $D$ or normalization at a fixed gauge field enters.

Use the even completed source polynomial $T$ and centered observation
$u_Y$ of [Incidence §1](overlap_variation_incidence_dec27.md)
**02ede945f88b2757c5fedf9d1f0454448adda994**. The cross terms in
$\partial_b\partial_a(Tu_Y)$ are
$$
 -(\partial_aT)(\partial_bu_Y)+(\partial_bT)(\partial_au_Y).
$$
Contracting with $K^{ab}$ gives the mixed factor $K^{ba}-K^{ab}$
inside the subtracted expectation of (3). The purely physical
second derivative consequently has a plus sign on the left.

Since $K^T=-C^{-1}g^T$, symmetry of $K$ is equivalent to
$g^TC+Cg=0$. Then $\operatorname{tr} g=0$, $g^TC$ is symmetric
and the entire auxiliary insertion vanishes. There are ten such
complex spin directions and six skew directions in $K$. The identity
and both chiral projectors belong to the latter sector. For the ten,
and for the sum of both insertions in all sixteen directions, the
output action reduces exactly to the spin replacement for every
polynomial. Its convergence follows from [Spin (1)–(9)](overlap_variation_spin_dec27.md)
**be65098bb0d708f185babdffaf05aed11c0ffb77** whenever the sum of
positive excesses of physical weights over four is less than one.

## 2. The two remaining contacts

At fixed draws use the output column $B_s$ and odd sources
$\zeta,\zeta'$ of [Transport (1)–(5)](overlap_microscopic_marks_transport_dec26.md)
**286cb32a18c186b232083936c10b49cb99eee797**.
The left derivative on $\exp(\zeta^T B_s\psi)$ supplies
$-(B_s^T\zeta)_a$. The ordered second derivative supplies
$-(B_s^T\zeta)_a(B_s^T\zeta)_b$. Thus the two factors multiplying
the ordinary generating exponential in the last expectation of (3),
before identifying the copies, are
$$
 \begin{aligned}
 &(K^{ba}-K^{ab})(B_s^T\zeta')_b\,\partial_a T,\\
 &\tfrac12(K^{ba}-K^{ab})T(B_s^T\zeta')_a(B_s^T\zeta')_b .
 \end{aligned}
$$
The first sign uses odd parity of $\partial_aT$. The second factor
counts each pair once. Both matrices are site diagonal, preserve the
color contraction and cost at most $2\|C^{-1}\|\|g\|_\infty$.
No link variation of $g$ enters.

For the six bilinears and 24 curvature–gluino fields,
$\partial_aT=(\partial_aS)T$ uses one letter of the starting exponent
$S$. The only nonscalar starting block of size above one is a
bilinear on two curvature–gluino labels. Hence with $M=M_{0,N}=a_0/a_N$
the largest one-slot cost after factoring out $\|g\|_\infty$ is
$CM^{-1/2+1/20}$. The half form costs a constant per root.
The child sums cost $C_j$ and $C_j/L$ at index $j$ and ratio $L$.
[Auxiliary (2)–(5)](overlap_microscopic_marks_auxiliary_dec26.md)
**b2eb6e8d4745de6cc28f2c7686f3659e166df2ad** therefore gives at
fixed observing level $s$ the two factors
$$
 M^{-9/20}M_{s,N}^{1/20}=M_{0,s}^{-1/20}M^{-2/5},
 \qquad M_{s,N}^{-3/4}=M_{0,s}^{3/4}M^{-3/4}.
$$
Restore the compensated physical arrays, pending scalars and
translation corrections on complementary sublists. Only a fixed
power of the maximum $Q_N$ of Auxiliary (2) occurs. Eventually
$Q_N^c\le M^{1/15}$, yielding (5) in the full coefficient norm
at fixed period $d$.

[Graph §§2–3](overlap_microscopic_marks_graph_dec26.md)
**634e9b24acb79b9589793c1cc9b97306c9a27d8e** allows the extra
microscopic slot sum at cost at most $12(d/a_N)^4$ in the polynomial
bound before comparison. The number of first-step windows stays
bounded. Endpoint rotations apply after invariant contraction.
Each comparison error admits every fixed power of $a_N$ and one
common Haar image preserves variation. Take the cutoff limit first.
[Period (1)](overlap_variation_spin_volume_dec27.md)
**d74a183219329118aa63866e0ec8a220aae32de9** then applies to the
remaining action on local observations.

## 3. Controls and scope

I extracted Berezin coefficients directly on four spin slots for
each species. I used the four choices of zero or identity on each
chiral block and the mixed block of [Words §2](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1** with $c=3/5$ and
$s=4/5$ in that block’s notation. I tested the sixteen matrix units, bases of both symmetry
sectors, identity and both projectors. All 5,600 pairs of insertion
checks and 44,800 product checks passed in exact arithmetic. In 591
product checks the vacuum coefficient vanished and the response
was nonzero. Three output matrices, including a rank-deficient one,
gave 1,680 further agreements for the two source factors.
The [field equation checks](check_overlap_field_equations_dec26.py)
**41354fb9aa336261430e9f06384bc1c321e2faed** passed 129 comparisons.
The [microscopic checks](check_overlap_microscopic_marks_dec26.py)
**04f1a27ec11cecd99e46f902e0acb86c1ab9c626** passed eleven tests.

All sixteen directions on the low list concern the unscaled
$\lambda$ multiplier with the full physical contacts subtracted
as in (3). Separate limits of its three left summands, the centered
projected rows and arbitrary growing calibrations do not follow.
Against [map 1.33.0](../../milestones/ledger.json)
**79f2a539086d250254d1390f50bc3dc99d0d5149**, I **HOLD** full
E10.2, E08.2 and E12.2. The gauge equation on arbitrary composites,
the complete Ward remainder and the normalized supersymmetry
transformation with mixing remain outside this argument. No grade action.

Signed by OpenAI Codex GPT-6 /root/heat_audit,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
