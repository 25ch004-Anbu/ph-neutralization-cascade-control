"""Strong-acid/base charge-balance pH plant with feedback vs feedforward + stiction."""
from __future__ import annotations

import numpy as np


def ph_from_excess_acid(w: float, kw: float = 1e-14) -> float:
    # [H+]^2 - w*[H+] - kw = 0
    h_plus = 0.5 * (w + np.sqrt(w * w + 4.0 * kw))
    return float(-np.log10(max(h_plus, 1e-15)))


def simulate_ph_loop(
    t_end: float = 60.0, dt: float = 0.2, use_feedforward: bool = False, stiction_band: float = 0.0
) -> dict[str, object]:
    n = int(t_end / dt) + 1
    t = np.linspace(0.0, t_end, n)
    tau = 5.0
    w = np.zeros(n)
    ph = np.zeros(n)
    w[0] = 0.0
    ph[0] = 7.0
    err_int = 0.0
    u_actual = 1e-3
    sp = 7.0
    for k in range(n - 1):
        # Acid feed disturbance step at t=10 min
        c_acid = 1e-3 if t[k] < 10.0 else 1.8e-3
        err = ph[k] - sp  # higher pH -> need less base
        err_int += err * dt
        u_ff = c_acid if use_feedforward else 1e-3
        u_cmd = float(np.clip(u_ff + 2e-4 * err + 5e-5 * err_int, 0.0, 5e-3))
        if abs(u_cmd - u_actual) >= stiction_band:
            u_actual = u_cmd
        w_in = c_acid - u_actual
        w[k + 1] = w[k] + (dt / tau) * (w_in - w[k])
        ph[k + 1] = ph_from_excess_acid(w[k + 1])
    iae = float(np.trapezoid(np.abs(ph - sp), t))
    return {"t": t, "pH": ph, "IAE": iae}
