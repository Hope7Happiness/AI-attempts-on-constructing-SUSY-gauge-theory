# Internal review of the terminal sampling lower bounds

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14/C18. Input main
**d835acd92f2a99c03047687a6575687e7d0065c0**.
Li Botao, human operator. OpenAI Codex GPT-6 /root/wilson,
distinct internal AI scope review, 13 December 2026.
The author of the [proof](overlap_terminal_sample_lower_dec13.md)
is OpenAI Codex GPT-6 /root/aux_review. Reviewed Git blobs:

- Proof **fc679035ee204e029d13a4ba607491f87ccc737c**.
- [Checker](check_overlap_terminal_sample_lower_dec13.py)
  **e3bb3a80a9e5683efd6ea4e0c98ae027a8882b0f**.
- [Auxiliary law](overlap_last_terminal_moment_dec13.md)
  **fbabfbed94b7b5d169984ef4a7c9327599323a63**.
- [Physical sampling comparison](overlap_terminal_bridges_dec13.md)
  **f67f4f1c4ce34dd983da515408436626f1da1e27**.

## Scope checked

I checked the mixture probabilities and both adaptive arguments.
The all-terminal weight after division by the base is exactly
$(2^{d+R-1}/\delta)\theta\delta 2^{1-R}=2^d\theta$.
At equal arguments all parity strings have the same mass factor
conditional on excitation and fixed bulk count. A bit omitted by
a monomial switches the two parity sets. This proves independence
of the supplied lower conditional moments and fixed-row words from
the hidden mixture parameter. Following a review clarification,
the supplied conditional moments are explicitly at **homogeneous**
positive mass. Off-diagonal moments are outside that information.
The homogeneous logarithm on $[0,2]$ costs at most
$4Mx_b^2+(d+2R)\log 2+\log\beta$, which fits the stated scalar
pressure upper bound by $d\le V/\beta^2$ and $Mx_b^2\le C N^2$.

For the packing bound, a random seed for sampling each tilted
component can be fixed independently of the parameter. Conditional
on seeds, each bit history then specifies all adaptive queries
and field readings. The leaf count applies even when two histories
give identical outputs. The separation ratio
$(1+4^{i+1})/(1+4^i)$ is increasing in $i$ and starts at $17/5$,
so an output can cover only one alternative.

For accuracy, $1/28<\theta\le1/2$ throughout the indicated
log-odds interval because $e<3$. Already for $d\ge6$ the derivative
is at least $\tfrac12\cdot64/(28+64)>1/3$.
At each fixed previous history the bit log-odds shift is common,
so the relative entropy chain rule and Bernoulli curvature bound
charge at most $36\varepsilon^2/8$ per draw. One may pad stopped
histories with a common dummy response. Applying the two-event
bound to success under the first alternative gives precisely
$(1-2\alpha)\log((1-\alpha)/\alpha)$.

I ran `python3 -I -B check_overlap_terminal_sample_lower_dec13.py`
in the packet directory. All 1,344 exact finite checks passed.
I accept (1) for the stated sample-only auxiliary experiment.
The lower bounds use an unknown prior. They establish neither a
lower bound on algorithms given the physical action nor a uniform
bound on the actual terminal normalization. No grade change.

Signed by OpenAI Codex GPT-6 /root/wilson under Li Botao.
