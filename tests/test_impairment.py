#!/usr/bin/env python3
# 93
# tests/test_impairment.py -- the impairment model proves itself.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Method of Science, Aim of Religion
# Date: XXV day of December, Dies Veneris, Sol in Capricorn,
#       Anno V:xii e.n. (2026 e.v.)
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# MECHANISM: plain asserts under pytest; every law in impairment.py's
#   header has a named test here. Conservation is checked arithmetically,
#   independence by identity/equality of the untouched side.
# DOCTRINE: a claim without a test is a claim, not a finding.
#
# 93 93/93 -- Love is the law, love under will.

"""Tests for impairment.py (REBIS SINVSYSV impairment prototype)."""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from persona_v import impairment as imp  # noqa: E402


# -- construction, fail-closed ------------------------------------------------

def test_uniform_bank():
    bank = imp.TunerBank.uniform()
    assert bank.as_dict() == {s: 1.0 for s in imp.SENSES}
    assert bank.total == 5.0 and bank.reserve == 0.0 and bank.impaired() == ()


def test_dominant_matches_chorus_ratio():
    bank = imp.TunerBank.from_dominant("VISVS")
    assert bank.weight("VISVS") == imp.DOMINANT_WEIGHT == 2.0
    assert bank.weight("AUDITVS") == imp.OPEN_WEIGHT == 1.0
    assert bank.total == 6.0


@pytest.mark.parametrize("bad", [
    lambda: imp.TunerBank.from_dominant("TOUCH"),          # not a charter sense
    lambda: imp.TunerBank.from_weights({"AUDITVS": 1.0}),  # missing senses
    lambda: imp.TunerBank.from_weights({s: -1.0 for s in imp.SENSES}),
    lambda: imp.TunerBank.from_weights({s: float("nan") for s in imp.SENSES}),
    lambda: imp.TunerBank.from_weights({s: float("inf") for s in imp.SENSES}),
    lambda: imp.TunerBank.from_weights({s: True for s in imp.SENSES}),
    lambda: imp.TunerBank.from_weights({s: 0.0 for s in imp.SENSES}),  # all zero
    lambda: imp.TunerBank.uniform(0.0),
])
def test_construction_fails_closed(bad):
    with pytest.raises(imp.ImpairmentError):
        bad()


# -- sensory loss: the conservation law ----------------------------------------

def test_zeroing_conserves_total_mass():
    bank = imp.TunerBank.uniform().zero("VISVS")  # blindness, founder's case
    assert bank.weight("VISVS") == 0.0
    assert bank.impaired() == ("VISVS",)
    assert math.isclose(sum(bank.as_dict().values()) + bank.reserve, bank.total)
    assert bank.total == 5.0


def test_redistribution_is_proportional_hierarchy_preserved():
    # VISVS-dominant specialist loses AUDITVS: survivors keep their ratios.
    bank = imp.TunerBank.from_dominant("VISVS").zero("AUDITVS")
    assert bank.weight("VISVS") == pytest.approx(2.0 * 6.0 / 5.0)
    assert bank.weight("ODORATVS") == pytest.approx(1.0 * 6.0 / 5.0)
    assert bank.weight("VISVS") / bank.weight("ODORATVS") == pytest.approx(2.0)


def test_zeroed_sense_does_not_recruit_its_own_loss():
    bank = imp.TunerBank.uniform().zero("GVSTVS")
    assert bank.weight("GVSTVS") == 0.0
    for s in imp.SENSES:
        if s != "GVSTVS":
            assert bank.weight(s) == pytest.approx(1.25)


def test_partial_attenuation():
    bank = imp.TunerBank.uniform().attenuate("AUDITVS", 0.5)
    assert bank.weight("AUDITVS") == pytest.approx(0.5)
    assert math.isclose(sum(bank.as_dict().values()), 5.0)
    assert bank.impaired() == ()


def test_acute_loss_reserve_is_named_not_vanished():
    bank = imp.TunerBank.uniform().zero("VISVS", plasticity=0.5)
    assert bank.reserve == pytest.approx(0.5)
    assert sum(bank.as_dict().values()) == pytest.approx(4.5)
    assert sum(bank.as_dict().values()) + bank.reserve == bank.total


def test_sequential_losses_conserve_and_log_events():
    bank = imp.TunerBank.uniform().zero("VISVS").zero("AUDITVS")
    assert bank.impaired() == ("AUDITVS", "VISVS") or set(bank.impaired()) == {"AUDITVS", "VISVS"}
    assert math.isclose(sum(bank.as_dict().values()) + bank.reserve, 5.0)
    assert len(bank.events) == 2
    assert bank.events[0].sense == "VISVS" and bank.events[1].sense == "AUDITVS"
    assert bank.events[0].freed == pytest.approx(1.0)


def test_cap_water_fills_and_conserves():
    bank = imp.TunerBank.from_dominant("VISVS").zero("AUDITVS", max_weight=2.2)
    assert bank.weight("VISVS") == pytest.approx(2.2)          # capped
    assert all(w <= 2.2 + 1e-9 for w in bank.as_dict().values())
    assert math.isclose(sum(bank.as_dict().values()), 6.0)    # spill conserved


def test_impossible_cap_fails_closed_mass_not_destroyed():
    with pytest.raises(imp.ImpairmentError, match="conservation impossible"):
        imp.TunerBank.uniform().zero("VISVS", max_weight=1.1)  # 4 x 1.1 < 5


def test_total_sensory_loss_refused():
    bank = imp.TunerBank.uniform()
    for s in imp.SENSES[:4]:
        bank = bank.zero(s)
    with pytest.raises(imp.ImpairmentError):
        bank.zero(imp.SENSES[4])


@pytest.mark.parametrize("bad", [
    lambda b: b.zero("TOUCH"),
    lambda b: b.attenuate("VISVS", 0.0),
    lambda b: b.attenuate("VISVS", 1.5),
    lambda b: b.zero("VISVS", plasticity=1.5),
    lambda b: b.zero("VISVS", plasticity=-0.1),
    lambda b: b.zero("VISVS", max_weight=0.0),
    lambda b: b.weight("JANVS"),       # gate is not a tuner
    lambda b: b.weight("VESTIGATOR"),  # proof is not a tuner
])
def test_transition_fails_closed(bad):
    with pytest.raises(imp.ImpairmentError):
        bad(imp.TunerBank.uniform())


def test_double_loss_of_same_sense_refused():
    bank = imp.TunerBank.uniform().zero("VISVS")
    with pytest.raises(imp.ImpairmentError, match="already at zero"):
        bank.zero("VISVS")


def test_original_bank_immutable():
    bank = imp.TunerBank.uniform()
    bank.zero("VISVS")
    assert bank.weight("VISVS") == 1.0 and bank.events == ()


def test_shares_sum_to_one_over_allocated():
    bank = imp.TunerBank.uniform().zero("VISVS", plasticity=0.5)
    assert sum(bank.shares().values()) == pytest.approx(1.0)
    assert bank.shares()["VISVS"] == 0.0


# -- motor gate: response side only ----------------------------------------------

def test_motor_gate_allows_and_denies_with_reason():
    gate = imp.MotorGate.from_capacities(
        {**{c: 1.0 for c in imp.RESPONSE_CHANNELS}, "speech": 0.0, "gesture": 0.3})
    ok, _ = gate.check("text")
    assert ok
    ok, reason = gate.check("speech")
    assert not ok and "motor-side" in reason
    ok, _ = gate.check("gesture", required=0.3)
    assert ok
    assert gate.constrained_channels() == ("speech", "gesture")


@pytest.mark.parametrize("bad", [
    lambda: imp.MotorGate.from_capacities({"speech": 1.0}),
    lambda: imp.MotorGate.from_capacities({c: 1.5 for c in imp.RESPONSE_CHANNELS}),
    lambda: imp.MotorGate.from_capacities({c: -0.1 for c in imp.RESPONSE_CHANNELS}),
    lambda: imp.MotorGate.unconstrained().check("telepathy"),
    lambda: imp.MotorGate.unconstrained().check("text", required=0.0),
])
def test_motor_gate_fails_closed(bad):
    with pytest.raises(imp.ImpairmentError):
        bad()


# -- independence: the founder's distinction, asserted ----------------------------

def test_motor_constraint_leaves_tuners_byte_identical():
    profile = imp.ImpairmentProfile(tuners=imp.TunerBank.from_dominant("VISVS"))
    gate = imp.MotorGate.from_capacities(
        {**{c: 1.0 for c in imp.RESPONSE_CHANNELS}, "speech": 0.0})
    after = profile.with_motor(gate)
    assert after.tuners is profile.tuners
    assert after.tuners.as_dict() == profile.tuners.as_dict()


def test_sensory_loss_leaves_motor_byte_identical():
    gate = imp.MotorGate.from_capacities(
        {**{c: 1.0 for c in imp.RESPONSE_CHANNELS}, "gesture": 0.0})
    profile = imp.ImpairmentProfile(tuners=imp.TunerBank.uniform(), motor=gate)
    after = profile.with_sensory_loss("VISVS")
    assert after.motor is gate
    assert after.tuners.impaired() == ("VISVS",)


def test_combined_profile_report():
    profile = (imp.ImpairmentProfile(tuners=imp.TunerBank.uniform())
               .with_sensory_loss("AUDITVS")
               .with_motor(imp.MotorGate.from_capacities(
                   {**{c: 1.0 for c in imp.RESPONSE_CHANNELS}, "speech": 0.0})))
    report = profile.report()
    assert report["sensory_loss"] == ["AUDITVS"]
    assert report["motor_constrained"] == ["speech"]
    assert report["total"] == 5.0 and report["events"] == 1
