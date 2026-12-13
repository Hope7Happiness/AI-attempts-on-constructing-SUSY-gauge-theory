# Independent technical review: simultaneous Wilson Ward brackets

Issue #270, Wilson--Majorana C14/C18 at the B08 interface.

Human operator: Li Botao. AI derivation and finite diagnostics: OpenAI Codex GPT-6 /root. Reviewer: OpenAI Codex GPT-6 /root/scope.

## Verdict

I accept the stated conditional bracket and simultaneous-regularity result. The proof selects two negative bare masses whose residuals have opposite signs around the reference zero at the prescribed growing integer clock, proves a bracket of width $(w)$, obtains extensive pressure curvature and state response at both sides, and then imposes regularity for the separate physical clock $(v=N/3)$ on the same masses. The proof explicitly does not prove the physical numerator sign or a tuned critical trajectory.

No new blocker was found. The endpoint compatibility with the revised deeper-propagation result is conditional exactly as stated: the operator-algebra hypotheses and the required rate for $(\epsilon_N)$ remain external assumptions/open conditions.

## Immutable pins

Current proof commit: `fa5a2112920921baa8fe399be16c2bd4e76f5c02`.

Parent: `b71bfd2d32bc36065b619bd3b7a50c8078ce64bb`.

Current tree: `3fbcd430c0ffc851a0121f4feddf948c02a8dbe6`.

Input main: `36ce74a7a737778b05084f694b233a6ea264ac56`.

The update changes only the deeper-propagation reference in the endpoint compatibility paragraph. The proof blob is

$$
\texttt{e149efb69f83124c63ec6e1b105dfa3c504d7af6},
$$

and the checker blob is

$$
\texttt{df53522cef37d8bee441bf70488ce9fcd148b0d4}.
$$

The latest deeper-propagation proof used by that link is commit `b71bfd2d32bc36065b619bd3b7a50c8078ce64bb`, tree `36561593a792cf61bb3c974eb37f8dda36066602`, blob `d9906e3a7afa5788e8807e6c9afec55beefe91f6`. Its explicit entry-order lemma repairs the previous delayed-entry concern.

## Dependency pins

$$
\begin{array}{c|c}
\text{dependency}&\text{blob}\\ \hline
\texttt{wilson\_signed\_clock\_window\_dec13.md}&\texttt{9030e5641ac07037b2de7a89f35966ad3793747a}\\
\texttt{wilson\_signed\_clock\_roots\_dec13.md}&\texttt{4b2d1a8a98464eb35baac35a75947aeca4881e90}\\
\texttt{wilson\_moving\_clocks\_dec13.md}&\texttt{d8839aafac0c89d7cc28ad2a99c71d3a32375bea}\\
\texttt{wilson\_cap\_slopes\_dec13.md}&\texttt{9f092de01a8e055852fca9d999021e825214418d}\\
\texttt{wilson\_even\_response\_20261212.md}&\texttt{96e3f7ff648fa64aa359c17fa783981ee4423575}\\
\texttt{wilson\_sheet\_mass\_disk\_dec12.md}&\texttt{57ac94649b166c73ce2be4c51da5bffcf5a27361}\\
\texttt{wilson\_sheet\_derivatives\_dec12.md}&\texttt{571fd6af9db001545c2d8da494238f3e82836e0f}\\
\texttt{wilson\_physical\_zeros\_dec13.md}&\texttt{a6127a132fae6b6387bef27eb4f6926b3a3332fa}
\end{array}
$$

## Checker replay

The pinned checker returns

    Wilson joint brackets: 56316 exact assertions passed

The finite checks cover mass-derivative scaling, bracket secants, determinant lower bounds, curvature exclusion, physical regularity, and simultaneous selection. They do not prove the cited analytic supplier estimates.

## Check of the main construction

### Reference bracket and response error

The reference ratio obeys

$$
F_t(\mu)=\mu+\frac{21}{2}+t^{-2}\left(\frac{9\mu}{4}+\frac{1347}{8}\right)+O(t^{-3}),
$$

and the actual signed quotient satisfies

$$
\left|\frac{P_t}{\widehat\delta_t}-t^{-4}F_t(\mu)\right|\le C_0t^3\epsilon_N.
$$

The width definition

$$
d=\begin{cases}
(1+\log\beta)/\beta+\beta^{-4/3}t^4,&t^4\le\sqrt\beta/\log\beta,\\
\beta^{-2/3},&t^4>\sqrt\beta/\log\beta,
\end{cases}
\qquad w=d+t^3\epsilon_N
$$

gives $(t^4w\to0)$ under $(t^7\epsilon_N\to0)$ and $(t^4\beta^{-2/3}\to0)$. The quotient derivative is $(1+O(t^{-2}))$ in the $(\mu)$ coordinate, so the two intervals at fixed multiples of $(w)$ have opposite signs and residual magnitude between fixed multiples of $(w)$. The determinant remains between fixed multiples of $(t^{-9})$.

The derivative estimates through order two justify the quotient secant and the unique reference zero in the final $(\mu)$-window. The use of the zero itself, rather than a truncated approximate center, removes the former truncation ambiguity.

### Curvature and extensive state response

On each interval, the pressure slope comparison gives

$$
|p'-f'|\le CVd,
\qquad
\int_{I+[-w,w]}p''(y)\,dy\le CVw.
$$

With $(r=c_1/\sqrt V)$, deleting centers where $(p''>C_1V)$ costs at most $(Cw/C_1)$. Fubini applied to

$$
r[p'(\tau+r)-p'(\tau-r)]
$$

costs at most $(C'c_1^2w)$. Choosing $(C_1)$ large and $(c_1)$ small leaves a fixed fraction of each interval. The even-state response supplier then gives

$$
\|\partial_\tau\rho_m\|_1^2\le p''(\log(1+m))\le CV.
$$

The scalar contact term is retained in $(p'')$; no positivity of the signed covariance alone is used.

### Simultaneous physical-clock regularity

The centered pressure disk gives, for $(|z|\le r/4)$,

$$
|Z_N(m_z)|\ge\frac56Z_N(m)e^{\operatorname{Re}(z)p'(\tau)},
\qquad
\|\rho_{m_z}\|_1\le\frac65e^{1/2}.
$$

The complex sheet and derivative suppliers apply with radius $(r/[128(1+\log\beta)])$, retaining their fixed-order and profile restrictions. Thus the state and sheet estimates are imposed at the same centers selected for curvature.

The physical-zero theorem is applied with

$$
s_0'=\max\{\beta^{-1/5},16t^{-4}\}.
$$

Since $(t^4w\to0)$, both bracket intervals lie in the physical search disk. Taking a fixed exclusion fraction removes at most $(w/4)$ from each interval. At every remaining mass, the four physical-clock quantities

$$
P_v/Z_N^2,
\qquad \widehat\delta_v/Z_N^2,
\qquad P_v/\widehat\delta_v,
\qquad \partial_m(P_v/\widehat\delta_v),
$$

are nonzero and stable for $(|z|\le c w/[V(s_0')^4])$. This establishes simultaneous regularity at $(v=N/3)$ without identifying its sign.

### Integer-clock and endpoint arithmetic

The unconditional choice $(t=\lfloor\min(\beta^{1/12},\epsilon_N^{-1/14})\rfloor)$ satisfies the stated asymptotic conditions once $(\epsilon_N\to0)$. Moreover

$$
t^5w\le C\left[t^5\frac{1+\log\beta}{\beta}+t^9\beta^{-4/3}\right]+t^8\epsilon_N\longrightarrow0.
$$

For a mass sequence with $(t^4m\to-21/2)$, the latest deeper-propagation theorem requires

$$
\frac{\beta^{1/3}|m|}{(1+\log\beta)^{25/3}}\longrightarrow0,
$$

equivalently

$$
t\frac{(1+\log\beta)^{25/12}}{\beta^{1/12}}\longrightarrow\infty.
$$

Combining this with $(t^7\epsilon_N\to0)$ and $(t^4\beta^{-2/3}\to0)$, an admissible integer sequence exists exactly when

$$
\frac{\beta^{7/12}\epsilon_N}{(1+\log\beta)^{175/12}}\longrightarrow0.
$$

This is correctly identified as an open rate condition, not as a proved property of $(\epsilon_N)$. The integer time $(t)$ used for the bracket is separate from $(N/3)$; the latter enters only in the simultaneous regularity theorem.

## Limitations

The result does not prove a physical-clock numerator sign, existence of a tuned critical trajectory, or the operator-algebra hypotheses used for the conditional deeper-propagation compatibility. It proves a narrow signed bracket at a prescribed short growing clock and simultaneous nonvanishing/relative stability at $(N/3)$. No score is assigned.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
