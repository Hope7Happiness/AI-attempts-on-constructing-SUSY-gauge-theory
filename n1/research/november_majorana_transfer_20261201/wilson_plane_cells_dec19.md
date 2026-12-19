# Large Wilson cells with rectangular tests on the original signed integral

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
Use [plane form](wilson_plane_form_dec19.md),
[plane phase](wilson_plane_phase_dec19.md) and
[plane spectrum](wilson_plane_spectrum_dec19.md) at
**45f66eebc5391be10a30c957e5d6c859a8c476e9**.
Keep the actual negative exponent and charge divisor,
the sixteen real seams, periodic gauge, $\beta/\log N$ in a
compact positive interval, $\ell=1+\log\beta$, $V=N^4$,
$\ell^{80}/\beta\le u=|m|\le1/\sqrt\beta$, and $s,L_a$
of plane form (1) and §3. Take any $L$ divisible by $L_a$
and bounded by a fixed power of $\beta$, with $2L\mid N$.
Then $16s\mid L_a$ for sufficiently large $\beta$.

## 1. A closed-cell estimate

In each closed $L$-cell $B$ let $F_B$ be a bounded Borel scalar
of its links, with
$$
 |F_B|\le\prod_{\substack{I\\\mathrm{list\ in}\ B}}
                        (1+\beta^a Q_{Y_I}(h_I)),\qquad
 h_I\in\{1,2\}.                                                      \tag{1}
$$
Here $a\ge1$ is fixed. Use the binomial polynomials of
plane form (5) on rectangles $I$ of lengths through $2s$,
$Y_I=|1-U_I|^2/a_I$ for $a_I$ faces, $X_I=\beta Y_I$.
Allow arbitrary repeated occurrences up to face multiplicity
$C_0\ell$ in each list, with fixed $C_0$. Every rectangle lies
in the closed cell. A list can be empty. For $j$ active cells,
with all other scalar factors equal to one, and $k$ ordered
deterministic site rows of norm at most one anywhere, we have,
for every fixed $D>0$ and sufficiently large $N$,
$$
 \boxed{\displaystyle
 \frac1{Z_4(m)}
 \left|I^\eta\left[\prod_{B\ \mathrm{cells}}F_B
                       \prod_{i=1}^k\lambda(v_i)\right]\right|
       \le (C\sqrt\beta)^k e^{j\beta^{-D}} .}                        \tag{2}
$$
The scalar factors may share boundary links. The exponents in
the fixed bounds on $L$, the multiplicity constant and $D$ enter
the threshold on $N$. The word length does not.

## 2. Splitting only in a positive bound

Repeat one $L$-cell by alternating reflections, with conjugation,
over $M_L=V/L^4$ cells. Each repeated list has multiplicity
at most $16C_0\ell$. We bound the **absolute value** after
this repetition by the nonnegative clip integral in
plane phase (3). This permits the following pointwise operation.

Cut each rectangle by the aligned $16s$-grid. An axis parallel
to a side introduces at most one interior cut transverse to that
side, hence there are at most four nonempty pieces. In a fixed
transverse wall choose one containing cell for the piece. All
new occurrences use faces of the original list only. By ordered
cancellation at the cuts as in plane form §1 and weighted
Cauchy–Schwarz,
$$
 X_I\le\frac{\beta}{a_I}
       \left(\sum_{\substack{J\\\mathrm{pieces\ of}\ I}}|1-U_J|\right)^2
        \le\sum_{\substack{J\\\mathrm{pieces\ of}\ I}} X_J .
$$
Thus, writing $H_J=\mathbf1_{\{X_J>\ell^6/4\}}$,
$$
 1+\beta^a Q_{Y_I}(h_I)
 \le (1+\beta^{a-D_0})
          \prod_{\substack{J\\\mathrm{pieces\ of}\ I}}
                      (1+\beta^a H_J) .                             \tag{3}
$$
Indeed if every $H_J=0$, $X_I\le\ell^6$ and plane form (5)
applies at either $h_I$. The estimate holds for every fixed
$D_0$ eventually. No link has been cut in the action. The
indicator product in (3) majorizes a positive function. Replacing
an integrand by a larger one under a signed functional would
not give this inequality for integrals.

## 3. A signed estimate for the indicators alone

Let $W$ be a product of $j'$ of these indicators supported
individually on closed cells of the $16s$-grid. The same proof
works for any such list of face multiplicity at most a fixed
multiple of $\ell$, including a repeated $L_a$-cell list.
For each fixed $D_1>0$,
$$
        |I^{(4)}[W]|/Z_4(m)\le\beta^{-D_1 j'}.                       \tag{4}
$$
Group the indicators by assigned small cell and apply the scalar
inequality of [signed cells §2](wilson_cell_seminorm_dec15.md).
In a repetition of one occupied cell with $j_0$ indicators and
$M'=V/(16s)^4$, the product is the event of $j_0 M'$ tests,
with at most another factor sixteen in multiplicity. Under the
positive four-antiperiodic mass law it has probability at most
$\exp(-c j_0 M'\ell^3)$ by
[rectangles (4)](wilson_plane_rectangles_dec19.md), since
$2s$ satisfies the length restriction and $32s\mid N$.
By the second line of plane spectrum (6) at $p=2,i=4$ and
Cauchy–Schwarz the signed modulus after the $M'$th root is
at most
$$
              \exp(C(16s)^4\rho-c j_0\ell^3/2),
 \qquad \rho=u\ell^8/\beta+\ell^{21}/\beta^2 .
$$
By (8) there the pressure contribution tends to zero. The
empty cell has seminorm one. Multiplication proves (4).
Under the pure probability the same $\beta^{-D_1 j'}$ bound
on $E_{\rm g}W$ follows directly from rectangles (4).

## 4. Summing the ranks on the intermediate cells

Assign each factor on the right of (3) to its containing
$L_a$-cell $B'$ via the $16s$-grid. Assign the constant factor
to any one of its pieces. Write $U_{B'}$ for the resulting
product there. It is at least one, with at most $C L_a^4\ell$
slots by the face bound. In a repeated $L_a$-cell keep these
assignments by reflection. Let $M=V/L_a^4$. For any fixed $D_2$
we have
$$
 \log E_{\rm g}(\mathcal R U_{B'})^4\le M\beta^{-D_2},
 \qquad \|U_{B'}\|_\square\le \exp(\beta^{-D_2}).                    \tag{5}
$$
Indeed expand the products on the whole repeated torus. The
constant slots cost at most $4\beta^{a-D_0}$ each in log in
either estimate. For an indicator,
$(1+\beta^a H_J)^4\le1+15\beta^{4a}H_J$. Apply (4) on every
sublist in the signed expansion, taking absolute values of
the integrals term by term, and its pure version in the fourth
moment. After division by $M$ the log costs are at most
$$
       C L_a^4\ell(\beta^{a-D_0}+\beta^{4a-D_1}).
$$
Take $D_0,D_1>D_2+4a+10$ using $L_a^4\le C\beta^2$.

Let $G_{B'}=\mathbf1_{\{h_{B'}=0\}}$ in plane form (7).
The signed seminorm of $(1-G_{B'}) U_{B'}$ is at most
$$
 \exp(C L_a^4\beta^{-221/220}+\beta^{-D_2}/4-c\beta/\ell^6)
            \le e^{-c'\beta/\ell^6}.
$$
Use the [second clipped moment (2)](wilson_signed_marks_dec12.md),
(5) and plane form (9) with Hölder exponents $2,4,4$ on the
repetition. The budget includes the reflected tests, so every
copy must have budget at least one. The scalar triangle inequality
therefore verifies plane phase (2) with
$\epsilon=2\beta^{-D_2}$. With $D_2>0$, summing (3) of plane
phase over all intermediate integer budgets gives
$$
 \frac1{Z_4(m)}\int C_m^\eta(1/\beta)
           \prod_{B'\ \mathrm{cells}} U_{B'}\,d\mu_\beta
 \le e^{2M\beta^{-D_2}}(1-e^{-c\beta/\ell^6})^{-M}
 \le e^{3M\beta^{-D_2}} .                                            \tag{6}
$$
Here $d\mu_\beta$ is the original undivided Wilson gauge weight.
The ratio of the two cell counts is $M/M_L=(L/L_a)^4$.
Choose $D_2$ so $3(L/L_a)^4\beta^{-D_2}\le\beta^{-D}$.
This is possible for every fixed polynomial upper bound on $L$.

After repetition of an active large cell with $k'$ rows, its
normalized signed modulus is bounded by
$\beta^{k'/2}\exp(M_L\beta^{-D})$ by complementary minors,
(3) and (6). An empty large cell with zero rows costs one
exactly. With rows only, use
[nested cuts (1)](wilson_nested_cuts_dec13.md) with no scalar
factors, its own grid length $\lfloor\beta^{1/8}\rfloor$ and
degree bound one, valid on the whole mass cap. Apply the ordered
slab inequalities of signed cells §2 to the original product. The mean row count is $k$
and basis changes cost at most $12^{2k}$. This proves (2)
without a restriction of the form $L^4\rho=o(\beta)$ or
a lower bound on the original Pfaffian at fixed links.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
