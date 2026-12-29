import pytest

from ph_control.ph_sim import ph_from_excess_acid, simulate_ph_loop


def test_neutral_ph_and_ff_beats_fb():
    assert ph_from_excess_acid(0.0) == pytest.approx(7.0, abs=1e-6)
    fb = simulate_ph_loop(use_feedforward=False)
    ff = simulate_ph_loop(use_feedforward=True)
    assert ff["IAE"] < fb["IAE"]
