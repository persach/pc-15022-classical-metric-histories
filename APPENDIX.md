# Five checks on the hypotheses and the delayed prediction

Sol (Max) obtained the five results below during an independent review of R1. This appendix gives their derivations in the notation of the [manuscript](PROOF.md). The author checked their inclusion in RC1. A separate Sol (Max) session then assessed the five arguments in RC1.

For all five, run `python3 -I -B checks/review_checks.py` as in the [README](README.md). Field names below refer to [the output](checks/independent.json). The rational calculations are in `exact_enclosures`. Matrix evaluations in `floating_diagnostics` illustrate the analytic arguments. Throughout A1 and A2 the ordered basis is **$(00,10,01,11)$**.

## A1. Why the circular rule does not transfer contrast

Use a fair classical coin and the two normalized states
$$
 \psi=(1,-i,-i,1)^t/2,\qquad \psi_+=(1,1,1,1)^t/2.
$$
At zero delay take $\psi$ on both outcomes. At the second setting take $\psi$ on one outcome and $\psi_+$ on the other. The first state results from a controlled sign followed by local factors $-i$ on the two one-bits. This is a fixed two-setting rule on finite states with the same populations and common axes.

For $\psi$ the scaled edges are $(-i,i)$ in each direction, giving shifts $\pi$ modulo $2\pi$ and $H=W=2$. For $\psi_+$ both shifts are zero. Thus every conditional circular defect vanishes. At the second setting the averaged edges in each direction are
$$
 z_{i,0}=(1-i)/2,\qquad z_{i,1}=(1+i)/2 .
$$
The shifts are $\pi/2$, so $\Delta=\pi$ and $H=\sqrt2$. The gain is $2-\sqrt2>0.05$. Even a large delayed angular distance together with perfect conditional cancellation leaves the gain undecided. This example tests an implication between finite-state hypotheses. It makes no claim to a causal gravitational realization or a fit to the full scan.

**Sol check.** [Program](checks/review_checks.py), `diagnostics`, fields `controls_output_order_H_W_RA_RB.sync` and `half`. A printed $-\pi$ represents the same angle as $\pi$.

## A2. Attainment with free populations

On one record set
$$
 \psi_\star=(1/\sqrt2,i/2,i/2,0)^t .
$$
Its unscaled entries in the order $A0,A1,B0,B1$ are $(i/(2\sqrt2),0,i/(2\sqrt2),0)$. The $11,00$ coherence is zero. A factor $-i$ on each local one-bit makes the surviving edges positive, so the condition of §6 is met with $q=0$. On the original axes each signed correlator is $1/\sqrt2$ and $W=\sqrt2$. Both directed phases are undefined. The §6 proof permits these zeros.

The populations are $(1/2,1/4,1/4,0)$. This establishes sharpness for free conditional populations. It does not determine the optimum under a prescribed balanced unconditional diagonal or a branch-preserving map on the plus input.

**Sol check.** [Program](checks/review_checks.py), `observables` and `diagnostics`, field `controls_output_order_H_W_RA_RB.star`. The two missing phases appear as `null`.

## A3. The middle of the scan reduces to one ramp integral

This independent calculation uses the conserved differences and full retarded expression (6) from §3.1. Use $b=1/4$ for the profile radius. Define
$$
 p_a(u)=(a-|u|)_+-(a_0-|u|)_+,\quad p=p_{a_1},\quad
 A(u)=\int_0^\tau p_{a(t)}(u)\,dt .
$$
The line projection of the common radial profile is a normalized even density supported in $[-b,b]$. After temporal smearing the plateau runs from $\tau+b$ to $\tau+T-b$. The rising transition from $-b$ to $\tau+b$ has integral $A(u)+b p(u)$. Indeed a shift $\xi\in[-b,b]$ contributes the entire unsmeared ramp and $(b-\xi)p(u)$ of the plateau. Its mean shift is zero. The falling transition has the same integral by reversal.

At $h_t=s-d$ with $\tau+2b<|h_t|<T-2b$, one transition of each program lies on the other's plateau. The two plateaus overlap for $T-2b-|h_t|$. Adding the two transition integrals gives
$$
 F_{uv}(h_t)=(T-|h_t|)p(u)p(v)+A(u)p(v)+p(u)A(v).
$$
The same expression holds on the other side by time reflection. In this open interval $F''=0$ and $F'=-\operatorname{sgn}(h_t)p(u)p(v)$. To impose it in **both** directions for every $16\le d=D+u-v\le24$, it suffices to take
$$
 1024.5=\tau+2b+d_+<|s|<T-2b-d_+=99975.5 .
$$
Then $\operatorname{sgn}(s-d)=\operatorname{sgn}(s)$ and $|s-d|+d\,\operatorname{sgn}(s-d)=|s|$. Thus the $dF'$ term cancels the travel distance in the overlap length. Define
$$
 h(a,z)=24\int\!\!\int \frac{p_a(u)p_z(v)}{(D+u-v)^5}\,du\,dv .
$$
It is symmetric by $(u,v)\mapsto(-v,-u)$. Substitution and $R_B(s)=R_A(-s)$ now give
$$
 R_A(s)=R_B(s)=\beta\left[(T-|s|)h(a_1,a_1)+2\int_0^\tau h(a(t),a_1)\,dt\right].
$$
This argument does not assert equality over the rest of the scan. Zero delay uses (7).

**Exact evaluation.** Integrate $\partial_u^2\partial_v^2(D+u-v)^{-1}$ against the tents as in (7). With $a_0=1$, put
$$
 J(x,y)=\frac{2D}{D^2-(x-y)^2}+\frac{2D}{D^2-(x+y)^2}.
$$
The signed endpoints give $h(a,z)=J(a,z)-J(a,1)-J(1,z)+J(1,1)$, in particular $h(2,2)=29627/411863760$. The denominator in the integral is positive, $p_a$ increases pointwise with $a$ and $S'(x)=30x^2(1-x)^2\ge0$. This proves monotonicity on the outward ramp without subtracting nearly equal floating values.

For $g(x)=h(1+S(x),2)$, $N=4096$, $Q=10^{22}$, the exact lower sum with downward rounding and a rigorous upper bound are
$$
 L=\frac{\sum_{j=0}^{N-1}\lfloor Qg(j/N)\rfloor}{NQ},\qquad
 L\le\tau^{-1}\int_0^\tau h(a(t),2)\,dt
 \le L+Q^{-1}+\frac{h(2,2)}N .
$$
The right sum differs from the unrounded left sum by $(g(1)-g(0))/N$ and $g(0)=0$. The rounding contribution to the mean is below $Q^{-1}$. On substitution at $s_*=50000$,
$$
 1.598998067036\le R_i(s_*)\le1.599013399069,\qquad
 3.085158509043\le\Delta_{\rm ref}\le3.085189173107 .
$$
Both shifts are on the action lifts with $\pi<2R_i<2\pi$, so $\Delta_{\rm ref}=2\pi-2R_i$. The code bounds $\pi$ with alternating sums for $16\arctan(1/5)-4\arctan(1/239)$ (Machin's identity) and rounds endpoints outwards. This refines, and lies inside, the independent wider R1 interval $1.56768<R_i<1.63513$.

**Sol check.** [Program](checks/review_checks.py), `kernel`, `ramp_bracket`, `pi_interval` and `exact_checks`, fields `half_bracket_4096_monotone_panels` and `half_circular_distance`. Compare [R1 calculation](check.py), fields `half_lower` and `half_upper` in [the rational certificate](certificate.json).

## A4. A nonlinear phase defeats the Gaussian edge implication

A joint diagonal instrument reads $n=a+b$ with $p(z|n)=\mathcal N(n,\sigma^2)$ and $\sigma=5/8$. Use the single Kraus density with diagonal entries
$$
 \sqrt{p(z|n)}\,\exp\{i n\theta\,\operatorname{sgn}(z-1)\},\qquad
 M=\operatorname{erf}(1/(2\sqrt2\sigma)),\quad \theta=\arctan(1/M).
$$
The integrated squared magnitudes are one. At fixed record the multiplier is a positive rank-one matrix, the normalized edge moduli are one and the phases are additive in the bits. The common phase function is nonlinear in $z$.

In each direction the two geometric means of likelihoods are normal densities centered at $1/2$ and $3/2$, times $e^{-1/(8\sigma^2)}$. Their mean signs about 1 are $-M,+M$. Therefore
$$
 z_{i,0}=e^{-1/(8\sigma^2)}(\cos\theta-iM\sin\theta),\qquad z_{i,1}=z_{i,0}^* .
$$
The arguments are $-\pi/4,+\pi/4$, so $\Delta=\pi$, yet
$$
 H^2=8 e^{-1/(4\sigma^2)}\frac{M^2}{1+M^2}>1.051677643508>1 .
$$
For $v=1/(2\sigma)=4/5$, take the first twelve alternating terms of $\int_0^v e^{-x^2/2}\,dx$ and of $e^{-v^2}$ as lower bounds. The terms decrease in magnitude. Squaring the positive integral bound and multiplying by $2/\pi_{\rm upper}$ bounds $M^2$ from below. The ratio increases with $M^2$. Thus Gaussian likelihoods and additive conditional phases alone cannot justify (16). The shared measurement lies outside §7.1. The result is consistent with E.

**Sol check.** [Program](checks/review_checks.py), `exact_checks`, field `nonaffine_H_squared_lower`.

## A5. Four branches do not imply positivity under rescaling

Take a common record law with zero mean shifts and $F=\ell=0$, $u=v=1/2$, $K_{AB}=0$, $q=\pi/3$, $\chi=0$. In the centered form of §4.3 set $A=B=e^{-1/2}$ and $c_+=c_-=A^2$. The odd and even block determinants are
$$
 (1-A^2)^2-4A^2\sin^2(q/2),\qquad
 (1+A^2)^2-4A^2\cos^2(q/2).
$$
Both diagonals in each block are positive. The first determinant is positive since $\sinh(1/2)>1/2=\sin(q/2)$. The second is at least $(1-A^2)^2>0$. Thus the full four-branch kernel is positive definite, although $|q|=\pi/3>1=2\sqrt{uv}$. With the indicated lifts $|R_A|+|R_B|=2\pi/3>4\sqrt{xy}=2$. Such coefficients cannot extend to arbitrarily small coherently selectable sources as stipulated in §4.3. G still holds, with centered $W=e^{-1/2}$.

**Sol check.** [Program](checks/review_checks.py), `diagnostics`, field `four_branch_block_determinants`. The positive decimal determinants illustrate the analytic sign test above.
