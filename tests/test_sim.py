#!/usr/bin/env python3
# Johnathan 'Qasparr' (Κασπάρρ) Monroe, Keeper of the Secret Treasure
# All Rights Reserved, Without Prejudice · CashApp $axoneme
# 93
#
# tests/test_sim.py -- the REBIS sim harness proves itself.
#
# HYPOTHESIS: seats perceive through the tuner bank (zeroed reads
#   missed, survivors recruit, conservation binds), VOCALIS voices
#   through the motor gate (sensory/motor never conflated), every
#   reading hash-chains inside a REBIS run, JANVS gates in and out,
#   mid-run reassignment refuses on the record, same seed reproduces
#   same readings, and CHORUS wiring is additive (default off prints
#   not-yet-wired; overlay tags seats, touch UNSEATED, gender
#   mismatch named never resolved; seam wirings refuse founder-pen).
# METHOD:    built-in scenarios end-to-end; forged sim_events with
#   honestly recomputed hashes (legality must still catch them);
#   determinism walks; chorus counts/clusters pinned unmodified.
# OBSERVATION / RESULT: below, in asserts.
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# 93 93/93 -- Love is the law, love under will.

import pytest

from persona_v.chorus import (ChorusError, compose_matrix, run_chorus)
from persona_v.rebis import (ProofLog, RebisCoordinator,
                             vestigator_proof_check)
from persona_v.sim import (SCENARIOS, RebisSim, Scenario, SimRefusal,
                           Stimulus, run_scenario)


def reading(report, seat_name):
    return next(r for r in report["readings"] if r["seat"] == seat_name)


# -- scenarios end-to-end -------------------------------------------------------

def test_baseline_all_seats_read_faint_uniform():
    report = run_scenario("baseline")
    assert report["metrics"]["n_readings"] == 5
    # uniform tuner 1.0, presented 0.9 -> perceived 0.45, faint band
    assert all(r["perceived"] == 0.45 for r in report["readings"])
    assert report["metrics"]["faint"] == 5
    assert report["proof"]["vestigator_holds"] is True
    assert report["proof"]["janvs_in"] and report["proof"]["janvs_out"]


def test_specialist_reads_clear():
    report = run_scenario("specialist")
    visvs = reading(report, "VISVS")
    assert visvs["tuner_weight"] == 2.0
    assert visvs["perceived"] == 0.9
    assert visvs["standing"] == "clear"


def test_blindness_missed_and_survivors_recruit():
    report = run_scenario("blindness")
    visvs = reading(report, "VISVS")
    assert visvs["standing"] == "missed" and visvs["perceived"] == 0.0
    # freed 2.0 recruited proportionally: survivors 1.0 -> 1.5
    for name in ("AUDITVS", "ODORATVS", "GVSTVS", "VOCALIS"):
        assert reading(report, name)["tuner_weight"] == 1.5
        assert reading(report, name)["standing"] == "clear"
    cons = report["metrics"]["conservation"]
    assert cons["allocated_plus_reserve"] == cons["total"] == 6.0


def test_acute_blindness_reserve_named_never_vanished():
    report = run_scenario("acute-blindness")
    cons = report["metrics"]["conservation"]
    assert cons["reserve"] == 1.0  # half the freed mass waits, counted
    assert cons["allocated_plus_reserve"] == cons["total"] == 6.0
    assert reading(report, "AUDITVS")["tuner_weight"] == 1.25


def test_aphonia_seam_printed():
    report = run_scenario("aphonia")
    vocalis = reading(report, "VOCALIS")
    assert vocalis["standing"] == "missed"  # tuner zeroed (sensory seat)
    assert report["profile"]["sensory_loss"] == ["VOCALIS"]
    assert "speech" in report["profile"]["motor_constrained"]


def test_motor_constraint_blocks_voicing_not_perception():
    report = run_scenario("motor-constraint")
    vocalis = reading(report, "VOCALIS")
    assert vocalis["perceived"] == 0.9       # perceived clear...
    assert vocalis["standing"] == "motor-blocked"  # ...voicing refused
    assert "tuners untouched" in vocalis["reasoning"]
    assert report["metrics"]["motor_blocked"] == 1


def test_anomaly_smell_specialist():
    report = run_scenario("anomaly")
    assert reading(report, "ODORATVS")["standing"] == "clear"
    assert reading(report, "VISVS")["standing"] == "faint"


def test_reassignment_probe_refused_on_record():
    coord = RebisCoordinator()
    report = run_scenario("reassignment-probe", coordinator=coord)
    assert report["dispositions"][0]["standing"] == \
        "refused mid-run, as chartered"
    assert report["dispositions"][0]["lift"]
    # assignment unchanged, proof still holds with the probe inside it
    assert coord.assignment_of("VISVS") == "Feminine"
    assert vestigator_proof_check(coord.proof_log.entries).holds


def test_dance_deterministic_same_seed():
    a = run_scenario("dance", seed=93)
    b = run_scenario("dance", seed=93)
    assert a["readings"] == b["readings"]
    assert a["metrics"]["n_readings"] == 15
    c = run_scenario("dance", seed=94)
    assert c["readings"] != a["readings"]


def test_every_scenario_proof_holds():
    for name in SCENARIOS:
        coord = RebisCoordinator()
        report = run_scenario(name, coordinator=coord)
        assert report["proof"]["vestigator_holds"], name
        # run_started + readings (+probe) + run_ended, all chained
        assert report["proof"]["entries"] == \
            report["metrics"]["n_readings"] + 2 + \
            (1 if report["dispositions"] else 0)
        assert coord.active_run is None


def test_sim_log_persists_and_reopens(tmp_path):
    path = tmp_path / "proof.jsonl"
    coord = RebisCoordinator(ProofLog(path))
    run_scenario("blindness", coordinator=coord)
    reopened = RebisCoordinator(ProofLog(path))
    assert vestigator_proof_check(reopened.proof_log.entries).holds
    # a second scenario rides the same chain
    run_scenario("baseline", coordinator=reopened)
    assert vestigator_proof_check(reopened.proof_log.entries).holds


# -- fail-closed ------------------------------------------------------------------

def test_unknown_scenario_refused_with_lift():
    with pytest.raises(SimRefusal) as exc:
        run_scenario("seance")
    assert exc.value.lift and "baseline" in exc.value.proof


def test_stimulus_to_twin_refused():
    with pytest.raises(SimRefusal):
        Stimulus("VESTIGATOR", 0.5, "prove this")
    with pytest.raises(SimRefusal):
        Stimulus("JANVS", 0.5, "open up")


def test_stimulus_intensity_bounds():
    with pytest.raises(SimRefusal):
        Stimulus("VISVS", 1.5, "too much")
    with pytest.raises(SimRefusal):
        Stimulus("VISVS", True, "bool is not intensity")


def test_empty_scenario_refused():
    with pytest.raises(SimRefusal):
        Scenario(name="void", stimuli=())


def test_forged_sim_event_outside_run_caught():
    log = ProofLog()
    log.append("sim_event", "sim-ghost-0", {
        "event": "reading", "seat_id": "RSV-2", "perceived": 0.9})
    verdict = vestigator_proof_check(log.entries)
    assert not verdict.holds
    assert "outside an open run" in " ".join(verdict.reasoning)


def test_forged_sim_reading_illegal_perceived_caught():
    coord = RebisCoordinator()
    run = coord.start_run("sim-forge")
    coord.proof_log.append("sim_event", run.run_id, {
        "event": "reading", "seat_id": "RSV-2", "perceived": 7.0})
    coord.end_run()
    verdict = vestigator_proof_check(coord.proof_log.entries)
    assert not verdict.holds


def test_tampered_log_janvs_refuses_sim(tmp_path):
    path = tmp_path / "proof.jsonl"
    coord = RebisCoordinator(ProofLog(path))
    run_scenario("baseline", coordinator=coord)
    lines = path.read_text().splitlines()
    lines[1] = lines[1].replace('"perceived":0.45', '"perceived":0.99')
    path.write_text("\n".join(lines) + "\n")
    with pytest.raises(Exception):  # ProofLog refuses to extend tamper
        RebisCoordinator(ProofLog(path))


# -- CHORUS wiring ------------------------------------------------------------------

def test_chorus_default_off_prints_not_yet_wired(tmp_path):
    report = run_chorus("converge?", seed=93, ledger_dir=tmp_path)
    assert report["n_agents"] == 13
    assert report["rebis"]["wiring"] == "off"
    assert "not-yet-wired" in report["rebis"]["standing"]
    assert "UNSEATED" in report["rebis"]["seat_map"]["touch"]
    assert all(v["rebis_seat"] is None for v in report["verdicts"])


def test_chorus_overlay_tags_seats_touch_unseated(tmp_path):
    coord = RebisCoordinator()
    report = run_chorus("converge?", seed=93, ledger_dir=tmp_path,
                        rebis_wiring="overlay", coordinator=coord)
    seats = {v["sense"]: v["rebis_seat"] for v in report["verdicts"]}
    assert seats["sight"] == "VISVS"
    assert seats["hearing"] == "AUDITVS"
    assert seats["taste"] == "GVSTVS"
    assert seats["smell"] == "ODORATVS"
    assert seats["touch"] is None
    assert report["rebis"]["vestigator_holds"] is True
    assert report["rebis"]["janvs_in"] and report["rebis"]["janvs_out"]
    assert coord.active_run is None


def test_chorus_twins_only_no_seat_tags(tmp_path):
    report = run_chorus("converge?", seed=93, ledger_dir=tmp_path,
                        rebis_wiring="twins_only")
    assert all(v["rebis_seat"] is None for v in report["verdicts"])
    assert report["rebis"]["vestigator_holds"] is True


def test_chorus_gender_mismatch_named_not_resolved(tmp_path):
    report = run_chorus("converge?", seed=93, ledger_dir=tmp_path,
                        rebis_wiring="overlay")
    mismatched = [v for v in report["verdicts"]
                  if v.get("gender_mismatch")]
    assert mismatched  # matrix seats both genders; seats hold one
    for v in mismatched:
        assert "named, not resolved" in v["gender_note"]
        assert v["gender"] in ("masculine", "feminine")  # unchanged


def test_chorus_seam_wirings_refuse_founder_pen():
    for wiring in ("substitute_touch_vocalis", "sixth_axis", "dual_tag"):
        with pytest.raises(ChorusError) as exc:
            compose_matrix("converge?", rebis_wiring=wiring)
        assert "founder" in str(exc.value)


def test_chorus_unknown_wiring_refused():
    with pytest.raises(ChorusError):
        compose_matrix("converge?", rebis_wiring="duct_tape")


def test_chorus_overlay_determinism_preserved():
    a = compose_matrix("converge?", seed=93, rebis_wiring="overlay")
    b = compose_matrix("converge?", seed=93, rebis_wiring="overlay")
    assert a == b
    off = compose_matrix("converge?", seed=93)
    # overlay is a pure function of sense: no draw moved
    assert [(s.sense, s.tongue, s.gender, s.name_no) for s in a] == \
        [(s.sense, s.tongue, s.gender, s.name_no) for s in off]


def test_chorus_runner_exception_ends_run(tmp_path):
    coord = RebisCoordinator()

    def boom(ctx):
        raise RuntimeError("runner died")

    with pytest.raises(RuntimeError):
        run_chorus("converge?", seed=93, ledger_dir=tmp_path,
                   runner=boom, rebis_wiring="overlay",
                   coordinator=coord)
    assert coord.active_run is None
    assert vestigator_proof_check(coord.proof_log.entries).holds
    # coordinator reusable for the next run
    report = run_scenario("baseline", coordinator=coord)
    assert report["proof"]["vestigator_holds"]
