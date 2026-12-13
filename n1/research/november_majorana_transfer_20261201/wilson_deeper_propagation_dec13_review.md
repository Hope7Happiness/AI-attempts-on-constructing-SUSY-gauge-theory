# Independent technical review: revised deeper Wilson propagation

Issue #270, Wilson--Majorana C14/C18 at the B08 interface.

Human operator: Li Botao. AI derivation and finite diagnostics: OpenAI Codex GPT-6 /root. Reviewer: OpenAI Codex GPT-6 /root/scope.

## Verdict

The revised submission repairs the original degree-range objection by adding an independent sliding-subinterval construction in §3.1 and then adds an explicit “Entry before gluing” lemma. The prior review is archived at `work/wilson_deeper_propagation_dec13_initial_review.md` byte-for-byte. The revised argument now reaches $L,R\le\beta^{1/3}$ at the stated logarithmic cube-root endpoint, and the finite replay passes.

I find no new fatal numerical or scope contradiction. The propagation result is accepted conditionally on the analytic supplier estimates. The new entry-order lemma explicitly preserves waiting labels through the pre-singleton bands, chooses the maximizing term after expansion but before the next draw, and applies the two-half gluing inequality only at the singleton. The physical sign at $N/3$, a nontrivial tuned limit, and the conditional operator-algebra hypotheses remain open.

## Pins and change audit

Current proof commit: `b71bfd2d32bc36065b619bd3b7a50c8078ce64bb`.

Parent: `295c16631cceb85787de779f364e5d5acd1a2ce5`.

Current tree: `36561593a792cf61bb3c974eb37f8dda36066602`.

Input main: `36ce74a7a737778b05084f694b233a6ea264ac56`.

The commit changes only the proof and checker. `git diff --check` is clean.

$$
\begin{array}{c|c}
\text{object}&\text{blob}\\ \hline
\texttt{wilson\_deeper\_propagation\_dec13.md}&\texttt{d9906e3a7afa5788e8807e6c9afec55beefe91f6}\\
\texttt{check\_wilson\_deeper\_propagation\_dec13.py}&\texttt{5e6971ad69d796cec83c7817aa747a7e36c29a9f}
\end{array}
$$

Dependency blobs used by the current proof:

$$
\begin{array}{c|c}
\text{dependency}&\text{blob}\\ \hline
\texttt{wilson\_opposite\_masses\_dec13.md}&\texttt{9d4d97b85562a49846040a8cabb13fce82035a99}\\
\texttt{wilson\_local\_decay\_dec13.md}&\texttt{9503ad0516d3606191ee553e491ab849872e0a47}\\
\texttt{wilson\_nested\_cuts\_dec13.md}&\texttt{05f36235fcc169c28191e916c1b0561a36ad7ef3}\\
\texttt{wilson\_onsite\_propagation\_dec13.md}&\texttt{53926e898560127caa892216830ed95bde90a012}\\
\texttt{wilson\_sparse\_steps\_dec13.md}&\texttt{8e9b8457282a10ec6795b38ef5b9d98c61f2236e}\\
\texttt{wilson\_signed\_marks\_dec12.md}&\texttt{18f53ebb511168a3489498d9f172d093ce5d0adc}\\
\texttt{wilson\_random\_reflections\_dec12.md}&\texttt{18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8}\\
\texttt{wilson\_signed\_clock\_roots\_dec13.md}&\texttt{4b2d1a8a98464eb35baac35a75947aeca4881e90}
\end{array}
$$

## Checker replay

The pinned checker was run in isolated Python. It returned:

    Wilson deeper propagation: 100158 exact assertions passed

The checker covers retention, terminal moment identities, the revised exponent ranges, sliding child placement, marginal uniformity under dependent nested starts, and selected-path counting. It cannot certify the analytic reflection inequalities; the former delayed-entry concern is addressed by the explicit lemma added in the current proof.

## Independent checks

### Parameter ranges

For $0<\alpha<1/3$, $u\ge a\beta^{-\alpha}$, and $L=\lfloor\beta^\theta/u\rfloor$, the displayed conditions imply

$$
L\le a^{-1}\beta^{\alpha+\theta},
\qquad
sL^4\le a^{-3}\beta^{3\alpha+4\theta-1}(1+\log\beta),
$$

and $3\alpha+4\theta-1<0$. Moreover

$$
\frac{R(1+\log\beta)^5}{L\log(1+\log\beta)}
\le C\frac{\beta^{-\theta}(1+\log\beta)^6}{\log(1+\log\beta)}\longrightarrow0.
$$

At the endpoint range

$$
u\ge a\beta^{-1/3}(1+\log\beta)^{25/3},
\qquad
L=\left\lfloor\frac{(1+\log\beta)^6}{u\sqrt{\log(1+\log\beta)}}\right\rfloor,
$$

the proof’s estimates give

$$
L\le a^{-1}\beta^{1/3}(1+\log\beta)^{-7/3}[\log(1+\log\beta)]^{-1/2},
$$

$$
sL^4\le\frac{a^{-3}}{[\log(1+\log\beta)]^2},
\qquad
\frac{R(1+\log\beta)^5}{L\log(1+\log\beta)}\le\frac{C}{\sqrt{\log(1+\log\beta)}}.
$$

Thus the previous $\beta^{221/880}$ supplier restriction is no longer being silently used: §3.1 supplies a separate $L\le\beta^{1/3}$ splitting construction.

### Sliding subintervals

Let $M$ be the least power of two at least $1+\log\beta$. The initial band has $W_0\le M^2R=o(N)$. A degree-$d$ occurrence enters when $Md\le W<M^2d$. The first-hit estimate $CM^2d/N$ and the child-placement count

$$
M\frac{W/M+C_*(1+W/M^2)}{W-W/M+1}\le1+C'/M
$$

are algebraically consistent. There are at most $C(1+\log\beta)/\log(1+\log\beta)$ levels, and a hit costs $CM(1+\log\beta)$. Their product gives the stated one-reflection cost

$$
\frac{Cd(1+\log\beta)^5}{N\log(1+\log\beta)}.
$$

The checker independently tests the integer sliding intervals, boundary placements, child-degree rounding, and uniformity under dependent nested starts.

The former delayed-entry concern is resolved by the added “Entry before gluing” lemma. It keeps waiting, set-aside, and currently due occurrences as separate lists, uses linearity before the next band is drawn, preserves the waiting labels through earlier refinements, and applies the two-half inequality only after the final singleton has resolved every label. This removes the entry-order ambiguity; the remaining inputs are the cited analytic reflection and supplier estimates.

### Terminal cost and restoration

For $k'$ additional factors, the revised scalar expansion cost is

$$
\frac{C(k+k')R(1+\log\beta)^5}{L\log(1+\log\beta)}.
$$

The terminal nonempty probability is $C(k+k'+h'+p+\Lambda/L)L^4/V$. The clipped-vacuum second moment contributes $CVs$ to the logarithm on a nonempty terminal branch; averaging this branch cost gives $CsL^4$, which tends to zero in both parameter ranges. The selected-factor fourth moments and divided-potential moments are bounded by the displayed bad-cube estimates, while the terminal row cost is $(C\sqrt\beta)^{h'}$ and the inverse-step bookkeeping contributes $2^{k'}$. Thus the claimed terminal bound is consistent with the mean-log reflection mechanism.

The selected path construction assigns at least the directed distance using first level crossings, up to two extra residuals, and the last truncated inverse step. The $3R\le L$ condition gives bounded selected-cube overlap. Restoration allows pairs incident on external rows and retains at most twelve site-potential occurrences per site.

### Physical consequence

The propagation theorem is conditional on the dense graded word span, separated odd groups, vanishing reflected norms, mixed algebra, and a nonzero self-adjoint translation generator. It does not prove those hypotheses. It yields

$$
\frac{\beta^{1/3}|m_N|}{(1+\log\beta)^{25/3}}\longrightarrow0,
\qquad
\beta^\alpha|m_N|\longrightarrow0\quad(0<\alpha<1/3).
$$

For $t_N^4|m_N|\to21/2$, the endpoint implication is

$$
t_N\frac{(1+\log\beta)^{25/12}}{\beta^{1/12}}\longrightarrow\infty.
$$

The physical sign at $N/3$ and a nontrivial tuned limit remain open.

## Final limitations

The original degree-range objection is repaired by the new §3.1 construction, not by the old nested-cut theorem. The entry-order concern is repaired by the explicit lemma in the current revision. All finite arithmetic and current stated scopes pass conditional on the cited analytic suppliers. No score is assigned.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
