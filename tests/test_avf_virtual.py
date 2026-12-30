#!/usr/bin/env python3
# 93
# test_avf_virtual.py -- AVF virtual hardware proof battery.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2. Method of Science, Aim of Religion.
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
# HYPOTHESIS: virtual devices build the frame road entire and
#   never promote VIRTUAL to SENSED. METHOD: determinism, chain
#   tamper, refusals, literal-channel feed, host probe, config.
# 93 93/93 -- Love is the law, love under will.
import copy
import unittest

from persona_v.avf_virtual import (
    VIRTUAL_DEVICES, AvfVirtualRefusal, VirtualDevice,
    VirtualHardwareBus, avf_virtual_report, avf_vm_config,
    blooming_lotus_pass, host_probe,
)


def _calibrated(channel):
    dev = VirtualDevice(channel)
    dev.register_virtual_calibration("cal-1", "virtual zero/scale")
    return dev


class TestAvfVirtual(unittest.TestCase):
    def test_four_devices_seated_with_ports(self):
        self.assertEqual(set(VIRTUAL_DEVICES),
                         {"ODORATVS", "GVSTVS", "RSV-T3", "TACTVS"})
        ports = [s["vsock_port"] for s in VIRTUAL_DEVICES.values()]
        self.assertEqual(len(set(ports)), 4)

    def test_synthetic_deterministic_and_virtual(self):
        a = _calibrated("ODORATVS").read_frame(
            seed=93, calibration_id="cal-1")
        b = _calibrated("ODORATVS").read_frame(
            seed=93, calibration_id="cal-1")
        self.assertEqual(a["vector"], b["vector"])
        self.assertEqual(a["chain_hash"], b["chain_hash"])
        self.assertEqual(a["standing"], "VIRTUAL")
        self.assertFalse(a["sensed"])
        self.assertFalse(a["sensor_claimed"])
        self.assertEqual(len(a["vector"]), 8)

    def test_uncalibrated_and_unlabelled_refuse(self):
        dev = VirtualDevice("TACTVS")
        with self.assertRaises(AvfVirtualRefusal):
            dev.read_frame(calibration_id="nope")
        dev.register_virtual_calibration("c", "m")
        with self.assertRaises(AvfVirtualRefusal):
            dev.read_frame(source_kind="SENSED", calibration_id="c")

    def test_replay_verbatim_and_exhaustion_refuses(self):
        dev = _calibrated("GVSTVS")
        dev.load_replay([[1.0] * 6, [2.0] * 6])
        f = dev.read_frame("REPLAY", calibration_id="cal-1")
        self.assertEqual(f["vector"], [1.0] * 6)
        dev.read_frame("REPLAY", calibration_id="cal-1")
        with self.assertRaises(AvfVirtualRefusal):
            dev.read_frame("REPLAY", calibration_id="cal-1")

    def test_gvstvs_bridged_unlogged_refuses(self):
        dev = _calibrated("GVSTVS")
        with self.assertRaises(AvfVirtualRefusal):
            dev.read_frame("BRIDGED-PRESENTED",
                           calibration_id="cal-1",
                           presented=[0.0] * 6)
        f = dev.read_frame("BRIDGED-PRESENTED",
                           calibration_id="cal-1",
                           presented=[0.0] * 6, sample_logged=True)
        self.assertEqual(f["standing"], "VIRTUAL")

    def test_chain_tamper_breaks(self):
        dev = _calibrated("RSV-T3")
        dev.read_frame(calibration_id="cal-1")
        dev.read_frame(calibration_id="cal-1", t_logical=0.5)
        self.assertTrue(dev.verify_chain()["ok"])
        forged = copy.deepcopy(dev._frames)
        forged[0]["vector"][0] = 0.999
        self.assertFalse(dev.verify_chain(forged)["ok"])

    def test_virtual_frame_downstream_stands_absent(self):
        for name in VIRTUAL_DEVICES:
            dev = _calibrated(name)
            frame = dev.read_frame(calibration_id="cal-1")
            literal = dev.feed_literal_channel(frame)
            self.assertEqual(literal["standing"], "ABSENT", name)
            self.assertFalse(literal["sensor_claimed"], name)

    def test_host_probe_honest(self):
        probe = host_probe(arch="x86_64", kvm_path="/nonexistent-kvm")
        self.assertFalse(probe["avf_pvm_here"])
        self.assertTrue(probe["bus_and_protocol_here"])
        self.assertIn("NOT applicable", probe["applicability"])

    def test_config_ports_match_bus_and_excluded_refuses(self):
        cfg = avf_vm_config(lair_path="/lair")
        for name, spec in VIRTUAL_DEVICES.items():
            self.assertEqual(cfg["vsock"]["ports"][name],
                             spec["vsock_port"])
        self.assertEqual(cfg["shared_lair"]["mode"], "read-only")
        with self.assertRaises(Exception):
            avf_vm_config(device="SM-S166V")

    def test_blooming_lotus_converges_velocity_zero(self):
        bus = VirtualHardwareBus()
        first = blooming_lotus_pass(bus)
        self.assertEqual(first["velocity"], 4)
        second = blooming_lotus_pass(bus)
        self.assertEqual(second["velocity"], 0)
        self.assertTrue(second["terminal_remainder"])

    def test_report_weighings(self):
        rep = avf_virtual_report()
        self.assertEqual(rep["weighings"]["VIRTIO"], 93)
        self.assertEqual(rep["weighings"]["BLOOMING"], 87)
        self.assertEqual(rep["second_pass_velocity"], 0)


if __name__ == "__main__":
    unittest.main()
