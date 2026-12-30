# PC-15022 · Conditional witness bounds for a recoil experiment

**RC1.1 · partial theoretical result.** A classical metric sourced by noisy local readings can match both directed phase curves of a conserved interferometer and still lose most of the fringe contrast. For one class of histories we bound the returned Pauli witness at every delay. A separate test uses only delayed phases and contrast. The open question is which phase restrictions follow from the physics of a general causal classical metric.

Read [the short result](Result.en.md), [the manuscript](PROOF.md) and [five checks from the Sol (Max) review of R1](APPENDIX.md). [Sources](RELATED.md) separate earlier results from this contribution. [Development log](log.md) records the route to the bounds. A separate local Codex session with Sol (Max) reviewed RC1. This revision corrects the typesetting of (3) and clarifies the hypotheses in the short result. The equations, numerical data and programs are unchanged.

## What is compared

The input is $|++\rangle$. Keep both outcomes of each remote readout and every run. Equation (3) uses $z_{A,b}=4\rho_{1b,0b}$ and $z_{B,a}=4\rho_{a1,a0}$ in the unconditional returned state. Set $R_i=\arg(z_{i,1}z_{i,0}^*)$, $H=\tfrac12\sum_{i,j}|z_{i,j}|$ and $W=|\langle Y_AZ_B\rangle|+|\langle Z_AY_B\rangle|\le H$. Phases require nonzero averaged edges.

* **G, §4.** Require a positive four-branch record–register measure $M/4$ with the exact normalized coherence kernel (9). Definite-branch laws for the complete history are Gaussian with mean $m_0+a m_A+b m_B$ and common covariance $S$. At fixed setting these parameters and $K,\ell,F,q,\chi$ are independent of the realized record. The normalized moduli are constant and the two flips of each direction share an affine phase row up to the bit offsets. Correlated attenuation and the alternating phase $q$ are allowed. The additional condition $\chi=0\bmod 2\pi$ on the complete conditional action includes meter backreaction. Then **$W\le1$**. With the same kernel and constant defect, $W\le1+2|\sin(\chi/2)|$. A joint measurement in §7.2 can entangle in this algebraic class. It is unavailable to the physical example. Only the optional stronger noise inequality uses small scalable sources.
* **Delayed tests, §5.** At $s_*=T/2$, let $\Delta$ be the circular distance of $R_A+R_B$ from zero. The Gaussian edge version allows four different constant normalized magnitudes, keeping the likelihoods and common affine row within each direction. With circular offset sum at most $\delta_0$ it gives $H(s_*)\le1$ if $\Delta-\delta_0\ge4\log2$. For arbitrary record statistics E requires positive conditional states and the actual history law on the delayed plus input. Except on probability at most $p$, either a conditional edge vanishes or the conditional shift sum has circular size at most $\delta_0$. With all averaged edges nonzero and $\Delta-\delta_0\ge2.9$, **$H(s_*)\le(1-p)\varphi+2p$**, $\varphi=(1+\sqrt5)/2$. No transfer is involved.
* **Synchronous consequence of E.** In this comparison require total circular mismatch to the target at most $0.04$ rad per direction, $\delta_0\le0.02$ rad and $p\le0.1$. These give $H(s_*)<1.6571$. Separately verifying $H(0)-H(s_*)\le0.05$ for the same model gives $W(0)\le0.9\varphi+0.25<1.7071$. See §5.3 for joint error accounting. The alternative one-setting test in §6 uses the phase of a double coherence.
* **Physical scope.** PC-2474 §4 supplies the complete prescribed motion with recoil and actuator, the radiative Minkowski vacuum calculation and the synchronous signal. With factorized shift-invariant local return moduli $\eta_i\ge0.9$ and independent centering, $W(0)>1.799$ and $H(s_*)>1.799$. In §7.1 one linear completely positive instrument estimates local program bits before launch. The retarded classical metric gives the same $R_A,R_B$ at every delay, with $H(0)<0.012851$ and $H(s_*)<0.491522$ for unit meter variances. It permits local endpoint operations and program-preserving interventions, with weak-field control in probability. These predictions concern prescribed sources. No experiment or general exclusion of classical metrics is claimed.

## Reproduce offline

Use the root of the extracted scientific archive. Python 3.10+ and its standard library suffice for both calculations. Keep assertions enabled. The optional integrity check uses GNU `sha256sum`.

```sh
sha256sum --quiet -c SHA256SUMS.txt
python3 -I -B check.py
python3 -I -B checks/review_checks.py
```

Both scripts print JSON to standard output. [Full local outputs](check_output.txt) include the environment and exit status. There is no official checking program for this expert-review problem. Python 3.14.10 reproduced both reference files byte for byte. On another system compare the rational strings and `exact_enclosures` exactly. Inspect any difference in `floating_diagnostics` separately, since library rounding may affect last digits.

| Calculation | What to compare |
|---|---|
| [R1 calculation with RC1 assertions](check.py) reads [fixed parameters](parameters.json) | [Rational certificate](certificate.json). Equations (6)–(8) give `hold_rate`, `E2`, `zero_*`, `half_*`, `B1`, `B2`, `gamma_upper`, `W_lower` and `H_lower`. No numerical quadrature here. |
| Same program, §§4–5 | Rational series bound the tangents in (14) and $\log2$. Two rational parameter pairs check block signs. `acute_norm_squared_upper` is $509/200$, `robust_W_upper` is $17071/10000$, `measured_gap_lower` is the conservative witness gap. Both gaps are asserted. |
| [Sol review calculation](checks/review_checks.py) uses its own fixed constants | [Reference output](checks/independent.json), `exact_enclosures`. A3 uses 4096 monotone panels. A4 uses alternating series. Also check the tighter $\varphi$ ceiling, both margins in §5.3 and the upper bounds from (20). |
| Same program, `floating_diagnostics` | A1, A2, A5, the negative partial-transpose compression in §7.2 and a seeded search over 16,000 pairs near (14). These illustrate the proofs. They provide no universal certificate. |

The examples and calculations are local to this edition. No network, external repository, earlier session files or installed Python packages are needed.
