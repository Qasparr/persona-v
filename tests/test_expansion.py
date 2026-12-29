#!/usr/bin/env python3
# 93
# tests/test_expansion.py -- REBIS expansion proves itself.
#
# HYPOTHESIS: Vocare lifecycle speaks charter law (advoke, invoke
#   on proof, evoke measured, devoke between runs, revoke releases,
#   convoke seals terminal); terminal board reopening takes lift +
#   fresh order, both, in the proof chain; convergence loop
#   measures spread/drift and never votes; proprioception proposal
#   prices roads and seats nothing.
# METHOD:    lifecycle walks, refusal matrix (reasoning/proof/lift
#   on every refusal), forged proof entries with honestly
#   recomputed hashes (VESTIGATOR legality must still catch them),
#   roster-unchanged asserts.
# OBSERVATION / RESULT: below, in asserts.
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# 93 93/93 -- Love is the law, love under will.

"""Tests for the REBIS expansion: vocare, terminal board,
convergence, proprioception proposal."""

import hashlib
import json

import pytest

from persona_v import __version__
from persona_v.chorus import SENSE_TO_SEAT
from persona_v.convergence import (
    ConvergenceLoop, ConvergenceRefusal, run_convergence)
from persona_v.proprioception import (
    CANDIDATE_NAMES, OPTIONS, proprioception_proposal,
    seat_proprioception)
from persona_v.rebis import (
    ENTRY_KINDS, ROSTER, ProofLog, RebisCoordinator, RebisRefusal,
    vestigator_proof_check)
from persona_v.terminal_board import TerminalBoard
from persona_v.vocare import (
    FOUNDER_VERBATIM, TABVLA, VERBS, VocareLifecycle, VocareRefusal)


def _coord():
    return RebisCoordinator(ProofLog())


def _refusal(excinfo):
    e = excinfo.value
    assert e.reasoning and e.proof and e.lift
    return e


# -- vocare -------------------------------------------------------------------

def test_founder_verbatim_and_tabvla():
    assert FOUNDER_VERBATIM.splitlines()[0].startswith(
        "ADVOKE(witness)")
    assert "CONVOKE(assembly)           = call together to " \
           "witness and seal." in FOUNDER_VERBATIM
    assert VERBS == ("ADVOKE", "INVOKE", "REVOKE", "DEVOKE",
                     "EVOKE", "CONVOKE")
    assert TABVLA == {"ADVOKE": 58, "INVOKE": 76, "REVOKE": 76,
                      "DEVOKE": 62, "EVOKE": 58, "CONVOKE": 85,
                      "VOCARE": 64}


def test_vocare_full_lifecycle_seals_in_proof():
    coord = _coord()
    voc = VocareLifecycle(coord)
    assert voc.state == "idle"
    assert voc.advoke("RSV-T1") == "VESTIGATOR"  # ref normalized
    voc.advoke("JANVS")
    grant = voc.invoke("REBIS")
    assert grant.startswith("grant:REBIS:")
    assert coord.active_run is not None
    resp = voc.evoke("call")
    assert resp["measure"] == hashlib.sha256(b"call").hexdigest()
    assert voc.evoke("call") == resp  # same stimulus, same response
    seal = voc.convoke(["VESTIGATOR", "JANVS"])
    assert voc.state == "sealed" and len(seal) == 64
    assert coord.active_run is None
    verdict = vestigator_proof_check(coord.proof_log.entries)
    assert verdict.holds, verdict.reasoning
    kinds = [e["payload"].get("verb") for e in coord.proof_log.entries
             if e["kind"] == "vocare_event"]
    assert kinds == ["ADVOKE", "ADVOKE", "INVOKE", "EVOKE", "EVOKE",
                     "CONVOKE"]
    with pytest.raises(VocareRefusal) as exc:  # terminal
        voc.advoke("VISVS")
    _refusal(exc)


def test_vocare_refusals_carry_reasoning_proof_lift():
    voc = VocareLifecycle(_coord())
    with pytest.raises(VocareRefusal) as exc:
        voc.evoke("too soon")  # evoke before invoke
    _refusal(exc)
    with pytest.raises(VocareRefusal) as exc:
        voc.convoke(["JANVS"])  # convoke before invoke
    _refusal(exc)
    voc.advoke("JANVS")
    with pytest.raises(VocareRefusal) as exc:
        voc.advoke("JANVS")  # duplicate witness
    _refusal(exc)
    voc.invoke("REBIS")
    with pytest.raises(VocareRefusal) as exc:
        voc.advoke("VISVS")  # mid-run witness change
    assert "mid-run" in _refusal(exc).reasoning
    with pytest.raises(VocareRefusal) as exc:
        voc.devoke("JANVS")  # mid-run devoke
    _refusal(exc)
    with pytest.raises(VocareRefusal) as exc:
        voc.devoke("REBIS")  # authority never devoked
    assert "REVOKE" in _refusal(exc).lift
    with pytest.raises(VocareRefusal) as exc:
        voc.convoke(["REBIS"])  # witness JANVS sealed outside
    assert "JANVS" in _refusal(exc).reasoning
    with pytest.raises(VocareRefusal) as exc:
        voc.revoke("grant:wrong")  # not the seated grant
    _refusal(exc)


def test_vocare_invoke_requires_holding_proof():
    coord = _coord()
    # Forge an illegal history with honest hashes: mid-run reassign.
    coord.start_run("forged")
    coord.proof_log.append("reassignment", None, {
        "seat_id": "RSV-2", "name": "VISVS", "old": "Feminine",
        "new": "Masculine", "reason": "forgery", "assigned_by": "X"})
    coord.end_run()
    voc = VocareLifecycle(coord)
    with pytest.raises(VocareRefusal) as exc:
        voc.invoke("REBIS")
    _refusal(exc)
    assert coord.active_run is None  # no run opened on bad proof


def test_vocare_revoke_releases_never_destroys():
    coord = _coord()
    voc = VocareLifecycle(coord)
    voc.advoke("JANVS")
    grant = voc.invoke("REBIS")
    voc.evoke("call")
    out = voc.revoke(grant)
    assert out["state"] == "revoked" and out["witnesses"] == ["JANVS"]
    assert out["responses"] == 1 and coord.active_run is None
    assert vestigator_proof_check(coord.proof_log.entries).holds
    with pytest.raises(VocareRefusal):
        voc.evoke("call")  # terminal after revoke


def test_vocare_devoke_between_runs():
    voc = VocareLifecycle(_coord())
    voc.advoke("JANVS")
    voc.advoke("VISVS")
    assert voc.devoke("JANVS") == "JANVS"
    assert voc.witnesses == ["VISVS"] and voc.devoked == ["JANVS"]


# -- terminal board -------------------------------------------------------------

def test_terminal_board_lift_plus_fresh_order():
    coord = _coord()
    board = TerminalBoard(coord)
    rec = board.seat_terminal("TB-1", "a held seat",
                              lift="the named evidence arrives")
    assert rec["standing"] == "held"
    with pytest.raises(RebisRefusal) as exc:  # neither
        board.reopen("TB-1")
    _refusal(exc)
    with pytest.raises(RebisRefusal) as exc:  # lift only
        board.reopen("TB-1", lift_met="evidence arrived")
    assert "fresh order" in _refusal(exc).reasoning
    with pytest.raises(RebisRefusal) as exc:  # order only
        board.reopen("TB-1", fresh_order="founder: reopen TB-1")
    _refusal(exc)
    rec = board.reopen("TB-1", lift_met="evidence arrived",
                       fresh_order="founder: reopen TB-1")
    assert rec["standing"] == "reopened"
    assert board.board()["reopened"] == ["TB-1"]
    assert vestigator_proof_check(coord.proof_log.entries).holds
    # Replay: a fresh board over the same log stands where proof says.
    assert TerminalBoard(coord).board()["reopened"] == ["TB-1"]


def test_terminal_board_seating_and_close_law():
    board = TerminalBoard(_coord())
    with pytest.raises(RebisRefusal) as exc:  # no lift named
        board.seat_terminal("TB-2", "gateless", lift="")
    _refusal(exc)
    board.seat_terminal("TB-2", "held", lift="pen seats it")
    with pytest.raises(RebisRefusal):  # duplicate, never vanished
        board.seat_terminal("TB-2", "again", lift="pen seats it")
    with pytest.raises(RebisRefusal) as exc:  # close, no disposition
        board.close("TB-2", "")
    _refusal(exc)
    rec = board.close("TB-2", disposition="struck by founder pen")
    assert rec["standing"] == "closed"
    assert board.board()["closed"] == ["TB-2"]


def test_forged_terminal_reopen_caught_by_vestigator():
    coord = _coord()
    board = TerminalBoard(coord)
    board.seat_terminal("TB-3", "held", lift="evidence")
    # Honest hashes, illegal act: reopened with no lift/order.
    coord.proof_log.append("terminal_board", None, {
        "action": "reopened", "seat_id": "TB-3"})
    verdict = vestigator_proof_check(coord.proof_log.entries)
    assert not verdict.holds
    assert any("reopened without" in r for r in verdict.reasoning)


def test_forged_vocare_and_convergence_caught():
    coord = _coord()
    coord.proof_log.append("vocare_event", None, {
        "verb": "EVOKE", "stimulus": "x", "measure": "short"})
    assert not vestigator_proof_check(coord.proof_log.entries).holds
    coord2 = _coord()
    coord2.proof_log.append("convergence_event", None, {
        "round": 0, "mean": 0.5, "spread": 7.0,
        "standing": "converged"})
    assert not vestigator_proof_check(coord2.proof_log.entries).holds
    coord3 = _coord()
    coord3.proof_log.append("vocare_event", None, {
        "verb": "INVOKE", "authority": "REBIS",
        "proof_presented": False})
    assert not vestigator_proof_check(coord3.proof_log.entries).holds


# -- convergence loop -----------------------------------------------------------

def test_convergence_converges_and_stops_early():
    coord = _coord()
    report = run_convergence(
        [{"AUDITVS": 0.40, "VISVS": 0.90},
         {"AUDITVS": 0.55, "VISVS": 0.75},
         {"AUDITVS": 0.64, "VISVS": 0.66},
         {"AUDITVS": 0.65, "VISVS": 0.655},
         {"AUDITVS": 0.65, "VISVS": 0.65}],
        label="test", coordinator=coord)
    assert report["standing"] == "converged"
    assert report["rounds_run"] == 4
    assert report["rounds_not_run"] == 1  # counted, never vanished
    assert report["final"]["spread"] <= report["epsilon"]
    assert report["proof"]["vestigator_holds"]
    assert report["proof"]["janvs_in"] and report["proof"]["janvs_out"]
    assert coord.active_run is None


def test_convergence_not_converged_prints_coordinates():
    report = run_convergence(
        [[0.1, 0.9], [0.2, 0.95], [0.05, 0.99]],
        label="parting", coordinator=_coord())
    assert report["standing"] == "not_converged"
    assert report["rounds_run"] == 3
    assert report["final"]["spread"] == pytest.approx(0.94)
    assert report["rounds"][2]["standing"] == "diverging"


def test_convergence_cap_and_validation():
    loop = ConvergenceLoop(_coord(), epsilon=0.01, max_rounds=2)
    report = loop.run([[0.1, 0.9]] * 5, label="capped")
    assert report["rounds_run"] == 2 and report["rounds_not_run"] == 3
    with pytest.raises(ConvergenceRefusal) as exc:  # one voice
        run_convergence([[0.5]], coordinator=_coord())
    _refusal(exc)
    with pytest.raises(ConvergenceRefusal):  # off scale
        run_convergence([[0.5, 1.5]], coordinator=_coord())
    with pytest.raises(ConvergenceRefusal):  # bad epsilon
        ConvergenceLoop(_coord(), epsilon=0)
    with pytest.raises(ConvergenceRefusal):  # no rounds
        run_convergence([], coordinator=_coord())


def test_convergence_bad_round_leaves_no_proof():
    coord = _coord()
    with pytest.raises(ConvergenceRefusal):
        run_convergence([[0.4, 0.6], [0.5, 9.9]], coordinator=coord)
    assert len(coord.proof_log) == 0 and coord.active_run is None


# -- proprioception proposal ------------------------------------------------------

def test_proprioception_g_seated():
    p = proprioception_proposal()
    assert p["standing"].startswith("SEATED")
    assert CANDIDATE_NAMES["TACTVS"] == 85
    assert CANDIDATE_NAMES["TACTVS"] == CANDIDATE_NAMES["CONVOKE"]
    assert CANDIDATE_NAMES["PROPRIOCEPTIO"] == 175
    assert [o["id"] for o in OPTIONS] == list("ABCDEFGH")
    assert p["recommendation"].startswith("G")
    assert p["lift"] and p["channel_spec"]["falsifier"]
    # G seated beside the twins: roster 5 + 2 untouched, touch
    # still UNSEATED (office, not sixth sense).
    assert [s.name for s in ROSTER] == [
        "AUDITVS", "VISVS", "ODORATVS", "GVSTVS", "VOCALIS",
        "VESTIGATOR", "JANVS"]
    assert SENSE_TO_SEAT["touch"] is None
    office = seat_proprioception()
    reading = office.read(
        {"position": 0.9, "effort": 0.8, "contact": 1.0})
    assert reading["seat_id"] == "RSV-T3"
    assert reading["standing"] == "clear"
    zeroed = office.read(
        {"position": 0.0, "effort": 0.0, "contact": 0.0})
    assert zeroed["standing"] == "missed"
    assert zeroed["motor_gate_width"] == 0.0
    assert zeroed["drift"] == 0.9
    with pytest.raises(RebisRefusal) as exc:
        office.read({"position": 2.0, "effort": 0.5, "contact": 0.5})
    _refusal(exc)


# -- wiring -----------------------------------------------------------------------

def test_expansion_wiring():
    assert __version__ == "0.25.0"
    for kind in ("vocare_event", "terminal_board",
                 "convergence_event", "body_state"):
        assert kind in ENTRY_KINDS
    # One chain carries vocare + board + convergence entire.
    coord = _coord()
    voc = VocareLifecycle(coord)
    voc.advoke("JANVS")
    voc.invoke("REBIS")
    voc.convoke(["JANVS"])
    board = TerminalBoard(coord)
    board.seat_terminal("TB-9", "held", lift="pen")
    run_convergence([[0.5, 0.505]], label="one-chain",
                    coordinator=coord)
    verdict = vestigator_proof_check(coord.proof_log.entries)
    assert verdict.holds, verdict.reasoning
    # Proof log survives JSON round-trip (the .jsonl form).
    entries = [json.loads(json.dumps(e))
               for e in coord.proof_log.entries]
    assert vestigator_proof_check(entries).holds
