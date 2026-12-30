#!/usr/bin/env python3
# 93
# avf_virtual.py -- AVF virtual hardware for the REBIS unbuilt
# seats: ODORATVS (20), GVSTVS (21), RSV-T3 (22), TACTVS (4).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Classification: Enterprise - Educational - Research & Development
# Method of Science, Aim of Religion
# Date: XXX day of December, Dies Mercurii, Sol in Capricorn,
#       Anno V:xii e.n. (2026 e.v.)
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# EPIGRAPH: "Method of Science, Aim of Religion."
#
# HYPOTHESIS: AVF (Android Virtualization Framework) can seat the
#   DEVICE side of the unbuilt hardware seats -- a protected VM
#   guest, a custom payload, vsock crossings, shared lair -- and
#   this module can seat the virtual devices themselves (typed
#   frames, virtual calibration, deterministic synthetic / replay
#   / bridged sources, hash-chained attestation) so every
#   downstream consumer, gate, and proof path runs end to end
#   TODAY, chamber-side. What AVF cannot seat is TRANSDUCTION:
#   no hypervisor smells or tastes; a virtual frame is VIRTUAL,
#   never SENSED, and the literal channels (rebis_hardware.py)
#   still stand ABSENT when fed these frames -- proven in tests,
#   not merely promised in prose.
# METHOD:    Blooming Lotus Manifest -- probe the host (arch,
#   /dev/kvm), split the seats by coordinate (device / frame /
#   calibration / transduction / ratification), build every
#   buildable coordinate, reiterate until velocity 0, print the
#   terminal remainder with lifts. Inputs/Processes/Outputs/
#   Tolerances stated per device; a device that cannot state
#   them does not ship.
# OBSERVATION: tests/test_avf_virtual.py -- deterministic frames,
#   tamper breaks the chain, synthetic never promotes, excluded
#   device refuses, host probe honest on x86_64/no-KVM.
# RESULT:    below, in mechanism. Tier CONSTRUCTED, chamber-built.
#   Applicability: AVF guest on an ARM64 AVF-capable host or a
#   dedicated unlocked test unit; AVD emulator for the same frame
#   protocol; this VM (x86_64, no /dev/kvm) runs the bus and the
#   protocol, never the pVM. SM-S166V excluded, Knox unspent.
#
# MECHANISM: stdlib only. Logical time presented by the caller.
# DOCTRINE:  VIRTUAL is a standing, not a euphemism. Synthetic,
#   replayed, and bridged frames carry their source_kind in every
#   record; classification stays INFERENCE (MEMORIA seat 9);
#   nothing is tasted, smelled, touched, or embodied by code.
#
# Weighings (English ordinal, reasoning inline, 777 law):
#   VIRTIO 93 -- the guest device road weighs the Will's number;
#     correspondence tier, resonance never proof of intent.
#   AVF 29, VSOCK 70, VIRTUAL 103, CHAMBER 50, PAYLOAD 74,
#   GUEST 72, SENSOR 90 = QASPARR (the sensor seat weighs with
#   the founder's name; the seat is his to fill, not the desk's),
#   SYNTHETIC 123, REPLAY 77 = AXONEME (replay rides the mouth
#   bank), BLOOMING = LOTUS = MANIFEST = 87 (seated 2026-12-28).
#
# 93 93/93 -- Love is the law, love under will.

"""AVF virtual hardware bus: VIRTUAL frames, never SENSED.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
from typing import Optional

from .lair import EXCLUDED_DEVICES, avf_avd_boundary
from .rebis import JUNG_CREDIT, RebisRefusal
from .rebis_hardware import CHANNEL_SPECS, HardwareChannel


class AvfVirtualRefusal(RebisRefusal):
    """An AVF-virtual gate refusal: reasoning, proof, lift."""


def _refuse(reasoning: str, proof: str, lift: str):
    raise AvfVirtualRefusal(reasoning=reasoning, proof=proof,
                            lift=lift)


def _ordinal(word: str) -> int:
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


# -- The virtual devices -------------------------------------------------------
# MECHANISM: one virtual device per unbuilt literal channel. The
# vsock port is seated here (93xx: the Will's number as prefix,
# seat number as suffix -- reasoning inline, constructed).
# Vector widths mirror rebis_hardware CHANNEL_SPECS outputs.
VIRTUAL_DEVICES = {
    "ODORATVS": {
        "seat": 20, "vsock_port": 9320, "vector_width": 8,
        "unit": CHANNEL_SPECS["ODORATVS"]["unit"],
        "transduction": "NOT VIRTUALIZABLE -- no hypervisor "
                        "transduces vapor; frame is synthetic / "
                        "replay / bridged only",
        "inputs": "seed (synthetic) | recorded ratio vectors "
                  "(replay) | external array values presented "
                  "by a human/bridge (bridged)",
        "processes": "deterministic ratio-vector generation or "
                     "verbatim replay; virtual calibration "
                     "zero/scale; hash-chained frame attestation",
        "outputs": "VIRTUAL frame {vector, quality VIRTUAL-OK, "
                   "source_kind, calibration_id, chain hash}; "
                   "odor names forbidden, as seat 20 law",
        "tolerances": "stale >5 s => VIRTUAL-STALE; uncalibrated "
                      "=> refused; source_kind missing => refused",
        "lift": "physical VOC array in hand + calibration run + "
                "founder seating (seat 20 lift, unchanged)"},
    "GVSTVS": {
        "seat": 21, "vsock_port": 9321, "vector_width": 6,
        "unit": CHANNEL_SPECS["GVSTVS"]["unit"],
        "transduction": "NOT VIRTUALIZABLE -- nothing is tasted "
                        "by the machine; no ingestion, no safety "
                        "claim, ever (seat 21 law entire)",
        "inputs": "seed | recorded potential vectors | presented "
                  "electrode values with sample_logged (bridged)",
        "processes": "deterministic potential-vector generation "
                     "or replay; rinse/blank flags carried, "
                     "never assumed",
        "outputs": "VIRTUAL frame; taste words INFERENCE only",
        "tolerances": "sample unlogged => refused (bridged); "
                      "stale >5 s => VIRTUAL-STALE",
        "lift": "electrodes in hand + standards + founder "
                "seating; human protocol founder-only"},
    "RSV-T3": {
        "seat": 22, "vsock_port": 9322, "vector_width": 4,
        "unit": CHANNEL_SPECS["RSV-T3"]["unit"],
        "transduction": "PARTLY VIRTUALIZABLE -- AVD virtual "
                        "sensors (accel/gyro) and synthetic IMU "
                        "streams seat the frame road entire; a "
                        "body is still not sensed",
        "inputs": "seed | recorded body-state vectors | AVD "
                  "virtual-sensor / bridged IMU values",
        "processes": "orientation/load/temperature/stillness "
                     "vector; per-axis quality carried",
        "outputs": "VIRTUAL body_state frame, axes named",
        "tolerances": "axis stale >1 s => VIRTUAL-STALE axis; "
                      "no axis OK => frame ABSENT",
        "lift": "body/sensor in hand + rest-pose calibration + "
                "founder seating"},
    "TACTVS": {
        "seat": 4, "vsock_port": 9304, "vector_width": 16,
        "unit": CHANNEL_SPECS["TACTVS"]["unit"],
        "transduction": "PARTLY VIRTUALIZABLE -- a 4x4 virtual "
                        "pressure grid seats the frame road; "
                        "literal touch stays UNSEATED (seat 4)",
        "inputs": "seed | recorded pressure grids | presented "
                  "array values (bridged)",
        "processes": "deterministic pressure-grid generation or "
                     "replay; zero-load virtual blank",
        "outputs": "VIRTUAL pressure frame; 'touch' percept is "
                   "INFERENCE, never RECORD",
        "tolerances": "stale >1 s => VIRTUAL-STALE; uncalibrated "
                      "=> refused",
        "lift": "founder seats touch + array in hand + known-load "
                "calibration"},
}

SOURCE_KINDS = ("SYNTHETIC", "REPLAY", "BRIDGED-PRESENTED")
FRAME_VERSION = 1
GENESIS = "0" * 64


def _frame_hash(frame: dict) -> str:
    body = {k: v for k, v in frame.items() if k != "chain_hash"}
    blob = json.dumps(body, sort_keys=True,
                      separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


def _synthetic_vector(channel: str, seed: int, seq: int,
                      width: int) -> list:
    """Deterministic, seeded, honestly synthetic vector.

    MECHANISM: a sine lattice over (seed, seq, index) -- same
    inputs, same frame, byte-identical on every host; that
    determinism is the point (proof replay), and the SYNTHETIC
    label is the honesty. Ranges follow each channel's unit:
    ratios near 1, potentials in mV, body axes in [0,1],
    pressures >= 0.
    """
    out = []
    for i in range(width):
        x = math.sin(seed * 0.913 + seq * 0.371 + i * 1.717)
        y = math.cos(seed * 0.317 + seq * 0.113 + i * 0.731)
        v = 0.5 + 0.5 * x * y  # in [0,1]
        if channel == "ODORATVS":
            out.append(round(0.6 + 0.8 * v, 6))       # Rs/R0
        elif channel == "GVSTVS":
            out.append(round(-120.0 + 240.0 * v, 4))  # mV
        elif channel == "RSV-T3":
            out.append(round(v, 6))                   # axes [0,1]
        else:  # TACTVS
            out.append(round(9.8 * v * v, 6))         # pressure
    return out


class VirtualDevice:
    """One AVF virtual device: calibrated frames, VIRTUAL standing.

    MECHANISM: register a virtual calibration (zero/scale of the
    frame road -- explicitly NOT a physical calibration), then
    read frames from a named source_kind. Every frame is hash-
    chained to its predecessor; tamper breaks verify_chain().
    """

    def __init__(self, channel: str):
        if channel not in VIRTUAL_DEVICES:
            _refuse(f"channel {channel!r} has no virtual device",
                    f"virtual devices are {tuple(VIRTUAL_DEVICES)}",
                    "name ODORATVS, GVSTVS, RSV-T3, or TACTVS")
        self.channel = channel
        self.spec = VIRTUAL_DEVICES[channel]
        self._calibrations: dict[str, dict] = {}
        self._frames: list[dict] = []
        self._replay: list[list] = []

    def register_virtual_calibration(self, calibration_id: str,
                                     method: str) -> dict:
        if not calibration_id or not method:
            _refuse("virtual calibration unnamed or methodless",
                    "every frame names its calibration_id; a "
                    "virtual calibration calibrates the frame "
                    "road only, never a sensor",
                    "name calibration_id and method")
        rec = {"calibration_id": str(calibration_id),
               "method": str(method), "kind": "VIRTUAL",
               "standing": "VIRTUAL -- frame road calibrated; "
                           "no sensor seated or claimed"}
        self._calibrations[str(calibration_id)] = rec
        return {**rec, "jung_credit": JUNG_CREDIT}

    def load_replay(self, vectors: list) -> dict:
        width = self.spec["vector_width"]
        for v in vectors:
            if len(v) != width:
                _refuse(f"replay vector width {len(v)} != {width}",
                        f"{self.channel} unit: {self.spec['unit']}",
                        f"present {width}-wide recorded vectors")
        self._replay = [list(v) for v in vectors]
        return {"channel": self.channel,
                "replay_vectors": len(self._replay),
                "standing": "VIRTUAL (REPLAY)"}

    def read_frame(self, source_kind: str = "SYNTHETIC",
                   seed: int = 93, t_logical: float = 0.0,
                   calibration_id: Optional[str] = None,
                   presented: Optional[list] = None,
                   sample_logged: bool = False) -> dict:
        if source_kind not in SOURCE_KINDS:
            _refuse(f"source_kind {source_kind!r} not seated",
                    f"source kinds are {SOURCE_KINDS}; an "
                    f"unlabelled frame could wear a sensed coat",
                    "label SYNTHETIC, REPLAY, or BRIDGED-PRESENTED")
        if calibration_id is None or \
                str(calibration_id) not in self._calibrations:
            _refuse(f"{self.channel} virtual frame refused: "
                    f"calibration {calibration_id!r} unknown",
                    "calibration is mandatory and named (hardware "
                    "common law); virtual frames inherit it",
                    "register_virtual_calibration first")
        if self.channel == "GVSTVS" and \
                source_kind == "BRIDGED-PRESENTED" and \
                not sample_logged:
            _refuse("GVSTVS bridged frame refused: sample unlogged",
                    "seat 21: sample identity/presentation are "
                    "human acts, logged as such; no ingestion, "
                    "no safety claim, ever",
                    "log the sample, then present")
        seq = len(self._frames)
        width = self.spec["vector_width"]
        if source_kind == "SYNTHETIC":
            vector = _synthetic_vector(self.channel, seed, seq,
                                       width)
        elif source_kind == "REPLAY":
            if seq >= len(self._replay):
                _refuse("replay exhausted",
                        f"{len(self._replay)} vectors loaded, "
                        f"seq {seq} requested; replay never "
                        f"loops silently or invents a tail",
                        "load more recorded vectors or stop")
            vector = list(self._replay[seq])
        else:  # BRIDGED-PRESENTED
            if presented is None or len(presented) != width:
                _refuse("bridged frame needs a presented vector "
                        f"of width {width}",
                        f"{self.channel} unit: {self.spec['unit']}",
                        "present the external values entire")
            vector = list(presented)
        frame = {
            "frame_version": FRAME_VERSION,
            "channel": self.channel, "seat": self.spec["seat"],
            "vsock_port": self.spec["vsock_port"],
            "seq": seq, "t_logical": t_logical,
            "vector": vector, "unit": self.spec["unit"],
            "source_kind": source_kind,
            "calibration_id": str(calibration_id),
            "quality": "VIRTUAL-OK", "standing": "VIRTUAL",
            "sensed": False, "sensor_claimed": False,
            "prev_hash": (self._frames[-1]["chain_hash"]
                          if self._frames else GENESIS),
            "jung_credit": JUNG_CREDIT,
        }
        frame["chain_hash"] = _frame_hash(frame)
        self._frames.append(frame)
        return dict(frame)

    def verify_chain(self, frames: Optional[list] = None) -> dict:
        frames = self._frames if frames is None else frames
        prev = GENESIS
        for i, f in enumerate(frames):
            if f.get("prev_hash") != prev or \
                    f.get("chain_hash") != _frame_hash(f) or \
                    f.get("seq") != i:
                return {"channel": self.channel, "ok": False,
                        "broken_at_seq": i,
                        "reasoning": "hash chain broken: tamper, "
                                     "reorder, or resealed foreign "
                                     "frame -- VIRTUAL frames are "
                                     "attested or they are nothing"}
            prev = f["chain_hash"]
        return {"channel": self.channel, "ok": True,
                "frames": len(frames), "head": prev}

    def feed_literal_channel(self, frame: dict) -> dict:
        """Wire proof: a VIRTUAL frame fed downstream stands ABSENT.

        MECHANISM: the literal HardwareChannel is the court; even
        a clean, calibrated, attested virtual frame is PRESENTED,
        never SENSED. This is the seat where 'AVF built it' and
        'the sense occurred' part company, by construction.
        """
        ch = HardwareChannel(self.channel)
        ch.register_calibration(
            frame["calibration_id"],
            "virtual frame road (avf_virtual); not physical",
            witnessed_by="avf_virtual bus")
        checks = {}
        if self.channel == "GVSTVS":
            checks["sample_logged"] = True
            checks["rinsed"] = True
        if self.channel == "ODORATVS":
            checks["warm_up_complete"] = True
        if self.channel == "RSV-T3":
            checks["axes_quality"] = {"body": "OK"}
            checks["imu_bias_ok"] = True
        return ch.present_reading(
            frame["vector"], calibration_id=frame["calibration_id"],
            t_logical=frame["t_logical"],
            now_t_logical=frame["t_logical"], quality="OK",
            **checks)


class VirtualHardwareBus:
    """The four virtual devices on one vsock-seated bus."""

    def __init__(self):
        self.devices = {name: VirtualDevice(name)
                        for name in VIRTUAL_DEVICES}

    def report(self) -> dict:
        return {
            "bus": "AVF virtual hardware (vsock-seated)",
            "devices": {name: {**dev.spec,
                               "frames": len(dev._frames),
                               "chain": dev.verify_chain()}
                        for name, dev in self.devices.items()},
            "standing": "VIRTUAL -- device/frame/calibration "
                        "seats BUILT; transduction NOT seated; "
                        "literal channels stand ABSENT",
            "sensor_claimed": False, "sensed": False,
            "jung_credit": JUNG_CREDIT,
        }


# -- Host probe + AVF config ---------------------------------------------------
def host_probe(arch: Optional[str] = None,
               kvm_path: str = "/dev/kvm") -> dict:
    """Probe this host honestly: can it run an AVF pVM here?

    MECHANISM: AVF is ARM64 (pKVM); this desk VM is x86_64 with
    no /dev/kvm (measured 2026-12-28, re-measured at call time).
    The probe returns applicability seats, never a wish.
    """
    arch = arch or platform.machine()
    kvm = os.path.exists(kvm_path)
    arm64 = arch in ("aarch64", "arm64")
    return {
        "arch": arch, "kvm_present": kvm,
        "avf_pvm_here": bool(arm64 and kvm),
        "bus_and_protocol_here": True,
        "applicability": (
            "AVF pVM seat applicable on this host" if arm64 and kvm
            else "AVF pVM NOT applicable here (needs ARM64 + "
                 "pKVM/KVM); bus, protocol, payload source, and "
                 "AVD-road frames are applicable chamber-side; "
                 "pVM lift = ARM64 AVF-capable host or dedicated "
                 "unlocked test unit (B/E/M), founder's hand"),
        "excluded_devices": list(EXCLUDED_DEVICES),
        "knox": "unspent; no flash, no root, none requested",
        "jung_credit": JUNG_CREDIT,
    }


def avf_vm_config(device: Optional[str] = None,
                  protected: bool = True,
                  lair_path: Optional[str] = None) -> dict:
    """Generate the AVF VM configuration of record (data, not a VM).

    MECHANISM: mirrors the Android Virtualization Framework
    shape -- custom payload, vsock ports per virtual device,
    optional shared lair directory read-only -- as seated data
    the Android-side builder consumes. This module creates no
    VM and opens no socket; the excluded handset refuses first.
    """
    boundary = avf_avd_boundary(device)  # SM-S166V refuses here
    return {
        "framework": "Android Virtualization Framework (AVF)",
        "protected_vm": bool(protected),
        "payload": "rebis-avf-guest (custom payload; source "
                   "seated with the MAGVS strike)",
        "vsock": {"host_cid": 2,
                  "ports": {name: spec["vsock_port"]
                            for name, spec in
                            VIRTUAL_DEVICES.items()}},
        "shared_lair": ({"path": lair_path, "mode": "read-only",
                         "auto_exec": "never"}
                        if lair_path else None),
        "virtual_devices": list(VIRTUAL_DEVICES),
        "network": "none by default (chamber law)",
        "boundary": boundary,
        "standing": "config BUILT and wired to the bus ports; "
                    "pVM execution NOT claimed on this host",
        "jung_credit": JUNG_CREDIT,
    }


def blooming_lotus_pass(bus: Optional[VirtualHardwareBus] = None,
                        seed: int = 93) -> dict:
    """One Blooming Lotus reiteration over the unbuilt seats.

    MECHANISM: probe -> build every buildable coordinate ->
    verify -> seal; velocity counts seats newly built this pass.
    Pass 1 builds the four virtual devices end to end; a second
    pass on the same bus builds nothing new (velocity 0) and the
    terminal remainder prints with lifts -- convergence, honest.
    """
    bus = bus or VirtualHardwareBus()
    built = []
    for name, dev in bus.devices.items():
        if dev._frames:
            continue
        dev.register_virtual_calibration(
            f"virt-cal-{name.lower()}-001",
            "virtual zero/scale of the frame road")
        frame = dev.read_frame(
            "SYNTHETIC", seed=seed, t_logical=0.0,
            calibration_id=f"virt-cal-{name.lower()}-001")
        literal = dev.feed_literal_channel(frame)
        assert literal["standing"] == "ABSENT", literal
        assert dev.verify_chain()["ok"]
        built.append(name)
    return {
        "method": "Blooming Lotus Manifest (probe, coordinate-"
                  "split, build, verify, seal, reiterate)",
        "velocity": len(built), "built_this_pass": built,
        "host": host_probe(),
        "terminal_remainder": [
            {"seat": "transduction ODORATVS/GVSTVS",
             "standing": "NOT VIRTUALIZABLE",
             "lift": "physical array/electrodes in hand + "
                     "calibration + founder seating"},
            {"seat": "literal touch TACTVS / body RSV-T3",
             "standing": "frame road BUILT, literal UNSEATED",
             "lift": "founder seats + hardware in hand"},
            {"seat": "AVF pVM execution",
             "standing": "config + payload source BUILT, "
                         "execution NOT claimed here",
             "lift": "ARM64 AVF host / unlocked test unit"},
            {"seat": "ratification / EVOKE ear / GSI expansion",
             "standing": "pen/ear seats, untouched by AVF",
             "lift": "founder pen / ear"},
        ],
        "jung_credit": JUNG_CREDIT,
    }


def avf_virtual_report() -> dict:
    bus = VirtualHardwareBus()
    first = blooming_lotus_pass(bus)
    second = blooming_lotus_pass(bus)
    return {"first_pass": first, "second_pass_velocity":
            second["velocity"], "bus": bus.report(),
            "config": avf_vm_config(),
            "weighings": {w: _ordinal(w) for w in (
                "VIRTIO", "AVF", "VSOCK", "VIRTUAL", "CHAMBER",
                "PAYLOAD", "GUEST", "SENSOR", "SYNTHETIC",
                "REPLAY", "BLOOMING", "LOTUS", "MANIFEST")},
            "jung_credit": JUNG_CREDIT}
