from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from ph_control.ph_sim import simulate_ph_loop


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    fb = simulate_ph_loop(use_feedforward=False, stiction_band=0.0)
    ff = simulate_ph_loop(use_feedforward=True, stiction_band=0.0)
    st = simulate_ph_loop(use_feedforward=False, stiction_band=2e-4)
    plt.figure(figsize=(8.8, 4.4), dpi=180)
    plt.plot(fb["t"], fb["pH"], lw=2, label=f"Feedback PI (IAE={fb['IAE']:.1f})")
    plt.plot(ff["t"], ff["pH"], lw=2, label=f"FF + PI (IAE={ff['IAE']:.1f})")
    plt.plot(st["t"], st["pH"], "--", lw=1.6, label=f"PI + Stiction (IAE={st['IAE']:.1f})")
    plt.axhline(7.0, color="#0f172a", ls=":", lw=1)
    plt.xlabel("Time (min)")
    plt.ylabel("Effluent pH")
    plt.title("Nonlinear pH Neutralization: Disturbance Rejection & Stiction")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    summary = {"project_id": "I-05", "data_origin": "deterministic_control_simulation", "IAE_FB": fb["IAE"], "IAE_FF": ff["IAE"], "IAE_Stiction": st["IAE"]}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# I-05 Verification Report\n\n- **IAE (FB):** {fb['IAE']:.2f} | **IAE (FF+PI):** {ff['IAE']:.2f} | **IAE (Stiction):** {st['IAE']:.2f}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
