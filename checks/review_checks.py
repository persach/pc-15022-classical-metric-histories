"""Sol (Max) review of PC-15022 R1. RC1 adds an optimization guard.

Standard library only, no input files. Only exact_checks certifies bounds.
"""
import cmath
import json
import math
import random
from fractions import Fraction as Q


def lower_display(value, digits):
    """Decimal directed down, without rounding in a binary float."""
    scale = 10**digits
    scaled = value * scale
    integer = scaled.numerator // scaled.denominator
    whole, remainder = divmod(abs(integer), scale)
    sign = "-" if integer < 0 else ""
    return f"{sign}{whole}.{remainder:0{digits}d}"


def interval_display(lo, hi, digits):
    rounded_hi = lower_display(-hi, digits)
    if rounded_hi.startswith("-"):
        rounded_hi = rounded_hi[1:]
    elif Q(rounded_hi) != 0:
        rounded_hi = "-" + rounded_hi
    return [lower_display(lo, digits), rounded_hi]


def atan_alternating(x, terms):
    form = sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(terms))
    following = form + (-1)**terms * x**(2*terms+1) / (2*terms+1)
    return min(form, following), max(form, following)


def pi_interval():
    a, b = atan_alternating(Q(1, 5), 28)
    c, d = atan_alternating(Q(1, 239), 10)
    return 16*a - 4*d, 16*b - 4*c


def log_interval(value, terms=32):
    x = (value-1) / (value+1)
    low = 2*sum(x**(2*k+1)/(2*k+1) for k in range(terms))
    return low, low + 2*x**(2*terms+1)/((2*terms+1)*(1-x*x))


def exp_lower(x, terms=32):
    return sum(x**k / math.factorial(k) for k in range(terms))


def kernel(a, z, separation):
    """Static pairing of the tent differences at excursions a and z."""
    def even_pair(x, y):
        return (2*separation/(separation**2-(x-y)**2)
                + 2*separation/(separation**2-(x+y)**2))

    return even_pair(a, z) - even_pair(a, Q(1)) - even_pair(Q(1), z) + even_pair(Q(1), Q(1))


def ramp_bracket(separation, steps):
    # h(a(t),2) is increasing. Sum on the left and add the exact changes
    # between left and right endpoint sums. Round terms down to keep the
    # denominators of the accumulated sum small.
    scale = 10**22
    total = 0
    for j in range(steps):
        u = Q(j, steps)
        position = 1 + u**3*(10+u*(-15+6*u))
        value = scale*kernel(position, Q(2), separation)
        total += value.numerator // value.denominator
    left = Q(total, scale*steps)
    right = left + Q(1, scale) + kernel(Q(2), Q(2), separation)/steps
    return left, right


def exact_checks():
    pi_low, pi_high = pi_interval()
    D, tau, hold, radius = Q(20), Q(1000), Q(100000), Q(1, 4)
    a1, speed, acc, jerk = Q(2), Q(15)/(8*tau), 15/tau**2, 60/tau**3
    beta = Q(808282629, 1851687500)
    static = kernel(a1, a1, D)
    rate = beta*static
    assert static == Q(29627, 411863760) and rate*hold == Q(157, 50)
    d_min, d_max = D-2*a1, D+2*a1
    inner, outer = d_min-2*radius, d_max+2*radius
    support = [inner-(hold+2*tau), outer+hold+2*tau]
    assert support == [Q("-101984.5"), Q("102024.5")]

    retarded_curvature_term = 32*beta*speed*a1*(a1*a1-1)/d_min**3
    zero_low = rate*(hold-2*radius-3*d_max) - retarded_curvature_term
    zero_high = rate*(hold+2*tau+2*radius+2*d_max) + retarded_curvature_term
    half_low = zero_low - rate*hold/2
    half_high = zero_high - rate*(hold/2-d_max)
    assert Q("3.13768") < zero_low < zero_high < Q("3.20437")
    assert Q("1.56768") < half_low < half_high < Q("1.63513")

    lower_ramp, upper_ramp = ramp_bracket(D, 4096)
    half_exact_low = rate*hold/2 + 2*beta*tau*lower_ramp
    half_exact_high = rate*hold/2 + 2*beta*tau*upper_ramp
    assert half_low < half_exact_low < half_exact_high < half_high
    assert 2*half_exact_low > pi_high
    half_distance_lo = 2*(pi_low-half_exact_high)
    half_distance_hi = 2*(pi_high-half_exact_low)
    paper_distance = min(2*half_low, Q("6.28")-2*half_high)
    assert paper_distance > Q("3.009") and half_distance_lo > paper_distance
    phase_allowance = 2*Q("0.04") + Q("0.02")
    assert paper_distance-phase_allowance > Q("2.9") > 4*log_interval(Q(2))[1]

    # L2 bound on the radiative Fourier transform after the r substitution.
    denominator = 1-speed
    numerator = (a1*speed, speed**2+a1*acc, 3*speed*acc+a1*jerk)
    derivative = (
        numerator[1]/denominator**2 + acc*numerator[0]/denominator**3,
        numerator[2]/denominator**3
        + (3*acc*numerator[1]+jerk*numerator[0])/denominator**4
        + 3*acc**2*numerator[0]/denominator**5,
    )
    angular_prefactor = Q(4)*Q(32, 15)*2/8
    gamma = angular_prefactor*beta*tau*(1+speed)*math.prod(derivative)
    assert gamma < Q("6.517e-9")
    h_lower = Q(9, 5)*(1-gamma)
    epsilon = max(Q(22, 7)-zero_low, zero_high-Q("3.14"))
    w_lower = h_lower*(1-epsilon**2/8)
    assert w_lower > Q("1.799") and h_lower > Q("1.799")

    slope, loss = Q(3, 4), Q(9, 50)
    assert slope*slope*pi_high*pi_high/32 < loss
    assert slope*pi_high/4-loss < Q(1, 2) and slope*pi_high/2-loss < 1
    frobenius_squared = 4-slope*Q("2.9")+4*loss
    phi_lo, phi_hi = Q("1.61803398874989484820"), Q("1.61803398874989484821")
    assert phi_lo**2-phi_lo-1 < 0 < phi_hi**2-phi_hi-1
    assert frobenius_squared == Q(509, 200) < phi_lo**2
    assert Q("1.618") < phi_lo < phi_hi < Q("1.619")
    exact_e_upper = Q("0.9")*phi_hi + Q("0.25")
    published_e_upper = Q("0.9")*Q("1.619") + Q("0.25")
    assert exact_e_upper < published_e_upper == Q("1.7071")
    measured_w_gap = w_lower - published_e_upper - Q("0.04")
    measured_h_gap = h_lower - (published_e_upper - Q("0.05")) - Q("0.04")
    assert measured_w_gap > Q("0.051") and measured_h_gap > Q("0.102")
    edge_radius, analyzer_error = Q("0.01"), Q("0.02")
    assert edge_radius < h_lower/2*(analyzer_error-analyzer_error**3/6)
    assert 4*edge_radius+Q("0.01") == Q("0.05")

    exponential_tangent = exp_lower(Q(1, 2))
    logarithm_tangent = log_interval(Q(5))[1]
    assert exponential_tangent/2 > Q(4, 5)
    assert 2*exponential_tangent > 4*(logarithm_tangent-Q(4, 5))

    # Certify the non-affine-feedback example with an alternating integral
    # series for erf(v/sqrt(2)). Work with M^2 to eliminate sqrt(2/pi).
    v = Q(4, 5)
    positive = sum((-1)**k * v**(2*k+1)/(2**k*math.factorial(k)*(2*k+1))
                   for k in range(12))
    next_term = v**25/(2**12 * math.factorial(12) * 25)
    m2_lo, m2_hi = 2*positive**2/pi_high, 2*(positive+next_term)**2/pi_low
    exp_negative = sum((-v*v)**k/math.factorial(k) for k in range(12))
    h_nonlinear_squared_lo = 8*exp_negative*m2_lo/(1+m2_lo)
    assert h_nonlinear_squared_lo > Q("1.025")**2 > 1
    assert m2_lo < m2_hi

    classical_upper = [2/exp_lower(Q(1, 8)+angle**2/2)
                       for angle in (zero_low, half_exact_low)]
    return {
        "hold_rate_exact": str(static),
        "one_direction_support": [str(x) for x in support],
        "R1_sync_bracket": interval_display(zero_low, zero_high, 12),
        "R1_half_bracket": interval_display(half_low, half_high, 12),
        "half_bracket_4096_monotone_panels": interval_display(half_exact_low, half_exact_high, 12),
        "half_circular_distance": interval_display(half_distance_lo, half_distance_hi, 12),
        "R1_distance_lower": lower_display(paper_distance, 12),
        "gamma_upper": interval_display(gamma, gamma, 21)[1],
        "W_lower": lower_display(w_lower, 12),
        "H_lower": lower_display(h_lower, 12),
        "E_upper_with_errors_and_gain": interval_display(exact_e_upper, exact_e_upper, 12)[1],
        "W_gap_after_both_budgets_lower": lower_display(measured_w_gap, 12),
        "H_delayed_gap_after_both_budgets_lower": lower_display(measured_h_gap, 12),
        "nonaffine_H_squared_lower": lower_display(h_nonlinear_squared_lo, 12),
        "classical_H_upper_without_self_noise": [interval_display(x, x, 12)[1] for x in classical_upper],
    }


BRANCHES = ((0, 0), (1, 0), (0, 1), (1, 1))
EDGES = ((1, 0), (3, 2), (2, 0), (3, 1))


def outer(amplitudes):
    return [[x*y.conjugate() for y in amplitudes] for x in amplitudes]


def observables(rho):
    a0, a1, b0, b1 = [4*rho[i][j] for i, j in EDGES]
    h = (abs(a0)+abs(a1)+abs(b0)+abs(b1))/2
    w = (abs((a0-a1).imag)+abs((b0-b1).imag))/2
    ra, rb = (cmath.phase(z1*z0.conjugate()) if z0 and z1 else None
              for z0, z1 in ((a0, a1), (b0, b1)))
    return h, w, ra, rb


def diagnostics():
    controlled = outer([0.5, -0.5j, -0.5j, 0.5])
    delayed = [[(value+0.25)/2 for value in row] for row in controlled]
    sync_result, delayed_result = observables(controlled), observables(delayed)
    assert sync_result[:2] == (2, 2)
    assert abs(delayed_result[0]-math.sqrt(2)) < 1e-14
    assert all(abs(result-math.pi/2)<1e-14 for result in delayed_result[2:])
    star = observables(outer([1/math.sqrt(2), 0.5j, 0.5j, 0]))
    assert abs(star[1]-math.sqrt(2)) < 1e-14 and star[2:] == (None, None)

    # Conditional Gram with q=pi/3 and u=v=1/2. Test against the complement.
    q, u = math.pi/3, 0.5
    gram = [[cmath.exp(-u*((a-c)**2+(b-d)**2)+1j*q*((a-.5)*(d-.5)-(b-.5)*(c-.5)))
             for c, d in BRANCHES] for a, b in BRANCHES]
    assert all(abs(gram[i][j]-gram[3-i][3-j])<1e-14 for i in range(4) for j in range(4))
    determinants = {}
    for sign in (-1, 1):
        d0 = (gram[0][0]+sign*gram[0][3]).real
        d1 = (gram[1][1]+sign*gram[1][2]).real
        off = gram[0][1]+sign*gram[0][2]
        determinant = d0*d1-abs(off)**2
        assert d0 > 0 and d1 > 0 and determinant > 0 and q > 2*u
        determinants[str(sign)] = determinant

    # Partial transpose of the R1 joint n=a+b instrument, lambda=1, sigma=1.
    loss = 0.625
    matrix = [[cmath.exp(-loss*(a+b-c-d)**2+1j*(a*b-c*d))
               for c, d in BRANCHES] for a, b in BRANCHES]
    part = [[matrix[BRANCHES.index((a, d))][BRANCHES.index((c, b))]
             for c, d in BRANCHES] for a, b in BRANCHES]
    zero_form = (part[0][0]+part[3][3]-part[0][3]-part[3][0]).real
    link = part[2][0]-part[2][3]
    assert zero_form == 0 and abs(link-math.exp(-loss)*(1-cmath.exp(-1j))) < 1e-14
    # The norm-one vector from the two-dimensional compression with
    # basis (|00>-|11>)/sqrt(2), |01> gives a strict negative expectation.
    mixing = abs(link)/math.sqrt(2)
    compressed_small_eig = ((1-math.sqrt(1+4*mixing**2))/2)/4
    assert compressed_small_eig < 0

    # Try the potentially delicate corner of (14), x small and y near
    # the t=1 boundary. This search is only a floating-point diagnostic.
    rng = random.Random(15022)
    maxima = [0.0, 0.0]
    for _ in range(16000):
        x = math.exp(rng.uniform(-22, math.log(math.log(2))))
        cap = -math.log(-math.expm1(-x))
        y = x+(cap-x)*rng.random()**0.05
        a, b = math.exp(-x), math.exp(-y)
        maxima[0] = max(maxima[0], (a+b)*math.sqrt(math.sinh(x)*math.sinh(y)))
        maxima[1] = max(maxima[1], 2*a*math.sqrt(x*y))
    assert maxima[0] < 0.75 and maxima[1] < 1
    return {
        "controls_output_order_H_W_RA_RB": {"sync": sync_result, "half": delayed_result, "star": star},
        "four_branch_block_determinants": determinants,
        "NPT_compressed_negative_expectation": compressed_small_eig,
        "G_maxima_in_16000_sample_search": maxima,
    }


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(json.dumps({"exact_enclosures": exact_checks(), "floating_diagnostics": diagnostics()}, indent=2))
