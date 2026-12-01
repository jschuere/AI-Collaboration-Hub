"""PILOT-001: T1-Relaxation (longitudinale Erholung nach idealer Sättigung).

Modell: Mz/M0 = 1 - exp(-t/T1). Keine Inversion, kein Bloch-Simulator.
Nur Python-Standardbibliothek.
"""

import math

__all__ = ["longitudinal_recovery"]


def _as_finite_float(value, name):
    """Gibt ``value`` als endlichen float zurück oder löst ValueError aus.

    Zulässig sind int und float (bool ausdrücklich nicht). NaN, +/-Inf und
    Ganzzahlen, die nicht als float darstellbar sind, werden abgelehnt.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(
            f"{name} muss eine endliche reelle Zahl (int/float, kein bool) sein, "
            f"erhalten: Typ {type(value).__name__}"
        )
    try:
        number = float(value)
    except OverflowError:
        raise ValueError(f"{name} ist nicht als endlicher float darstellbar") from None
    if not math.isfinite(number):
        raise ValueError(f"{name} muss endlich sein, erhalten: {number!r}")
    return number


def longitudinal_recovery(t_ms: float, t1_ms: float) -> float:
    """Normierte longitudinale Magnetisierung Mz/M0 = 1 - exp(-t/T1).

    Annahme: ideale Sättigung zum Zeitpunkt t = 0 (Mz = 0).

    Args:
        t_ms: Zeit seit der Sättigung in ms; endlich, t >= 0.
        t1_ms: Longitudinale Relaxationszeit T1 in ms; endlich, T1 > 0.

    Returns:
        Mz/M0 im Bereich [0, 1]; monoton steigend in t, für t -> inf gegen 1.

    Raises:
        ValueError: Bei Nichtzahlen, bool, NaN/Inf, t < 0 oder T1 <= 0.
    """
    t = _as_finite_float(t_ms, "t_ms")
    t1 = _as_finite_float(t1_ms, "t1_ms")
    if t < 0:
        raise ValueError(f"t_ms muss >= 0 sein, erhalten: {t!r}")
    if t1 <= 0:
        raise ValueError(f"t1_ms muss > 0 sein, erhalten: {t1!r}")
    # abs() normiert -0.0 zu +0.0, sodass t = 0 stets +0.0 ergibt (nie -0.0).
    # expm1 vermeidet Auslöschung bei kleinen t/T1.
    return -math.expm1(-(abs(t) / t1))
