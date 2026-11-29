# Easing functions. See https://easings.net for curve previews

import math

PI = math.pi
_C1 = 1.70158
_C2 = _C1 * 1.525
_C3 = _C1 + 1
_C4 = (2 * PI) / 3
_C5 = (2 * PI) / 4.5


def _approx(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-6)


def linear(t: float) -> float:
    return t


def ease_in_sine(t: float) -> float:
    return 1 - math.cos((t * PI) * 0.5)


def ease_out_sine(t: float) -> float:
    return math.sin((t * PI) * 0.5)


def ease_in_out_sine(t: float) -> float:
    return -(math.cos(PI * t) - 1) * 0.5


def ease_in_quad(t: float) -> float:
    return t * t


def ease_out_quad(t: float) -> float:
    return 1 - (1 - t) * (1 - t)


def ease_in_out_quad(t: float) -> float:
    return 2 * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 2 * 0.5


def ease_in_cubic(t: float) -> float:
    return t * t * t


def ease_out_cubic(t: float) -> float:
    return 1 - (1 - t) ** 3


def ease_in_out_cubic(t: float) -> float:
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 * 0.5


def ease_in_quart(t: float) -> float:
    return t * t * t * t


def ease_out_quart(t: float) -> float:
    return 1 - (1 - t) ** 4


def ease_in_out_quart(t: float) -> float:
    return 8 * t ** 4 if t < 0.5 else 1 - (-2 * t + 2) ** 4 * 0.5


def ease_in_quint(t: float) -> float:
    return t ** 5


def ease_out_quint(t: float) -> float:
    return 1 - (1 - t) ** 5


def ease_in_out_quint(t: float) -> float:
    return 16 * t ** 5 if t < 0.5 else 1 - (-2 * t + 2) ** 5 * 0.5


def ease_in_expo(t: float) -> float:
    return 0.0 if _approx(t, 0.0) else 2 ** (10 * t - 10)


def ease_out_expo(t: float) -> float:
    return 1.0 if _approx(t, 1.0) else 1 - 2 ** (-10 * t)


def ease_in_out_expo(t: float) -> float:
    if _approx(t, 0.0):
        return 0.0
    if _approx(t, 1.0):
        return 1.0
    if t < 0.5:
        return 2 ** (20 * t - 10) * 0.5
    return (2 - 2 ** (-20 * t + 10)) * 0.5


def ease_in_circ(t: float) -> float:
    return 1 - math.sqrt(1 - t ** 2)


def ease_out_circ(t: float) -> float:
    return math.sqrt(1 - (t - 1) ** 2)


def ease_in_out_circ(t: float) -> float:
    if t < 0.5:
        return (1 - math.sqrt(1 - (2 * t) ** 2)) * 0.5
    return (math.sqrt(1 - (-2 * t + 2) ** 2) + 1) * 0.5


def ease_in_back(t: float) -> float:
    return _C3 * t * t * t - _C1 * t * t


def ease_out_back(t: float) -> float:
    return 1 + _C3 * (t - 1) ** 3 + _C1 * (t - 1) ** 2


def ease_in_out_back(t: float) -> float:
    if t < 0.5:
        return ((2 * t) ** 2 * ((_C2 + 1) * 2 * t - _C2)) * 0.5
    return ((2 * t - 2) ** 2 * ((_C2 + 1) * (t * 2 - 2) + _C2) + 2) / 2


def ease_in_elastic(t: float) -> float:
    if _approx(t, 0.0):
        return 0.0
    if _approx(t, 1.0):
        return 1.0
    return -(2 ** (10 * t - 10)) * math.sin((t * 10 - 10.75) * _C4)


def ease_out_elastic(t: float) -> float:
    if _approx(t, 0.0):
        return 0.0
    if _approx(t, 1.0):
        return 1.0
    return 2 ** (-10 * t) * math.sin((t * 10 - 0.75) * _C4) + 1


def ease_in_out_elastic(t: float) -> float:
    if _approx(t, 0.0):
        return 0.0
    if _approx(t, 1.0):
        return 1.0
    if t < 0.5:
        return -(2 ** (20 * t - 10) * math.sin((20 * t - 11.125) * _C5)) * 0.5
    return (2 ** (-20 * t + 10) * math.sin((20 * t - 11.125) * _C5)) * 0.5 + 1


def ease_out_bounce(t: float) -> float:
    n1 = 7.5625
    d1 = 2.75

    if t < 1 / d1:
        return n1 * t * t
    elif t < 2 / d1:
        t -= 1.5 / d1
        return n1 * t * t + 0.75
    elif t < 2.5 / d1:
        t -= 2.25 / d1
        return n1 * t * t + 0.9375
    else:
        t -= 2.625 / d1
        return n1 * t * t + 0.984375


def ease_in_bounce(t: float) -> float:
    return 1 - ease_out_bounce(1 - t)


def ease_in_out_bounce(t: float) -> float:
    if t < 0.5:
        return (1 - ease_out_bounce(1 - 2 * t)) * 0.5
    return (1 + ease_out_bounce(2 * t - 1)) * 0.5