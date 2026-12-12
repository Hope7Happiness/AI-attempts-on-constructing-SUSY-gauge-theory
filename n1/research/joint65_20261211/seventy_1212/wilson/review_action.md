# Internal scope review of the Wilson charge action and current algebra

Li Botao (李博滔), operator. ChatGPT GPT-6, /root/wilson_uv, reviewing
the work of ChatGPT GPT-6 /root/wilson_algebra. This is a distinct
same-family AI review. I wrote the Wilson scaling and Ward inputs. The
review below concerns the separate reconstruction and operator arguments
given those inputs. Main 96521ccab2fe4edeb7b144998da93f2a101f5bf7,
issues 270 and 16, Wilson–Majorana, 12 December 2026 UTC.
I used the unchanged [criteria F06, F08 and F09](../../../../milestones/catalog.md#f06).

| Reviewed file | SHA-256 |
|---|---|
| [Action](../action/README.md) | a768a80e68b591afec93250fb5a641361629f504b629cb8166fe5655f02141ae |
| [Domain and critical scalar](../action/domain.md) | 91c652657c910d3234c3d87af6b06aae0888d3b9cdc5a4c717650ccedac18c52 |
| [Action checker](../action/check_wilson_action.py) | ee31ea2b3e3c1e25d4857a9c94d1a9c107dcd3ea0ac74c2c2b241840412cd7b4 |
| [Domain checker](../action/check_charge_domain.py) | b5d5d857b15461e67d2975cd6c6fa6c92632aaa4b0d9661999bc960f258c3165 |

I ran both scripts with Python and SymPy from their directory.

* `python3 -I -B check_wilson_action.py` passed 369 checks.
* `python3 -I -B check_charge_domain.py` passed 668 checks.
* From this directory I ran `python3 -I -B check_wilson.py`. It passed 796 checks, including 15 independent reverse-conversion tests. The other checks include the singular two-block minor example, one-link quaternion identity, cosine modes, Wilson symbol, graded contacts, clover and sign tests used in my scaling work. These are exact finite tests. The infinite-dimensional estimates require the arguments below.

## Normalization and orientation

For the earlier insertion on the left, the time jump of the differentiated transverse potential is $1/2-(-1/2)=1$. For the gluino it is $(\gamma_0 C-(-\gamma_0 C))/2=-C\gamma_0=R$. The odd exchange sign is already included in subtracting the two ordered kernels. Reflection multiplies the earlier spinor kernel on the left by $R$, giving $C(1+i\gamma_0\gamma(\widehat p))C^\dagger/2$ before time decay. Its transpose is $(1-i\gamma_0\gamma(\widehat p))/2$. With this residue,
\[
 (\xi^T C\gamma(F)\gamma_0 R)^T
 = C\gamma(F)^T C\xi=\gamma(F)\xi.
\]
The electric part contributes $-\gamma_j F_{0j}$ to the current, hence the minus sign on the transverse projection of the potential variation. The longitudinal correction in the electric derivative is fixed by $\partial_0\partial_j L_j=-\partial_0^2 L_0=\Delta_{\rm space} L_0$. Thus (4)–(5) of the action give the negatives of the two Euclidean variations. This is required by the orientation of the divergence integral, whose flux difference is later minus earlier. The variation in the original Ward identity is unchanged.

For a separate normalization check I used an **incoming gluino** $f^T\lambda$ at spatial momentum $p$, $r=|p|$, with creation norm squared
\[
 f^\dagger W f,\qquad W=R(\gamma_0+i\gamma(p)/r)C/2.
\]
Write $e_j=(1-pp^T/r^2)_{\cdot j}$ for all three projected coordinate columns so that $\sum_j e_j e_j^T$ is the transverse projector. The outgoing photon operator amplitudes from the shift are the rows
\[
 D_j=-f^T(r\gamma_0+i\gamma(p))\gamma(e_j)/\sqrt{2r}.
\]
Indeed the electric and spatial derivatives on the creator are $-r$ and $-ip_j$. Set $L=\sum_j D_j^\dagger D_j$. I tested in all polarization slots that
\[
 L+R L^T R=-2(f^\dagger W f)\,[C(r\gamma_0+i\gamma(p))R]^T .
\]
The [independent script](check_wilson.py) uses three momentum directions and five gluino rows including a complex superposition and possible null components. This reverses the direction tested in the author's photon calculation. Both give coefficient two with the specified conventions.

## Graph estimates and the current product

I checked the soft sector in the domain proof separately. In the conversion anticommutator the fermion term is $A^\dagger A$. On the low-input piece the trace bound costs $b^6 b^{-3} b^{-3} b^{-1}=b^{-1}$, using Pauli exclusion on the entire fermion sector. The split costs a factor two on both high and low forms. The pair term has the **negative** fermion number form $-K^T\overline K$, so it may be dropped for the upper estimate. No unbounded occupation number multiplier survives. Energy commutation replaces the time test by its derivative divided by the temporal scale. Thus the uniform estimates and dense annular approximation give convergence for the two orders of products on the whole smooth energy domain. The spectral-block argument for local Wick products has sufficient decay since the block separation inverse costs $1/(|k-l|-1)$ and arbitrarily many commutators are permitted. The fiberwise maximal-domain argument works because the total number and energy projections commute with the conversion at equal momentum. Singlet projection preserves all these bounds.

For the pair norm the Wilson residue divides the polarization sum by two. In variables $u=Tp,z=b(p+q)$ the Jacobian with the kernel factors is $b^3/T^4$. The angular zero contributes $T^2/b^2$, and the majorant near $u=0$ after the curvature factor has radial power $r\,dr$. The scalar coefficient from three colors is $3(4\pi/3)=4\pi$ before the Fourier denominator. At $T/\sqrt b\to\tau\in(0,\infty)$ the vacuum norm squared therefore tends to $\|\xi\|^2 I/\tau^2$. The mixed pair bracket yields $2 I\,\xi^T R\eta/\tau^2$ by both orders. Although the norm need not vanish there, the one-leg operator norms cost $T^{-1/2}$ each, and the weighted mixed conversion-pair Hilbert–Schmidt norm squared costs $C(T^{-1}+b^{-1})$ on finite packets. Uniform graph estimates extend this bracket to the whole domain. This profile must be excluded for strong convergence of the individual charges. With $T=b$ and the stated plateau, the conversion multiplier is one and the upper bound $C b/T^2$ tends to zero. The same reasoning applies to the specified intermediate universal profiles. Unit test integral alone would be insufficient at $T=b$.

## Scope decisions

* **F06.** I accept a physical graded action in the reconstructed ultraviolet Hilbert space on the two generators and the resulting smeared Wick and singlet algebra. The graded rule extends because conversion preserves creation and annihilation separately and the energy bounds control local products. The transposed and ordinary wave equations are used only on shell. The actual Euclidean contacts with elementary fields are kept in [the Ward calculation](ward.md). The interacting renormalized action is unresolved.
* **F08.** The two reductions of the spin dyad agree. The vector trace gives $\gamma(v)/2$, and summed gamma conjugation kills its bivector part, leaving $-\gamma(v)$. In the spin stress term the transposed Dirac equation removes the left factor $\gamma_\rho$, whereas in the square acting on a spinor the right factor $\gamma_\rho$ contracts the ordinary Dirac equation. The Maxwell blade reduction has opposite signs on the two complementary planes, producing twice the traceless quadratic stress. Thus the square acts by $2v\cdot\partial$ on generators. With the earlier-on-left convention this is $-2(v_0H+i v_jP_j)$ in the bracket. The residual commutes with the colored generators, kills their vacuum and hence vanishes on graph-dense polynomial states. The same translations occur in the reconstructed kernels. Smearing the symmetric stress contact with the universal profiles and using product convergence identifies the integrated charge bracket, with the Weyl coefficient two. This does not prove current-current contact renormalization in an interacting theory.
* **F09.** Same-chirality polarization gives zero vector since $C$ preserves chirality and a single gamma matrix reverses it. The symmetric local contact and the universal same-chirality bracket both vanish. The gradient term is eliminated by the transverse projection or curl and color rotations act trivially on the singlets. Annular packet approximation with the stated graph bounds excludes extra scalar or surface terms in the specified normalizable vacuum sector. No wall, string or externally charged sector is inferred. Associativity on the common invariant domain gives graded Jacobi there.

I recommend **default partial only** for Wilson F06, F08 and F09. The accepted results concern the specified ultraviolet reconstruction, with the limits and source restrictions of its input. They do not establish the common interacting continuum sector demanded by the complete gates. I make no custom-grade recommendation and no separate route assessment.
