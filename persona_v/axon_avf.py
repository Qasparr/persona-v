#!/usr/bin/env python3
# 93
# axon_avf.py -- AVF VM working concept: AXON tristate x BTRUFD.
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
# EPIGRAPH: "Right but a VM working concept is better than nothing"
#   -- founder order, 2026-12-30 13:42 EST, after the AXON court
#   parted at the device seat.
#
# HYPOTHESIS: the AXON tristate x BTRUFD marriage, parted as a
#   physical device, seats entire as an AVF VM working concept:
#   a protected-VM guest payload owns the tristate director
#   (-1 COOL / 0 SCAN / +1 CARRY) and the BTRUFD generations;
#   the host crosses only by framed, hash-chained vsock ops;
#   SCAN returns syndrome, never payload; rollback is attested
#   dry-run. The concept RUNS today chamber-side as a separated
#   guest process over the vsock-mapped transport, so boot,
#   attestation, threshold, hysteresis, snapshot, scan, and
#   rollback are measured end to end at the VM seat -- while
#   the physical liquid-crystal cell and the real BTRFS mount
#   remain honestly unseated, named with lifts, never claimed.
# METHOD:    Blooming Lotus Manifest -- probe host, split seats
#   by coordinate (definition mapping / guest payload / transport
#   / director / generations / transduction / mount), build
#   every buildable coordinate, reiterate, print remainder.
# OBSERVATION: tests/test_axon_avf.py -- guest boots in its own
#   process, impulse 0.25 holds centre, 0.8 seats +1, weak drive
#   retains the seat (hysteresis), COOL snapshots a generation,
#   SCAN syndrome carries no payload, CARRY rollback dry-run
#   attested, tamper breaks the chain, excluded handset refuses.
# RESULT:    below, in mechanism. Tier CONSTRUCTED, chamber-built.
#   Applicability: pVM execution needs ARM64 AVF host or
#   dedicated unlocked test unit; this desk VM (x86_64, no
#   /dev/kvm) runs the guest payload as a separated process over
#   the same frame protocol the vsock seat carries. SM-S166V
#   excluded, Knox unspent, no flash, no root, no real mount.
#
# MECHANISM: stdlib only. Logical time presented by the caller.
# DOCTRINE:  VIRTUAL is a standing, not a euphemism. The guest
#   director is a model seat; no liquid crystal is switched, no
#   filesystem is mounted, by this code. What is proven is the
#   VM definition mapping and the operator protocol entire.
#
# Weighings (English ordinal, reasoning inline, 777 law):
#   AXON 54 = VOICE 54 -- the operator weighs with the voice.
#   TRISTATE 112 = SNAPSHOT 112 -- three seats, snapshot, one.
#   BTRUFD 71 = HANDSHAKE 71 -- duty multiplied, byte-exact,
#     expansion NOT-SEATED, founder pen.
#   CONCEPT 76 = MAPPING 76 -- the working concept IS the new
#     AVF definition mapping; the order weighed itself.
#   WORKING 97. VIRTUAL 103. GUEST 72. CHAMBER 50. VSOCK 70.
#   VIRTIO 93 -- guest device road, the Will's number.
#   COOL 45 = GPV 45. SCAN 37 = SEAL 37. CARRY 65 = METHOD 65.
#   MOMENTVM 115 = MOMENTUM 114 + 1, the V leg.
#   ENTROPY 113 = SYNERGY 113 = SYNDROME 113 -- return leg.
#   PROTOCOL 114 = SOVEREIGN 114. WEDDING 66 = JANVS 66.
#   Correspondence tier; resonance never proof of intent.
#
# 93 93/93 -- Love is the law, love under will.

"""AXON tristate x BTRUFD as an AVF VM working concept.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import hashlib
import json
import math
import subprocess
import sys
from typing import Optional

from .avf_virtual import host_probe
from .lair import EXCLUDED_DEVICES, avf_avd_boundary
from .rebis import JUNG_CREDIT, RebisRefusal


class AxonAvfRefusal(RebisRefusal):
    """An AXON-AVF gate refusal: reasoning, proof, lift."""


def _refuse(reasoning: str, proof: str, lift: str):
    raise AxonAvfRefusal(reasoning=reasoning, proof=proof,
                         lift=lift)


def _ordinal(word: str) -> int:
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


WEIGHINGS = {w: _ordinal(w) for w in (
    "AXON", "VOICE", "TRISTATE", "SNAPSHOT", "BTRUFD",
    "HANDSHAKE", "CONCEPT", "MAPPING", "WORKING", "VIRTUAL",
    "GUEST", "CHAMBER", "VSOCK", "VIRTIO", "COOL", "GPV",
    "SCAN", "SEAL", "CARRY", "METHOD", "MOMENTVM", "MOMENTUM",
    "ENTROPY", "SYNERGY", "SYNDROME", "PROTOCOL", "SOVEREIGN",
    "WEDDING", "JANVS", "MARRY", "UNIFY", "LIQVID", "BACKFLOW",
    "THRESHOLD", "QVANTVM", "HYSTERESIS", "DIRECTOR", "POCKET",
    "SECRET", "LILITH", "ROLLBACK", "FLAGPOLE", "MANIFEST",
    "BLOOMING", "PAYLOAD")}

# -- The AVF definition mapping -------------------------------------------
# MECHANISM: every AXON/BTRUFD seat named onto an AVF seat, so the
# parted device court gains a definition the hypervisor can carry.
# vsock port 9354: 93 prefix (Will) + 54 (AXON) -- reasoning inline.
AXON_DEVICE = {
    "name": "AXON-TRISTATE",
    "vsock_port": 9354,
    "operator": {-1: "COOL", 0: "SCAN", 1: "CARRY"},
    "inputs": "framed host ops over vsock: IMPULSE / DRIVE "
              "(MOMENTVM paid in), SNAPSHOT (COOL), SCAN, "
              "CARRY_ROLLBACK with consent seat named",
    "processes": "guest-owned tristate director integration; "
                 "BTRUFD generation manifest hash-chain; "
                 "syndrome-only return leg; attested dry-run "
                 "rollback gate",
    "outputs": "hash-chained VIRTUAL frames {seat, x, "
               "transmission, syndrome | generation | dry-run "
               "attestation}; payload never on the return leg",
    "tolerances": "impulse scan never bisect (non-monotone); "
                  "rollback without consent or unattested "
                  "target refused; real mount refused chamber-"
                  "side; tamper breaks chain verify",
    "transduction": "NOT VIRTUALIZABLE -- no liquid crystal is "
                    "switched by the guest; director is a "
                    "model seat, VIRTUAL standing entire",
    "lift": "named physical tristate cell + measured loop "
            "(device seat); ARM64 AVF host / unlocked test "
            "unit (pVM execution seat)",
}

AVF_DEFINITION_MAPPING = [
    {"axon_seat": "tristate director -1/0/+1",
     "avf_seat": "guest payload state (axon-avf-guest)",
     "standing": "BUILT -- runs in guest process chamber-side"},
    {"axon_seat": "COOL -1 snapshot held cold",
     "avf_seat": "virtio-blk COW generation seat (manifest "
                 "model; image file on test unit)",
     "standing": "BUILT as manifest generations; real BTRFS "
                 "snapshot NOT claimed"},
    {"axon_seat": "SCAN 0 syndrome never payload",
     "avf_seat": "vsock return frames, syndrome fields only",
     "standing": "BUILT -- payload absence asserted in tests"},
    {"axon_seat": "CARRY +1 rollback / repair flow",
     "avf_seat": "vsock op + attested dry-run executor",
     "standing": "BUILT dry-run; executor strike founder pen"},
    {"axon_seat": "MOMENTVM impulse / drive",
     "avf_seat": "host->guest framed ops, hash-chained",
     "standing": "BUILT -- threshold/hysteresis measured"},
    {"axon_seat": "liquid form, phase window",
     "avf_seat": "no AVF seat -- physical cell seat",
     "standing": "NOT-SEATED, lift named, never faked"},
    {"axon_seat": "shared lair / generations at rest",
     "avf_seat": "shared directory read-only, auto-exec never",
     "standing": "config BUILT; mount exercised on test unit"},
]

FRAME_VERSION = 1
GENESIS = "0" * 64
OPS = ("BOOT", "IMPULSE", "DRIVE", "SNAPSHOT", "SCAN",
       "CARRY_ROLLBACK", "STATUS", "SHUTDOWN")


def _hash(body: dict) -> str:
    blob = json.dumps(body, sort_keys=True,
                      separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


# -- Tristate director (guest-owned model seat) ----------------------------
# MECHANISM: triple-well potential V = a*x^2*(x^2-1)^2, minima at
# -1, 0, +1; impulse is momentum paid in, damping taxes every
# transition, conservation seated -- no MOMENTVM from nothing.
def _force(x: float, a: float = 1.0) -> float:
    return -a * (6 * x**5 - 8 * x**3 + 2 * x)


def seat_of(x: float) -> int:
    return -1 if x < -0.5 else (1 if x > 0.5 else 0)


class TristateDirector:
    """The guest's director: state carries memory between drives."""

    def __init__(self):
        self.x = 0.0
        self.v = 0.0

    def run(self, impulse: float = 0.0, drive: float = 0.0,
            seconds: float = 14.0, dt: float = 0.005,
            damping: float = 0.25) -> dict:
        x, v = self.x, self.v + impulse
        peak, backflow, prev_v = x, 0, v
        t_trans = None
        start_seat = seat_of(x)
        for i in range(int(seconds / dt)):
            v += (_force(x) - damping * v + drive) * dt
            x += v * dt
            if abs(x) > abs(peak):
                peak = x
            if prev_v != 0 and v != 0 and \
                    (v > 0) != (prev_v > 0) and abs(x) > 0.05:
                backflow += 1
            prev_v = v
            if t_trans is None and seat_of(x) != start_seat:
                t_trans = round(i * dt, 3)
        self.x, self.v = x, v
        return {"seat": seat_of(x), "x": round(x, 6),
                "operator": AXON_DEVICE["operator"][seat_of(x)],
                "transition_time": t_trans,
                "overshoot": round(abs(peak) - 1.0, 6)
                if abs(peak) > 1.0 else 0.0,
                "backflow_sign_flips": backflow,
                # crossed-polarizer readout seat: centre dark,
                # seated bright -- legible without touching.
                "transmission": round(
                    1.0 - math.exp(-3.0 * x * x), 6)}


# -- BTRUFD generations (guest-owned manifest seat) ------------------------
class BtruFdGenerations:
    """Hash-chained generations; COOL holds cold, CARRY returns.

    MECHANISM: each snapshot seals {generation, director seat,
    prev_hash} -- content payload is represented by its hash
    only, so SCAN can return the syndrome entire and payload
    never crosses. Dry-run rollback attests, executes nothing.
    """

    def __init__(self):
        self.generations: list[dict] = []

    def snapshot(self, director: dict, payload_hash: str) -> dict:
        gen = {"generation": len(self.generations) + 1,
               "seat": director["seat"], "x": director["x"],
               "payload_hash": payload_hash,
               "prev_hash": (self.generations[-1]["chain_hash"]
                             if self.generations else GENESIS),
               "standing": "COOL -- held cold, entropy exported"}
        gen["chain_hash"] = _hash(gen)
        self.generations.append(gen)
        return dict(gen)

    def syndrome(self, director: dict) -> dict:
        """SCAN return leg: stability syndrome, never payload."""
        return {"seat": director["seat"],
                "operator": director["operator"],
                "transmission": director["transmission"],
                "generations": len(self.generations),
                "head": (self.generations[-1]["chain_hash"]
                         if self.generations else GENESIS),
                "chain_ok": self.verify()["ok"],
                "payload": None,
                "standing": "syndrome only -- payload never "
                            "crosses the return leg"}

    def verify(self, generations: Optional[list] = None) -> dict:
        gens = self.generations if generations is None \
            else generations
        prev = GENESIS
        for i, g in enumerate(gens):
            body = {k: v for k, v in g.items()
                    if k != "chain_hash"}
            if g.get("prev_hash") != prev or \
                    g.get("chain_hash") != _hash(body) or \
                    g.get("generation") != i + 1:
                return {"ok": False, "broken_at_generation": i + 1,
                        "reasoning": "manifest chain broken: "
                                     "tamper, reorder, or "
                                     "foreign generation"}
            prev = g["chain_hash"]
        return {"ok": True, "generations": len(gens),
                "head": prev}

    def rollback_dry_run(self, generation: int,
                         consent: bool) -> dict:
        if not consent:
            _refuse("rollback refused: consent seat unnamed",
                    "CARRY crosses only under named consent "
                    "(JANVS gate; MOMENTVM thesis NFC seat)",
                    "name consent, then re-issue CARRY")
        if not 1 <= generation <= len(self.generations):
            _refuse(f"rollback refused: generation {generation} "
                    f"unattested",
                    f"{len(self.generations)} generations sealed; "
                    f"an unattested target is a foreign seat",
                    "name a sealed generation")
        if not self.verify()["ok"]:
            _refuse("rollback refused: manifest chain broken",
                    "attestation precedes carry, entire",
                    "repair chain from sealed record")
        target = self.generations[generation - 1]
        return {"generation": generation,
                "target_seat": target["seat"],
                "target_hash": target["chain_hash"],
                "executed": False,
                "standing": "attested dry-run -- nothing "
                            "executed; real mount / executor "
                            "is a later ordered strike, "
                            "test-unit gated"}


# -- The guest payload ------------------------------------------------------
class AxonGuest:
    """axon-avf-guest: owns director + generations, framed ops.

    MECHANISM: every host op returns a hash-chained VIRTUAL
    frame; refusal frames carry reasoning/proof/lift and break
    nothing. BOOT attests the definition mapping hash.
    """

    def __init__(self):
        self.director = TristateDirector()
        self.btrufd = BtruFdGenerations()
        self.frames: list[dict] = []
        self.booted = False

    def _frame(self, op: str, result: dict) -> dict:
        frame = {"frame_version": FRAME_VERSION, "op": op,
                 "seq": len(self.frames),
                 "vsock_port": AXON_DEVICE["vsock_port"],
                 "result": result, "standing": "VIRTUAL",
                 "sensed": False, "physical_claim": False,
                 "prev_hash": (self.frames[-1]["chain_hash"]
                               if self.frames else GENESIS),
                 "jung_credit": JUNG_CREDIT}
        frame["chain_hash"] = _hash(frame)
        self.frames.append(frame)
        return dict(frame)

    def handle(self, op: str, **kw) -> dict:
        if op not in OPS:
            _refuse(f"op {op!r} not seated on the AXON device",
                    f"ops are {OPS}",
                    "name a seated op")
        if op == "BOOT":
            self.booted = True
            return self._frame(op, {
                "payload": "axon-avf-guest",
                "definition_hash": _hash(
                    {"device": {k: v for k, v in
                                AXON_DEVICE.items()
                                if k != "operator"},
                     "mapping": AVF_DEFINITION_MAPPING}),
                "operator": {"-1": "COOL", "0": "SCAN",
                             "1": "CARRY"},
                "standing": "guest booted; director centre "
                            "seat; generations empty"})
        if not self.booted:
            _refuse("guest op refused before BOOT",
                    "attestation precedes operation, entire",
                    "BOOT first")
        if op == "IMPULSE":
            return self._frame(op, self.director.run(
                impulse=float(kw.get("impulse", 0.0))))
        if op == "DRIVE":
            return self._frame(op, self.director.run(
                drive=float(kw.get("drive", 0.0))))
        if op == "SNAPSHOT":
            payload_hash = kw.get("payload_hash") or _hash(
                {"x": self.director.x})
            return self._frame(op, self.btrufd.snapshot(
                {"seat": seat_of(self.director.x),
                 "x": round(self.director.x, 6)},
                str(payload_hash)))
        if op == "SCAN":
            state = {"seat": seat_of(self.director.x),
                     "operator": AXON_DEVICE["operator"][
                         seat_of(self.director.x)],
                     "transmission": round(
                         1.0 - math.exp(
                             -3.0 * self.director.x ** 2), 6)}
            return self._frame(op, self.btrufd.syndrome(state))
        if op == "CARRY_ROLLBACK":
            return self._frame(op, self.btrufd.rollback_dry_run(
                int(kw.get("generation", 0)),
                bool(kw.get("consent", False))))
        if op == "STATUS":
            return self._frame(op, {
                "seat": seat_of(self.director.x),
                "x": round(self.director.x, 6),
                "generations": len(self.btrufd.generations),
                "frames": len(self.frames),
                "chain": self.verify_chain()})
        return self._frame(op, {"standing": "guest shutdown; "
                                           "state sealed in "
                                           "frames of record"})

    def verify_chain(self, frames: Optional[list] = None) -> dict:
        frames = self.frames if frames is None else frames
        prev = GENESIS
        for i, f in enumerate(frames):
            body = {k: v for k, v in f.items()
                    if k != "chain_hash"}
            if f.get("prev_hash") != prev or \
                    f.get("chain_hash") != _hash(body) or \
                    f.get("seq") != i:
                return {"ok": False, "broken_at_seq": i,
                        "reasoning": "frame chain broken: "
                                     "tamper or foreign frame"}
            prev = f["chain_hash"]
        return {"ok": True, "frames": len(frames), "head": prev}


# -- Host side: the VM working concept --------------------------------------
def axon_avf_definition(device: Optional[str] = None) -> dict:
    """The new AVF definition mapping, seated as data.

    MECHANISM: mirrors the AVF shape -- protected VM, custom
    payload, vsock crossing, virtio-blk generation seat, shared
    lair read-only, network none. Excluded handset refuses
    first, through the lair boundary of record.
    """
    boundary = avf_avd_boundary(device)  # SM-S166V refuses here
    return {
        "framework": "Android Virtualization Framework (AVF)",
        "protected_vm": True,
        "payload": "axon-avf-guest (custom payload; this module)",
        "vsock": {"host_cid": 2,
                  "ports": {"AXON-TRISTATE":
                            AXON_DEVICE["vsock_port"]}},
        "virtio_blk": "BTRUFD generation image seat (COW "
                      "snapshots on test unit; manifest model "
                      "chamber-side)",
        "shared_lair": {"mode": "read-only", "auto_exec": "never"},
        "network": "none by default (chamber law)",
        "definition_mapping": AVF_DEFINITION_MAPPING,
        "device": {**AXON_DEVICE,
                   "operator": {"-1": "COOL", "0": "SCAN",
                                "1": "CARRY"}},
        "boundary": boundary,
        "host": host_probe(),
        "standing": "definition mapping BUILT; guest payload "
                    "RUNS chamber-side as separated process; "
                    "pVM execution NOT claimed on this host",
        "excluded_devices": list(EXCLUDED_DEVICES),
        "knox": "unspent; no flash, no root, none requested",
        "jung_credit": JUNG_CREDIT,
    }


_GUEST_MAIN = r"""
import json, sys
sys.path.insert(0, sys.argv[1])
from persona_v.axon_avf import AxonGuest
from persona_v.rebis import RebisRefusal
guest = AxonGuest()
for line in sys.stdin:
    req = json.loads(line)
    try:
        out = guest.handle(req["op"], **req.get("kw", {}))
    except RebisRefusal as exc:
        out = {"refused": True, "reasoning": exc.reasoning,
               "proof": exc.proof, "lift": exc.lift}
    sys.stdout.write(json.dumps(out) + "\n")
    sys.stdout.flush()
    if req["op"] == "SHUTDOWN":
        break
"""


class AxonVmConcept:
    """Host seat: boots the guest in its own process, framed ops.

    MECHANISM: transport is the vsock seat mapped chamber-side
    to a pipe pair -- same frames, same refusals, process
    isolation real. On an ARM64 AVF host the same payload
    crosses real vsock CID 2 : 9354; that execution seat is
    named, never claimed here.
    """

    def __init__(self, package_root: Optional[str] = None):
        import os
        root = package_root or os.path.dirname(
            os.path.dirname(os.path.abspath(__file__)))
        self.proc = subprocess.Popen(
            [sys.executable, "-c", _GUEST_MAIN, root],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            text=True)
        self.transport = ("vsock-mapped pipe pair (chamber); "
                          "real vsock CID 2:9354 on AVF host")

    def op(self, op: str, **kw) -> dict:
        assert self.proc.stdin and self.proc.stdout
        self.proc.stdin.write(
            json.dumps({"op": op, "kw": kw}) + "\n")
        self.proc.stdin.flush()
        line = self.proc.stdout.readline()
        if not line:
            _refuse("guest process closed the crossing",
                    "no frame returned; guest seat empty",
                    "reboot the guest; inspect payload")
        return json.loads(line)

    def close(self) -> dict:
        try:
            frame = self.op("SHUTDOWN")
        finally:
            assert self.proc.stdin
            self.proc.stdin.close()
            self.proc.wait(timeout=10)
        return frame


def axon_avf_report() -> dict:
    """Run the working concept end to end, measured seats only."""
    definition = axon_avf_definition()
    vm = AxonVmConcept()
    try:
        boot = vm.op("BOOT")
        hold = vm.op("IMPULSE", impulse=0.25)
        seat = vm.op("IMPULSE", impulse=0.8)
        snap = vm.op("SNAPSHOT")
        scan = vm.op("SCAN")
        weak = vm.op("DRIVE", drive=0.12)
        refused = vm.op("CARRY_ROLLBACK", generation=1,
                        consent=False)
        carry = vm.op("CARRY_ROLLBACK", generation=1,
                      consent=True)
        status = vm.op("STATUS")
    finally:
        shutdown = vm.close()
    return {
        "definition": definition,
        "transport": vm.transport,
        "boot": boot["result"],
        "impulse_hold_centre": hold["result"],
        "impulse_seats_carry": seat["result"],
        "snapshot_cool": snap["result"],
        "scan_syndrome": scan["result"],
        "weak_drive_hysteresis": weak["result"],
        "rollback_without_consent": refused,
        "rollback_dry_run": carry["result"],
        "status": status["result"],
        "shutdown": shutdown["result"],
        "firmware_simulation": firmware_simulation_report(),
        "weighings": WEIGHINGS,
        "standing": "VM working concept RUNS chamber-side; "
                    "physical cell + real mount + pVM "
                    "execution NOT seated, lifts named",
        "jung_credit": JUNG_CREDIT,
    }


# -- Firmware + device hardware concept, simulated -------------------------
# MECHANISM: the guest payload seated as a firmware image concept --
# boot ROM stages, a virtio-axon device register map simulated in
# code (MMIO seats named, vsock carries the frames chamber-side),
# IRQ seats declared, DMA refused by construction (syndrome-only
# return leg; no payload path exists to DMA over). Simulation is
# the honest seat: registers behave, silicon is not claimed.
# Weighings: FIRMWARE 93 = VIRTIO 93 -- the firmware road weighs
# the Will's number with the guest device road. DRIVER 76 =
# CONCEPT 76 = MAPPING 76. KERNEL 65 = CARRY 65 = METHOD 65.
# HARDWARE 78 = ARPEGGIO 78. REGISTER 101. SIMULATION 133.
FIRMWARE_IMAGE = {
    "name": "axon-avf-guest.firmware",
    "format": "custom AVF payload seat (Microdroid-class guest; "
              "image built on ARM64 host / test unit)",
    "boot_stages": ["ROM: definition hash attested",
                    "STAGE1: director centre seat, generations "
                    "empty, chain genesis",
                    "STAGE2: vsock 9354 listener, ops seated",
                    "RUN: framed ops, hash-chained frames"],
    "standing": "firmware concept SIMULATED chamber-side; "
                "image build + pVM boot NOT claimed here",
    "lift": "ARM64 AVF host / unlocked test unit + payload "
            "signing seat (founder pen)",
}

DEVICE_HARDWARE = {
    "device": "virtio-axon-tristate (concept device)",
    "transport": "virtio-mmio register seat + vsock frame seat",
    "registers": {
        "0x00 STATUS": "seat -1/0/+1 + chain_ok + generations",
        "0x08 IMPULSE": "write MOMENTVM impulse (paid in)",
        "0x10 DRIVE": "write sustained drive",
        "0x18 SNAPSHOT": "write 1 = COOL generation seal",
        "0x20 SCAN": "read syndrome head hash (payload: none)",
        "0x28 CARRY": "write generation + consent bit; "
                      "dry-run attestation readback",
        "0x30 IRQ_STATUS": "threshold / backflow / chain-break "
                           "interrupt seats, declared",
    },
    "irq": ["THRESHOLD_CROSSED", "BACKFLOW_SIGN",
            "CHAIN_BREAK", "GENERATION_SEALED"],
    "dma": "REFUSED by construction -- no payload path exists; "
           "syndrome-only return leg (SCAN law entire)",
    "standing": "device hardware concept SIMULATED; no silicon, "
                "no MMIO bus, no interrupt controller claimed",
}


class AxonDeviceSimulation:
    """Register-level simulation of the virtio-axon device.

    MECHANISM: writes drive the same guest director/generations
    the framed ops drive -- one operator, two faces (register
    seat and vsock seat). IRQ seats latch on threshold crossing
    and generation seal; reading IRQ_STATUS clears the latch.
    """

    def __init__(self):
        self.guest = AxonGuest()
        self.guest.handle("BOOT")
        self.irq_latched: list[str] = []
        self.boot_log = list(FIRMWARE_IMAGE["boot_stages"])

    def write(self, register: str, value) -> dict:
        if register == "IMPULSE":
            before = seat_of(self.guest.director.x)
            out = self.guest.handle("IMPULSE",
                                    impulse=float(value))["result"]
            if out["seat"] != before:
                self.irq_latched.append("THRESHOLD_CROSSED")
            if out["backflow_sign_flips"]:
                self.irq_latched.append("BACKFLOW_SIGN")
            return out
        if register == "DRIVE":
            return self.guest.handle(
                "DRIVE", drive=float(value))["result"]
        if register == "SNAPSHOT":
            out = self.guest.handle("SNAPSHOT")["result"]
            self.irq_latched.append("GENERATION_SEALED")
            return out
        if register == "CARRY":
            gen, consent = value
            return self.guest.handle(
                "CARRY_ROLLBACK", generation=int(gen),
                consent=bool(consent))["result"]
        if register == "DMA":
            _refuse("DMA refused on the AXON device",
                    "no payload path exists by construction; "
                    "SCAN returns syndrome, never payload",
                    "use SCAN syndrome seat; payload DMA is "
                    "never seated on this device")
        _refuse(f"register {register!r} not seated",
                f"registers are {tuple(DEVICE_HARDWARE['registers'])}",
                "name a seated register")

    def read(self, register: str) -> dict:
        if register == "STATUS":
            return self.guest.handle("STATUS")["result"]
        if register == "SCAN":
            return self.guest.handle("SCAN")["result"]
        if register == "IRQ_STATUS":
            latched, self.irq_latched = self.irq_latched, []
            return {"irq_latched": latched,
                    "standing": "declared IRQ seats, simulated "
                                "latch; no controller claimed"}
        _refuse(f"register {register!r} not readable/seated",
                f"registers are {tuple(DEVICE_HARDWARE['registers'])}",
                "name STATUS, SCAN, or IRQ_STATUS")


def firmware_simulation_report() -> dict:
    """Boot the firmware concept and drive the device registers."""
    sim = AxonDeviceSimulation()
    hold = sim.write("IMPULSE", 0.25)
    seat = sim.write("IMPULSE", 0.8)
    snap = sim.write("SNAPSHOT", 1)
    scan = sim.read("SCAN")
    irq = sim.read("IRQ_STATUS")
    carry = sim.write("CARRY", (1, True))
    return {"firmware": FIRMWARE_IMAGE,
            "device_hardware": DEVICE_HARDWARE,
            "boot_log": sim.boot_log,
            "impulse_hold_centre": hold,
            "impulse_seats_carry": seat,
            "snapshot_cool": snap, "scan_syndrome": scan,
            "irq": irq, "rollback_dry_run": carry,
            "weighings": {w: _ordinal(w) for w in (
                "FIRMWARE", "VIRTIO", "DRIVER", "CONCEPT",
                "MAPPING", "KERNEL", "CARRY", "HARDWARE",
                "REGISTER", "SIMULATION", "DEVICE", "BOOT")},
            "standing": "firmware + device hardware SIMULATED; "
                        "silicon/MMIO/pVM NOT claimed, lifts "
                        "named in FIRMWARE_IMAGE",
            "jung_credit": JUNG_CREDIT}
