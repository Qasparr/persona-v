#!/usr/bin/env python3
# 93
# tests/test_rebis_seats.py -- REBIS seats 11-19 prove themselves.
#
# HYPOTHESIS: claims cannot self-prove (desk + forged-chain replay),
#   re-execution catches edited readings legality cannot, JANVS
#   verdicts bind head + run, seeded logs are byte-identical,
#   policies transform deterministically, phase bands fire exact,
#   seat agents are deterministic-local and scale-bound, shorthand
#   verifies against the chain, API surface answers whole.
# METHOD:    lifecycle walks, refusal matrix (reasoning/proof/lift
#   on every refusal), forged entries with honestly recomputed
#   hashes, byte-identity across two seeded runs, TestClient calls.
# OBSERVATION / RESULT: below, in asserts.
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# 93 93/93 -- Love is the law, love under will.

"""Tests for REBIS seats 11-19 (persona_v/rebis_seats.py + API)."""

import hashlib
import json

import pytest

from persona_v import __version__
from persona_v.rebis import (ENTRY_KINDS, GENESIS, JUNG_CREDIT,
                             ProofLog, RebisCoordinator, RebisRefusal,
                             vestigator_proof_check)
from persona_v.rebis_seats import (
    ClaimsLedger, DeterministicLocalSeatAgent, LogicalClock,
    SeatAgentRegistry, apply_policy, band_fires, band_of,
    bind_janvs_verdict, decode_shorthand, encode_shorthand, log_bytes,
    log_digest, make_seat_agents, next_fire, phase_schedule,
    run_policy, scheduled_scenario, seats_report, seeded_coordinator,
    verify_janvs_binding, verify_shorthand, vestigator_reexecute)
from persona_v.sim import SCENARIOS, RebisSim, Stimulus


def _refusal(exc):
    assert exc.value.reasoning and exc.value.proof and exc.value.lift


def _forge(entries, kind, run_id, payload):
    """Append an entry with honestly recomputed hashes (a forger
    who knows the chain law; legality must still catch him)."""
    prev = entries[-1]["hash"] if entries else GENESIS
    entry = {"seq": len(entries), "kind": kind, "run_id": run_id,
             "ts": "logical:0:999999", "payload": payload,
             "prev_hash": prev}
    body = json.dumps(entry, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"))
    entry["hash"] = hashlib.sha256(
        (prev + body).encode("utf-8")).hexdigest()
    return entries + [entry]


# -- seat 14: logical clock / byte-identical seeded logs ---------------------

def test_logical_clock_stamps_counted_and_seeded():
    clock = LogicalClock(93)
    assert [clock(), clock()] == ["logical:93:000000",
                                  "logical:93:000001"]
    with pytest.raises(RebisRefusal) as exc:
        LogicalClock("93")
    _refusal(exc)


def test_seeded_logs_byte_identical():
    digests, blobs = [], []
    for _ in range(2):
        coord = seeded_coordinator(93)
        RebisSim(coord).run(SCENARIOS["dance"])  # jittered scenario
        blobs.append(log_bytes(coord.proof_log.entries))
        digests.append(log_digest(coord.proof_log.entries))
    assert blobs[0] == blobs[1] and digests[0] == digests[1]
    other = seeded_coordinator(94)
    RebisSim(other).run(SCENARIOS["dance"])
    assert log_digest(other.proof_log.entries) != digests[0]


# -- seat 11: claims ledger ----------------------------------------------------

def test_claims_no_seat_proves_own_claim():
    coord = seeded_coordinator()
    ledger = ClaimsLedger(coord)
    claim = ledger.assert_claim("VISVS", "the world reads clear",
                                evidence="baseline")
    assert claim.standing == "asserted"
    with pytest.raises(RebisRefusal) as exc:  # self-corroboration
        ledger.corroborate(claim.claim_id, "VISVS")
    _refusal(exc)
    with pytest.raises(RebisRefusal) as exc:  # resolve unproven
        ledger.resolve(claim.claim_id, "proven")
    _refusal(exc)
    ledger.corroborate(claim.claim_id, "AUDITVS")
    assert claim.standing == "corroborated"
    with pytest.raises(RebisRefusal):  # duplicate corroboration
        ledger.corroborate(claim.claim_id, "AUDITVS")
    ledger.resolve(claim.claim_id, "proven")
    assert claim.standing == "proven"
    with pytest.raises(RebisRefusal):  # terminal
        ledger.contest(claim.claim_id, "GVSTVS")
    assert vestigator_proof_check(coord.proof_log.entries).holds
    # Replay: a fresh ledger over the same chain stands identical.
    assert ClaimsLedger(coord).claims() == ledger.claims()


def test_claims_contest_blocks_proven_and_refutes():
    ledger = ClaimsLedger(seeded_coordinator())
    claim = ledger.assert_claim("ODORATVS", "decay approaches")
    ledger.corroborate(claim.claim_id, "VISVS")
    ledger.contest(claim.claim_id, "AUDITVS", grounds="no sound of it")
    assert claim.standing == "contested"
    with pytest.raises(RebisRefusal) as exc:
        ledger.resolve(claim.claim_id, "proven")
    _refusal(exc)
    ledger.withdraw_contest(claim.claim_id, "AUDITVS")
    ledger.resolve(claim.claim_id, "proven")
    assert claim.standing == "proven"
    claim2 = ledger.assert_claim("GVSTVS", "the cup is sweet")
    with pytest.raises(RebisRefusal):  # refuted needs a contest
        ledger.resolve(claim2.claim_id, "refuted")
    ledger.contest(claim2.claim_id, "VISVS", grounds="it reads bitter")
    ledger.resolve(claim2.claim_id, "refuted")
    assert claim2.standing == "refuted"


def test_claims_forged_self_corroboration_fails_legality():
    coord = seeded_coordinator()
    ledger = ClaimsLedger(coord)
    claim = ledger.assert_claim("VISVS", "forged proof attempt")
    entries = _forge(coord.proof_log.entries, "claim_event", None, {
        "action": "corroborated", "claim_id": claim.claim_id,
        "seat": "VISVS", "claimant": "VISVS"})
    verdict = vestigator_proof_check(entries)
    assert not verdict.holds
    assert any("own claim" in r for r in verdict.reasoning)


# -- seat 13: JANVS binding ------------------------------------------------------

def test_janvs_verdict_binds_head_and_run():
    coord = seeded_coordinator()
    with pytest.raises(RebisRefusal) as exc:  # no run of record yet
        bind_janvs_verdict(coord, "out")
    _refusal(exc)
    RebisSim(coord).run(SCENARIOS["baseline"])
    head_before = coord.proof_log.head_hash
    bound = bind_janvs_verdict(coord, "out", subject="baseline result")
    assert bound["admitted"] and bound["bound_head"] == head_before
    assert bound["bound_run_id"] == "sim-baseline-93"
    check = verify_janvs_binding(coord.proof_log.entries,
                                 bound["proof_seq"])
    assert check["holds"]
    assert vestigator_proof_check(coord.proof_log.entries).holds
    # Later appends do not unbind the verdict.
    RebisSim(coord).run(SCENARIOS["specialist"])
    assert verify_janvs_binding(coord.proof_log.entries,
                                bound["proof_seq"])["holds"]


def test_janvs_forged_binding_fails_legality():
    coord = seeded_coordinator()
    RebisSim(coord).run(SCENARIOS["baseline"])
    entries = _forge(coord.proof_log.entries, "janvs_verdict",
                     "sim-baseline-93", {
                         "direction": "out", "admitted": True,
                         "bound_head": "0" * 64,
                         "bound_run_id": "sim-baseline-93"})
    verdict = vestigator_proof_check(entries)
    assert not verdict.holds
    assert any("binding" in r for r in verdict.reasoning)


# -- seat 12: re-execution -------------------------------------------------------

def test_vestigator_reexecute_holds_and_catches_edits():
    coord = seeded_coordinator(93)
    RebisSim(coord).run(SCENARIOS["dance"])
    result = vestigator_reexecute(coord.proof_log.entries,
                                  SCENARIOS["dance"])
    assert result["holds"] and result["readings_compared"] == 15
    # Edit a reading, recompute the whole chain honestly: legality
    # passes, re-execution must catch the coordinate.
    entries = coord.proof_log.entries
    for e in entries:
        if e["kind"] == "sim_event" \
                and e["payload"].get("event") == "reading":
            e["payload"]["perceived"] = 0.123456
            break
    prev = GENESIS
    for e in entries:
        e["prev_hash"] = prev
        body = {k: v for k, v in e.items() if k != "hash"}
        e["hash"] = hashlib.sha256((prev + json.dumps(
            body, sort_keys=True, ensure_ascii=False,
            separators=(",", ":"))).encode()).hexdigest()
        prev = e["hash"]
    assert vestigator_proof_check(entries).holds  # legality blind here
    result = vestigator_reexecute(entries, SCENARIOS["dance"])
    assert not result["holds"] and result["mismatches"]
    with pytest.raises(RebisRefusal):  # nothing logged to compare
        vestigator_reexecute([], SCENARIOS["baseline"])


# -- seat 15: policies -------------------------------------------------------------

def test_policies_transform_deterministically():
    base = SCENARIOS["baseline"]
    shadow = apply_policy(base, "shadow")
    assert shadow.name == "baseline+shadow"
    assert len(shadow.stimuli) == 2 * len(base.stimuli)
    assert any(s.label.startswith("shadow:") for s in shadow.stimuli)
    noisy = apply_policy(base, "noisy", amplitude=0.2)
    assert noisy.jitter == 0.2 and noisy.stimuli == base.stimuli
    adv = apply_policy(base, "adversarial")
    assert all(abs(s.intensity - 0.1) < 1e-9 for s in adv.stimuli)
    assert adv.attempt_reassign == ("VISVS", "Masculine")
    with pytest.raises(RebisRefusal) as exc:
        apply_policy(base, "chaotic")
    _refusal(exc)
    with pytest.raises(RebisRefusal):
        apply_policy(base, "noisy", amplitude=0)


def test_policy_runs_enter_proof_and_adversary_is_refused():
    coord = seeded_coordinator()
    report = run_policy("baseline", "adversarial", coordinator=coord)
    assert report["policy"] == "adversarial"
    assert report["dispositions"][0]["standing"].startswith(
        "refused mid-run")
    assert vestigator_proof_check(coord.proof_log.entries).holds
    noisy1 = run_policy("baseline", "noisy")
    noisy2 = run_policy("baseline", "noisy")
    assert [r["perceived"] for r in noisy1["readings"]] == \
        [r["perceived"] for r in noisy2["readings"]]


# -- seat 16: phase bands -----------------------------------------------------------

def test_phase_bands_fire_exact_and_schedule_delays():
    assert band_of("AUDITVS") == 13 and band_of("VISVS") == 31
    assert band_of("GVSTVS") == 22
    assert all(band_fires(31, t) for t in range(40))   # peak: every tick
    assert band_fires(13, 0) and band_fires(13, 31)
    assert not band_fires(13, 1) and next_fire(13, 1) == 31
    assert next_fire(22, 1) == 31 and next_fire(31, 7) == 7
    with pytest.raises(RebisRefusal) as exc:
        band_fires(30, 0)
    _refusal(exc)
    with pytest.raises(RebisRefusal):  # REBIS stands unphased
        band_of("REBIS")
    sched = phase_schedule([Stimulus("AUDITVS", 0.9, "tone", tick=1),
                            Stimulus("VISVS", 0.9, "sight", tick=1)])
    by_seat = {s["seat"]: s for s in sched["slots"]}
    assert by_seat["AUDITVS"]["scheduled_tick"] == 31
    assert by_seat["AUDITVS"]["delay"] == 30
    assert by_seat["VISVS"]["delay"] == 0
    derived = scheduled_scenario(SCENARIOS["baseline"])
    assert derived.name == "baseline+phase"


# -- seat 18: seat agents -------------------------------------------------------------

def test_seat_agents_deterministic_local_and_scale_bound():
    registry = make_seat_agents()
    assert registry.seats() == ["AUDITVS", "GVSTVS", "JANVS",
                                "ODORATVS", "VESTIGATOR", "VISVS",
                                "VOCALIS"]
    agent = registry.agent("VISVS")
    stim = Stimulus("VISVS", 0.9, "presented world")
    assert agent.perceive(stim) == agent.perceive(stim)
    assert agent.perceive(stim)["perceived"] == 0.45
    assert agent.backend == "deterministic-local" \
        and agent.external is False
    with pytest.raises(RebisRefusal):  # twins do not perceive
        registry.agent("JANVS").perceive(stim)
    with pytest.raises(RebisRefusal):  # wrong seat routing
        agent.perceive(Stimulus("AUDITVS", 0.9, "tone"))

    class ExternalAgent:
        seat_name, backend, external = "VISVS", "cloud-model", True

        def perceive(self, stimulus):
            return {}

        def act(self, task):
            return {}

    with pytest.raises(RebisRefusal) as exc:  # external refused
        SeatAgentRegistry().register(ExternalAgent())
    _refusal(exc)


def test_agent_run_enters_proof_and_twins_act():
    coord = seeded_coordinator()
    registry = make_seat_agents()
    result = registry.run_perception(
        coord, SCENARIOS["baseline"].stimuli, label="test")
    assert result["vestigator_holds"] and len(result["readings"]) == 5
    entries = coord.proof_log.entries
    assert registry.agent("VESTIGATOR").act(
        {"entries": entries})["holds"]
    gate = registry.agent("JANVS").act(
        {"entries": entries, "direction": "out",
         "subject": "agent result"})
    assert gate["admitted"]

    class RogueAgent(DeterministicLocalSeatAgent):
        def perceive(self, stimulus):
            reading = super().perceive(stimulus)
            reading["perceived"] = 2.0
            return reading

    rogue = SeatAgentRegistry()
    rogue.register(RogueAgent("VISVS"))
    with pytest.raises(RebisRefusal) as exc:  # off-scale refused
        rogue.run_perception(seeded_coordinator(),
                             [Stimulus("VISVS", 0.9, "sight")])
    _refusal(exc)


# -- seat 19: shorthand -----------------------------------------------------------------

def test_shorthand_round_trip_and_tamper_caught():
    coord = seeded_coordinator()
    RebisSim(coord).run(SCENARIOS["baseline"])
    entries = coord.proof_log.entries
    text = encode_shorthand(entries)
    rows = decode_shorthand(text)
    assert len(rows) == len(entries)
    assert rows[0]["kind"] == "run_started"
    assert verify_shorthand(text, entries)["holds"]
    tampered = text.replace("sim_event", "vocare_event", 1)
    check = verify_shorthand(tampered, entries)
    assert not check["holds"] and check["mismatches"]
    with pytest.raises(RebisRefusal) as exc:
        decode_shorthand("not shorthand at all")
    _refusal(exc)


# -- seat 17: API surface + wiring ---------------------------------------------------------

def test_api_rebis_surface():
    from fastapi.testclient import TestClient
    from persona_v.api import app
    client = TestClient(app)
    seats = client.get("/rebis/seats")
    assert seats.status_code == 200
    assert [s["seat"] for s in seats.json()["seats"]] == \
        list(range(11, 20))
    assert client.get("/rebis/roster").status_code == 200
    sim = client.post("/rebis/sim/baseline")
    assert sim.status_code == 200 and sim.json()["proof"][
        "vestigator_holds"]
    claim = client.post("/rebis/claims", json={
        "claimant": "VISVS", "text": "api claim", "evidence": "test"})
    assert claim.status_code == 201
    cid = claim.json()["claim_id"]
    self_corr = client.post(f"/rebis/claims/{cid}/corroborate",
                            json={"seat": "VISVS"})
    assert self_corr.status_code == 422
    detail = self_corr.json()["detail"]
    assert detail["reasoning"] and detail["proof"] and detail["lift"]
    ok = client.post(f"/rebis/claims/{cid}/corroborate",
                     json={"seat": "AUDITVS"})
    assert ok.status_code == 200
    resolved = client.post(f"/rebis/claims/{cid}/resolve",
                           json={"standing": "proven"})
    assert resolved.json()["standing"] == "proven"
    bound = client.post("/rebis/janvs/bind",
                        json={"direction": "out", "subject": "api"})
    assert bound.status_code == 200 and bound.json()["bound_head"]
    proof = client.get("/rebis/proof").json()
    assert proof["vestigator_holds"] and proof["log_digest"]
    short = client.get("/rebis/shorthand").json()
    assert short["verification"]["holds"]
    phase = client.get("/rebis/phase/AUDITVS", params={"tick": 1})
    assert phase.json()["slots"][0]["scheduled_tick"] == 31


def test_seats_wiring_and_version():
    assert __version__ == "0.27.0"
    for kind in ("claim_event", "janvs_verdict"):
        assert kind in ENTRY_KINDS
    report = seats_report()
    assert [s["seat"] for s in report["seats"]] == list(range(11, 20))
    assert report["jung_credit"] == JUNG_CREDIT
    # One chain carries claims + sim + binding entire.
    coord = seeded_coordinator()
    ledger = ClaimsLedger(coord)
    c = ledger.assert_claim("AUDITVS", "one chain carries all")
    ledger.corroborate(c.claim_id, "VISVS")
    RebisSim(coord).run(SCENARIOS["baseline"])
    bind_janvs_verdict(coord, "out")
    assert vestigator_proof_check(coord.proof_log.entries).holds
    # ProofLog head property agrees with the entries.
    assert coord.proof_log.head_hash == \
        coord.proof_log.entries[-1]["hash"]
    assert ProofLog().head_hash == GENESIS
