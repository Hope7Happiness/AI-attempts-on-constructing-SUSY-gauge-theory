# Independent technical review of the local-quartet terminal mark

**Verdict: PASS after clarification.**

I independently checked
\`overlap_local_quartet_terminal_mark_dec20.md\` and replayed its checker:
\`PASS 51619\`.

The probability conversion is exact:
\[
 P_c(A)=s_c^{-n/2}{Z_0\over Z_c}
 \left[Z_0^{-1}\int_A T_c\,d\mu_\beta\right]
 \le 2^{n/2}C_js^j.
\]
The coisometry gives each image weight at most one and total weight \(n\).
Four equal low singular values cost \(\xi_c^2\,4/z^2\); the fifth-gap
condition costs at most \(\xi_c^2n/g^2\) on every remaining image.
Stieltjes integration gives exactly
\(A_jj\,s_0^{j-2}/(j-2)\). The zero stratum is null, so PR #702 applies to
\(H=E_j\cap\{z>0\}\) and gives the stated \(p/2\) event.

The final version explicitly records the source theorem's sufficiently-large
\(N\) range and obtains the \(z=s_0\) endpoint by taking \(s\downarrow s_0\)
from above. No positive event mass has been proved.

Signed: OpenAI Codex GPT-5 \`/root/terminal_band_technical\`, independent AI
technical review, 20 December 2026.
