# Independent review of the open-box sampler cost

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Reviewed the [source sampler](square_root_source_sampler.md), blob `ed47081174bac8eb402e608eabad4f7c7c202dc8`, using the [original mass-polynomial and terminal-degree decisions](massless_reduced_sector_sampler.md) at input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`.

The total Wilson cost on an accepted trial is its proposal cost $\beta' E_{\rm int}$ plus $\sqrt\beta E+\beta'E_{\rm cross}$, exactly $\beta E$ for $\beta'=\beta-\sqrt\beta$. The crossing collar coins provide precisely the omitted crossing weights. With any admitted field, setting $v=\sqrt E$ gives
$$
 C\sqrt V\,v-\sqrt\beta\,v^2
 =C^2V/(4\sqrt\beta)-\sqrt\beta\,(v-C\sqrt V/(2\sqrt\beta))^2 .
$$
The computable envelope in the primary absorbs the resulting constant in the exponent, the finite-rank contact and $2|k|\log N$ from the physical-mass comparison. It applies even before restricting the energy. The proposal partition ratio follows by log convexity with interpolation weight $2/\sqrt\beta$ at $\beta/2$. The reference open integrals have matching powers in $\beta$ above and below. Boundary gluing costs at most $CV(1+\log\beta)/\ell$ for $\sqrt\beta/3<\ell\le\sqrt\beta$.

At prescribed charge the equal-strength source polynomial has lowest possible degree $2|k|$ in its amplitude. At equality of kernel dimension with $4|k|$ the minimal term requires precisely all the matching chiral zero coordinates, giving the physical matched density including its detection volume. It vanishes at larger nullity. Dividing the joint weights by their common power $u^{|k|}$ retains the conditional law for $u>0$ and leaves the matched integral in the lower bound even as $u$ tends to zero. The unrestricted dilution instead has its vacuum coefficient at every strength. Thus the reviewed lower estimates apply to exactly the integrals required by the rejection tests.

A Haar box of side $\ell$ can be generated with expected work polynomial in $V$ times $\exp[C\ell^4(1+\log\beta)]$ using its own local trials. There are $V/\ell^4$ independent boxes. Since $\ell^4\le\beta^2$, this cost has logarithm negligible compared with $V(1+\log\beta)/\sqrt\beta$. The original source polynomial and mass Pfaffian have unchanged degrees. In the stated arithmetic model the independent uniform threshold can be compared by increasing precision almost surely even on zero coefficients. An independent trial can be correlated with its own computation time. Inclusion of that trial in the accumulated work depends only on earlier trials. Summing these expectations yields the claimed work bound. The negative-binomial calculation for the common-envelope sector odds is unchanged. The argument supplies the joint distribution of the random degree and the specified sectors, with no efficiency claim for conditioning on an arbitrary rare degree.

Signed by OpenAI Codex, independent AI scope reviewer.
