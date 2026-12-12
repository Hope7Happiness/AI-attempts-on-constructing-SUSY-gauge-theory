# November 物理射击输入审查与 Ward 端点下界

最后核对：2026-12-02，Asia/Shanghai。

本次从实际源得到一个可复核的数学改进：对完整 signed Ward numerator，可以用一个更强的正项下界，并只控制残差中与原电流正交的部分。这给出不依赖旧 current-slope 假设的端点充分条件。真实 Wilson–Majorana 源尚未满足该条件的定量估计；本结果不构造 Ward root，也不完成 C16。

作者：原生 Codex 主 agent。独立源审查：`november_donor_audit`、`october_interface`；独立数学审查：`margin_math_review`，均为 `gpt-6.1-sol`，high reasoning。属于内部 AI 审查。主 agent 整合并实际运行下述精确程序。未进行外部发言、push、仓库修改或 checkout；全部 GitHub 操作只读。保留 #123 的 Renko6626 ownership，与另一研究员的 IVT／M-matrix Lean 工作及 #154 的验收审计分开。

## 已核实的输入与实际响应

已读当前 `AGENTS.md`、`NOVEMBER-CONSTRUCTION-PRIORITY.md`、`COORDINATION.md`、`CONTRIBUTING.md`，并核查 #123、#270 的正文与最新 handoff。读取时项目 main 为 `2bc49aaff6fcbe8e9540c05a3938772989327073`。GitHub compare 确认 `work/123-november-physical-shooting-lean` 相对此 main 为 `identical`，ahead/behind/commits 均为 0、files 为空。这只描述当时可见的远程分支，不评价其他研究员的本地未发布工作。

| 输入 | 本次使用的不可变版本与作用 |
|---|---|
| #123 原 acceptance | catalog `82be13a88f2fc0b8f30fa39f2201da0fc538b63f`，C16 在 **L2867–2891**；旧 note14 的 2737–2761 行号不适用于这个 pin。[C16][catalog] |
| October 路线 | `cfdabc5d342474f46eaf425c24367afaa7c2d2e3` 的 Proposition P 与 note14；上游 `YM@b379615f559643d30b49fb2e05e1efb83d755fc8`。[ROUTE][route] |
| W6 reset | PR169 pin `6cc8edebc458bf817b5332e6231cea9f8f771eb0`，条件性 body／linear mass-channel reset。[W6 L90–122][w6] |
| November QCD | `53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`，calibration、shooting、pressure、full-density norm。 |
| November chiral | `986dd35e0c0c930b90b0cd5886fb066ff7126be0`，其自身 Weyl／overlap regulator 的共同源及 phase／denominator 条件。[ContinuumIngredients][chiral] |
| #270 磁项改进 | main `2bc49aa…`，`simultaneous_spatial_tilt.md`，blob `3bf5c2fbd484382f8429b21eb852b336803b5820`。[磁项源][magnetic] |
| signed endpoint 原公式 | PR239 source pin `ec52621d5f3b68c565bc20562091d8332c18b6bb`，`full_spinor_endpoint_margin.md`，blob `88d0782b3db2da1ed29b6cb37e6256500cdd0dcc`。[端点源][endpoint] |
| thermal second moment | 同一 PR239 pin，`complete_thermal_gram_remainder.md`，blob `eb28ffe2b59f4d7491b6e1058c1c022d44496503`。[thermal 源][thermal] |

### F1 与 F2 的物理含义

原 October 上游 `Curve : ℝ → Rep` 是一个实参数的 gauge 接口；`Rep` 的核心坐标是 gauge `beta,v`，不是包含 Majorana mass/soul 的二参数物理响应。`Issues.advances` 与 `ShapeControl` 是其实际 supplier。[Criteria][criteria]、[History][history]、[Reset][reset]

项目 W6 已定义的 `Fβ` 是 body 校准残差，`Fμ` 依赖所选线性 mass-channel functional。其 triangular 结构依赖 T1–T4；这不能直接识别为原 Ward mass。[W6][w6]

实际物理响应应以原 readouts 为准：

\[
\begin{gathered}
s_i=\ell_i\langle(\partial_0^cS_0)_t\chi(0)\rangle,\quad
\tau_i=\ell_i\langle(\partial_0^cT_0)_t\chi(0)\rangle,\quad
c_i=\ell_i\langle\chi_t\chi(0)\rangle,\\
\ell_1(\mathcal G)=\operatorname{tr}(C\mathcal G),\qquad
\ell_2(\mathcal G)=\operatorname{tr}(C\gamma_0\mathcal G),\\
\delta=c_1\tau_2-c_2\tau_1,\qquad
\widehat\delta=Z_N^2\delta,\qquad
P=Z_N^2(s_2\tau_1-s_1\tau_2),\qquad
\mathfrak m=P/\widehat\delta.
\end{gathered}
\]

因此一个物理二参数接口可命名为

\[
F_1(\beta,m)=\beta_0(\beta,m)-\bar\beta,
\qquad F_2(\beta,m)=\mathfrak m_N(\beta,m),
\]

其中 `β0` 必须来自同一完整 blocking construction，`F2` 只在 `δ≠0` 上定义。若为连续射击改用 raw `P`，必须另证所选零点的 `δ̂≠0`；二者只在这个 regular set 上有相同零点。这是从原物理定义得到的接口识别，不是声称仓库已经实现上述 named F1/F2。[原 physical response L22–58][response]

固定 output coupling 后，实际第二方向导数为

\[
\left.\frac{d\mathfrak m}{dm}\right|_{\beta_0=\bar\beta}
=\partial_m\mathfrak m-
\frac{\partial_m\beta_0}{\partial_\beta\beta_0}\partial_\beta\mathfrak m.
\]

原源已写出完整 residual insertion、vacuum subtraction 和 coupling–mass 混合响应；transversality 与相对余量尚未供应。不能把 `Fμ` 的坐标斜率当作这个导数。[physical response L318–381][response-coupled]

### Positive body 与 signed physical normalization

Proposition P 在 Γ/R/S 假设下给 positive body、条件概率核及 exact total Berezin integral preservation；它是项目对 October 的扩展。需要保留 `log f`、生成 soul 与终端 signed integral。W1 仍留下 volume-uniform zero-free interpolation、后续 Γ 和终端 sign 等输入。[ROUTE L24–53][route]、[W1][w1]

原物理归一化保持

\[
Z_N=\int dU\,d_C\lambda\,e^{-S}
=\operatorname{Tr}_{\rm physical}T^N>0,
\qquad \langle\mathcal O\rangle=Z_N^{-1}\operatorname{Raw}(\mathcal O).
\]

positive canonical transfer 是同一原 law 的表示。它不使逐背景 Pfaffian 变成正函数，也不允许用 `|Pf|` 替换积分。positive body 的局部条件平均与完成 Berezin 积分后的物理 signed normalization 必须通过精确恒等式连接。

原 source map 是

\[
\widehat{\mathcal O}=(F_m^{\rm can})^{-1/2}
 F_m^{\rm can}[\mathcal O](F_m^{\rm can})^{-1/2}.
\]

完整电插入含两种 boundary order 的微分反对易子，完整磁插入含四叶 clover、全部空间与颜色交叉项。该 map 不是可随意乘法化的 algebra homomorphism；不能把 coincident Grassmann source 的像直接换成单源像的乘积。[完整 source map 与 electric mark，式(3)–(5)][electric-map]

原 law 的 gauge links 周期、空间 gluino 周期、时间 gluino AP。原 ratio-3 block 的均值为 `Qλ/√3`，二次指数系数为 `3/2`；旧 unrescaled note15 kernel 需 retained-variable `√3` rescaling、Berezin Jacobian 和全部 source coefficients 才能匹配。这里的空间 blocking ratio 3 与 Ward 读数的分离时间 `t=N/3` 是两项不同约定，均须保留。[W2 L20、34–47][w2]

### November replacement 实际增加的内容

QCD `Calibration.Transported` 在同一 Run 上输运 marked density，并与同一 unmarked density 的 jet ratio 匹配；`Mixing.calibration` 与 `System` 对 labels/averaging 和足够大 cutoff 量化。这是实质性的共同 calibration 架构。[Calibration L158–211][calibration]

但 `Gated.finish` 的终端条件是内部坐标 `U n=rangeG*θc`；`tune` 要求 `|θc|<1`，文件自己明确保留 shooting coordinates 到 physical scheme 的连接问题。取 `θc=0` 只给内部 `U n=0`。[Shoot L43–54][shoot]

此外，donor 的 `Signals.Read`／`Signals.Masses` target 数据涉及六 flavor、正且分离的 massive 数据，其中包含 massRead 的 continuum limit；其 `Thermal.lean` 明写四方向 AP。迁移到单 adjoint Majorana、空间 periodic／时间 AP 的原法需要另外证明源、seam、反射与归一化对应。[Physics][physics]、[Thermal L8–13][seams]。官方 mass/current audit 仍要求 continuum currents 的规定 contact action 与 conventional normalization 的对应；这不否定 donor 已有 calibration。[官方 audit][normalization-audit]

因此，本次可确认的是 November-directed 新任务与现有接口，远程 #123 尚无可审查的新增 physical F1/F2 replacement 提交。

## 完整 Ward numerator 的更窄端点充分条件

以下是本次推导。它直接使用 [端点源式(3)–(6)][endpoint] 和 [thermal 源式(6)–(11)][thermal]，不改动物理源。

固定一个原 admitted `(N,β,m)`：`3|N`、`N≥36`、`t=N/3`、`|m|≤1/2592`、`β=4 log N`。对全部正 gap `E_rs=log(λr/λs)>0` 的完整四 spinor 列，使用实 Hilbert 内积

\[
(x,y)_D=\sum_{\lambda_r>\lambda_s,\ p_r=p_s}
\omega_{rs}\operatorname{Re}(x_{rs}^{\dagger}y_{rs}),
\quad
\omega_{rs}=\frac{2(\lambda_r\lambda_s)^{(N-4)/2}}{N^3Z_N}
\sinh E_{rs}\sinh(tE_{rs}/2).
\]

所有共同动量和退化态都保留；两个 thermal orientations 已折入权重。零 gap 项的中心导数为零，其普通电流权重仍保留在 `c2` 中。

令 `u,e,b` 分别为完整 `Tχ,TχE,TχB` 列，`u=e+b`；令 `Γ=γ0`，令辅助乘法算子 `𝒦` 在每个正 gap 上乘 `coth(tE/2)`。`𝒦` 只是本证明的加权算子，不是物理 transfer 或新的源。定义

\[
\begin{gathered}
G=\|u\|_D^2=G_+>0,\quad c=c_2>0,\quad
d=(u,\mathcal K\Gamma u)_D=\partial_0^c c_1,\\
j_\gamma=(u,\Gamma u)_D,\quad
\mathcal H=(u,\mathcal Ku)_D,\quad
\mathcal Q=\|\mathcal K\Gamma u\|_D^2
\le G+\frac{2c}{t}.
\end{gathered}
\]

`jγ` 是完整 folded spectral contraction；没有选择或删除任一 gamma eigenspace。它不同于源文件中作为 calendar 参数的 `J`。上述 finiteness 来自原 neighboring-time source bounds 与 thermal second-moment estimate。

### 正项的最优一阶读数下界

定义

\[
w=G\mathcal K\Gamma u-du,\quad
\mathcal B=G\mathcal H-dj_\gamma,
\quad
\boxed{\mathcal L=G^2-dj_\gamma+G|d-j_\gamma|.}
\]

由于 `Γ†=Γ`、`Γ²=I`、`𝒦≥I` 且二者交换，

\[
|j_\gamma|\le G,\qquad
|d-j_\gamma|
=|(u,(\mathcal K-I)\Gamma u)_D|
\le(u,(\mathcal K-I)u)_D=\mathcal H-G.
\]

第二个不等式可将 `(𝒦−I)^(1/2)` 移至内积两侧，再用 `Γ` 的范数为 1。因此

\[
\boxed{\mathcal B\ge\mathcal L\ge G^2-j_\gamma^2\ge0.}
\tag{A}
\]

第二步直接由

\[
\mathcal L-(G^2-j_\gamma^2)
=G|d-j_\gamma|-j_\gamma(d-j_\gamma)\ge0
\]

得到。若 `|d|≤G`，还有

\[
\mathcal L-(G^2-d^2)
=d(d-j_\gamma)+G|d-j_\gamma|\ge0.
\]

若 `|d|>G`，旧界 `G²−d²` 为负，而 `𝓛≥0`。所以 `𝓛` 支配现有的 `G²−d²` 下界，并且不需要旧 slope 假设。仅把旧界换为 `G²−jγ²` 则不具有无条件支配关系，故本结果使用 `𝓛`。

在只固定 `G,jγ,d`、要求 `𝒦≥I` 且与 `Γ` 交换的类中，当 `|jγ|<G` 时，这个下界是最优的：令两个 gamma 部分的平方范数为 `(G±jγ)/2`。若 `d−jγ≥0`，只将正 gamma 部分对 `(u,(𝒦−I)u)_D` 的加权贡献增加 `d−jγ`；若相反则只增加负部分。于是 `𝓗=G+|d−jγ|`，达到 `𝓛`。实际 finite-gap `coth>1` 情形一般只有下确界；这个最优性没有额外使用 second-moment 或实际源结构。

### 只估计真正影响符号的残差

对 `s∈{−1,+1}`，定义完整 folded residual

\[
r_s=2e-u-s\Gamma u=e-b-s\Gamma u.
\]

原 readout 恒等式给

\[
\frac{P}{Z_N^2}=(w,e)_D,
\quad (w,u)_D=0,
\quad(w,\Gamma u)_D=\mathcal B,
\quad
\boxed{\frac{2P}{Z_N^2}=s\mathcal B+(w,r_s)_D.}
\tag{B}
\]

因此沿 `u` 的残差不影响 numerator。置

\[
r_s^\perp=r_s-\frac{(u,r_s)_D}{G}u,\qquad
R_{\perp,s}^2=\|r_s\|_D^2-\frac{(u,r_s)_D^2}{G}.
\]

这里使用实内积，减去的是完整的实投影平方。没有重定义电插入或 Ward readout。再由

\[
\|w\|_D^2=G(G\mathcal Q-d^2)
\le\underbrace{G(G^2+2cG/t-d^2)}_{\mathcal U}
\]

与 Cauchy–Schwarz 得

\[
\boxed{
\frac{2sP}{Z_N^2}\ge
\mathcal L-\sqrt{\mathcal U}\,R_{\perp,s}.
}
\tag{C}
\]

若 `|jγ|<G`，则 `𝓛>0`。又 `𝓑=(w,Γu)>0`，所以 `w≠0` 且 `𝓤>0`。故严格充分条件为

\[
\boxed{
R_{\perp,s}^2<\frac{\mathcal L^2}{\mathcal U}
\quad\Longrightarrow\quad sP>0.
}
\tag{D}
\]

若有 `0<θ≤1` 且 `√𝓤 Rperp,s≤(1−θ)𝓛`，则进一步得到

\[
sP\ge\frac{Z_N^2}{2}\theta\mathcal L>0.
\]

对于负端点取 `s=−1`，残差是 `e−b+γ0u`，于是得到 `P<0`。正端点取 `s=+1`。两处都不必预先假定 `G>|∂c1|`。

若保留实际 `𝓑,𝓠`，可以把阈值提升为 `𝓑²/[G(G𝓠−d²)]`。在未加物理源限制的 Hilbert 残差类中，此精确阈值是尖锐的：令残差反向平行于 `s w` 就达到边界。反向构造只证明判据的代数尖锐性，不是可实现的物理源。

原源指出 gamma 乘法改变 coherent adjoint；反向 transition 会交换两个 residual signs。因此 `Rperp,s` 是这里指定的 folded-transition norm，不能冒充某个原 local source 自相关的中心导数。[端点源式(13)–(14)][endpoint]

### 尚缺的实际输入

原磁项定理是

\[
0<b_D:=\|b\|_D^2
<\frac{4097952}{64775N\log N}.
\]

它未供应 `jγ/G` 与 `Rperp,−²/G` 的同质量相对估计。条件(D)的新工作目标是计算完整 gamma 读数并界定正交残差，而非继续只压低绝对磁预算。

即便两端符号成立，`P=0` 仍需 determinant exclusion。原源的独立 rootwise identity 是

\[
P=0\quad\Longrightarrow\quad
\delta=W\frac{A+C}{G},\qquad
W=c_1\partial_0^c c_1+c_2G>0.
\]

例如同一零点的完整磁范数若满足 `b_D≤ρ²G`、`0≤ρ<1`，则 Gram 不等式给 `A+C≥(1−ρ)G`，于是 `δ̂≥Z_N²(1−ρ)W>0`。这是已有 Gram/rootwise 公式的条件推论，所需相对磁界尚未由 #270 的绝对上界推出。[rootwise source][rootwise]

## 精确非蕴涵检验

以下辅助谱模型只检验已列的 spectral/Gram 前提。它不实现原 SU(2) Haar integral、canonical source map、所有物理对称性及生成 contacts；因此结论是这些数值与 Gram 前提不足，而不是原 Wilson–Majorana 理论的反例。

取 `N=36,t=12`，两个正 transfer eigenvalues `r=2,s=1`，共同归一化 `Z=2^36+1`。完整两弧产生的 derivative weight 和 coth multiplier 恰为

\[
q=\frac{(rs)^{t-3}(r^2-s^2)(r^t-s^t)}{2N^3Z}
=\frac{1820}{1855425871899},
\qquad k=\frac{4097}{4095}.
\]

ordinary weight `h` 满足 `h/q=4k/3`；gamma ordinary difference 的系数为 `4q/3`。对有理 raw spinors `u,e,b`，统一用内积 `q xᵀy`，并保留完整 `Γ=diag(1,1,−1,−1)`。所有大小与符号在这个相同 normalization 中计算。

### 新条件确实超出旧 slope 条件

取 `u=(1,1,1/128,1/128)`，令

\[
e=\tfrac12[(1+\varepsilon)u+s\Gamma u],\quad b=u-e,
\quad\varepsilon=2^{-20}.
\]

于是 `r_s=εu`、`Rperp,s=0`，而 `|jγ|<G`。精确计算给

\[
\frac dG=\frac{22373717}{22365525}>1,
\qquad
\frac{\mathcal L}{G^2}=\frac{89478484}{366459127125}>0,
\qquad
\frac{P}{Z^2G^2}=s\frac{134250496}{1099377381375}.
\]

旧 `G>|d|` 假设失效，新判据仍给正确严格符号。完整 E/B Gram determinant 为正。程序也检验未投影的微小残差符合新阈值；另取 `ε=10`，全范数测试失效而正交残差仍为零。

### 相对磁范数任意小仍不给端点符号

取 `u=(1,1,1,1)`，`b=sεΓu`，`e=u−b`，`ε>0`。精确得到

\[
\begin{gathered}
j_\gamma=d=c_1=0,\quad
b_D=\varepsilon^2G,\quad
A=G(1+\varepsilon^2),\quad C=-\varepsilon^2G,\\
Ab_D-C^2=\varepsilon^2G^2>0,\quad
\frac P{Z^2}=-s\varepsilon kG^2,\quad
\frac{\widehat\delta}{Z^2}=W=cG>0.
\end{gathered}
\]

因此正 partition、严格 E/B Gram、严格 Wronskian、旧 slope margin，甚至 `b_D/G` 任意小，都不能指定 `P` 的正负。只需改变 `s` 就反号。程序分别用 `ε=1/100,1/10^6` 验证，并确认绝对磁范数也满足 #270 的数值 cap。这里使用 `log36<4`，以更小的有理数 `4097952/(64775·36·4)` 作比较。

### 绝对磁上界仍允许共同零点

同一 `u` 改取 `e=(1,−1,1,−1)`、`b=u−e`。此时 `e` 同时正交于 `u,Γu`，所以 `τ1=τ2=0`，从而

\[
P=\widehat\delta=0,
\qquad G,W>0,\qquad G>|d|,
\qquad Ab_D-C^2=G^2>0.
\]

该模型的 `b_D` 仍小于上述保守有理 cap。共同零点的存在说明，抽象射击输入中的非退化性不能仅由这些 absolute/Gram estimates 填入。

## 指定 Ward history 上更弱的 pressure 输入

November `Ray.pressure` 的精确量词为：在其共同 Budget 下，存在同一 `x∈[1/2,1]`，使所有指定 stops 满足

\[
U_iL_i^{21}\le|Z_i(x)/Y_i(x)|\le U_i.
\]

`Y` 的 zero-free 假设不表示 `Z` 无零点；这个 existential selector 不能改写为预先指定 Ward root 的界。[Runs L87–135][pressure]

#270 已给 complex-core zero-free 条件下的 exponent 5，其 donor 原声明是 [Disk.harnack][harnack]；以及实轴双侧累计响应条件下的 exponent 2。[critical_pressure_transfer §5][pressure-transfer] 后者可进一步削弱为一侧累计下降预算。

设 `θ(0)` 是已控制的锚点、`θ(1)` 是**预先指定的同一 physical Ward history 上的质量点**。对每个 stop，固定同一 vacuum-scalar convention，令

\[
Q_i(s)=Z_i(\theta(s))/Y_i(\theta(s))>0.
\]

假定 `U_i>0`、`log Q_i` 绝对连续，且有

\[
Q_i(0)\ge U_i e^{-a c_i^4},\qquad
\int_0^1\frac d{ds}\log Q_i(s)\,ds\ge-b c_i^4,
\qquad a,b\ge0,
\tag{E}
\]

以及该终点完整 Grassmann density 的条件

\[
\int\left\|\rho_i(U;\theta(1))/Y_i(\theta(1))\right\|dU\le U_i.
\tag{F}
\]

令 `X_i` 为同一 endpoint density 除以实际 signed `Z_i(θ(1))` 的完整 normalized Pixel，保留相同 coefficient norm 与 Pixel identification。由微积分基本定理及范数的绝对齐次性直接得到

\[
\boxed{Q_i(1)\ge U_i e^{-(a+b)c_i^4},\qquad
\operatorname{Stated}(X_i)\le e^{(a+b)c_i^4}.}
\tag{G}
\]

这只需要累计响应的下界；无需双侧绝对值界，也无需整个 complex core 无零点。`θ` 若同时改变 coupling、mass、wavefunction 或 blocking kernel，总导数必须包含全部这些响应、source derivatives 与指定 scalar subtraction。把 `Y` 变成任意有利的 counterterm 会改变(E)/(F)的任务，不能这样消除原物理输入。

在 donor `Bank.planetary` 的其余条件全部成立时——完整 source norm、continuity、`Cvol=1`、各方向 `Healing`、even coarse side≥4、Fence/WithinP/support margin——其 `J.J=4` 局部源结论变成

\[
|\operatorname{Tide.fresh}(X_i,x)|
\le e^{(a+b)(2r+1120)^4}w.
\]

`Healing` 对所有适当的 bounded gauge-neutral Grassmann tests 量化，不能仅保留偶 tests。其四方向反射输入仍需与原空间 periodic／时间 AP law 匹配。[Bank.planetary][bank]、[Healing][healing]、[Fable][fable]

这仍是条件性 supplier：真实 `(E)`、`(F)` 与物理 source radii 尚缺。在固定 retained coarse side 上，`a,b`、source radii、support margin 与 `w` 还须具有所需 cutoff-independent bounds。若要从相对界得到 canonical terminal partition 的 cutoff-uniform 绝对正下界，还需该 scalar convention 下 `U_i` 的统一正下界。源比值中 `U_i` 的抵消本身没有证明该下界。

## 验证与后续使用

实际执行：

```text
python -I -B outputs/verify_ward_margin.py
```

环境为 Python 3.15.2；程序仅使用标准库 `fractions.Fraction`，全部 assertions 是精确有理数比较，无浮点判断。结果为 `PASS`：14 个端点 fixtures，涵盖 `N=36,39,72`、两种符号、balanced/unbalanced gamma、巨大平行残差与额外零 gap ordinary weight；8 个最优一阶下界 fixtures；3 个非零正交残差的充分条件／尖锐边界实例；4 个任意小相对磁范数的反号实例；1 个严格 Gram 下的共同零点实例。一般定理与极限／量词论证由上文解析证明，有限程序只检查其列明的代数实例。

未发现本地 PATH 上的 Lean/lake，因此没有运行 Lean build，也没有把检查程序称为形式证明。没有运行大规模 lattice 实验或 interacting Haar integral。

独立数学审查确认了(A)–(D)、严格与非严格结论的区别、平行残差消去，以及第一矩下界的范围。独立源审查确认 donor calibration、pressure 量词、October body–soul 条件及 seam／ratio-3 不匹配。检查未覆盖整个上游证明库的正确性。

交给 #123 的最窄接口建议是：F1/F2 绑定原 β0 与 raw P／regular Ward quotient；body–soul 保留原 signed integral；将(D)作为尚需实际源证明的 endpoint hypothesis，将原 rootwise determinant condition 单独保留。下一项实质性估计是负端点完整 gamma 读数与 `Rperp,−` 的实际同质量相对界，随后才可接入二参数射击。这里不重做拓扑存在证明，不改变 frozen acceptance 或分数。

[catalog]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/82be13a88f2fc0b8f30fa39f2201da0fc538b63f/n1/milestones/catalog.md#L2867-L2891
[route]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/cfdabc5d342474f46eaf425c24367afaa7c2d2e3/n1/research/october_recovery_20261125/ROUTE.md#L24-L53
[w6]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/6cc8edebc458bf817b5332e6231cea9f8f771eb0/n1/research/october_route_20261125/w6_two_parameter_shooting/README.md#L90-L122
[criteria]: https://github.com/yang-mills-group/YM/blob/b379615f559643d30b49fb2e05e1efb83d755fc8/submissions/openai-20261028/submission/YM/Shoot/Criteria.lean#L51-L106
[history]: https://github.com/yang-mills-group/YM/blob/b379615f559643d30b49fb2e05e1efb83d755fc8/submissions/openai-20261028/submission/YM/RG/History.lean#L165-L240
[reset]: https://github.com/yang-mills-group/YM/blob/b379615f559643d30b49fb2e05e1efb83d755fc8/submissions/openai-20261028/submission/YM/UVNext/COUPLING_RESET/Reset.lean#L64-L140
[response]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaff6fcbe8e9540c05a3938772989327073/n1/research/cliff40_20261126/13/coupled_physical_response.md#L22-L58
[response-coupled]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaff6fcbe8e9540c05a3938772989327073/n1/research/cliff40_20261126/13/coupled_physical_response.md#L318-L381
[w1]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaff6fcbe8e9540c05a3938772989327073/n1/research/october_route_20261125/w1_body_soul/README.md#L236-L319
[w2]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaff6fcbe8e9540c05a3938772989327073/n1/research/october_route_20261125/w2_fermion_block/README.md#L15-L84
[electric-map]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ec52621d5f3b68c565bc20562091d8332c18b6bb/n1/research/cliff40_20261126/15/b08_bv_electric_row_20261129/electric/complete_integrated_electric_row_bound.md#L29-L75
[calibration]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Target/Calibration.lean#L158-L211
[shoot]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Tuner/Shoot.lean#L43-L54
[physics]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Target/Physics.lean#L37-L96
[seams]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/TorusPCAC/Geometry/Thermal.lean#L8-L13
[normalization-audit]: https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/docs/mass-current-normalization.md#L5-L55
[chiral]: https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/GaugeFieldConstruction/ContinuumIngredients.lean#L108-L180
[magnetic]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaff6fcbe8e9540c05a3938772989327073/n1/research/november_majorana_transfer_20261201/simultaneous_spatial_tilt.md#L247-L373
[endpoint]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ec52621d5f3b68c565bc20562091d8332c18b6bb/n1/research/cliff40_20261126/15/b08_bv_current_bridge_20261201/signed/full_spinor_endpoint_margin.md#L35-L298
[thermal]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ec52621d5f3b68c565bc20562091d8332c18b6bb/n1/research/cliff40_20261126/15/b08_bv_exchange_20261201/conditional/complete_thermal_gram_remainder.md#L90-L149
[rootwise]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ec52621d5f3b68c565bc20562091d8332c18b6bb/n1/research/cliff40_20261126/15/b08_actual_tuning_20261201/residual/rootwise_electric_margin_and_total_selector.md#L23-L112
[pressure]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L87-L135
[pressure-transfer]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaff6fcbe8e9540c05a3938772989327073/n1/research/november_majorana_transfer_20261201/critical_pressure_transfer.md#L340-L422
[harnack]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Interior.lean#L41-L49
[bank]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Reservoir/Norm.lean#L15-L25
[healing]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/QCD/Tide/Patron.lean#L24-L28
[fable]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/QCD/Plum/Fable.lean#L19-L30
