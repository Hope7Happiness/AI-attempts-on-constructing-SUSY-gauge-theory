# Exact factorial tests for the full terminal mass and a homogeneous comparison

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

This checks [the factorial criterion and complete-matrix
example by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7674189655)
on their input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.
The test in §2 also allows any homogeneous mass with
bounded vacuum ratio. The complete auxiliary calculation
in §3 concerns the information in the homogeneous data.

## 1. Exact coefficients in one positive physical law

Keep [mass marks (1)–(4)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**,
[susceptibility (1)–(3)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**,
[calibration (1)–(4)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556** and
[the terminal normalization criterion](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**.
Use $N=32b$ with $b=3^j\ge3$, $V=N^4$, $r=12\cdot32^4$,
$R=r/2$, $x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$.
Keep $\beta/\log N$ in a fixed compact positive interval.
The physical law is the full thermal adjoint half overlap,
positive Majorana exponent, periodic links and spatial
spin, antiperiodic temporal spin and the original smooth
collar. For the transported terminal coisometry $Q_b$,
$H_b(s,t)$ uses masses $x_b s,x_b t$ on the range of
$Q_b^T$ and the orthogonal complement. Its
nonnegative monomial law has corresponding counts
$A\le R$, $B\ge0$ with $S=A+B$ even. The gauge integral
is included. The full top is $s_b^R H_b(1,0)$ with
the original ordered noise contacts.

With $Z_m=H_b(m/x_b,m/x_b)$, use $0<u<1$ determined by
$\mathbb E_{u,u} S=1$ for large $N$. Thus
$1\le Z_{x_bu}/Z_0\le2$. For every even $2\le a\le R$
let $h_a=[s^a]H_b(s,0)$, the corresponding integrated
coefficient. Then

$$
 \boxed{\begin{aligned}
 \frac{h_a}{Z_0}
    &=\frac{Z_{x_bu}}{Z_0}u^{-a}
         \mathbb E_{u,u}\!\left[\binom Aa\mathbf1_{\{S=a\}}\right],\\
 \frac{H_b(1,0)}{Z_0}
    &=1+\frac{Z_{x_bu}}{Z_0}
       \sum_{\substack{2\le a\le R\\{\rm even\ terminal\ counts}}}
            u^{-a}\mathbb E_{u,u}\!\left[\binom Aa\mathbf1_{\{S=a\}}\right].
 \end{aligned}}                                                       \tag{1}
$$

Indeed on $S=a$, $\binom Aa$ is zero unless $A=a$
and is then one. This selects exactly $B=0$ and the
homogeneous weight $u^a$. There is no division by a
fieldwise vacuum. The constant term is $Z_0$ including
all gauge sectors in the original definition.

Consequently the complete fixed-resolution criterion
holds if and only if each of the displayed expectations
is bounded by $C_a u^a$ with constants independent of
the cutoff. This uses positivity, the fixed finite list
of counts, and $2^{-R}\le s_b^R\le1$. Singular sectors
can contribute at every available positive degree.

## 2. The complementary count at a positive second mass

For any $0<v\le1$ with $Z_{x_b v}/Z_0\le C_0$ and
every even $2\le a\le R$, consider only the factorial
moment on $S=a$ in (1), with $v$ in place of $u$.
The same identity holds with this normalization.
There is also a positive estimate without the condition
$S=a$. For $0<q\le1$ and even $a\ge2$,

$$
 \boxed{\displaystyle
 0\le v^{-a}\mathbb E_{v,v}\!\left[\mathbf1_{\{A=a\}} q^B\right]
                  -\frac{h_a}{Z_{x_b v}}
       \le v^{-a}q^2\Pr_{v,v}(A=a,\ B\ge2).}                        \tag{2}
$$

Parity gives $B\ge2$ whenever $A=a$ and $B>0$.
The left expectation equals
$[s^a]H_b(vs,vq)/Z_{x_bv}$. Thus at $q=v^{a/2}$
the error is at most the indicated probability. At the
calibration it is at most $C\delta/a$ where
$\delta=32^4\beta^{-1/220}(\log\beta)^4$ by the mean
bound of calibration (4).

In particular at the **single** strictly positive
complementary argument $u^{1+R/2}$, set $q=u^{R/2}$
and sum the even terminal degrees including zero.
Writing $H_b^{\rm ev}(1,t)=[H_b(1,t)+H_b(-1,t)]/2$
for this positive coefficient sum gives

$$
  0\le\frac{H_b^{\rm ev}(1,u^{1+R/2})-H_b(1,0)}{Z_0}
       \le C(\delta+u^R).                                           \tag{3}
$$

Indeed for $A=0$, $B\ge2$ the error in units of
$Z_{x_bu}$ is at most $q^2$. For the other even
counts sum (2) with $v=u$ and $u^{-a}q^2\le1$.
The sum of probabilities is at most $\mathbb E_{u,u} A$.
The even part can be read directly by an event of
the positive law without evaluating a signed Pfaffian.
This estimate leaves the size of the even sum open.

## 3. Verification of the auxiliary example

Here use complete auxiliary circle matrices at the
same dimension $12V$. Use the real charge convention
$C=-\mathrm{spinJ}\,\mathrm{chir}$ and donor matrices of
[neutral repeated marks (6)–(8)](overlap_neutral_repeated_marks_dec13.md)
**24844734a573390f5b6d2fae893c6aac1ea18e22**.
Use all $3V$ four-spin blocks. The terminal set consists
of $R/2$ such blocks. Distinguish $k$ blocks there and
$k$ in its complement, $2\le k\le R/2$ fixed. On
$M=3V-R/2-k$ remaining complementary blocks take
$D=(1+\gamma_4\,\mathrm{chir})/2$. The other terminal
blocks have $D=1$. In the base configuration all
distinguished blocks have $D=1$. In configuration
$j=0,\ldots,k$ set the first $j$ distinguished terminal
blocks and first $k-j$ distinguished complementary
blocks to $D=0$ with all other distinguished blocks
at one.

By the cited Clifford identities these choices respect
charge, antiunitary symmetry, chirality and the circle,
and the Hermitian kernel $\mathrm{chir}(2D-1)$ squares
to one. Every index is zero. The excited nullity is
$4k$. Each bulk block has squared singular values $1/2$
and contributes one to
$\operatorname{Tr}D^\dagger D(1-D^\dagger D)$, giving
$M\ge12V/128$ eventually. By [the charge orientation §2](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13** each
four-spin charge block has Pfaffian $-1$. The raw
block Pfaffians are $-1$, $-m^2$ and $-(1+m^2)/2$
for identity, zero and bulk respectively. Extracting
the full factor $(-1)^{3V}=1$ gives the positive
factors $1$, $m^2$ and $(1+m^2)/2$ used below.

Use $0<\delta<1$ as above for sufficiently large $N$.
The base has probability $w_0=x_b^{2k}\delta^2/(1+x_b^{2k}\delta^2)$.
The two choices for the remaining conditional law are

$$
 \pi^\pm(j)=(1-\delta)\mathbf1_{\{j=0\}}+
    \delta\,2^{1-k}\binom kj\mathbf1_{\{(-1)^{k-j}=\pm1\}}.
$$

The binomial theorem gives normalization. Applying
$(z\partial_z)^h$ to $(z-1)^k$ at $z=1$ gives
agreement on every moment of order $0\le h<k$.
The common mean of $j$ is $\delta k/2$. With
$Z_0=w_0 2^{-M}$ direct multiplication yields

$$
 \frac{H^\pm(s,t)}{Z_0}
   =(1+x_b^2t^2)^M\left[1+\delta^{-2}
         \sum_{\substack{0\le j\le k\\{\rm terminal\ zero\ blocks}}} \pi^\pm(j)s^{2j}t^{2(k-j)}\right],
 \qquad
 \frac{H^\pm(t,t)}{Z_0}=(1+x_b^2t^2)^M(1+\delta^{-2}t^{2k}).
$$

Here $j$ counts distinguished terminal zero blocks.
At every homogeneous mass, conditional on the total
$S$, the base or excited choice and the bulk count
have the same joint distribution in the two laws.
Only on the excited part is there an additional
terminal count, $A=2j$ with the indicated conditional
law, independent of the bulk. Hence all conditional
moments through order $k-1$ agree, including
$\mathbb E[A\mid S]\le\delta S/2$ since excitation
requires $S\ge2k$. The homogeneous pressure difference
at one is bounded by $M x_b^2+\log(1+\delta^{-2})$,
at most $C V\beta^{-221/220}$ for large $N$. Yet

$$
       \frac{H^+(1,0)}{Z_0}=1+\frac{2^{1-k}}{\delta},
              \qquad \frac{H^-(1,0)}{Z_0}=1
$$

since only $j=k$ survives in the excited part.
Thus the stated homogeneous data do not establish the
coefficient estimates (1) in general. The auxiliary
matrices do not implement the gauge links or transported
frame. This does not refute a physical bound.

[Exact checks](check_overlap_factorial_test_dec13.py)
test the positive criteria, complementary power,
binomial cancellation and complete polynomial mixture.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
