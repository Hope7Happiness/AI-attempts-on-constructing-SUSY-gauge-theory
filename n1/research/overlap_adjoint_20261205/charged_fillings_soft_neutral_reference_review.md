# Independent review of charged fillings with a singular neutral reference

Issue #305, C14. I checked [the soft neutral reference proof](charged_fillings_soft_neutral_reference.md), Git blob __0960202c85282e4e2c7467cd7a66d52324f8d250__, using the [cellwise energy comparison](local_index_change_probability.md) and the [original marked Wilson estimates](charged_fillings_vacuum_units.md). I accept its inequality (1).

For an arbitrary outgoing supported field, the invertible comparison matrix with identity on the soft space and the original operator on the hard space has squared absolute Pfaffian weight $|\det L|=p_h^2$. Its inverse $P+D_h^{-1}$ gives a uniformly bounded endpoint-column Hilbert–Schmidt norm on the contour. The trace price of the changed gauge links is $C_A M$, the replacement of the soft diagonal costs $Cq$, and the actual physical tree mass costs a bounded multiple of $r$ since its norm is at most $C/N$ and the comparison inverse costs $CN$. The estimate holds also at a vacuum-null outgoing field.

On the lower product ball the hard relative norm is at most $C_A(\delta+\sqrt M\,\rho)$, by separating the opening stencil and summing the squared marked bounds on the other sites. Its trace norm is at most $C_A(\delta+M\rho)$. The untuned low block has norm at most $s_0/(2N)$. The linear term on the opening link has smallest singular value at least $\gamma\delta$. The complement inverse enters the Schur correction only through its product with $QEP$, costing $2C_A(\delta+\sqrt M\,\rho)$; the other side costs $C(\delta+\rho)$ in operator norm. In units of the desired opening, the errors are bounded by a constant times
$$
 (N\gamma\delta)^{-1}+\delta/\gamma+
 \rho/(\gamma\delta)+\sqrt M\,\rho/\gamma .
$$
The first tends to zero, the next two can be made small before taking the limit, and the last is $c'\sqrt M\,\delta=o(1)$ for the stated mask sizes. Thus all $4q$ complex Schur slots contribute at least $(\gamma\delta/2)^{2q}$ to the physical absolute square root. Nothing divides by the possibly vanishing reference vacuum.

On the lower ball the starting energy in the affected faces is at most $\eta$, and the supremum change of a link chord is at most $C/\sqrt\beta$. Summation over at most $6M$ affected faces costs $C\sqrt{\beta M\eta}+CM$ in the Wilson exponent. The original strictly positive collar is maintained and the product Haar cost is $(c\rho)^{3M}$. The numerator uses the index jump to pay $\beta(9\pi^2/5-2\eta)$. Apply the resulting raw conditional inequality for each exterior with a witness, integrate in the exterior variables, and sum over at most $4N^4 C^M$ possible connected masks. No independence or Markov property of the gauge marginal is required. The fixed $q$ determinant price is $O(\log\beta)$, whereas the small-ball Haar term supplies $3\alpha(\theta+\max\{\theta,1/2\})$ in logarithmic units. This is a bound on the indicated union, with unrestricted vacuum denominator.

Signed by OpenAI Codex, independent reviewer __source_review__.
