#!/usr/bin/env python3
# 93
# test_rebis_pen.py -- proof of REBIS pen seats 1-10 + hardware 20-22.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Classification: Enterprise - Educational - Research & Development
# Method of Science, Aim of Religion
# Date: XXIX day of December, Dies Martis, Sol in Capricorn,
#       Anno V:xii e.n. (2026 e.v.)
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# HYPOTHESIS: every seat law holds at the desk AND in VESTIGATOR
#   legality replay -- forged entries with honest hashes fail.
# METHOD:    assert each gate both ways: the lawful road passes,
#   the unlawful road refuses with reasoning/proof/lift.
# OBSERVATION/RESULT: this file passing is the observation.
#
# 93 93/93 -- Love is the law, love under will.

import hashlib
import io
import wave

import pytest
from fastapi.testclient import TestClient

from persona_v.api import app
from persona_v.evoke import evoke_report, render_evoke
from persona_v.rebis import (FOUNDER, JUNG_CREDIT, ProofLog,
                             RebisCoordinator, RebisRefusal, seat,
                             vestigator_proof_check)
from persona_v.rebis_hardware import (GvstvsChannel, HardwareChannel,
                                      OdoratvsChannel, RsvT3Channel,
                                      TactvsChannel, hardware_report)
from persona_v.rebis_pen import (MemoriaRegister, RatificationRecord,
                                 RsvT3Assignment, VocalisSeam,
                                 janvs_dual_face_gate, janvs_face,
                                 merge_auditvs_variant,
                                 pen_seats_report, qvbr_check,
                                 qvbr_reading_b, resolve_auditvs)
from persona_v.rebis_seats import seeded_coordinator
from persona_v.vocare import VocareLifecycle


def _refusal(excinfo):
    exc = excinfo.value
    assert exc.reasoning and exc.proof and exc.lift
    return exc


def _forge(coord, kind, payload, run_id=None):
    """Append with honest hashes; legality replay must still judge."""
    return coord.proof_log.append(kind, run_id, payload)


# -- Seat 1: ratification record ----------------------------------------------
def test_seat1_table_recorded_not_ratified():
    coord = seeded_coordinator(93)
    rat = RatificationRecord(coord)
    assert rat.ratification_claimed is False
    out = rat.record_table()
    assert out["standing"] == "decided_in_synergy_not_ratified"
    assert "NOT CLAIMED" in out["founder_ratification"]
    assert out["table"]["tier"] == "CONSTRUCTED"
    assert vestigator_proof_check(coord.proof_log.entries).holds
    with pytest.raises(RebisRefusal) as exc:
        rat.record_table()  # second recording forges a proof event
    _refusal(exc)


def test_seat1_desk_cannot_ratify_revise_strike():
    rat = RatificationRecord(seeded_coordinator(93))
    for act in (lambda: rat.ratify("REBIS"),
                lambda: rat.revise("desk", {"RSV-1": "x"}),
                lambda: rat.strike("JANVS", "grounds")):
        with pytest.raises(RebisRefusal) as exc:
            act()
        assert "verdict seat" in _refusal(exc).reasoning
    assert rat.ratification_claimed is False


def test_seat1_founder_acts_recorded_replayed():
    coord = seeded_coordinator(93)
    rat = RatificationRecord(coord)
    rat.record_table()
    out = rat.ratify(FOUNDER, note="ratified by pen")
    assert out["ratification_claimed"] is True
    out = rat.revise(FOUNDER, {"RSV-T2": "dual face confirmed"})
    assert out["standing"] == "revised" and out["revisions"]
    # Replay on a fresh record over the same chain.
    again = RatificationRecord(coord)
    assert again.standing == "revised" and again.revisions
    assert vestigator_proof_check(coord.proof_log.entries).holds


def test_seat1_strike_terminal_and_forgery_fails_replay():
    coord = seeded_coordinator(93)
    rat = RatificationRecord(coord)
    rat.strike(FOUNDER, "table struck entire")
    assert rat.standing == "struck"
    with pytest.raises(RebisRefusal):
        rat.ratify(FOUNDER)
    forged = seeded_coordinator(93)
    _forge(forged, "ratification_event",
           {"action": "ratified", "actor": "REBIS"})
    assert not vestigator_proof_check(forged.proof_log.entries).holds
    forged2 = seeded_coordinator(93)
    _forge(forged2, "ratification_event",
           {"action": "recorded", "tier": "CONSTRUCTED",
            "ratification_claimed": True})
    assert not vestigator_proof_check(forged2.proof_log.entries).holds


# -- Seat 2: JANVS dual face ----------------------------------------------------
def test_seat2_dual_faces():
    ingress, verdict = janvs_face("in"), janvs_face("out")
    assert (ingress["face"], ingress["sign"], ingress["trump"]) == \
        ("ingress", "Cancer", "Chariot VII")
    assert (verdict["face"], verdict["sign"], verdict["trump"]) == \
        ("verdict", "Libra", "Adjustment VIII")
    with pytest.raises(RebisRefusal) as exc:
        janvs_face("sideways")
    _refusal(exc)
    coord = seeded_coordinator(93)
    coord.start_run()
    coord.end_run()
    gate = janvs_dual_face_gate(
        "out", vestigator_proof_check(coord.proof_log.entries))
    assert gate["admitted"] and gate["sign"] == "Libra"
    spec = coord.personality_spec("JANVS")
    assert "Cancer/Chariot" in spec.taro_trait
    assert "Libra/Adjustment" in spec.taro_trait


# -- Seat 3: QVBR ---------------------------------------------------------------
def test_seat3_qvbr_reading_a_wired_b_not_seated():
    assert qvbr_check(128)["standing"] == "WIRED"
    assert qvbr_check(16)["bitrate_kbps"] == 16
    with pytest.raises(RebisRefusal) as exc:
        qvbr_check(100)  # off-ladder, nearest quanta named
    assert "96" in _refusal(exc).proof
    with pytest.raises(RebisRefusal):
        qvbr_check("fast")
    with pytest.raises(RebisRefusal) as exc:
        qvbr_reading_b(128)
    assert "NOT-SEATED" in _refusal(exc).reasoning
    with pytest.raises(RebisRefusal):
        qvbr_check(128, reading="B")


# -- Seat 4 + 20-22: hardware ---------------------------------------------------
def test_seat4_tactvs_85_unseated_honest():
    coord = seeded_coordinator(93)
    tactvs = TactvsChannel(coord)
    assert tactvs.spec["weight"] == 85
    assert "UNSEATED" in tactvs.spec["standing"]
    assert tactvs.read()["standing"] == "ABSENT"
    with pytest.raises(RebisRefusal) as exc:
        tactvs.claim_touch()
    assert "UNSEATED" in _refusal(exc).reasoning
    assert vestigator_proof_check(coord.proof_log.entries).holds


def test_hardware_absent_under_every_presentation():
    for cls in (OdoratvsChannel, GvstvsChannel, RsvT3Channel):
        coord = seeded_coordinator(93)
        channel = cls(coord)
        assert channel.read()["quality"] == "ABSENT"
        # No calibration: UNCALIBRATED -> ABSENT.
        out = channel.present_reading([0.1], sample_logged=True)
        assert out["quality"] == "UNCALIBRATED"
        assert out["standing"] == "ABSENT"
        assert out["sensor_claimed"] is False
        channel.register_calibration("CAL-1", channel.spec["calibration"])
        # Clean, calibrated, fresh: still PRESENTED, never SENSED.
        out = channel.present_reading([0.1], calibration_id="CAL-1",
                                      sample_logged=True)
        assert out["standing"] == "ABSENT"
        assert "never SENSED" in out["reason"]
        with pytest.raises(RebisRefusal):
            channel.seat_sensor()
        assert vestigator_proof_check(coord.proof_log.entries).holds


def test_hardware_tolerances_named():
    odor = OdoratvsChannel()
    odor.register_calibration("CAL-1", "clean-air zero + reference",
                              expires_t_logical=100.0)
    assert odor.present_reading(
        [1.0], "CAL-1", t_logical=0.0,
        now_t_logical=10.0)["quality"] == "STALE"  # >5 s
    assert odor.present_reading(
        [1.0], "CAL-1", drift_pct=25.0)["quality"] == "UNCALIBRATED"
    assert odor.present_reading(
        [1.0], "CAL-1", warm_up_complete=False)["quality"] == "ABSENT"
    assert odor.present_reading(
        [1.0], "CAL-1", now_t_logical=200.0)["quality"] == \
        "UNCALIBRATED"  # expired
    gvstvs = GvstvsChannel()
    gvstvs.register_calibration("CAL-1", "blank + two standards")
    with pytest.raises(RebisRefusal) as exc:
        gvstvs.present_reading([0.2], "CAL-1")  # sample unlogged
    assert "unlogged" in _refusal(exc).reasoning
    assert gvstvs.present_reading(
        [0.2], "CAL-1", sample_logged=True,
        rinsed=False)["quality"] == "ABSENT"
    rsv = RsvT3Channel()
    rsv.register_calibration("CAL-1", "rest-pose zero")
    assert rsv.present_reading(
        {}, "CAL-1", axes_quality={"imu": "STALE"})["quality"] == \
        "ABSENT"
    assert rsv.present_reading(
        {}, "CAL-1", imu_bias_ok=False)["quality"] == "UNCALIBRATED"
    report = hardware_report()
    assert report["sensor_claimed"] is False
    assert {c["seat"] for c in report["channels"]} == {20, 21, 22, 4}
    forged = seeded_coordinator(93)
    _forge(forged, "hardware_event",
           {"channel": "ODORATVS", "standing": "SENSED",
            "sensor_claimed": True, "quality": "OK"})
    assert not vestigator_proof_check(forged.proof_log.entries).holds


# -- Seat 5: VOCALIS seam ---------------------------------------------------------
def test_seat5_vocalis_seam_separately_named():
    coord = seeded_coordinator(93)
    seam = VocalisSeam(coord)
    heard = seam.hear("a voice")
    with pytest.raises(RebisRefusal) as exc:
        seam.direct_echo(heard["heard_id"])
    assert "never direct" in _refusal(exc).reasoning
    bridged = seam.rebis_bridge(heard["heard_id"])
    assert bridged["side"] == "REBIS-BRIDGE"
    assert bridged["direct_coupling"] is False
    # Aphonia lesson: either side zeroed, the other stands.
    seam.afferent_enabled = False
    with pytest.raises(RebisRefusal):
        seam.hear("unheard")
    assert seam.produce("still singing")["side"] == "VOCALIS-M"
    seam.afferent_enabled, seam.motor_enabled = True, False
    assert seam.hear("heard still")["side"] == "VOCALIS-A"
    with pytest.raises(RebisRefusal):
        seam.produce("silent")
    assert vestigator_proof_check(coord.proof_log.entries).holds
    forged = seeded_coordinator(93)
    _forge(forged, "vocalis_event",
           {"side": "VOCALIS-A", "direct_coupling": True})
    assert not vestigator_proof_check(forged.proof_log.entries).holds


# -- Seat 6: AUDITVS alias law ----------------------------------------------------
def test_seat6_auditvs_never_merged():
    charter = resolve_auditvs("AUDITVS")
    assert charter["weight"] == 96 and charter["seat_id"] == "RSV-1"
    variant = resolve_auditvs("AVDITVS")
    assert variant["weight"] == 97 and variant["merged"] is False
    assert variant["canonical"] is None
    with pytest.raises(RebisRefusal) as exc:
        merge_auditvs_variant()
    assert "never merged" in _refusal(exc).reasoning
    with pytest.raises(RebisRefusal):
        seat("AVDITVS")  # unchartered; resolver flags, seat refuses
    with pytest.raises(RebisRefusal):
        resolve_auditvs("AUDITUS")


# -- Seat 7: CONVOKE presence ------------------------------------------------------
def test_seat7_convoke_presence_mandatory():
    coord = seeded_coordinator(93)
    voc = VocareLifecycle(coord)
    voc.advoke("JANVS")
    voc.invoke("REBIS")
    voc.convoke(["JANVS", "REBIS"])
    assert voc.presence == "PRESENT"
    entry = [e for e in coord.proof_log.entries
             if e["payload"].get("verb") == "CONVOKE"][-1]
    assert entry["payload"]["presence"] == "PRESENT"
    assert vestigator_proof_check(coord.proof_log.entries).holds

    coord2 = seeded_coordinator(93)
    voc2 = VocareLifecycle(coord2)
    voc2.advoke("JANVS")
    voc2.invoke("REBIS")
    voc2.convoke(["JANVS"])  # authority unstated, not in assembly
    assert voc2.presence == "UNKNOWN"  # fails closed downstream

    coord3 = seeded_coordinator(93)
    voc3 = VocareLifecycle(coord3)
    voc3.advoke("JANVS")
    voc3.invoke("REBIS")
    with pytest.raises(RebisRefusal) as exc:
        voc3.convoke(["JANVS"], presence="PRESENT")  # contradiction
    _refusal(exc)
    voc3.convoke(["JANVS"], presence=False)
    assert voc3.presence == "ABSENT"

    forged = seeded_coordinator(93)
    _forge(forged, "vocare_event",
           {"verb": "CONVOKE", "assembly": ["JANVS"]})  # no presence
    assert not vestigator_proof_check(forged.proof_log.entries).holds


# -- Seat 8: RSV-T3 per-run assignment ----------------------------------------------
def test_seat8_rsvt3_per_run_between_runs_only():
    coord = seeded_coordinator(93)
    rsv = RsvT3Assignment(coord)
    assert rsv.current is None and rsv.report()["standing_assignment"] \
        is None
    rsv.assign_next_run("Feminine", lettering="I·S(F)")
    assert rsv.current is None  # pending until the run opens
    rsv.start_run()
    assert rsv.current["gender"] == "Feminine"
    with pytest.raises(RebisRefusal) as exc:
        rsv.assign_next_run("Masculine")  # mid-run
    _refusal(exc)
    ended = rsv.end_run()
    assert ended["expired"]["assignment"]["gender"] == "Feminine"
    assert rsv.current is None  # expired with the run
    with pytest.raises(RebisRefusal):
        rsv.set_standing("Feminine")
    assert vestigator_proof_check(coord.proof_log.entries).holds
    # Replay: assignment state survives reopening on the chain.
    assert RsvT3Assignment(coord).current is None
    forged = seeded_coordinator(93)
    _forge(forged, "rsvt3_assignment",
           {"action": "assigned", "gender": "Feminine",
            "standing_claimed": True})
    assert not vestigator_proof_check(forged.proof_log.entries).holds


# -- Seat 9: MEMORIA ------------------------------------------------------------------
def test_seat9_memoria_tags_gate_and_retag_law():
    coord = seeded_coordinator(93)
    memoria = MemoriaRegister(coord)
    assert memoria.owner == "VESTIGATOR"
    with pytest.raises(RebisRefusal) as exc:
        memoria.write(None, "untagged memory")
    _refusal(exc)
    with pytest.raises(RebisRefusal):
        memoria.write("DREAM", "off-register")
    perception = memoria.write("PERCEPTION", "tone heard now")
    inference = memoria.write("INFERENCE", "tone likely the gate")
    memoria.record_absence("GVSTVS", "no sensor seated")
    assert memoria.report()["counts"] == {
        "PERCEPTION": 1, "RECORD": 1, "INFERENCE": 1}
    with pytest.raises(RebisRefusal) as exc:
        memoria.retag(inference["memoria_id"], "RECORD")
    assert "never be re-tagged RECORD" in _refusal(exc).reasoning
    with pytest.raises(RebisRefusal):
        memoria.retag(perception["memoria_id"], "RECORD")
    assert vestigator_proof_check(coord.proof_log.entries).holds
    forged = seeded_coordinator(93)
    _forge(forged, "memoria_event",
           {"tag": "RECORD", "owner": "JANVS",
            "janvs_admitted": True, "text": "forged owner"})
    assert not vestigator_proof_check(forged.proof_log.entries).holds


# -- Seat 10: EVOKE ---------------------------------------------------------------------
def test_seat10_evoke_silence_without_opt_in_or_presence():
    for kwargs in ({}, {"opt_in": True},
                   {"opt_in": True, "presence": "UNKNOWN"},
                   {"opt_in": True, "presence": "ABSENT"},
                   {"presence": "PRESENT"}):
        out = render_evoke("probe", **kwargs)
        assert out["verdict"] == "REFUSED"
        assert out["wav_bytes"] == b"" and out["midi_bytes"] == b""
        assert out["reasoning"] and out["proof"] and out["lift"]


def test_seat10_evoke_deterministic_wav_midi():
    coord = seeded_coordinator(93)
    a = render_evoke("probe", opt_in=True, presence="PRESENT",
                     coordinator=coord)
    b = render_evoke("probe", opt_in=True,
                     presence={"presence": "PRESENT"})
    assert a["verdict"] == "SOUNDED"
    assert a["wav_bytes"] == b["wav_bytes"]  # deterministic bytes
    assert a["midi_bytes"] == b["midi_bytes"]
    assert a["measure"] == hashlib.sha256(a["wav_bytes"]).hexdigest()
    assert a["notes_midi"] == [58, 65, 70]
    assert a["duration_s"] == 1.35 and a["peak"] <= 0.5
    assert "NOT-SEATED" in a["ear_verdict"]  # no ear verdict claimed
    with wave.open(io.BytesIO(a["wav_bytes"]), "rb") as wav:
        assert wav.getframerate() == 44100
        assert wav.getnchannels() == 1
        assert wav.getnframes() == int(1.35 * 44100)
    assert a["midi_bytes"][:4] == b"MThd"
    assert b"MTrk" in a["midi_bytes"]
    assert vestigator_proof_check(coord.proof_log.entries).holds
    assert evoke_report()["opt_in_default"] is False
    forged = seeded_coordinator(93)
    _forge(forged, "evoke_event",
           {"verdict": "SOUNDED", "opt_in": False,
            "presence": "UNKNOWN", "measure": "0" * 64})
    assert not vestigator_proof_check(forged.proof_log.entries).holds


# -- Board + API + CLI surfaces -----------------------------------------------------------
def test_pen_board_and_jung_credit():
    report = pen_seats_report()
    assert [s["seat"] for s in report["seats"]] == list(range(1, 11))
    assert report["jung_credit"] == JUNG_CREDIT
    assert report["weighings"]["TACTVS"] == 85
    assert report["weighings"]["AUDITVS"] == 96
    assert report["weighings"]["AVDITVS"] == 97


def test_api_pen_hardware_evoke_surfaces():
    client = TestClient(app)
    assert client.get("/rebis/pen").status_code == 200
    rat = client.get("/rebis/ratification").json()
    assert rat["ratification_claimed"] is False
    assert client.get("/rebis/janvs/face/in").json()["sign"] == "Cancer"
    assert client.get("/rebis/janvs/face/out").json()["sign"] == "Libra"
    assert client.get("/rebis/qvbr",
                      params={"bitrate_kbps": 128}).status_code == 200
    assert client.get("/rebis/qvbr",
                      params={"bitrate_kbps": 100}).status_code == 422
    variant = client.get("/rebis/auditvs/AVDITVS").json()
    assert variant["weight"] == 97 and variant["merged"] is False
    written = client.post("/rebis/memoria", json={
        "tag": "INFERENCE", "text": "api inference"})
    assert written.status_code == 201
    assert client.post("/rebis/memoria", json={
        "text": "untagged"}).status_code == 422
    silent = client.post("/rebis/evoke", json={"event": "api"}).json()
    assert silent["verdict"] == "REFUSED"
    assert silent["wav_bytes_len"] == 0
    sounded = client.post("/rebis/evoke", json={
        "event": "api", "opt_in": True, "presence": "PRESENT"}).json()
    assert sounded["verdict"] == "SOUNDED"
    assert sounded["wav_bytes_len"] > 0
    hardware = client.get("/rebis/hardware").json()
    assert hardware["sensor_claimed"] is False
    boundary = client.get("/rebis/lair/boundary").json()
    assert boundary["excluded_devices"] == ["SM-S166V"]
