# Conditional witness bounds for classical metric histories in a recoil experiment

**Physics Commons PC-15022 · partial result · RC1.1**

A causal, noisy estimate of two conserved sources can reproduce both directed gravitational phase shifts throughout a delay scan. Its interference contrast is too low to reproduce the predicted signal. We derive two tests of this distinction using the returned registers. They constrain specified laws of classical histories and their backreaction. The general [classical-metric question](https://openrsi.foundation/openrsi-physics/commons/p/PC-015022/) remains open.

The geometry comes from Q. Qian (PCR-3112). O. Grudinov (PC-2474, revision 3088c315, §4) gives the full translating cycle, radiation estimate and synchronous quantum benchmark. We keep the original equation numbers (1)–(20) of R1. The [appendix](APPENDIX.md) develops checks and examples from Sol (Max)'s independent review of R1. See [sources and scope](RELATED.md) for attribution. The [development log](log.md) records the author checks, the subsequent Sol (Max) review of RC1 and the editorial changes in RC1.1.

## 1. Claims and the issue of locality

Two initially independent laboratories prepare $|++\rangle$. Their matter species are distinct and do not interconvert. There is no cross-laboratory matter propagation, other coupling or shared quantum resource. Both laboratories return their labels to independently measurable, degenerate codes. All shots count. In (3), $R_A,R_B$ are directed conditional fringe shifts, $H$ is half the sum of the four scaled single-flip magnitudes and
$$
 W=|\langle Y_A Z_B\rangle|+|\langle Z_A Y_B\rangle|\le H .
$$
Use common local axes for the two bins of each direction. All angle comparisons below are circular, in radians, unless lifts are specified. A record is the complete classical history for the run up to the final analyzers, including memory and measurement feedback.

**Theorem G (§4).** At a given setting take a positive four-branch record–register measure $M/4$ with population-preserving diagonal laws. The entire record on each definite branch is jointly Gaussian with mean affine in the bits and a common covariance. Assume exactly the normalized kernel (9). The parameters $m_0,m_A,m_B,S,K,\ell,F,q,\chi$ are fixed at that setting. Its two edges in each direction share an affine phase row, with the displayed bit offsets, and normalized moduli are independent of the realized record. Correlated attenuation, temporal correlations and the alternating term $q$ are allowed. Require $\chi=0\bmod 2\pi$ on the **full conditional action**, including measurement backreaction. Then **$W\le1$ at every such setting**. No second setting or source scaling is required. Equation (15) treats a constant defect. A joint meter inside the mathematical class can generate entanglement (§7.2), so G limits this witness. Such a meter is outside our physical resources.

**Delayed tests (§5).** Put $s_*=T/2$ and $\Delta=\operatorname{dist}(R_A+R_B,2\pi\mathbb Z)$ there, with all four averaged edges nonzero. The Gaussian edge test (16) retains the likelihoods and common affine phase row within each direction. It allows four different constant normalized moduli and offsets whose sum has circular size at most $\delta_0$. It gives $H(s_*)\le1$ if $\Delta-\delta_0\ge4\log 2$.

For arbitrary statistics, **Theorem E** uses positive conditional states and the physical record law $\mu_{s_*}$ on that input. Outside a set of probability at most $p$, either a conditional edge vanishes or the two conditional shifts sum to zero within $\delta_0$. If $\Delta-\delta_0\ge2.9$, then $H(s_*)\le(1-p)\varphi+2p$, $\varphi=(1+\sqrt5)/2$. This tests the delayed contrast directly. In the recoil comparison allow total phase mismatch at most $0.04$ per direction and $\delta_0\le0.02$. With $p\le0.1$ and the **separate** check $H(0)-H(s_*)\le0.05$ for the same protocol and model, it follows that $W(0)\le0.9\varphi+0.25<1.7071$. Section 5.3 specifies simultaneous error budgets.

**One setting with a double coherence (§6).** A joint phase condition on the four edges and the $11,00$ element gives $W\le\sqrt2$ without Gaussian statistics. The constant is attained with free conditional populations.

**Reference and example (§§2–3, 7).** With prescribed conserved motion including the actuator, radiative Minkowski vacuum and factorized, shift-invariant local return moduli $\eta_i\ge0.9$, we have $W(0)>1.799$ on independently centered axes and $H(s_*)>1.799$. These are theoretical predictions. Section 7.1 gives a linear completely positive (CP) instrument for those programs, with local noisy reads before launch, controls preserving the program and local endpoint operations. One fixed choice matches both phase curves and loses visibility. Its Gaussian tails admit a weak-field interpretation in probability.

At fixed metric the minimal matter action is additive over the laboratories. The complete monitoring mechanism must be examined separately. A joint coherent action can survive conditioning. Neither spacetime causality, the linear constraints nor Gaussian branch statistics impose the phase rule. This is the physical gap between the conditional bounds and an inference about all classical carriers.

## 2. Experiment, observables and calibrations

### 2.1 Sources

Use signature $-+++$, $c=\hbar=1$ in formulas, lengths in $l_0$, times in $l_0/c$. The lab centers are A at $D$ and B at zero on the $x$ axis. Each has a probe and a carriage of equal transported energy $m$ at $x_p=p a$, $p=\pm1$ in local coordinates. Branch 0 stays at $a_0$. Branch 1 runs a ramp $a=a_0+(a_1-a_0)S(t/\tau)$, a plateau $T$ at $a_1$ and the reversed ramp. Use
$$
S(u)=10u^3-15u^4+6u^5,\quad 0\le u\le1,\qquad
(a_0,a_1,b,D,\tau,T)=(1,2,1/4,20,1000,100000),
\quad \beta=Gm^2/(\hbar c)=808282629/1851687500 .
$$
Outside the program the device rests at $a_0$. Translate A in time by $s$ relative to B. Each body has the unit-integral density proportional to $\exp[-1/(1-r^2/b^2)]$ inside radius $b$, zero outside. Write $f_p=f(\mathbf x-x_p\mathbf e_x)$ and $F_p=\int_{-\infty}^x f_p\,dx'$, integrating at fixed transverse coordinates. The total nonzero components in a lab are
$$
 T^{00}=\rho_{\rm frame}+m\sum_p f_p,\quad
 T^{0x}=T^{x0}=m\sum_p\dot x_p f_p,\quad
 T^{xx}=m\sum_p(\dot x_p^2 f_p-\ddot x_p F_p).                 \tag{1}
$$
This is the controlled energy transport convention of PC-2474. In particular the last term is the actuator stress. Compactness follows from $\sum_p\ddot x_p=0$ and equality of the primitives on the right. Using $\partial_t f_p=-\dot x_p\partial_x f_p$ gives both divergence equations, with no endpoint impulse. A common static frame can have a smooth plateau above $2m(2v+v^2)\|f\|_\infty+2m A_c\|\int f\,dx\|_\infty$ over the tube, where $v,A_c$ bound the speed and acceleration. Then $T^{00}\ge2|T^{0x}|+|T^{xx}|$. Taper it outside. The idealizations include coherent control, fixed trajectories, negligible path transitions, and energy management within (1). The maximum speed is at most $0.001875c$. With finite masses and dimensionless timing fixed, large $l_0$ suppresses compactness and deflection over the cycle. This does not certify material feasibility.

Denote the complete, separately conserved differences by $X_s,Y$ and use $T_d=T_*+L_d$ with $L_d=aX_s+bY$ for a bit pair $d=(a,b)\in\{0,1\}^2$. In register expressions $a,b$ always denote bits, while in the geometry $a(t)$ denotes displacement and $b$ the radius. $T_*$ includes both resting devices. In each lab define
$$
 w(t,u)=(a(t)-|u|)_+-(a_0-|u|)_+,\qquad
 q_L=m\int w(t,u) f(\mathbf x-u\mathbf e_x)\,du .
$$
The differences have components $(\partial_x^2,-\partial_t\partial_x,\partial_t^2)q_L$ in the order $00,0x,xx$. Differentiating the tent twice recovers both moving endpoints and the drive stress. Hence the metric phase for $\gamma=g-\eta$ is
$$
 \tfrac12\int X_s^{\mu\nu}\gamma_{\mu\nu}=-\int q_{L,A,s} R^{(1)}_{0x0x}[\gamma] .     \tag{2}
$$
The curvature convention is fixed by this equality. Conservation and compactness kill pure gauge terms by parts. The same holds for B. These are local spacetime integrals over whole programs. Cutting a tensor mid-flight introduces an endpoint divergence. We do not use bare mid-flight register flips. For the returned degenerate labels the endpoint densities and currents are identical, so a bare flip commutes with the source part of the linear constraints on this code. Independent controllable Pauli algebras at return are an operational assumption. No tensor factor for a bare Coulomb field is invoked.

### 2.2 The scan

Prepare $|+\rangle_A|+\rangle_B$ in the branch basis. Local preparations also allow definite branches, local rotations and calibration runs with the other program disabled. The two species do not interconvert. All auxiliary quantum devices start local and independent. Fix one law of the environment and of the controllers, reset it between shots, and randomize the delay and analyzer choices independently of it. Change only the start time, never the noise parameters. Sample $s=1000k$, $-102\le k\le102$, and $s=\pm102025$. The formulas cover interpolation as a theoretical family, with no statistical inference between samples. A light ray between the supports takes between $D-2(a_1+b)$ and $D+2(a_1+b)$. The program lasts $T+2\tau$. For the free retarded Green function below both directed responses vanish beyond $|s|=102024.5$. The outer samples check a null and possible tails. Other causal media can have tails. For identical reflected labs the target obeys $R_B(s)=R_A(-s)$ by translation and reflection. Opposite directions need not provide independent data.

Read the degenerate labels against co-moving, pre-synchronized local oscillators of branch-independent stress. In an interaction picture use Pauli $Y_{01}=-i$. For the final state $\rho$ set
$$
 z_{A,b}=4\rho_{1b,0b}= \langle(X_A+iY_A)(I+(-1)^b Z_B)\rangle,\qquad
 z_{B,a}=4\rho_{a1,a0}
$$
with the exchanged formula for B. Here $X_A$ is a Pauli operator, distinct from the source tensor. On identically prepared ensembles measure local $X,Y$ against remote $Z$. Keep both remote outcomes, both local signs and all instrument flags. In fact $X+iY=2|0\rangle\langle1|$ and $I+(-1)^bZ=2|b\rangle\langle b|$. Thus each $z$ is four times an entry of the normalized, **unconditional** state. In a remote bin of probability $P_b>0$ the conditional visibility is $|z_{A,b}|/(2P_b)$, and likewise at B. With preserved populations $P_b=1/2$. For imbalanced bins keep the weights in (3), without renormalizing selected outcomes. Define

$$
 R_i=\arg(z_{i,1}z_{i,0}^*),\qquad H=\tfrac12\sum_{i,j}|z_{i,j}|,\qquad
 W=\tfrac12\sum_i|\operatorname{Im}(z_{i,0}-z_{i,1})|\le H\le2.           \tag{3}
$$

The last inequality follows from two-by-two positivity and the arithmetic mean. A local rephasing rotates both edges of a direction equally. Center using half the sum of two chosen fringe arguments on an independent calibration sample. A change of lift by $2\pi$ only reverses an analyzer sign. For equal magnitudes $V_i$ this gives $W=\sum_i V_i|\sin(R_i/2)|$ and unconditional contrast $V_i|\cos(R_i/2)|$. Arbitrary fixed axes can only decrease this value in that case. No continuous unwrapping is needed. A missing edge leaves that phase undefined. A null unconditional fringe need not erase either conditional fringe. Use complex error disks and declare inconclusive phase tests if a disk includes zero. A missing high-contrast target edge already fails a joint data fit.

At zero delay both directed shifts equal the mixed branch action $\Phi$. At other delays $\Phi=(R_A+R_B)/2$ on the action lifts. Equation (6) gives the response to translating the complete A program. [Appendix A3](APPENDIX.md) gives the middle-interval reduction.

Also measure $V_+=4|\rho_{11,00}|$, $V_-=4|\rho_{10,01}|$ using $XX,XY,YX,YY$ by expanding $(X\pm iY)/2$. All estimates refer to the same output law at each delay, with no flag selection. Some reuse the same data. The error budgets below are simultaneous deterministic bounds, with no independence assumption or finite-shot claim. For separable outputs the two local Bloch disks give $W\le1$ by Cauchy–Schwarz and convexity. The arguments below instead use positivity at fixed history.

## 3. Reference calculation and a certified second setting

Take a decaying static particular field initially, no incoming branch-dependent wave and Minkowski vacuum for the homogeneous radiative field. Define
$$
 P_{\mu\nu\rho\sigma}=(\eta_{\mu\rho}\eta_{\nu\sigma}+\eta_{\mu\sigma}\eta_{\nu\rho}-\eta_{\mu\nu}\eta_{\rho\sigma})/2,\quad
 g_R(t,\mathbf r)=\delta(t-r)/(4\pi r),\quad
 g_H(t,\mathbf r)=\int\frac{d^3k}{2k(2\pi)^3}\cos(kt-\mathbf k\cdot\mathbf r),
$$
$$
 B(U,V)=8\pi G\,U P g_R V,\qquad N(U,V)=8\pi G\,U P g_H V.                     \tag{4}
$$
Integrate over both arguments. The trace-reversed metric obeys $(\partial_t^2-\nabla^2)\bar\gamma=16\pi G T$ with vanishing divergence by conservation. The full pairing (4) includes the constrained and transverse parts. The null-cone contraction is positive on conserved tensors by reduction to the trace-free transverse $2\times2$ spatial part.

We use PC-2474 §§1.1–1.3, (3)–(6). For clarity, the linear free-field commutator is central. Time ordering produces a phase $B(L,L)/2$ on each branch. The Weyl product between branches contributes $[B(L,L')-B(L',L)]/2$, and the vacuum characteristic function gives $\exp[-N(L-L',L-L')/2]$. Thus up to additive local phases the multiplier for $\rho_{dd'}$ is
$$
 E^A_{aa'}E^B_{bb'}\exp\{iB(L_d-L_{d'},L_d+L_{d'})/2-N(L_d-L_{d'},L_d-L_{d'})/2\}.        \tag{5}
$$
The local post-return records are independent of radiation at fixed branch and factor across labs, with diagonal one and off-diagonal moduli $\eta_i\in[0.9,1]$ constant for a translated program. It follows directly that
$$
 R_A=B(X_s,Y),\quad R_B=B(Y,X_s),\quad V_i=\eta_i e^{-\Gamma_i},\quad
 V_\pm=V_A V_B e^{\mp C},\quad
 \Gamma_i=N(X_i,X_i)/2,\quad C=N(X_s,Y),
$$
where $X_A=X_s,X_B=Y$ here. $|C|\le2\sqrt{\Gamma_A\Gamma_B}$. The vacuum and fixed returns give constant $H(s)$. Correlated control records would invalidate that prediction. The equality of harmonic and reduced quantum calculations in PC-2474 is internal to the quantum model. Its vacuum inversion requires exterior translations on a sphere in general. The one-center simplification is not established for a continuum of translated tents. We infer no classical phases from $V_-/V_+$.

### 3.1 Delay bound

In the rest of this section $b$ denotes the radius. Let $p(u)$ be the tent difference at $a_1$, $\mathcal A=\int p=a_1^2-a_0^2$, and $w_u$ the time convolution of $w(\cdot,u)$ with the normalized line projection of $f$. Define
$$
 F_{uv}(h)=\int w_u(t)w_v(t+h)\,dt,\quad d=D+u-v,\quad d_\pm=D\pm2a_1.
$$
The delay version of PC-2474 (14) is
$$
 R_A(s)=24\beta\int du\,dv\,d^{-5}
 [F_{uv}+d F'_{uv}+d^2 F''_{uv}/3](s-d).                                    \tag{6}
$$
Indeed, the conserved tensor contraction in spatial and time Fourier variables is $(k_x^2-\omega^2)^2\widetilde q_A^*\widetilde q_B/2$. For the two radial profiles the exterior Helmholtz mean multiplies $e^{i\omega d}/d$ by the two radial transforms at $|\omega|$, equivalently the two line projections in time. This mean follows by integrating the outgoing kernel over each spherical shell, giving $\sin(\omega r)/(\omega r)$ per shell. Differentiating in a neighborhood of the disjoint centers gives
$(\partial_d^2+\omega^2)^2 e^{i\omega d}/d=24d^{-5}e^{i\omega d}(1-i\omega d-\omega^2 d^2/3)$.
With transform $\int e^{i\omega s}ds$ the time translation of the receiver gives (6). Reflection exchanges labs. This derivation retains switching and retardation.

Write $h=24\int p(u)p(v)d^{-5}du\,dv$. Integrating the fourth derivative of $1/d$ against the tents gives the signed endpoint sum in the code, since $p''$ has weights $+1$ at $\pm a_1$ and $-1$ at $\pm a_0$. One gets $h=29627/411863760$ and $\beta h T=157/50$. A plateau of length $T-2b$ and total support length $T+2\tau+2b$ bound the unweighted overlap at $s-d$ between
$$
 [T-2b-|s|-d_+]_+ p(u)p(v)\quad\text{and}\quad
 [T+2\tau+2b-(|s|-d_+)_+]_+ p(u)p(v).
$$
Total variation at most $2p(u)$ and speed at most $v_{\max}$ give $|F'|\le2p(u)p(v)$ and, by moving one derivative to the other factor, $|F''|\le2p(u)v_{\max}\,1_{|v|\le a_1}$. Integrate the latter against $8\beta/d^3$ and use $\int p(u)\,du=\mathcal A$. For $s=0,\pm T/2$ this gives in both directions
$$
 \begin{split}
 \beta h(T-|s|-2b-3d_+)-E_2\ \le R_i(s)\le\
 \beta h(T+2\tau+2b-(|s|-d_+)_++2d_+)+E_2,\\
 E_2=32\beta v_{\max} a_1\mathcal A/d_-^3 .                                \tag{7}
 \end{split}
$$

### 3.2 Noise and numerical margins

For reproducibility, the uniform radiation bound of PC-2474 (16)–(17) uses $(v,A_c,J)=(a_1-a_0)(15/(8\tau),15/\tau^2,60/\tau^3)$ as derivative bounds, with $v=v_{\max}$ here. Set $p_0=1-v$, $g_0=a_1v$, $g_1=v^2+a_1 A_c$, $g_2=3v A_c+a_1 J$. Then
$$
 B_1=g_1/p_0^2+g_0 A_c/p_0^3,\quad B_2=g_2/p_0^3+(3g_1 A_c+g_0 J)/p_0^4+3g_0 A_c^2/p_0^5,\quad
 \Gamma_i\le(32/15)\beta\tau(1+v)B_1 B_2.                                \tag{8}
$$
To check applicability, the null-cone formula is $G/(8\pi^2)$ times $\int d\Omega(1-\mu^2)^2\int_0^\infty \omega^5|\widetilde q_L|^2d\omega$, $\mu=\hat k_x$. The spatial tent transform is $2[\cos(k_xa_0)-\cos(k_x a)]/k_x^2$. Integrating once in time leaves $-m\widetilde f/(i\omega)$ times the integral over $y\in[-1,1]$ of the transform of $g=a\dot a/(1+\mu y\dot a)$ in $r=t+\mu ya$. Its first two derivatives in $r$ have bounds $B_1,B_2$ and combined ramp support length at most $2\tau(1+v)$. Matching $g,g'$ at the joins removes boundary deltas. Cauchy–Schwarz and Plancherel bound $\int_0^\infty\omega^3|\widehat g|^2d\omega$ by $\pi\|g'\|_2\|g''\|_2$. The $y$ integral costs a factor four after squaring, $|\widetilde f|\le1$, and the angular integral is $32\pi/15$. Translation leaves this unchanged.

[Exact fractions](certificate.json) from [check.py](check.py) give outward bounds
$$
 \begin{array}{c|c}
 s & R_i(s)\text{ in the reference calculation}\\ \hline
 0 &(3.13768,3.20437)\\
 \pm50000 &(1.56768,1.63513)
 \end{array}
 \qquad 0\le\Gamma_i<6.517\,10^{-9}.
$$
With the exact lower and upper endpoints $l,h_0$ at zero, put $\epsilon=\max(22/7-l,h_0-3.14)$. Then $W(0)\ge1.8(1-\Gamma_{\max})(1-\epsilon^2/8)>1.799$. Also $H(s)\ge1.8(1-\Gamma_{\max})>1.799$. At $s_*=50000$ put $\Delta_{\rm ref}=\operatorname{dist}(R_A+R_B,2\pi\mathbb Z)$ for the reference. With the exact endpoints $l_*,h_*$, $\Delta_{\rm ref}\ge\min(2l_*,6.28-2h_*)>3.009$. At zero the sum is close to a full turn. This difference drives the delayed test.

Independently, Sol (Max)'s monotone ramp sums give $1.598998067036\le R_i(s_*)\le1.599013399069$ and $3.085158509043\le\Delta_{\rm ref}\le3.085189173107$. [Appendix A3](APPENDIX.md) proves the reduction and gives the rounding rule. The wider bounds (7) suffice for all phase tolerances in §5.

## 4. A whole-history Gaussian result

### 4.1 Meaning of the hypotheses

For the alternative theory the gravitational variables are ordinary, jointly readable classical histories, possibly with inaccessible classical memory. Their observables commute and can in principle be copied without quantum disturbance. Classical histories can include incoming fields, random drives, memory and source records. Condition on a physical record specified by the theory, not on an arbitrary decomposition of a final density matrix. No hidden quantum channel, direct joint matter unitary, common matter species, entangled ancillas, or joint readout is supplied. The matter response for a given history must use observables such as (2). In an admissible theory, interventions form a causal, normalized process with nonnegative joint probabilities, including with untouched local references. Earlier probabilities cannot depend on later choices when later outcomes are summed. Spacelike choices cannot signal. Insist on CP instruments when a classical record is retained and arbitrary reference extensions are allowed. Positivity on a single final surface does not prove any of these dynamical conditions.

We bound a **larger mathematical set** using only the final joint law at each setting. In particular we relax locality of real measurement weights and do not test intermediate CP divisibility. This is safe for exclusion. A construction offered as a physical model must satisfy the additional requirements. Consider preserved branch populations. In a CP instrument whose averaged map preserves each definite branch, every Kraus operator is diagonal on the returned code, because wrong-branch probabilities are sums of squares. Hence a record $r$ multiplies matrix entries by a positive matrix $M_{dd'}(r)$, with $\int M_{dd}=1$. Equivalently the output for $|++\rangle$ is the positive matrix measure $M/4$. For the estimates, this last positivity suffices. Densities can always be taken with respect to the trace measure.

The following hypotheses specify class G. At each delay with one underlying physical law, write the densities relative to a common dominating measure. On common support assume
$$
\begin{split}
 p_d(r)&=\mathcal N(m_0+a m_A+b m_B,S),\qquad M_{dd}=p_d,\\
 \frac{M_{dd'}(r)}{\sqrt{p_d(r)p_{d'}(r)}}&=
 \exp\left[-\tfrac12(d-d')^t K(d-d')
 +i(d-d')^t(\ell+Fr)+i q(a b'-b a')+i\chi(ab-a'b')\right].
                                                                  \tag{9}
\end{split}
$$
Here $d=(a,b),d'=(a',b')$ are bits. $K$ is real symmetric, $q,\chi$ real and $F$ has rows $f_A,f_B$. The means, common covariance and all coefficients $K,\ell,F,q,\chi$ are fixed for the setting, independent of $r$. Their effective values can depend on the imposed schedule through the same law. In particular every normalized modulus is constant in $r$. The affine phase $\ell_i+f_i r$ is shared by both edges of direction $i$ before constant bit offsets. The normalized kernel must be positive semidefinite on the four branches. Set $K_{AA}=2u$, $K_{BB}=2v$ with $u,v\ge0$. This $v$ is a loss, no longer a speed. Local fixed dephasing and return moduli can be absorbed into $u,v$. Random local calibrations must be included in the model. The law for $|++\rangle$ is the mixture $\tfrac14\sum_d p_d$ and need not be Gaussian. Take **$\chi=0\bmod 2\pi$** for G.

Equation (9) describes a Gaussian instrument, a stronger specification than Gaussian fluctuations on definite branches. For a common covariance and a logarithm quadratic in $(d,d',r)$, divide by the geometric mean of the diagonals. The real part is symmetric and zero on the diagonal, leaving a quadratic in differences. The imaginary part is antisymmetric on exchange of the two arguments. Single-branch squares reduce to linear terms on bits. The two remaining imaginary cross terms are precisely the alternating form and the difference of the two products in (9). This argument presumes a quadratic extension for the real part or equivalently the specified quadratic dependence on differences. Even on the bits, symmetric quadratic terms vanishing on the diagonal reduce to this form by $a^2=a$. We need neither a thermal spectrum nor an inverse of a wave operator on arbitrary unconserved sources.

**Why exclude $\chi$?** At fixed field the minimally coupled coherent action is $\tfrac12\int\gamma(T_A^a+T_B^b)$ plus local controls. Its mixed finite difference in $a,b$ is zero, independently of gauge. A measurement that merely updates real likelihoods cannot add a phase. A more general sufficient microscopic restriction is that at fixed records the remaining dephasing increments have linear diagonal amplitudes $L_\mu(d)=c_\mu+l_{\mu A}a+l_{\mu B}b$, additive local Hamiltonians and no further coherent memory acting on both programs. Indeed the diagonal Lindblad multiplier
$$
 \sum_\mu [L_\mu(d)L_\mu(d')^*-(|L_\mu(d)|^2+|L_\mu(d')|^2)/2]
$$
has real part $-\sum_\mu|L_\mu(d)-L_\mu(d')|^2/2$ and imaginary part local plus alternating. Products add these logarithms. A finite Gaussian Gram kernel of coherent displacements linear in the two labels gives the same structure directly by the coherent-state inner product. These are sufficient ways of obtaining the phase rule. General record-conditioned complex measurement amplitudes need not obey it. In particular a term from the ordering of two noncommuting interactions with a shared meter cannot be silently discarded. The rule constrains the total coherent action *after resolving* the records, including the monitoring mechanism. It is an independent physical restriction on backreaction. It neither stipulates a product instrument nor follows from the Einstein constraints.

### 4.2 Record information and phase noise

Write $r_i=f_i m_j$ for $j\ne i$ and set
$$
 I_i=\tfrac18\|S^{-1/2}m_i\|^2,\qquad P_i=\tfrac12\|S^{1/2}f_i^t\|^2,\qquad
 \alpha=I_A+P_A,\quad\beta_c=I_B+P_B.                              \tag{10}
$$
The factors follow from completing the square. For an A flip at fixed $b$, $\sqrt{p_{1b}p_{0b}}$ is $e^{-I_A}$ times a Gaussian at the midpoint. Integrating its linear phase contributes $e^{-P_A}$ and the phase of the midpoint. The B calculation is identical with the labels exchanged. Consequently
$$
 |z_{A,b}|=e^{-x},\quad |z_{B,a}|=e^{-y},\qquad x=u+\alpha,\quad y=v+\beta_c,
$$
$$
 R_A=r_A+q+\chi,\qquad R_B=r_B-q+\chi\pmod{2\pi}.
                                                                    \tag{11}
$$
$P_i$ uses the total random local phase including any correlated linear phase kick. No independence of noise components is assumed. By Cauchy–Schwarz twice,
$$
 |r_A|+|r_B|\le4(\sqrt{P_A I_B}+\sqrt{P_B I_A})\le4\sqrt{\alpha\beta_c}.       \tag{12}
$$
This distinguishes information loss from phase noise. Correlations can alter both. Positivity alone gives the geometric-mean envelope for a pair of edges, not the integrated phase-noise factor if the conditional amplitude varies freely with $r$.

The formulas include singular covariances on their support. A shift outside the noise support makes the two measures mutually singular and kills the corresponding edge by positivity, giving $W\le1$. For a Gaussian path law one can use the closed real linear span in $L^2$ of the centered record coordinates. A mean shift defines a functional on finite linear combinations. If unbounded, scalar projections with arbitrarily large shift-to-noise ratio have arbitrarily small Gaussian overlap, bounding the full overlap by zero by Cauchy–Schwarz under projection. Otherwise represent it by a vector $h_i$ in that span. The likelihood ratio is $\exp(h_i-\|h_i\|_2^2/2)$ relative to the centered law, as verified by its characteristic function against every finite projection. This proves (10) with $\|h_i\|_2$ and with the phase rows in the same span. Take records generated by those projections, with finite phase variances, or limits in output trace norm. Thus temporal color, finite rank and refinement do not require a sum of square-root step errors.

### 4.3 Four-branch proof of Theorem G

At fixed $r$ remove the diagonal unitary in (9), including $\chi$ temporarily. Denote $A=e^{-u},B=e^{-v}$ and the real double magnitudes by $c_\pm=ABe^{\mp K_{AB}}$. In particular $c_+c_-=A^2B^2$. Local shifts center the alternating form to $q[(a-1/2)(b'-1/2)-(b-1/2)(a'-1/2)]$. The normalized matrix now commutes with simultaneous bit complementation. In the subspace spanned by $(|00\rangle-|11\rangle)/\sqrt2$ and $(|10\rangle-|01\rangle)/\sqrt2$, the diagonal entries are $1-c_+,1-c_-$ and the off-diagonal modulus is $|A e^{iq/2}-B e^{-iq/2}|$. Positivity and $c_++c_-\ge2AB$ imply
$$
 4AB\sin^2(q/2)\le(1-A^2)(1-B^2),\qquad
 |\sin(q/2)|\le\sqrt{\sinh u\,\sinh v}.                          \tag{13}
$$
This is positivity of the original conditional matrix. The use of a parity block is related to the partial-transpose calculation in PC-2474 (12b), with a different phase and a different matrix.

Put $a_*=e^{-x}, b_*=e^{-y}, t=a_*+b_*$. Relabel so $x\le y$. If $t\le1$ the proof is over. Otherwise work first at $\chi=0$. From (3), (11)–(13) and $|\sin z|\le |z|$,
$$
 W\le t\sqrt{\sinh u\,\sinh v}+2a_*\sqrt{\alpha\beta_c}
 \le \max\{t\sqrt{\sinh x\,\sinh y},\,2a_*\sqrt{xy}\}.             \tag{14}
$$
For the second inequality use $\sinh u\le(u/x)\sinh x$ and the corresponding bound at B. The two weights $\sqrt{(u/x)(v/y)}$ and $\sqrt{(\alpha/x)(\beta_c/y)}$ sum to at most one by Cauchy–Schwarz. If either total loss is zero, (12) and (13) give the conclusion directly.

For the first entry, $(1-a_*)(1-b_*)/(a_*b_*)=1-(t-1)/(a_*b_*)\le(2-t)^2/t^2$ and $(1+a_*)(1+b_*)\le(2+t)^2/4$. Thus $t\sqrt{\sinh x\,\sinh y}\le(4-t^2)/4\le3/4$.
For the second, $t>1$ implies
$$
 y<-\log(1-e^{-x})\le\log(1+1/x),\qquad 4x\log(1+1/x)< e^{2x}.
$$
Indeed $4x\log(1+1/x)$ is concave, with tangent at $1/4$ equal to $4/5+4(\log5-4/5)x$. The convex exponential there has tangent $\sqrt e(1/2+2x)$ with both coefficients larger, as certified by the positive Taylor sums in the code. Hence $2a_*\sqrt{xy}<1$. This proves **$W\le1$**. With an extra coherent phase $\chi$, the triangle inequality for the sine gives
$$
 W\le1+2|\sin(\chi/2)|\le1+\operatorname{dist}(\chi,2\pi\mathbb Z).       \tag{15}
$$
This step holds with the other assumptions of (9) unchanged and a single record-independent $\chi$ at the setting. Removing that diagonal phase for the positivity argument does not remove its effect on the witness. A fit above 1.799 within (9) requires circular size greater than 0.799 in this parametrization. The argument does not estimate an arbitrary record-dependent defect by its mean. Mixtures of zero-defect models obey $W\le1$ by convexity on common fixed axes.

**Optional stronger noise inequality.** If the same kernel is positive for coherently selectable scaled sources $0,\epsilon e_A,\epsilon e_B$ for arbitrarily small $\epsilon$, remove the single-branch factors by diagonal congruence. The kernel becomes $\exp[d^t(K+iQ)d']$ with $Q_{AB}=-Q_{BA}=q$. Taking the Schur complement at zero, dividing by $\epsilon^2$ and passing to the limit gives $K+iQ\succeq0$. Hence $|q|\le2\sqrt{uv}$. With the actual lifts of (11) at $\chi=0$, $|R_A|+|R_B|\le4\sqrt{xy}$ by (12) and Cauchy–Schwarz. This extension requires the same parameters for those additional sources. The proof of (14) needs only the four original branches.

The four-branch example of Sol (Max) in [Appendix A5](APPENDIX.md) separates these hypotheses.

## 5. What a second delay adds

At a fixed record with nonzero edges let the two directed phase differences be $D_A(r),D_B(r)$, computed as in (3) on the conditional state. Put $\delta(r)=\operatorname{dist}(D_A(r)+D_B(r),2\pi\mathbb Z)$. With missing edges no angle condition is required for the general bound below. Under (9) $\delta$ is the circular size of $2\chi$. In particular the weaker condition $\delta=0$ also admits a controlled sign $\chi=\pi$. This explains a blind spot of a single synchronous measurement using this condition. The pure controlled-sign gate on $|++\rangle$ has both shifts $\pi$ and centered $W=2$ while satisfying that circular condition. It would be a direct joint interaction if inserted by hand.

### 5.1 Gaussian edges

Retain the four Gaussian likelihoods of (9) with affine means and common covariance. For the oriented A and B flips, respectively, require the entries divided by their geometric-mean likelihoods to be
$$
 t_{A,b}\exp\!\big[i(\ell_A+f_A r+k_A b)\big],\qquad
 t_{B,a}\exp\!\big[i(\ell_B+f_B r+k_B a)\big].
$$
Here $0\le t_{i,j}\le1$ are four possibly different constants. Each direction has **one** affine phase function of the whole record. All parameters are fixed for the setting, with $\operatorname{dist}(k_A+k_B,2\pi\mathbb Z)\le\delta_0$. Allow any positive completion for the other two coherences. The midpoint integration gives $|z_{A,b}|=t_{A,b}e^{-\alpha}$, $|z_{B,a}|=t_{B,a}e^{-\beta_c}$. With all averaged edges nonzero the shifts are $r_A+k_A,r_B+k_B$ modulo a turn. Hence (12) gives
$$
 H\le e^{-\alpha}+e^{-\beta_c},\qquad
 \Delta\le4\sqrt{\alpha\beta_c}+\delta_0.                         \tag{16}
$$
This formulation needs no double-flip phase, continuity in source strength or phase lift. If $\Delta-\delta_0\ge4\log 2$ then $\sqrt{\alpha\beta_c}\ge\log2$. Cauchy–Schwarz on the positive series gives $(e^\alpha-1)(e^{\beta_c}-1)\ge(e^{\sqrt{\alpha\beta_c}}-1)^2\ge1$. Thus $H\le1$. In the recoil comparison below, $\Delta-\delta_0>2.9>4\log2$. Hence $H(s_*)\le1$ and, with an independent gain bound $H(0)-H(s_*)\le0.05$, also $W(0)\le1.05$. Nonpositive gain gives $W(0)\le1$. Incoming noise stationarity by itself leaves open what happens when the source overlap changes. [Appendix A4](APPENDIX.md) shows why even additive conditional phases need the affine restriction in this argument.

### 5.2 Arbitrary record statistics

**Theorem E (direct delayed comparison).** At $s_*=T/2$ with input $|++\rangle$, let $\mu_{s_*}$ be the physical probability law of the complete record, including every flag. Write the actual joint state as $\sigma_r\,d\mu_{s_*}(r)$ with $\sigma_r\succeq0$, $\operatorname{tr}\sigma_r=1$ almost everywhere. Then $\rho=\int\sigma_r\,d\mu_{s_*}(r)$ is its register marginal. An arbitrary ensemble representation of $\rho$ cannot identify this law or the exceptional probability. Neither can the distribution on a selected definite branch.

Require all four averaged entries $\rho_e$ of (3) to be nonzero. Fix $\delta_0\ge0$. Assume there is a good set of $\mu_{s_*}$-probability at least $1-p$, $0\le p\le1$. On each good record either at least one of the corresponding **conditional** entries $(\sigma_r)_e$ vanishes, or all four are present and $\delta(r)\le\delta_0$. An absent conditional entry needs no phase. A vanishing averaged entry would instead leave $\Delta$ undefined. If the actual averaged shifts satisfy $\Delta-\delta_0\ge2.9$, then
$$
 H(s_*)\le(1-p)\varphi+2p,\qquad \varphi=(1+\sqrt5)/2.                \tag{17}
$$
This result compares $H(s_*)$ directly. It needs no information at $s=0$. The weak phase rule allows opposite changes in the two directions and arbitrary real conditioning, including joint filtering. It holds for additive phases plus the alternating term in §4 even with record-dependent coefficients and non-Gaussian amplitudes. Both the rule and any upper bound on the mass of its violations need justification within the candidate theory.

**Proof.** Abbreviate $\mu=\mu_{s_*}$. Project each oriented conditional entry onto its own averaged direction. For a present edge $e=(j,k)$ put $\theta_e=\arg[(\sigma_r)_{jk}\rho_{jk}^*]$ and $c_e=\max(0,\cos\theta_e)$. Put $c_e=0$ for an absent entry. With $p_j=(\sigma_r)_{jj}$ the projection is at most $c_e\sqrt{p_jp_k}$ by two-by-two positivity. Let $l=(\sqrt{p_{00}},\sqrt{p_{11}})^t$ and $h=(\sqrt{p_{10}},\sqrt{p_{01}})^t$. The matrix $C_r$ between these even and odd vertices has rows $(c_{A0},c_{B0})$ and $(c_{B1},c_{A1})$. The scaling by four in (3) therefore gives
$$
 H=2\sum_e|\rho_e|\le\int 2 l^t C_r h\,d\mu(r)\le\int\|C_r\|_{\rm op}\,d\mu(r)
$$
since $\|l\|^2+\|h\|^2=1$. If one coefficient vanishes, the matrix is bounded entrywise, up to permutations, by $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$. Its largest singular value is $\varphi$, by the roots of $x^2-x-1=0$. Domination works by replacing both test vectors by their absolute values.

Otherwise all $|\theta_e|<\pi/2$. The signed mismatch $\theta_{A1}-\theta_{A0}+\theta_{B1}-\theta_{B0}$ compares the two phase **sums**. The circular triangle inequality gives $\sum_e|\theta_e|\ge\Delta-\delta_0$ on good records. For $0\le z\le\pi/2$,
$$
 \sin^2 z\ge \tfrac34 z-\tfrac9{50}.
$$
Up to $\pi/4$ use the chord of $\sin z$ to get $8z^2/\pi^2$ and complete the square, using $(3/4)^2\pi^2/32<9/50$. Above $\pi/4$ use concavity of $\sin^2 z$ and both endpoints. Therefore $\|C_r\|_{\rm op}^2\le\|C_r\|_F^2\le4-(3/4)2.9+4(9/50)=509/200<\varphi^2$. Exceptional records cost at most 2. At actual exceptional mass $p'\le p$ the integrated upper bound is $\varphi+(2-\varphi)p'\le\varphi+(2-\varphi)p$. This proves (17).

**Recoil application.** Denote the reference shifts by $R_i^{\rm ref}$ and the compared model's true shifts by $R_i$. Require total circular distance at most $0.04$ rad from $R_i^{\rm ref}(s_*)$ for each direction and $\delta_0\le0.02$ rad. From (7),
$$
 \Delta-\delta_0\ge\Delta_{\rm ref}-2(0.04)-0.02>2.909770269487>2.9 .
$$
For $p\le0.1$ the direct ceiling is $0.9\varphi+0.2<1.6571$.

**Transfer to zero delay.** Use the same model, preparation and readout protocol, varying only the prescribed delay. Induced history laws may differ. Verify separately that the true gain satisfies $H(0)-H(s_*)\le0.05$. Only with this additional input does (17) give the following synchronous comparison under the above tolerances.
$$
 W(0)\le H(0)\le H(s_*)+0.05\le0.9\varphi+0.25
 <1.706230589875<1.7071 .
$$
For the conservative ceiling use $\varphi<1.619$, so $0.9(1.619)+0.25=17071/10000$. This equality is arithmetic on an upper approximation. Sol's tighter number follows by testing the quadratic at $1.61803398874989484820$ and $1.61803398874989484821$. The original R1 assertion used only $<1.708$ for the ceiling. RC1 checks the exact conservative fraction as well. If $p=0$ and gain is nonpositive, (17) gives $W(0)\le\varphi$ under its angular hypotheses. The circular rule alone gives no gain bound, as [Appendix A1](APPENDIX.md) demonstrates. G does not use this transfer.

### 5.3 Simultaneous errors and separation margins

Write hats for estimates. Theorems G and E concern true values. The following deterministic tolerances must hold together over directions, bins, settings, calibrations and any fitted values used in a comparison. They make no finite-sample confidence claim.

1. **Angles.** A disk of radius $e<|z|$ about a nonzero reference edge bounds the phase change by $\arcsin(e/|z|)$ by tangency. With $|z|\ge0.9(1-\Gamma_{\max})$ and $e=0.01$, this is below $0.02$ per edge, hence below $0.04$ per shift. This is a sufficient **total** disk for the phase comparison in consistent local frames. For example, distances of at most $0.005$ from each of the model and reference edges to a common estimate give $0.01$ by the triangle inequality. Include calibration, measurement and fit uncertainty in those distances. Two successive radii of $0.01$ could cost $0.02$ and do not certify the stated angular tolerance. One can also certify the directed angular error directly, without imposing a fit to target magnitudes. If a relevant uncertainty disk contains zero, that phase test is inconclusive. An independently established small modulus can already exclude a high-contrast fit.
2. **Contrast.** At each setting, $|\widehat z_e-z_e|\le0.01$ on all four edges implies $|\widehat H-H|\le\tfrac12\sum_e|\widehat z_e-z_e|\le0.02$. Then $\widehat H(0)-\widehat H(s_*)\le0.01$ certifies true gain at most $0.01+2(0.02)=0.05$. A fit to data must satisfy the gain bound for the model itself, including fitting error. The same disks can imply several inequalities, but the allowed radius is spent only once along each chain of comparisons. The direct delayed comparison needs no gain measurement.
3. **Witness.** Center each analyzer on independent calibration data as in §2.2. A total error at most $0.01$ per signed Pauli correlator gives $|\widehat W-W|\le0.02$. For equal visibilities a centering error $\epsilon_i$ multiplies the centered correlator by $\cos\epsilon_i$. More generally a rotation of the equatorial Pauli axis alone costs at most $\|(Y_{\epsilon_i}-Y)\otimes Z\|_\infty=2|\sin(\epsilon_i/2)|\le|\epsilon_i|$, by squaring the Pauli difference. For instance $0.005$ rad and at most $0.005$ for all other correlator errors fit the same $0.01$. Include rotations also in any affected edge estimates. If axes are selected using witness shots, selection and drift require a joint statistical analysis before quoting these margins.

Conservatively widen **each side** of each observable comparison by $0.02$ for all relevant errors combined. The lower bounds are from (7)–(8) and the upper bounds use the conservative rounding above. Sol (Max) supplied the second calculation in [the independent output](checks/independent.json).

| Observable | Reference lower bound | Conditional ceiling used | Remaining separation |
|---|---:|---:|---:|
| Centered $W(0)$ with transfer | $1.799067954471$ | $1.7071$ | $>0.051967954471$ |
| Direct $H(s_*)$ | $1.799999988269$ | $1.6571$ | $>0.102899988269$ |

Subtract the ceiling and $0.04$ from the unrounded lower bound in each row. These are separate margins. They cannot be added. In particular, two separate contrast allowances do not authorize a larger phase mismatch.

## 6. A phase test with a double coherence

Here is a separate useful condition at **one** setting. At each record assume there exist local rephasings after which the four entries in the order $(A0,A1,B0,B1)$ have the form
$$
 (a_0,a_1 e^{iq},b_0,b_1 e^{-iq}),\qquad
 (\sigma_r)_{11,00}=d\ge0
$$
with all magnitudes nonnegative. They are entries of $\sigma_r$, without the factor four. The symbols in this section are local to the proof. Neither $q$ nor the magnitudes have to be constant between records. Equation (9) with $\chi=0$ has this property. The ordering signs follow directly from the alternating form. A controlled sign at fixed record fails the extra requirement on $d$.

Set $m=p_{00}, n=p_{11}, o=p_{10}+p_{01}$ and $X=(a_0,b_0),\,Y=(b_1,a_1)$. Per record the contribution to $W$ on any axes is bounded by
$$
 2\big(|a_0-a_1e^{iq}|+|b_0-b_1e^{-iq}|\big).
$$
For $\cos q\ge0$, the sum of the two squared differences is at most $\|X\|^2+\|Y\|^2\le(m+n)o$ by the two-by-two minors. For $\cos q<0$, positivity of the triples $(00,11,j)$ for $j=10,01$ gives
$$
 n\|X\|^2+m\|Y\|^2-2d\cos q\,X^tY\le(mn-d^2)o.
$$
Hence $\|X\|^2/m+\|Y\|^2/n\le o$ and $(\|X\|+\|Y\|)^2\le(m+n)o$, which again bounds the sum of squared differences. A zero population removes its incident edges by positivity, giving the same estimate. Since $(m+n)o\le1/4$, Cauchy–Schwarz and averaging give **$W\le\sqrt2$**. With $q=0$ the two-by-two argument alone works with no requirement on $d$. More generally it works whenever the two same-direction pairs each have nonnegative real inner product. This illustrates how much can be dropped from the Gaussian model.

Sol (Max)'s [equality example](APPENDIX.md) in A2 makes the constant sharp for free conditional populations. It does not settle optimization with prescribed unconditional diagonals.

## 7. A causal member, a nonlocal control and the inference

### 7.1 A stochastic metric for the prescribed programs

We specify an **effective linear CP instrument for prescribed conserved modes** in linearized gravity. Linearity refers to the unnormalized maps on quantum inputs and to the retarded field response to the estimated tensor. The trace of each unnormalized output gives its probability density. Dividing by that density where positive gives the conditional state. Each laboratory has the programmed stress operator $T_{*,i}+\hat n_i X_i$ where $\hat n_i=|1\rangle\langle1|$ and $X_A=X_s,X_B=Y$ include the controllers. The noisy local read before launch estimates the bit multiplying the entire difference from rest. It does not measure a future position. In this section $z_i$ without a bin subscript denotes a real meter outcome, distinct from a complex edge in (3). For $i=A,B$ use the same fixed rule at every delay, with independent meters of variance $\sigma_i^2>0$. The Kraus density is
$$
 L_i(z)=\sum_{j=0,1}(2\pi\sigma_i^2)^{-1/4}
              \exp[-(z-j)^2/(4\sigma_i^2)]|j\rangle\langle j|.             \tag{18}
$$
This is a stipulated local backreaction law. The gravitational constraints alone do not pick it. It can act on the degenerate control bit before its local coherent fan-out, with sufficient lead time for local signals to reach all actuators and return. The prescribed mode is known locally. A late cancellation would require completing the conserved source with a new local return path. The experiments considered here choose complete programs before motion. In particular there is no advance measurement in a remote tube and no communication of $z$ to the opposite controller apart from the metric it sources.

Use the real retarded field with decaying static baseline
$$
 T_{\rm eff}=T_*+z_A X_s+z_B Y,\qquad
 \bar\gamma=\bar\gamma_*+16\pi G\, g_R*(z_A X_s+z_B Y).
                                                                    \tag{19}
$$
Set any additional homogeneous wave to zero. There is no branch-dependent incoming radiation. Take $\sigma_A=\sigma_B=1$ throughout the scan. On a definite branch $z_i=j+\xi_i$ with centered unit normal $\xi_i$. On a superposition the record law is the Born mixture of branch Gaussians. The actual matter tensors are (1). The field responds to a stochastic **estimate** whose mean on a definite branch equals its apparatus tensor. The same coefficient multiplies the full template at every spacetime point. Consequently $\partial_\mu T_{\rm eff}^{\mu\nu}=0$ and the linear constraints with this source hold on every realization. The estimate can have negative density. No operator equality with quantum stress, nonlinear Einstein solution or trajectory backreaction is asserted.

For any positive tail tolerance choose a finite cutoff on both $|z_i|$ outside of which the probability is smaller, uniformly over the four branches and their mixtures. On that bounded set the fixed smeared dimensionless profiles give bounded field coefficients times $Gm/(c^2l_0)$, including a finite frame contribution at fixed mass ratio. Increasing $l_0$ at fixed dimensionless timing makes these perturbations small. The Gaussian tails remain in the average. This is weak-field control in probability, with no pointwise weak-field guarantee. Clipping or rejecting outcomes would change (18)–(20). Exact distinguishable branch records instead destroy the relevant coherence by the singular-record argument in §4.

Matter accumulates phase (2) in the actual field, with fixed local controls and factorized final return records. The conditional propagation is a product of local diagonal unitaries. The interaction can be implemented by integrating the local curvature coupling along each tube with the preloaded degenerate controls and later undoing their copies. Opposite-lab dependence comes through the retarded solution only. Multiplying the trace-reversed solution by the trace reversal and pairing with $X_i/2$ gives exactly $B(X_i,X_j)$. In the static limit the $00,00$ contraction gives $G/r$ in the phase of a pair of unit masses. Thus the mean field gives the gravitational force law for stationary sources and the switching response is the full tensor response. The gravitational interaction retained on the quantum matter is the phase and the associated loss of coherence, with no computation of the trajectory deflection.

Here $S=\mathrm{diag}(\sigma_A^2,\sigma_B^2)$, $m_i=e_i$, $f_{ij}=B(X_i,X_j)$ and $q=\chi=0$. Self terms are finite for the given smearing. The response on the register is precisely $R_i=B(X_i,X_j)$ for $i\ne j$ at **every** delay. The single-edge visibility is
$$
 \eta_i\exp\left[-\frac{1}{8\sigma_i^2}
                   -\frac12\sum_j \sigma_j^2 B(X_i,X_j)^2\right].            \tag{20}
$$
The first loss comes from the overlap of the two measurement amplitudes. The second follows by averaging the actual classical field phase, including self noise. Ordinary midpoint calibration cannot remove random self phases. With $B_{ij}=B(X_i,X_j)$ the comparison at the same fixed $\eta_i\in[0.9,1]$ is
$$
 \begin{aligned}
 (R_A^{\rm cl},R_B^{\rm cl})(s)&=(B_{AB},B_{BA})=(R_A^{\rm ref},R_B^{\rm ref})(s)\pmod{2\pi},\\
 V_i^{\rm cl}(s)&=\eta_i\exp[-1/8-(B_{ii}^2+B_{ij}^2)/2],\quad j\ne i,\\
 V_i^{\rm ref}(s)&=\eta_i e^{-\Gamma_i}.
 \end{aligned}
$$
This compares both phase functions and both visibilities throughout the scan. In the attenuation one must use the actual field pairings $B_{ij}$ before reducing any phase modulo a turn. For a common positive lower bound $L$ on the two cross pairings, dropping self noise gives $H^{\rm cl}\le2e^{-1/8-L^2/2}$. Sol's [rational calculation](checks/independent.json) uses the lower endpoints from (7) at zero and [Appendix A3](APPENDIX.md) at half hold. Using the first 32 positive terms of the exponential in the denominator yields
$$
 H^{\rm cl}(0)<0.012851,\qquad H^{\rm cl}(s_*)<0.491522 .
$$
Both are far below $H^{\rm ref}>1.799$. Also $H^{\rm cl}(0)\le H^{\rm cl}(s_*)$ since the self terms are translation invariant and (7) orders the positive cross pairings. The smeared pairings are finite, so the model edges remain nonzero. A very small visibility can make their angles practically unresolvable at fixed precision.

**Memory and consistency.** The same draw acts for the entire cycle. For any two smeared metric samples $U,V$ the noise covariance conditional on a definite branch is $\sum_i\sigma_i^2 B(U,X_i)B(V,X_i)$ in phase units. Even disjoint samples can be correlated if they depend on the same estimates. An earlier readout can change the posterior law of the later field. The model admits a Markov description if one retains the classical amplitudes, program clocks and field Cauchy data. For example (18) can also be generated by independent weak Gaussian readings of a fixed bit over a finite preparation interval. Splitting the precision $1/\sigma_i^2$ into positive pieces and completing the square gives the precision-weighted mean as sufficient record, with independent, branch-blind residuals. The continuum version uses $dY=j\,dt+\sigma_i\,dB_t$ on a unit interval for a definite bit and the same square-root likelihood instrument. Thus this example makes no claim to irreducible non-Markovianity. The estimates in §§4–6 require no Markov representation or white-noise limit.

For each classical past use the instruments (18), deterministic transport of the classical data, local phase increments in the retarded field and arbitrary local CP preparation and readout instruments at allowed endpoints. Intermediate classical observations, local operations on independent ancillas and nondemolition controls preserve the program. Arbitrary sequences of completed cycles can use fresh meters with the existing retarded data. The probability density for a history of outcomes is the trace of the iterated unnormalized CP maps. Since $\int L_i^\dagger L_i\,dz=I$, recursively summing over future outcomes for any allowed choices gives the earlier marginal. For spacelike operations the local instruments commute on fixed incoming data, their choices cannot enter the other field before the light cone, and normalization removes any dependence of earlier or spacelike marginals on those choices. Local meter or memory copies use only classical data. This proves consistency for the stated interventions. It does not specify a generally covariant law for arbitrary quantum matter.

### 7.2 An entangling control in the mathematical class

As a mathematical control, measure $n=a+b$ jointly with a Gaussian readout $z$ of variance $\sigma^2$ using the square root likelihood. Apply the phase $\lambda z n$ on that record. This satisfies (9) with $q=\chi=0$ and has a positive, normalized CP instrument. The unconditional multiplier, after removing local phases, is
$$
 e^{-D(n-n')^2}e^{i\lambda(ab-a'b')},\qquad
 D=1/(8\sigma^2)+\lambda^2\sigma^2/2 .
$$
On the plus input, the $00,11$ principal block of $4\rho^{T_B}$ is all ones. The vector $|00\rangle-|11\rangle$ has zero quadratic form yet has matrix element $e^{-D}(1-e^{-i\lambda})$ against $\langle01|$. For $\lambda\notin2\pi\mathbb Z$ this contradicts positivity, so the state is entangled. Transposition on one side preserves positivity on every separable state. This control is inside the algebraic bound, **outside the allowed physical resources** because it needs a joint measurement. It explains why one cannot replace the proof by a generic LOCC assertion or interpret $W\le1$ as absence of entanglement. Similarly removing the restriction on $\chi$ admits a deterministic two-body phase at fixed record. That is precisely the extra action whose physical origin must be explained.

### 7.3 Relation to PCR-4375 and what remains open

Qian and Yu require identified gauge-invariant commuting full matrix algebras including memories, a complete classical interface with sectorwise separable inputs and normalized CP advances on every incoming history. Each patch touches at most one tube. The **averaged** adjoint fixes every spectator unitary on the stationary part of the surface. For an advance with isometry $V$, expanding $(UV-VU)^\dagger(UV-VU)$ proves that each Kraus operator intertwines all spectator unitaries, hence acts trivially there. This uses common identifications and a history space valid for comparison inputs. Passing to a continuum of advances requires an output trace-norm limit. In (18)–(20) the explicit local operations on the programmed logical systems do have this property at the effective circuit level. This does not construct local gravitationally dressed matrix units during an arbitrary physical surface deformation. Our exclusion uses only returned observables.

Use the trace norm $\|X\|_1=\operatorname{tr}\sqrt{X^\dagger X}$ **without a factor of one half**. For uniform incoming-sector bounds $\delta_j$ on the operator-norm change of spectator unitaries, PCR-4375 bounds the distance in that norm to the separable set by $\sum_j\min(2,2\sqrt{2\delta_j}+2\delta_j)$. The comparison requires the full identified algebra on all inputs, including comparison inputs, and a common measurable history or failure-sector extension. The intertwining error is at most $\sqrt{2\delta_j}$. Averaging over the spectator unitaries gives a commuting contraction. Its completion costs at most $2\delta_j$ by the variance identity. Two cross terms and telescoping give the stated sum.

For their norm-one witness take $O=(s_1Y_A Z_B+s_2 Z_A Y_B-I)/3$ with signs of the correlations. The Pauli products commute, their product is $X_AX_B$, and each joint sign projector has trace one. Hence the numerator has minimum eigenvalue $-3$ and maximum $1$, so $\|O\|_\infty=1$. The separable expectation is nonpositive. With a success flag the positive signal for $W>1$ is $p_{\rm succ}(W-1)/3$. Here $p_{\rm succ}=1$ and the exceptional probability $p$ in (17) is unrelated. For $n$ equal bounds $d$, $d<(\sqrt{1+p_{\rm succ}(W-1)/(3n)}-1)^2/2$ suffices for exclusion by that estimate. Uniform $o(n^{-2})$ suffices for convergence of the error sum, whereas a per-step error of order $1/n$ alone does not. We assign no such defect to general constrained gravity. Our own inequalities assume no heralded renormalization. Trace-norm limits preserve $W,H$ and phase tests away from zero edges.

The implication for noncommutation is conditional. If a commutative gravitational carrier is complete, has a positive history description and fixed-field backreaction of the stipulated kind, the predicted signal rules it out. If these conditions are independently guaranteed for every classical candidate and gravity is the only possible transmitting resource, a successful test requires going beyond such a commutative carrier. It would not identify a separate scalar oscillator. Spacetime causality does not guarantee positivity of simultaneous classical histories, additive conditional action, Gaussian response of coherences, or identifiability of the readout code. In particular a constrained or effectively classical theory can leave a residual coherent term after one conditions on its metric, and a hidden quantum environment can implement a noisy joint operation. There is no derivation here that every causal classical metric satisfying the full problem statement must have (9) with $\chi=0$ or satisfy (17). Nor is a physical counterexample reproducing the target supplied. The unresolved step is to derive comparable fixed-history restrictions from a more general causal dynamics, or exhibit a consistent mechanism violating them without importing a quantum resource or a direct interaction. This is a partial result for PC-15022, with no proposed solution to PC-4.
