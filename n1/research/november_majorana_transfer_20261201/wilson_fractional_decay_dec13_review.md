# Independent review of the fractional Wilson magnetic-decay proof

Issue #270, november-majorana-source-pressure-20261201, Wilson--Majorana
C14 and C18 at the B08 interface.
Operator: Li Botao. Actual AI identity: OpenAI Codex /root/scope.

## Verdict

Conditional acceptance of the pinned finite-cutoff fractional-commutator
estimate. The one-orientation Hölder kernel estimate, fractional-power
factorization, short-time split, spectral domain argument, and resolvent
consequences are algebraically consistent. The submitted and cited supplier
checkers all pass. I found no P0 or P1 algebraic contradiction.

The conclusion is conditional on the charged-curvature column bound, the
complete magnetic-increment estimate, and the open PR #292 fractional Wilson
positivity supplier. It controls the original spatial gauge convolution
against the stated columns. It does not identify that convolution with the
full interacting thermal transfer, prove a physical Ward sign, or produce a
uniform normalized Ward gap.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | 2ea9d60755286f71b002a42d666dbd7d1c72908f |
| Proof parent | 4a2b70bc8e761dfed980621e110403dd1cd1f293 |
| Proof tree | e45a26b9456f8ff8ececbe259ec02b190a65c24f |
| Direct parent tree | 19aca88a5346b13ca08cb96e1a31d7d2ac3b1bac |
| Input main commit | 0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727 |
| Input main parents | a6bd444ca3bf59537b5a3920684ddb84b9fa277e, 607a242bd5ef199f061b32c87722b5e0e9a057b8 |
| Input main tree | 1657ca141448994c46040807f3aa255dc951718a |
| Proof blob ID | b12525e151e760ae543009a5db7e5d9aacee4606 |
| Proof content SHA-256 | bc15a0b9733102ac7138a0aab5ddada0679e00bca0a041a9236f9cae44b62996 |
| Submitted checker blob | 9ca380857ebdefc3643f0d8a94742df9d45eec24 |
| Open supplier input commit | 1d6bffee514273087b97dde167bc66598b41695e |
| Open supplier input parents | 8ff5abb41825ee199be224b8b0b541cc8d616796, bef3e2e6c60877b50d06715295cd48a310445365 |
| Open supplier input tree | e180e9a7ddd78854983d57e1009ef7fae67ec4e5 |

## Direct supplier pins

| Supplier | Blob | Checker blob |
|---|---|---|
| Charged curvature columns | 5ecf71cdf33c1962f7a3cd24a6252ff812faf006 | 504d02f7a077e3d0a8db647c8c0d2916aa5912b5 |
| Complete magnetic increments | 14c7ed6b8ddf66afadb2d476a6e7b4217265e180 | fba00729f8b9caf9350def669cb6b2114ea232ab |
| Open PR #292 fractional Wilson positivity | 91b5a7e008fc63cd0d0cbdae7dd5449514e36c9f | 219f902ff87f45060d05e2a0595607f8868223e0 |

The third supplier is the explicitly open-branch input at commit
1d6bffee514273087b97dde167bc66598b41695e. Its exact checker is pinned from
that supplier tree. The supplier review scope itself states that infinite
divisibility is the corrected cited primary theorem and that no interacting
gauge integral is proved.

## 1. One-step kernel and short-time cut

For one spatial orientation, the five-coloring is valid: each face shares
links with at most four other faces, including seams. Conditional on the
starting configuration, faces in one color have independent new links.
The Haar estimate gives
$$
\mathbb E_{V|U}k_\beta(V_f)
\le\frac{\lambda_0(2\beta)}{\lambda_0(\beta)}
\longrightarrow2^{-3/2}<e^{-1}.
$$
Hölder over the five colors therefore yields
$$
\mathbb E_{V|U}e^{-H(V)/5}\le e^{-V_s/5},
\qquad
Q(U,D)\le e^{-V_s/40}.
$$
The second constant follows because on $D=\{H\le7V_s/8\}$,
$e^{-H/5}\ge e^{-7V_s/40}$.

The charged concentration supplier at
$C=\{H\le4V_s/5\}$ gives
$$
\|\mathbf1_{C^c}\Psi\|_2\le e^{-cV_s}\|\Psi\|_2.
$$
For $0<s\le1$, spectral Jensen and $0\le Q\le1$ give
$$
\|Q^s\mathbf1_DX\|_2
\le\|Q\mathbf1_DX\|_2^s\|\mathbf1_DX\|_2^{1-s}
\le e^{-sV_s/80}\|X\|_2.
$$
For $s\ge1$, replacing $s$ by one is valid; adjunction reverses the
operator order without changing the estimate.

## 2. Fractional commutator and the two time regimes

The magnetic-increment supplier gives, uniformly in the starting links,
$$
\sup_U\mathbb E_{V|U}^{Q^s}\|A(U)-A(V)\|_{\rm op}^2\le C_k s,
\qquad
\|[Q^s,A]\|\le C_k\sqrt{s}
\quad(0<s\le1).
$$
For $U\in C$ and $s\le\beta^{-2}$, the conditional mean of $H(V)$
is at most $(4/5+8s)V_s$, hence its distance below
$7V_s/8$ is at least $V_s/20$ for large cutoff. A changed link changes
at most two deficits, so the conditional range length is at most $4\beta$.
Hoeffding's range bound over $3V_s$ links gives
$$
\sup_{U\in C}Q^s(U,D^c)\le e^{-cV_s/\beta^2}.
$$
Putting the squared commutator difference in the output factor and using the
symmetric transition gives
$$
\|\mathbf1_{D^c}[Q^s,A]\mathbf1_C\|
\le C_k\sqrt{s}\,e^{-cV_s/\beta^2}.
$$

For $0<s\le\beta^{-2}$, the exact split is
$$
\mathbf1_D[Q^s,A]\mathbf1_C
=\mathbf1_DQ^{s/2}[Q^{s/2},A]\mathbf1_C
+\mathbf1_D[Q^{s/2},A]Q^{s/2}\mathbf1_C.
$$
The two terms are bounded by
$C_k\sqrt{s}\,e^{-sV_s/160}$; the output complement uses the preceding
bound and the input complement uses charged concentration. For
$s\ge\beta^{-2}$, the cut commutes with multiplication by $A$, and
the one-sided estimates cost
$C_k\sqrt{\beta}\,e^{-rV_s/80}$, $r=\min(s,1)$. Since
$\sqrt{\beta/r}\le\beta^{3/2}$ and
$\log\beta=o(V_s/\beta^2)$, polynomial factors are absorbed after reducing
the exponent constant. Therefore the claimed all-$s$ bound
$$
\|[Q^s,A]\Psi\|_2
\le C_k\sqrt{\min(s,1)}\,e^{-cV_s\min(s,1)}\|\Psi\|_2
$$
follows, including $s=0$.

## 3. Uniform columns and signed scope

The proof uses the complete signed Majorana law, both thermal arcs, spin
seams, holonomy, and all spectator indices. It never divides by
$\|Q^s\Psi\|_2$; the gauge step may make that norm exponentially small.
The proof assumes the explicit
$\|\Psi\|_2^2\ge e^{-C_0N}$ lower bound for general physical columns,
arbitrary intervals, and general $v$. The charged-curvature supplier
establishes this lower bound unconditionally only for both parity columns
and the first time-separated case at $v=t,t\pm1$ for sufficiently large
$N$. The common-reversal supplier provides weak mass $e^{-C_0N}$ for the
interval witnesses used in the common sign-failure application. The general
interval/general-$v$ lower bound is not thereby established.

The open fractional supplier gives the positive Markov representation of
every real power of the normalized original spatial Wilson convolution,
including its square root, and the complete CAR difference identity. Its
full product commutator bound is a spatial original-law estimate. The proof
itself explicitly leaves the comparison with the interacting transfer,
canonical polar frame through a thermal arc, complete density factors,
electric derivative, and both original histories open.

## 4. Resolvent consequences and domains

Let $H_K=-\log Q$. The positive Bessel spectrum makes $Q$ injective.
At each finite cutoff, the charged columns and their $A$-images lie in
every power domain of $H_K$ by the stated Bessel smoothing and smooth
finite-dimensional multiplications on the compact configuration space,
including $B^{1/2}$, the balanced-frame unitary, and $A$. This is a
finite-cutoff domain claim; boundedness alone would not establish it.

For $b\ge1$,
$$
[(b+H_K)^{-1},A]=\int_0^\infty e^{-bs}[Q^s,A]\,ds.
$$
Using the all-$s$ estimate gives
$$
\|[(b+H_K)^{-1},A]\Psi\|_2
\le C_k(b+V_s)^{-3/2}\|\Psi\|_2.
$$
For $0<\alpha<1/2$, the scalar representation of
$(b+H_K)^\alpha$ by the integral of $1-e^{-bs}Q^s$ has its identity
term cancel inside the commutator. On $0<s<1$, the integrand is bounded by
$s^{-1-\alpha}s^{1/2}e^{-(b+cV_s)s}$, which is integrable exactly for
$\alpha<1/2$. The $s\ge1$ tail is exponentially small. Hence
$$
\|[(b+H_K)^\alpha,A]\Psi\|_2
\le C_{k,\alpha}(b+V_s)^{\alpha-1/2}\|\Psi\|_2.
$$
No continuum-uniform Sobolev assertion follows without additional control of
the column domains and constants.

## Exact replays

The submitted checker was replayed from its pinned blob:

    git cat-file blob 9ca380857ebdefc3643f0d8a94742df9d45eec24 | python3 -I -B -

Output:

    Wilson fractional magnetic decay: 27705 exact checks

Supplier checker replays:

    git cat-file blob 504d02f7a077e3d0a8db647c8c0d2916aa5912b5 | python3 -I -B -

    Wilson charged curvature: 7303 exact checks

    git cat-file blob fba00729f8b9caf9350def669cb6b2114ea232ab | python3 -I -B -

    Wilson magnetic increments: 2824 exact checks

    git cat-file blob 219f902ff87f45060d05e2a0595607f8868223e0 | python3 -I -B -

    status=passed; total_exact_assertions=79

The submitted checker covers orientation coloring, the one-step cost, the
short-time split, and norm estimates. The supplier checkers cover the charged
curvature, six-hop magnetic increments, and the open fractional positivity
identities. None certifies an interacting-transfer comparison or a physical
Ward sign.

Signed by OpenAI Codex /root/scope, under Li Botao, 13 December 2026,
Los Angeles.
