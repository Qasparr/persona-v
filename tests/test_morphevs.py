#!/usr/bin/env python3
# 93
# test_morphevs.py -- MORPHEVS RSV-T4 seated 2026-12-30, proof.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Method of Science, Aim of Religion
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
# MECHANISM: dream INFERENCE only, loot JVECES-gated incl. a twin,
# corroboration a new RECORD never a re-tag, VESTIGATOR replay
# catches forged dream_events however honest their hashes.
# DOCTRINE: a dream cannot prove a waking claim.
# 93 93/93 -- Love is the law, love under will.
import copy

import pytest

from persona_v.morphevs import (OFFICE, WEIGHINGS, GREEK_WEIGHINGS,
                                MorphevsOffice, seat_morphevs)
from persona_v.rebis import (ROSTER, RebisCoordinator, RebisRefusal,
                             vestigator_proof_check)


def _office():
    coord = RebisCoordinator()
    return coord, seat_morphevs(coord)


def test_weighings_and_office():
    assert WEIGHINGS["MORPHEVS"] == 116 == WEIGHINGS["RESONANTIA"]
    assert WEIGHINGS["MORPHEVS"] == WEIGHINGS["THRONVS"]
    assert WEIGHINGS["JVECES"] == 64 == WEIGHINGS["VOCARE"]
    assert WEIGHINGS["JUDGES"] == 66 == WEIGHINGS["JANVS"]
    assert WEIGHINGS["ISIS"] == 56 == WEIGHINGS["WILL"]
    assert WEIGHINGS["DREAM"] == 41 == WEIGHINGS["OZ"]
    assert GREEK_WEIGHINGS == {"Μορφεύς": 1315, "Ἶσις": 420}
    assert OFFICE["seat_id"] == "RSV-T4"
    assert [s.name for s in ROSTER] == [
        "AUDITVS", "VISVS", "ODORATVS", "GVSTVS", "VOCALIS",
        "VESTIGATOR", "JANVS"]  # roster 5+2 untouched


def test_dream_enters_inference_only():
    coord, office = _office()
    dream = office.record_dream("the throne by the strait")
    assert dream["tag"] == "INFERENCE"
    assert office.memoria.entries("INFERENCE")[0]["memoria_id"] \
        == dream["memoria_id"]
    for bad in ("RECORD", "PERCEPTION"):
        with pytest.raises(RebisRefusal) as exc:
            office.record_dream("dressed as waking", tag=bad)
        assert exc.value.lift  # gate carries its lift
    with pytest.raises(RebisRefusal):
        office.record_dream("   ")
    assert vestigator_proof_check(coord.proof_log.entries).holds


def test_loot_jveces_gate():
    coord, office = _office()
    dream = office.record_dream("booty counted twice")
    with pytest.raises(RebisRefusal):
        office.extract_loot("treasure", [])
    with pytest.raises(RebisRefusal):
        office.extract_loot("treasure", ["MORPHEVS"])  # self alone
    with pytest.raises(RebisRefusal):
        office.extract_loot("treasure", ["AUDITVS", "VISVS"])  # no twin
    with pytest.raises(RebisRefusal):
        office.extract_loot("treasure", ["NOBODY", "JANVS"])
    loot = office.extract_loot("REBVS 66 = JANVS 66",
                               ["VESTIGATOR", "JANVS"],
                               dream_id=dream["dream_id"])
    assert loot["booty"] == 77
    assert vestigator_proof_check(coord.proof_log.entries).holds


def test_corroboration_never_retags():
    coord, office = _office()
    dream = office.record_dream("a gate renamed by a leg")
    corr = office.corroborate(dream["dream_id"],
                              "waking count: REBVS 66 = JANVS 66",
                              ["VESTIGATOR"])
    assert corr["retagged"] is False
    assert corr["dream_tag"] == "INFERENCE"
    tags = {e["memoria_id"]: e["tag"]
            for e in office.memoria.entries()}
    assert tags[dream["memoria_id"]] == "INFERENCE"
    assert tags[corr["record_memoria_id"]] == "RECORD"
    with pytest.raises(RebisRefusal):
        office.corroborate(dream["dream_id"], "evidence", [])
    with pytest.raises(RebisRefusal):
        office.corroborate("DRM-9999", "evidence", ["JANVS"])
    assert vestigator_proof_check(coord.proof_log.entries).holds


def test_vestigator_replay_catches_forged_dream_event():
    coord, office = _office()
    office.record_dream("honest dream")
    entries = copy.deepcopy(coord.proof_log.entries)
    # Forge: re-chain a dream dressed as RECORD with honest hashes
    # via a fresh coordinator whose log we then tamper in payload
    # only -- chain breaks; and legality breaks on re-chained log.
    forged_coord = RebisCoordinator()
    forged_coord.proof_log.append("dream_event", None, {
        "action": "dream", "seat_id": "RSV-T4", "name": "MORPHEVS",
        "dream_id": "DRM-0001", "report": "dressed", "tag": "RECORD",
        "memoria_id": "MEM-0001"})
    verdict = vestigator_proof_check(forged_coord.proof_log.entries)
    assert not verdict.holds
    assert any("INFERENCE only" in r for r in verdict.reasoning)
    unjudged = RebisCoordinator()
    unjudged.proof_log.append("dream_event", None, {
        "action": "loot", "seat_id": "RSV-T4", "name": "MORPHEVS",
        "treasure": "plunder", "judges": ["MORPHEVS"]})
    assert not vestigator_proof_check(unjudged.proof_log.entries).holds
    assert vestigator_proof_check(entries).holds


def test_report_and_persistence():
    coord, office = _office()
    office.record_dream("first")
    again = MorphevsOffice(coord)
    assert len(again.dreams()) == 1  # rebuilt from proof chain
    rep = office.report()
    assert rep["office"]["seat_id"] == "RSV-T4"
    assert rep["roster_unchanged"] == [s.name for s in ROSTER]
    assert "Jung credited" in rep["jung_credit"]
