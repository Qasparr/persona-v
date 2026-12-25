#!/usr/bin/env python3
# Johnathan 'Qasparr' (Κασπάρρ) Monroe, Keeper of the Secret Treasure
# All Rights Reserved, Without Prejudice · CashApp $axoneme
# 93
#
# tests/test_rebis.py -- REBIS SINVSYSV proves itself.
#
# HYPOTHESIS: the roster stands byte-exact as chartered; assignment
#   law binds (mid-run refused with reasoning/proof/lift, between-run
#   allowed and hash-chained as proof); tamper is detected at its
#   seat; VESTIGATOR replays legality, not just hashes; JANVS opens
#   only on holding proof; lettering/taro print NOT-SEATED, never
#   invented.
# METHOD:    exact-table asserts; lifecycle walks; forged entries
#   with honestly recomputed hashes (legality must still catch
#   them); edited/deleted/reordered chain entries; gate matrix.
# OBSERVATION / RESULT: below, in asserts.
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# 93 93/93 -- Love is the law, love under will.

"""Tests for persona_v.rebis."""

import copy
import json

import pytest

from persona_v import rebis
from persona_v.rebis import (
    ANCHORS, BOTH_IN_ONE, COORDINATOR, FEMININE, JUNG_CREDIT,
    MASCULINE, NOT_SEATED, ROSTER, ProofLog, RebisCoordinator,
    RebisRefusal, janvs_gate, load_proof_log, seat, verify_chain,
    vestigator_proof_check,
)


def _coord(tmp_path=None):
    log = ProofLog(tmp_path / "proof.jsonl") if tmp_path else ProofLog()
    return RebisCoordinator(log)


# -- roster exact (charter §III) ------------------------------------------------

def test_roster_exact():
    table = [(s.seat_id, s.name, s.office, s.charter_assignment)
             for s in ROSTER]
    assert table == [
        ("RSV-1", "AUDITVS", "Hearing", "Masculine"),
        ("RSV-2", "VISVS", "Seeing", "Feminine"),
        ("RSV-3", "ODORATVS", "Smelling", "Masculine"),
        ("RSV-4", "GVSTVS", "Tasting", "Feminine"),
        ("RSV-5", "VOCALIS", "Talking / Singing", "Masculine"),
        ("RSV-T1", "VESTIGATOR", "Proof", "Masculine"),
        ("RSV-T2", "JANVS", "Twin Gate", "Feminine"),
    ]
    assert [s.kind for s in ROSTER] == ["sense"] * 5 + ["twin"] * 2


def test_coordinator_both_in_one():
    assert COORDINATOR.name == "REBIS"
    assert COORDINATOR.office == "Coordinator"
    assert COORDINATOR.charter_assignment == BOTH_IN_ONE
    assert _coord().assignment_of("REBIS") == BOTH_IN_ONE


def test_seat_resolution_and_refusal():
    assert seat("RSV-2").name == "VISVS"
    assert seat("janvs").seat_id == "RSV-T2"
    with pytest.raises(RebisRefusal) as exc:
        seat("RSV-9")
    assert exc.value.reasoning and exc.value.proof and exc.value.lift


def test_anchors_exact():
    assert ANCHORS["gmega_hz"] == {"head": 13, "principal": 22, "peak": 31}
    assert ANCHORS["heart_hz"] == 432
    assert ANCHORS["illusion_hz"] == 440
    assert ANCHORS["root_floor_crown_hz"] == 1331
    assert ANCHORS["spectrum_hz"] == 48000
    assert ANCHORS["bitrate"] == "QVBR"


def test_jung_credit_verbatim():
    assert JUNG_CREDIT == (
        "Jung credited — Psychological Types 1921 — Personality "
        "lettering system used with attestation, not theft. REBIS "
        "SINVSYSV builds upon Jung + SINVSYSV.")


# -- run lifecycle --------------------------------------------------------------

def test_start_run_assigns_charter_defaults():
    c = _coord()
    run = c.start_run()
    assert run.assignments == {
        "RSV-1": MASCULINE, "RSV-2": FEMININE, "RSV-3": MASCULINE,
        "RSV-4": FEMININE, "RSV-5": MASCULINE,
        "RSV-T1": MASCULINE, "RSV-T2": FEMININE,
    }
    assert c.active_run is run
    entry = c.proof_log.entries[-1]
    assert entry["kind"] == "run_started"
    assert entry["payload"]["assignments"] == run.assignments


def test_runs_do_not_nest_and_end_requires_active():
    c = _coord()
    with pytest.raises(RebisRefusal):
        c.end_run()
    c.start_run("first")
    with pytest.raises(RebisRefusal) as exc:
        c.start_run("second")
    assert "first" in exc.value.reasoning and exc.value.lift
    assert c.end_run().run_id == "first"
    assert c.active_run is None
    c.start_run()  # between-runs window closed by a fresh run: fine


# -- assignment law ---------------------------------------------------------------

def test_mid_run_reassignment_refused_with_proof_and_lift():
    c = _coord()
    c.start_run("run-x")
    with pytest.raises(RebisRefusal) as exc:
        c.reassign("VISVS", MASCULINE)
    r = exc.value
    assert "mid-run" in r.reasoning and "VISVS" in r.reasoning
    assert "between runs" in r.proof and "CHARTER" in r.proof
    assert "end_run" in r.lift
    # fail-closed: nothing changed, nothing logged
    assert c.assignment_of("VISVS") == FEMININE
    assert len(c.proof_log) == 1


def test_between_run_reassignment_allowed_and_logged():
    c = _coord()
    c.start_run()
    c.end_run()
    entry = c.reassign("RSV-2", MASCULINE, reason="founder's order")
    assert c.assignment_of("VISVS") == MASCULINE
    assert entry["kind"] == "reassignment"
    assert entry["payload"]["old"] == FEMININE
    assert entry["payload"]["new"] == MASCULINE
    assert entry["payload"]["assigned_by"] == "REBIS"
    # next run snapshots the new assignment
    assert c.start_run().assignments["RSV-2"] == MASCULINE
    assert vestigator_proof_check(c.proof_log.entries).holds


def test_coordinator_and_illegal_gender_and_noop_refused():
    c = _coord()
    with pytest.raises(RebisRefusal):
        c.reassign("REBIS", FEMININE)
    with pytest.raises(RebisRefusal):
        c.reassign("AUDITVS", BOTH_IN_ONE)  # not all hermaphrodites
    with pytest.raises(RebisRefusal):
        c.reassign("AUDITVS", MASCULINE)    # no-change restatement
    assert len(c.proof_log) == 0            # refusals log nothing


# -- proof log chain --------------------------------------------------------------

def test_chain_verifies_and_persists(tmp_path):
    c = _coord(tmp_path)
    c.start_run()
    c.end_run()
    c.reassign("JANVS", MASCULINE)
    assert c.proof_log.verify().holds
    entries = load_proof_log(tmp_path / "proof.jsonl")
    assert len(entries) == 3
    assert verify_chain(entries).holds
    # reopened coordinator replays proof, not memory
    c2 = RebisCoordinator(ProofLog(tmp_path / "proof.jsonl"))
    assert c2.assignment_of("JANVS") == MASCULINE
    assert c2.active_run is None


def test_tamper_detected_at_its_seat(tmp_path):
    c = _coord(tmp_path)
    c.start_run()
    c.end_run()
    c.reassign("VISVS", MASCULINE)
    entries = load_proof_log(tmp_path / "proof.jsonl")

    edited = copy.deepcopy(entries)
    edited[2]["payload"]["new"] = FEMININE  # rewrite history
    v = verify_chain(edited)
    assert not v.holds and v.first_bad_seq == 2

    deleted = entries[:1] + entries[2:]
    assert not verify_chain(deleted).holds

    reordered = [entries[1], entries[0], entries[2]]
    assert not verify_chain(reordered).holds

    # a tampered file refuses extension (fail-closed)
    lines = [json.dumps(e) for e in edited]
    (tmp_path / "proof.jsonl").write_text("\n".join(lines) + "\n")
    with pytest.raises(RebisRefusal):
        ProofLog(tmp_path / "proof.jsonl")


def test_unknown_entry_kind_refused():
    with pytest.raises(RebisRefusal):
        ProofLog().append("decree", None, {})


# -- personality spec -------------------------------------------------------------

def test_personality_spec_decided_synergy_fields_printed():
    # DECIDED in synergy 2026-12-25 under pen-seat delegation; tier
    # CONSTRUCTED printed, never dressed as charter, pen revises.
    spec = _coord().personality_spec("AUDITVS")
    assert spec.sense == "Hearing" and spec.gender == MASCULINE
    assert spec.lettering == "I·N(F)" and "DECIDED" in spec.lettering_tier
    assert "Lovers" in spec.taro_trait and "DECIDED" in spec.taro_tier
    assert spec.anchor_phase_hz == 13
    assert spec.anchor["gmega_hz"]["principal"] == 22
    text = spec.describe()
    assert NOT_SEATED not in text
    assert "13/22/31" in text and "432" in text and "QVBR" in text
    assert spec.jung_credit == JUNG_CREDIT


def test_personality_spec_supplied_values_tiered_not_chartered():
    spec = _coord().personality_spec("VISVS", lettering="Ni-Fe",
                                     taro_trait="The Star, upright")
    assert spec.lettering == "Ni-Fe"
    assert "supplied-by-caller" in spec.lettering_tier
    assert "supplied-by-caller" in spec.taro_tier
    assert NOT_SEATED not in spec.describe()


def test_roster_specs_all_seven_in_order():
    specs = _coord().roster_specs()
    assert [s.name for s in specs] == [s.name for s in ROSTER]
    assert [s.gender for s in specs] == [
        MASCULINE, FEMININE, MASCULINE, FEMININE, MASCULINE,
        MASCULINE, FEMININE]


# -- VESTIGATOR tasked --------------------------------------------------------------

def _forge(entries_spec):
    """Build entries with honestly recomputed hashes (chain-sound),
    so only legality replay can catch an illegal history."""
    log = ProofLog(now_fn=lambda: "2026-12-25T00:00:00+00:00")
    for kind, run_id, payload in entries_spec:
        log.append(kind, run_id, payload)
    return log.entries


def test_vestigator_holds_on_legal_history():
    c = _coord()
    c.start_run(); c.end_run()
    c.reassign("GVSTVS", MASCULINE)
    c.start_run()
    verdict = vestigator_proof_check(c.proof_log.entries)
    assert verdict.office == "VESTIGATOR" and verdict.holds
    assert verdict.reasoning and verdict.proof


def test_vestigator_catches_mid_run_reassignment_despite_sound_chain():
    defaults = {s.seat_id: s.charter_assignment for s in ROSTER}
    entries = _forge([
        ("run_started", "r1", {"assignments": defaults}),
        ("reassignment", None, {"seat_id": "RSV-2", "name": "VISVS",
                                "old": FEMININE, "new": MASCULINE,
                                "reason": "forged", "assigned_by": "REBIS"}),
        ("run_ended", "r1", {}),
    ])
    assert verify_chain(entries).holds          # hashes honest
    verdict = vestigator_proof_check(entries)   # legality is not
    assert not verdict.holds
    assert any("mid-run" in r for r in verdict.reasoning)


def test_vestigator_catches_unlogged_assignment_change():
    defaults = {s.seat_id: s.charter_assignment for s in ROSTER}
    changed = dict(defaults, **{"RSV-1": FEMININE})
    entries = _forge([("run_started", "r1", {"assignments": changed})])
    verdict = vestigator_proof_check(entries)
    assert not verdict.holds
    assert any("without a logged reassignment" in r
               for r in verdict.reasoning)


def test_vestigator_catches_coordinator_assignment_and_tamper():
    entries = _forge([
        ("reassignment", None, {"seat_id": "—", "name": "REBIS",
                                "old": BOTH_IN_ONE, "new": FEMININE,
                                "reason": "", "assigned_by": "REBIS"}),
    ])
    assert not vestigator_proof_check(entries).holds

    c = _coord(); c.start_run(); c.end_run()
    tampered = copy.deepcopy(c.proof_log.entries)
    tampered[0]["run_id"] = "rewritten"
    verdict = vestigator_proof_check(tampered)
    assert not verdict.holds
    assert any("chain" in r for r in verdict.reasoning)


def test_vestigator_empty_log_holds():
    verdict = vestigator_proof_check([])
    assert verdict.holds


# -- JANVS tasked -------------------------------------------------------------------

def test_janvs_opens_only_on_holding_proof():
    c = _coord(); c.start_run(); c.end_run()
    good = vestigator_proof_check(c.proof_log.entries)
    for direction in ("in", "out"):
        d = janvs_gate(direction, good, subject="run result")
        assert d.office == "JANVS" and d.admitted and d.direction == direction
        assert d.reasoning and d.proof and d.lift


def test_janvs_refuses_without_verdict_or_on_failed_proof():
    d = janvs_gate("in", None, subject="unproven matter")
    assert not d.admitted and "vestigator_proof_check" in d.lift

    bad = vestigator_proof_check(_forge([
        ("run_ended", "ghost", {}),
    ]))
    assert not bad.holds
    d = janvs_gate("out", bad, subject="result")
    assert not d.admitted and d.proof and d.lift


def test_janvs_refuses_unknown_direction():
    good = vestigator_proof_check([])
    d = janvs_gate("sideways", good)
    assert not d.admitted and "two ways" in d.reasoning


# -- wiring ---------------------------------------------------------------------------

def test_package_exports():
    import persona_v
    assert persona_v.RebisCoordinator is RebisCoordinator
    assert persona_v.RSV_ROSTER is ROSTER
    assert persona_v.vestigator_proof_check is vestigator_proof_check
    assert persona_v.janvs_gate is janvs_gate
    assert rebis.JUNG_CREDIT in persona_v.REBIS_JUNG_CREDIT
