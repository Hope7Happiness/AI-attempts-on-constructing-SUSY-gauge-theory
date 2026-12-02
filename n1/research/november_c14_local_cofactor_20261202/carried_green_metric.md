# A carried Green metric across one exact Wilson–Majorana block

C14 / #145 and #153 interface, with C15 admission implications only. Input main 2bc49aaff6fcbe8e9540c05a3938772989327073. Internal ChatGPT saturation lane, Li Botao project owner. No changes to the active generalized source transport PR #280 or conditional endpoint PR #278. This gives a proved no-loss linear source supplier and a sharp pressure boundary, not a new official milestone.

## 1. The actual conditional block and its carried defect

Use the ratio-three centered gauge-covariant average Q and actual Gaussian kernel of the Wilson route: B=Q/sqrt(3), c=I/3, ||Q||<=1. For the literal collapsed kernels B and c are those of the full ordered-composed average and full accumulated contact, as in main n1/research/cliff40_20261126/01/composed_kernel_and_gap.md Eqs. (4)–(13). Work on the real compact gauge cycle, including the original thermal seams and all four spin components and three adjoint colors. General incoming D may be the actual generated quadratic, not replaced by a bare Wilson stencil. Assume charge compatibility, and assume invertibility of M=D+B* c^(-1)B on the stipulated real conditional domain. Define

    R=M^(-1) B* c^(-1),
    D_c=c^(-1)-c^(-1) B R.

In exact compact Wilson Grassmann coordinates B* is the real transpose and the prescribed charge matrices remain. At a fixed fine history let E>=0 be a positive-semidefinite **metric defect**, not an action modification, and assume H=Re D+E>0. For a negative bare m one example is H=W+u with u>0 and E=(u-m)I. Define E'=R* E R and H'=Re D_c+E'. The exact joint block identity is

    H' = R* H R + (I-BR)* c^(-1)(I-BR).                              (1)

Proof: evaluate the block matrix with quadratic form [D+B*c^-1 B, -B*c^-1; -c^-1 B, c^-1] on the column (R v,v). Its upper product is zero by MR=B*c^-1, and its lower product is D_c v. Taking the real part gives Eq. (1) after adding R*ER. This works without positive or invertible original D, including exact physical Pfaffian zeros. The right side of (1) is positive definite: simultaneous zero terms force Rv=0 and v=BRv, hence v=0.

With all external labels and factor rho_a for each original source radius unchanged (put the diagonal rho factor on F), the source bridge F_c=F R satisfies the Loewner and Gram inequalities

    F_c H'^(-1) F_c* <= F H^(-1) F*,                               (2)
    det((F_c)_J H'^(-1) (F_c)_J*) <= det(F_J H^(-1) F_J*)

for every row subset J. This follows from ||H^(1/2) R H'^(-1/2)||<=1. It controls the whole row operator even if its unweighted coordinate norm grows. Keeping E' matters: Re D_c alone can be negative, while the carried metric is positive. This is a source-radius supplier, not an assertion of matrix-gap admission.

Eq. (1) additionally gives the Green comparison

    H' >= (c+B H^(-1) B*)^(-1).                                  (3)

Indeed minimize x* H x+(v-Bx)* c^(-1)(v-Bx) over arbitrary fine x; its minimum is v*(c+B H^-1 B*)^-1 v, and Rv is one admissible x. For ratio three, writing t=||H^(-1)|| gives ||H'^(-1)|| <= (1+t)/3 at a fixed admitted history. For an actual prescribed family of local test vectors the right side of (3) retains the supported B and previous Green kernel: one need not replace them by the scalar worst-case bound.

## 2. An exact real gauge-average supplier and the generated quadratic loss

After the fine Grassmann fluctuation, write the exact conditional integrand before the gauge average as a scalar body rho(U,V) times exp ell_U(chi,eta,J), with ell_U(0,0,0)=0. Here U is the fine integration variable and V the prescribed retained gauge field. rho is the complete zero-field zero-source body, including gauge weights, the oriented lifted Pfaffian, both Gaussian normalization factors, and the full zero-source expectation of the *incoming* interaction. It is not the physical terminal Pfaffian. Assume it is nonnegative and has positive conditional integral at this V. For example, a sufficient condition on a compact real conditional domain is accretivity/orientation of the lifted fluctuation and the actual connected-log smallness q<1 with its reality condition (main n1/research/october_route_20261125/w5_soul_step/fermion/connected_majorana_log.md, Eqs. (19)–(25)). If the admissible branch is only part of the compact law, the other histories must be treated separately; this theorem does not delete them.

Assume the displayed metric expectations are finite in the indicated retained sector. Let pi_V(dU)=rho(U,V) dnu_V(U)/integral rho dnu_V be the exact normalized body law for the step. The whole effective source functional is exactly

    (integral rho dnu_V) * exp[ log E_pi exp ell_U(chi,eta,J) ].

The logarithm is well-defined formally about the constant body 1; an analytic norm lower margin is an additional hypothesis. It keeps every external tag, every degree of incoming/generated interaction, and all collision terms. The physical signed partition is still obtained by original coarse Berezin integration and normalized gauge kernel. In particular its coefficientwise equality to the previous physical partition is Fubini with the normalized kernels, not division by a pointwise original Pfaffian or replacement of the signed law.

At J=0 joint parity forbids degree-one terms. Consequently the exact coefficients of chi^2 and eta chi in the effective **logarithm** are averages of their per-U coefficients, even though all higher connected cumulants are generated. For ell_U built from (13), let Dbar=E_pi D_c, Fbar=E_pi (F R), Hbar=E_pi H', Ebar=E_pi E'. Then D_actual=Dbar+DeltaD and F_actual=Fbar+DeltaF, where the corrections are **exact** quadratic and mixed coefficients of the fluctuation-interaction logarithm, averaged with this same exact body. Linear commuting sources can introduce degree-one terms in J; if kept, the full degree-two log also contains 1/2 Cov_pi(ell_1,ell_1). These terms are pure commuting source here and are retained in the exact generating functional; they do not alter these two coefficients at J=0.

Block-PSD averaging followed by its Schur complement proves

    Fbar Hbar^(-1) Fbar* <= E_pi[(F R) H'^(-1) (F R)*]
                        <= E_pi[F H^(-1) F*],                    (4)
    Hbar^(-1) <= E_pi H'^(-1) <= E_pi[c+B H^(-1) B*].             (5)

For (4) average the positive block Gram with diagonal H', cross F R, lower diagonal (FR)H'^-1(FR)*. For (5) use F R replaced by the identity in that block-convexity statement before using (3). No convex step of this proof applies to signed conditional body weights or complex gauge dependence.

Use the **carried** Ebar at the actual output, H_next=Re D_actual+Ebar. If the actual generated coefficients satisfy

    Re DeltaD >= -delta Hbar,       0<=delta<1,
    ||rho DeltaF Hbar^(-1/2)|| <= d,  (rho denotes the external radius diagonal in these inequalities, not the vacuum density),

then the exact one-step radius and metric bounds are

    g_next <= (g+d)/sqrt(1-delta),
    H_next^(-1) <= (1-delta)^(-1) E_pi[c+B H^(-1) B*],             (6)

where g may be the uniform incoming ||rho F H^-1/2|| on the actual conditional domain. A repeated ratio-three chain obeys t_next <= (1+t)/(3(1-delta)), with t=||H^-1|| (uniform envelope over admitted histories). Uniform delta<=delta0<2/3 makes this scalar recurrence stable; summability of delta_k,d_k makes the row-radius recurrence bounded. These are numerical criteria for actual outputs, not verified estimates for the interacting trajectory.

A sufficient budget conversion is explicit when the fluctuation log has a complete rooted coefficient norm K (e.g. K<=epsilon_W/(1-q) under the cited forest hypotheses after paying all shifts) at retained internal coefficient radius h and unchanged odd source radii. If every term's support contains the sites of both participating labels, then the mixed eta/chi and chi/chi coefficient matrices have controlled row and column sums separately by rooting at either label. Thus ||DeltaD||<=K/h^2, ||rho DeltaF||<=K/h, with orientation signs irrelevant for these bounds. Here chi coefficients of -chi^T C DeltaD chi/2 are counted once for each unordered pair, hence no artificial factor 2; C is unitary. With Hbar>=h_* I, one can take delta=K/(h^2 h_*), d=K/(h sqrt(h_*)). Uniform fixed-U K propagates through the real normalized-body average by the triangle inequality; any genuinely different norm with gauge suprema inside sums must reprove that conversion. None of this bounds the higher conditional gauge cumulants, rooted metric tails, generated input geometry or jets by itself. For gauge derivatives the derivative of pi contributes Cov_pi(X,partial log rho) in addition to E_pi(partial X); it cannot be omitted.

## 3. Contacts are exact and are not paid by the radius slack

The original odd-source contact in (13) is -eta^T F M^(-1) C_f^(-1) F^T eta/2 when the source is on the left. For a positive H let H^#=C_f^(-1) H^T C_f; it is the charge-dual positive metric and need not equal H after carrying E'. When Re M>=theta H and Re M>=theta H^# for theta>0, factor M through Re M to obtain

    ||H^(1/2) M^(-1) (H^#)^(1/2)|| <= theta^(-1).

This implies the contact Gram bound in the same row metric. For the bare fluctuation with Re M>=gamma and |m|<=gamma as in composed_kernel_and_gap.md (18), H=W+gamma I meets this condition with theta=1/3 because H=Re M-B*c^-1 B+(gamma-m)I<=3 Re M and H commutes with charge transpose. It is not an all-depth interacting margin.

One cannot derive a better bound by automatically charging the covariance to the unused row radius from (2). Exact charge-compatible counterexample: in normalized H=I units, take D=diag(D0,D0^T), D0=[[1,-1],[1,1]], paired charge [[0,I],[-I,0]], and penalty p on the first coordinate of each block. The retained field has one pair, with B selecting the penalized coordinates and c=I. Put row l=(1,-1) in the first block and r=(1,1) in the second. Each has radius slack 4/(p+2), but the magnitude of the cross contact in A^-1, A=C M, is |p-2|/(p+2). Their ratio (p-2)/4 is arbitrarily large. This is purely finite charge-compatible block algebra, not an asserted physical Wilson gauge configuration. To use the actual ratio-three numerical c=1/3 and a contraction Q one can rescale physical D to h D with h=1/(3p) and choose B=1/3 on the same components, which leaves identical normalized comparisons.

Along a fixed exact Gaussian chain there is a different repair: **the contacts telescope as an identity of the complete original source polynomial.** Compose normalized kernels before fine integration. The new B is B_last ... B_first and c is the full ordered recursive contact (main literal block, Eqs. (4)–(9)). Integrating first step by step gives contact sum of the transported F_k M_k^-1 C_k^-1 F_k^T, with exactly one factor per path-level. Integrating the composed kernel gives the single collapsed contact F_0 M_coll^-1 C_0^-1 F_0^T. They agree by finite Grassmann Fubini, with no physical D inverse. Uniformity can instead be proved on its positive comparison metric if an admitted collapsed fluctuation exists. Contacts generated by interactions and conditional gauge cumulants are not assumed to telescope.

## 4. Actual naked-block gap obstruction and remaining acceptance

On the already established flat thermal toron with seam Ad holonomy diag(-1,-1,1), the two charged constant color sectors survive the AP seam. On every normalized transported constant section the literal ratio-three kernel yields the scalar map d -> 3d/(1+d). After L=3^j, the previously published value is d_L=Lm/[1+(L-1)m/2] (literal block Eq. (10)). Set L=3^7 and m=-2/(3L-1)=-1/3280, inside the declared compact interval |m|<=1/2592, on a torus compatible with all eight block ratios. Until stage seven the constant component itself has positive lifted mass d+1>0. At stage seven the retained value is -1, so the next uncorrected actual ratio-three fluctuation has a zero lifted mass on that channel **if the previous full matrices were invertible**. If one failed earlier, the all-background naked quadratic induction already failed. This is an actual regulator channel, not an assertion that this mass or gauge history realizes the physical tuned trajectory; the real gauge integral, generated interactions and matching may change its behavior. It shows why E>0 as a metric is no replacement for the next original lift gap.

The November QCD donor proof/YM/Massive/Reservoir/Pixels.lean at 53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7, visible_ratio/active_step/state_health (lines 46,68,74), requires actual normalized transport on one history. Equations (1)–(6) identify a concrete sufficient real body/Green supplier for part of that transfer. They do not verify the full-radius physical source norm, all conditional compact histories, repeated gauge Ursell controls and same-history signed pressure at the Ward root. No C14/C15 score is earned. Exact replay verifies the algebraic tests only; no fresh Lean build.


## Independent analytic review

A distinct ChatGPT RG lane independently checked (1)–(6), the ordered charged-contact contraction and exact contact telescope. Its charge-paired check gives slack 4/(p+2) versus signed contact (2−p)/(p+2), and it checked the rescaling to the physical c=1/3 convention. The root reran `node replay_carried_green.js`. These are analytic and finite-algebra checks; no interacting all-depth criterion or score is asserted.
