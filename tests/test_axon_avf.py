#!/usr/bin/env python3
# 93
# test_axon_avf.py -- AVF VM working concept AXON x BTRUFD, proof.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Method of Science, Aim of Religion
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
# MECHANISM: guest boots separated, threshold/hysteresis measured,
# COOL snapshot, SCAN syndrome payload-free, CARRY dry-run gated,
# tamper breaks chains, excluded handset refuses definition.
# DOCTRINE: VIRTUAL standing entire; no cell switched, no mount.
# 93 93/93 -- Love is the law, love under will.
import copy

import pytest

from persona_v.axon_avf import (AVF_DEFINITION_MAPPING, WEIGHINGS,
                                AxonGuest, AxonVmConcept,
                                axon_avf_definition,
                                axon_avf_report)
from persona_v.rebis import RebisRefusal


def test_weighings_and_mapping():
    assert WEIGHINGS["AXON"] == 54 == WEIGHINGS["VOICE"]
    assert WEIGHINGS["TRISTATE"] == 112 == WEIGHINGS["SNAPSHOT"]
    assert WEIGHINGS["CONCEPT"] == 76 == WEIGHINGS["MAPPING"]
    assert WEIGHINGS["BTRUFD"] == 71 == WEIGHINGS["HANDSHAKE"]
    assert WEIGHINGS["MOMENTVM"] == WEIGHINGS["MOMENTUM"] + 1
    assert WEIGHINGS["ENTROPY"] == WEIGHINGS["SYNDROME"] == 113
    seats = [m["axon_seat"] for m in AVF_DEFINITION_MAPPING]
    assert any("COOL" in s for s in seats)
    assert any("SCAN" in s for s in seats)
    assert any("CARRY" in s for s in seats)
    # physical seat printed NOT-SEATED, never faked
    assert any("NOT-SEATED" in m["standing"]
               for m in AVF_DEFINITION_MAPPING)


def test_guest_threshold_hysteresis_mirror():
    g = AxonGuest()
    g.handle("BOOT")
    assert g.handle("IMPULSE", impulse=0.25)["result"]["seat"] == 0
    seated = g.handle("IMPULSE", impulse=0.8)["result"]
    assert seated["seat"] == 1 and seated["operator"] == "CARRY"
    assert seated["transmission"] > 0.9
    weak = g.handle("DRIVE", drive=0.12)["result"]
    assert weak["seat"] == 1  # hysteresis: pocket remembers
    g2 = AxonGuest()
    g2.handle("BOOT")
    assert g2.handle("IMPULSE", impulse=-0.8)["result"]["seat"] == -1
    assert g.verify_chain()["ok"]


def test_cool_scan_carry_and_refusals():
    g = AxonGuest()
    with pytest.raises(RebisRefusal):
        g.handle("SCAN")  # attestation precedes operation
    g.handle("BOOT")
    g.handle("IMPULSE", impulse=0.8)
    snap = g.handle("SNAPSHOT")["result"]
    assert snap["generation"] == 1 and "COOL" in snap["standing"]
    scan = g.handle("SCAN")["result"]
    assert scan["payload"] is None and scan["chain_ok"]
    assert "payload_hash" not in scan
    with pytest.raises(RebisRefusal) as exc:
        g.handle("CARRY_ROLLBACK", generation=1, consent=False)
    assert exc.value.lift
    with pytest.raises(RebisRefusal):
        g.handle("CARRY_ROLLBACK", generation=9, consent=True)
    carry = g.handle("CARRY_ROLLBACK", generation=1,
                     consent=True)["result"]
    assert carry["executed"] is False  # dry-run, nothing executed
    with pytest.raises(RebisRefusal):
        g.handle("MOUNT_REAL")


def test_tamper_breaks_chains():
    g = AxonGuest()
    g.handle("BOOT")
    g.handle("SNAPSHOT")
    forged = copy.deepcopy(g.frames)
    forged[1]["result"]["generation"] = 99
    assert not g.verify_chain(forged)["ok"]
    gens = copy.deepcopy(g.btrufd.generations)
    gens[0]["seat"] = -1
    assert not g.btrufd.verify(gens)["ok"]


def test_vm_concept_runs_separated_process():
    vm = AxonVmConcept()
    try:
        boot = vm.op("BOOT")["result"]
        assert boot["payload"] == "axon-avf-guest"
        assert vm.op("IMPULSE", impulse=0.8)["result"]["seat"] == 1
        vm.op("SNAPSHOT")
        scan = vm.op("SCAN")["result"]
        assert scan["payload"] is None
        refused = vm.op("CARRY_ROLLBACK", generation=1,
                        consent=False)
        assert refused["refused"] and refused["lift"]
        carry = vm.op("CARRY_ROLLBACK", generation=1,
                      consent=True)["result"]
        assert carry["executed"] is False
        status = vm.op("STATUS")["result"]
        assert status["chain"]["ok"]
    finally:
        vm.close()
    assert vm.proc.returncode == 0


def test_definition_and_excluded_handset():
    d = axon_avf_definition()
    assert d["vsock"]["ports"]["AXON-TRISTATE"] == 9354
    assert d["protected_vm"] is True
    assert "NOT claimed" in d["standing"]
    with pytest.raises(RebisRefusal):
        axon_avf_definition(device="SM-S166V")


def test_report_end_to_end():
    rep = axon_avf_report()
    assert rep["impulse_hold_centre"]["seat"] == 0
    assert rep["impulse_seats_carry"]["seat"] == 1
    assert rep["scan_syndrome"]["payload"] is None
    assert rep["rollback_without_consent"]["refused"]
    assert rep["rollback_dry_run"]["executed"] is False
    assert rep["status"]["chain"]["ok"]


def test_firmware_device_simulation():
    from persona_v.axon_avf import (AxonDeviceSimulation,
                                    firmware_simulation_report)
    rep = firmware_simulation_report()
    assert rep["weighings"]["FIRMWARE"] == 93
    assert rep["weighings"]["FIRMWARE"] == rep["weighings"]["VIRTIO"]
    assert rep["weighings"]["DRIVER"] == rep["weighings"]["CONCEPT"]
    assert rep["impulse_seats_carry"]["seat"] == 1
    assert rep["scan_syndrome"]["payload"] is None
    assert "THRESHOLD_CROSSED" in rep["irq"]["irq_latched"]
    assert "GENERATION_SEALED" in rep["irq"]["irq_latched"]
    assert rep["rollback_dry_run"]["executed"] is False
    sim = AxonDeviceSimulation()
    with pytest.raises(RebisRefusal) as exc:
        sim.write("DMA", 1)  # no payload path, by construction
    assert exc.value.lift
    with pytest.raises(RebisRefusal):
        sim.write("NOPE", 1)
    assert sim.read("IRQ_STATUS")["irq_latched"] == []
