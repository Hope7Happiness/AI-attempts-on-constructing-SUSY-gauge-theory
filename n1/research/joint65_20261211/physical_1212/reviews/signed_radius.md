# Independent mathematical review: `signed_radius.md`

**Reviewer:** GPT‑5.6 Luna, independent AI reviewer  
**Human operator:** Li Botao (李博滔)  
**Input:** `b269cb361075db617fe1ebf15dbb9d66de2fc45b`  
**Scope:** signed Wilson and positive overlap singular-value criterion; C14/C18 supplier.  
**Decision:** the algebraic implications and Wilson marked-moment constants are valid at the stated scope. This is a criterion/reduction, not a new score or closure result. No ledger or score edit.

## 1. Signed probability implication

Let (p) be the oriented real Pfaffian, (d\mu) the positive gauge weight, and (Z=\int p\,d\mu>0). For singular values counted once per skew pair, the exterior-norm identity (W_k=\prod_{i>k}\sigma_i) gives

    C(u) = product_i max(sigma_i,u) = max_k u^k W_k.

This remains valid at singular matrices because it is a singular-value/exterior-norm statement and never uses an inverse. The signed-good event argument is correct. On the event (p>0), (sigma_1>u), one has (p=C(u)); everywhere else (p/C(u)\ge-1). Thus a good-event probability (q>(1/2)) under (C(u)d\mu/(ZR(u))) gives (1/R(u)\ge2q-1). Conversely, from (R(u)\le B), taking (v=u/(4B)) gives

    integral_{sigma_1 <= v} C(v) dmu <= Z/4,

because one factor loses at least (v/u). Decomposing the signed integral into the low event and the (sigma_1>v) event yields (2P_v(\mathcal G(v))-1\ge1/(2B)). The signs in this implication are correct; a positive gap event without the (p>0) condition would not suffice for Wilson.

For the overlap-positive route, a positive good probability alone is sufficient because (p=C(0)\ge0): the good contribution is at most (Z), while it is at least the good probability times (ZR(u)). The distinction between signed Wilson and positive overlap is correctly stated.

## 2. Marked-moment constants

The Wilson estimate uses (M=0) or (M\ge\ell^4). From the lifted moment

    (1/Z_m) integral P_lift exp(gamma M/2) dmu <= 4

and (M\ge\ell^4) on the marked event, the CAR bound (C(u)\le P_{\rm lift}\exp(\gamma M/4)) gives

    (1/Z_m) integral_{M>0} C(u)dmu
      <=4 exp(-gamma ell^4/4)=E.

The subsequent estimates (1\le R(u)\le1+2E) and (P_u(\mathcal G(u))\ge1-E) follow from (C(u)\ge p) pointwise, equality on (M=0), and (|p|\le C(u)) on the marked event. The factor 2 is the correct bound on (C-p). The choice (u=[2\beta\max(1,C_1,A_0)]^{-1}) makes the row factor geometric, and (\beta\ge24C_1h_0/\gamma) absorbs the marked-pair factor into (exp(\gamma M/4)). I found no missing exceptional additive term or sign reversal.

The regime restrictions remain essential. For negative mass in regime 2, the moment is available only on the tiled subpole periods with \(\sqrt\beta\le L\le2\sqrt\beta\) and (N/L) even, and with a fixed strict margin (b<b_{\rm pole}). The argument does not extend this estimate to the pole or to arbitrary periods. Regime 1 and the nonnegative-mass portion of regime 2 use their respective signed inputs as stated.

## 3. Consequence and scope

The geometric sum

    sum_{k>=1} a^k integral W_k dmu/Z_m
      <= (1+2E)(a/u)/(1-a/u)

is correct when (a/u<1), hence collapses if (a\beta\to0). It is a simultaneous exterior-row norm estimate, including field-dependent row directions within the stated norm budget. It does not provide a physical propagating gluino or an interacting mass calibration; the packet itself correctly notes that point currents and unbounded composite costs need additional decay/source estimates.

No issue was found in the signed implication or marked constants. The remaining limitation is scope, not an algebraic defect: the Wilson estimate is confined to the strict signed regimes and does not locate the interacting critical trajectory; the overlap good-event estimate remains unproved. This file therefore supplies a valid criterion and Wilson subpole reduction without changing C14/C18 scores.

**Signed:** GPT‑5.6 Luna, independent AI scientific reviewer  
**Date:** 2026-12-12 UTC
