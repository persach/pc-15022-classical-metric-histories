"""PC-15022 RC1. R1 exact calculation with stricter publication checks."""
import json
from fractions import Fraction as F
from math import factorial
from pathlib import Path


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    raw = json.loads(Path(__file__).with_name("parameters.json").read_text(encoding="utf-8"))
    assert raw["switch_low_to_high_coefficients"] == [0, 0, 0, 10, -15, 6]
    p = {k: F(w) for k, w in raw.items() if k not in
         ("profile", "length_unit", "time_unit", "switch_low_to_high_coefficients")}
    a, z, b, d, r, t, beta, eta = (p[k] for k in
        ("a0", "a1", "radius", "D", "ramp", "hold", "beta", "eta_min"))
    assert 0 < b < a < z and z-a > 2*b and 0 < eta <= 1
    assert (a, z, b, d, r, t) == (1, 2, F(1, 4), 20, 1000, 100000)
    dm, dp = d-2*z, d+2*z
    total = t+2*r
    outer = total+dp+2*b
    assert dm > 2*b and p["outer_null"] > outer
    hstep = p["test_delay"]
    assert t/2 == hstep and t > hstep+dp+2*b
    assert hstep % p["delay_step"] == 0 and hstep <= p["delay_step"]*p["last_step"]

    # PC-2474 §4. The hold coefficient is an energy of four signed endpoints.
    endpoints = [(s*y, sign) for s in (-1, 1) for y, sign in ((z, 1), (a, -1))]
    h = sum(i*j/(d+x-y) for x, i in endpoints for y, j in endpoints)
    assert h == F(29627, 411863760) and beta*h*t == F(157, 50)
    vel = (z-a)*15/(8*r)
    acc, jerk = (z-a)*15/r**2, (z-a)*60/r**3
    assert vel == F(3, 1600)
    inv = 1/(1-vel)
    g0, g1, g2 = z*vel, vel**2+z*acc, 3*vel*acc+z*jerk
    b1 = g1*inv**2 + acc*g0*inv**3
    b2 = g2*inv**3 + (3*acc*g1+jerk*g0)*inv**4 + 3*acc**2*g0*inv**5
    noise = F(32, 15)*beta*r*(1+vel)*b1*b2
    tail = 32*beta*vel*z*(z*z-a*a)/dm**3
    lower = lambda s: beta*h*(t-abs(s)-2*b-3*dp)-tail
    upper = lambda s: beta*h*(total+2*b-max(F(0),abs(s)-dp)+2*dp)+tail
    lo, hi, l1, h1 = lower(0), upper(0), lower(hstep), upper(hstep)
    pi0, pi1 = F(157, 50), F(22, 7)
    err = max(pi1-lo, hi-pi0)
    w = 2*eta*(1-noise)*(1-err**2/8)
    contrast = 2*eta*(1-noise)
    assert F("3.13768") < lo < hi < F("3.20437")
    assert 0 <= noise < F("6.517e-9") and w > F("1.799")
    assert F("1.56768") < l1 < h1 < F("1.63513")
    distance = min(2*l1, 2*pi0-2*h1)
    assert distance > F("3.009")
    phase_tol = p["directed_phase_tolerance_rad"]
    allowance = p["fixed_record_phase_allowance_rad"]
    robust = distance - 2*phase_tol - allowance
    assert robust > F("2.9")
    assert (phase_tol, allowance) == (F("0.04"), F("0.02"))
    assert robust > F("2.909770269487")
    # Radius of the error disk about a complex edge. arcsin(error/V) < .02.
    edge_error = p["edge_complex_error"]
    rad = phase_tol/2
    assert 0 < rad < 1 and edge_error < (contrast/2)*(rad-rad**3/6)
    assert 4*edge_error + F("0.01") <= p["contrast_transfer_allowance"]

    # Tangents to exp(2x) and 4x log(1+1/x) at 1/4 and the log(2) test.
    def exp_under(x, n):
        return sum(x**j/factorial(j) for j in range(n+1))
    ehalf_lo = exp_under(F(1, 2), 3)
    log5_hi = F("1.62")
    assert exp_under(log5_hi, 6) > 5
    assert ehalf_lo/2 > F(4, 5) and 2*ehalf_lo > 4*(log5_hi-F(4, 5))
    assert exp_under(F("0.7"), 4) > 2 and robust/4 > F("0.7")
    # Bound sin^2(theta) on [0,pi/2] and the norm of the missing-edge matrix.
    slope, loss = F(3, 4), F(9, 50)
    assert slope**2*pi1**2/32 < loss
    assert slope*pi1/4-loss < F(1, 2) and slope*pi1/2-loss < 1
    frob2 = 4-slope*F("2.9")+4*loss
    assert frob2 < F(13, 5) and (2*F(13, 5)-3)**2 < 5
    golden_hi = F("1.619")
    assert golden_hi**2-golden_hi-1 > 0
    bad, gain = p["exceptional_probability"], p["contrast_transfer_allowance"]
    assert 0 <= bad < 1 and 0 <= gain
    alt = (1-bad)*golden_hi + 2*bad + gain
    # R1 checked alt < 1.708. Check the stated conservative ceiling exactly.
    assert (bad, gain) == (F("0.1"), F("0.05"))
    assert alt == F("1.7071") and alt-gain == F("1.6571")
    ce = p["correlator_error"]
    assert ce == edge_error == F("0.01")
    # Bounds are on separate comparisons, each widened on both sides.
    assert w-alt-4*ce > F("0.051967954471")
    assert contrast-(alt-gain)-4*edge_error > F("0.102899988269")
    # Regression for complement parity, entirely in rational pairs.
    parity_checks()
    out = dict(hold_rate=h, outer_support=outer, speed=vel, B1=b1, B2=b2,
               E2=tail, gamma_upper=noise, zero_lower=lo, zero_upper=hi,
               zero_pi_error=err, W_lower=w, H_lower=contrast,
               half_lower=l1, half_upper=h1, half_distance_lower=distance,
               half_after_allowances=robust, exp_half_lower=ehalf_lo,
               acute_norm_squared_upper=frob2, robust_W_upper=alt,
               measured_gap_lower=w-alt-4*ce)
    print(json.dumps({k: str(v) for k,v in out.items()}, indent=2, sort_keys=True))


def parity_checks():
    # Real block determinants with cos(q/2)=3/5 and sin(q/2)=4/5.
    # Test the signs against an explicit product of conjugates. No rounding.
    for a,b,g in ((F(1,2), F(2,3), F(5,4)), (F(4,5), F(3,4), F(9,10))):
        c, d = a*b*g, a*b/g
        for sign in (-1, 1):
            re, im = (a+sign*b)*F(3,5), (a-sign*b)*F(4,5)
            det = (1+sign*c)*(1+sign*d)-re**2-im**2
            assert det == (1-a*a)*(1-b*b)+sign*(c+d-2*a*b*F(-7,25))


if __name__ == "__main__":
    main()
