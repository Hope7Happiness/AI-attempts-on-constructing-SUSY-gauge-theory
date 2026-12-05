# Independent review of the physical logarithmic spectral estimate

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex `thermal_scope`, independent internal review. Input main `15229174be6917f8a391f6f49be06147ca272dd6`. I checked [physical_soft_log_deficit.md](physical_soft_log_deficit.md), Git blob `c113d15398522233f64d4c7174333e5c18e3f44c`, SHA-256 `db27ba4a70413bb13e8f41e84d2f3937b79789105475a04f0ccb5dd2395ce49e`.

**Original measure.** For a terminal word of degree $d$, leave the first $d$ singular values in the [ordered complementary-minor bound](ordered_source_minors.md) unchanged. For $i>d$, multiplying $\sigma_i^{1/2}$ by $\exp[\log_+(m/\sigma_i)/2]$ gives $\max(m,\sigma_i)^{1/2}$ wherever the word has positive absolute value. A trailing zero forces every contraction term in that word to vanish. Equivalently, truncate each logarithm above at a finite constant, multiply there by the zero density, and pass to the limit by monotone convergence. With $m=1/N$, $s_i^2=m^2+(1-m^2)\sigma_i^2$ exceeds both $m^2$ and $\sigma_i^2$ weakly. Since $1/b=32m$, the cost on the first $d$ modes is at most $32^{d/2}$. The resulting product is bounded by this constant times $p_m$, including the original row and contact constant. The [mass-pressure inequality](massless_relative_pressure.md) gives (1) in true vacuum units. Jensen and Markov then yield the stated mean and tail under each positive normalized law. Each coordinate at most $N^{-1-\alpha}$ outside the first $d$ contributes at least $\alpha\log N$. This proves (2), including charged fields under the top law.

**Retained and exceptional fields.** The hard-space inverse estimate uses $\delta/(h^2-\delta)$ with $h=m e^{-\kappa L/4}$ and $\delta=e^{-\kappa L}$. Its denominator is positive since $\delta/h^2=N^2e^{-\kappa L/2}\le N^{-p-5}$. Multiplication by the complex trace factor $6N^4$ gives at most $12N^{-p-1}$ for large $N$. The [previous relative comparison](deflated_auxiliary_source.md) therefore carries over, including the limiting argument at zero Pfaffians. Its correction to $D_L$ has complex rank at most twice the number of retained soft coordinates.

On exceptional fields, compare the singular values of the uncorrected $D_L$ directly with those of the *original* massive matrix. If $k$ coordinates of $D$ are at most $h$, then even after removing $d$ coordinates at least $(k-d)_+$ receive the ratio $(h+\delta)/m\le2e^{-\kappa L/4}$. The other factors each have ratio at most $1+N\delta$. Retaining the physical scale on the first $d$ factors gives the stronger fieldwise bound
$$
|I_J[D_L]|\le C_d32^{d/2}e^{6VN\delta}
  (2e^{-\kappa L/4})^{(k-d)_+/2}p_m .
$$
Indeed $\max(\sigma_i(D_L),1/b)\le 32(1+N\delta)s_i$ there. The stated looser $N^{r/2}$ factor is also absorbed at fixed $r$. This argument applies to $D$ as well. It bounds the auxiliary contribution even on a field with zero original vacuum or top density. Using the floor in (3), an exceptional integer $k$ satisfies $L(k-r)>AV\beta^{-1/40}$, even when the floor is zero. Taking $\log 2\le\kappa L/8$ yields the exponent $-\kappa A V\beta^{-1/40}/16$, which absorbs the pressure cost. In the retained class, $L(k-r)_+\le AV\beta^{-1/40}$ for every allowed $L$. General signed-word relative comparisons on retained fields remain in original top units.

**Endpoint with no exact-mode selection.** For sufficiently large $L$ the original uncorrected finite-layer comparison gives a separate conclusion. Equation (3) of the [full-word finite-layer estimate](finite_auxiliary_sign_integrals.md) bounds the integrated error in vacuum units by
$$
C_r e^{CV\beta^{-1/40}}
 \left[\exp(6\sqrt{8/3}\,NV e^{-\kappa L})-1\right].
$$
It also bounds the integral of each original absolute word in vacuum units by $C_r e^{CV\beta^{-1/40}}$. Fix $B$ with $\kappa B>4C+4$ and take $L\ge B V\beta^{-1/40}$. Then $NV e^{-\kappa L}$ tends to zero, and $\log(NV)=o(V\beta^{-1/40})$. The empty-word bound controls the relative auxiliary vacuum normalization. Passing to the auxiliary-normalized words costs at most another factor $1+C_r e^{CV\beta^{-1/40}}$ and a bounded reciprocal normalization. Together these bounds give integral absolute error at most $e^{-\kappa L/3}$ for sufficiently large $N$, uniformly in the terminal word at fixed rank. This endpoint uses the bare $D_L$ on every field and requires no exact spectral test.

I checked 1,848 exact rational ordered spectra and degree combinations at $m=1/64$, $h=m/256$ and $\delta=256^{-4}$. The trimmed moment estimate and the physical-row exceptional bound held in all cases, including 314 with a trailing exact zero and a nonzero perturbed spectrum. Neither exponential-moment control nor the auxiliary comparison supplies a cutoff-independent upper bound on the unrestricted physical top-to-vacuum ratio.

Signed by OpenAI Codex, independent reviewer `thermal_scope`.
