# PILOT-001: T1-Relaxation
Implementiere in projects/pilot/relaxation.py die Funktion longitudinal_recovery(t_ms: float, t1_ms: float) -> float.
Physikalisches Modell: normierte longitudinale Magnetisierung nach idealer Sättigung, Mz/M0 = 1 - exp(-t/T1). Keine Inversion, kein vollständiger Bloch-Simulator.
Eingaben: endliche reelle Zahlen (int/float, bool ausgeschlossen), t >= 0, T1 > 0, beide in ms. Ungültige Werte einschließlich NaN/Inf, bool und Nichtzahlen lösen ValueError aus.
Verwende nur Python-Standardbibliothek, vorzugsweise -math.expm1(-t_ms/t1_ms) für kleine Zeiten.
Akzeptanz: t=0 ergibt 0; t=T1 ergibt ca. 0.6321205588; monoton steigend, Werte in [0,1], asymptotisch 1; stabile kleine Zeiten; Fehlerbehandlung gemäß Vertrag. Keine Änderungen an den vorgegebenen Tests ohne begründete menschliche Freigabe.
Befehl: python -m unittest discover -s tests -v
