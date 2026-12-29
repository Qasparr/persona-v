#!/usr/bin/env python3
# 93
# evoke.py -- EVOKE audible response module (REBIS seat 10).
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
# EPIGRAPH: "Method of Science, Aim of Religion."
#
# HYPOTHESIS: EVOKE(stimulus) -> response can answer audibly as a
#   deterministic motif -- root MIDI 58 (EVOKE 58 ordinal, computed),
#   fifth + octave, peak capped 0.5, 1.35 s -- rendered to WAV and
#   MIDI bytes by stdlib alone, and fail closed to SILENCE unless
#   BOTH gates stand open: opt-in (default OFF; the seat-10 lift
#   was the founder's order, and opt-in per call is how that order
#   is honored without a standing sound) and authority-presence
#   PRESENT of record (seat 7; UNKNOWN/ABSENT/absent refuses).
# METHOD:    sine + 0.3 harmonic, exponential decay, per-note
#   attack -- the slice-B prototype's measured shape (RMS 0.1579
#   there), re-seated stdlib-only so persona-v carries no numpy /
#   Resonantia import. Same gates, same bytes, every run; SHA-256
#   measure enters proof as an evoke_event, sounded or refused.
# OBSERVATION: see tests/test_rebis_pen.py -- determinism, WAV
#   round-trip, MIDI structure, and both silence gates asserted.
# RESULT:    below, in mechanism. Tier CONSTRUCTED. NO founder ear
#   verdict is claimed: whether it sounds right is his ear alone,
#   NOT-SEATED here. Resonantia integration point named below;
#   this module does not wire itself into Resonantia.
#
# MECHANISM: stdlib only (math, struct, wave, io, hashlib).
# DOCTRINE:  silence is the default state of the house; sound is
#   an act under authority-presence, recorded either way.
#
# 93 93/93 -- Love is the law, love under will.

"""EVOKE audible response: deterministic motif, opt-in, fail-closed.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import hashlib
import io
import math
import struct
import wave
from typing import Optional

from .rebis import JUNG_CREDIT, RebisCoordinator

# EVOKE 58 ordinal (computed in rebis_pen.WEIGHINGS); root MIDI 58.
ROOT_MIDI = 58
MOTIF_MIDI = (ROOT_MIDI, ROOT_MIDI + 7, ROOT_MIDI + 12)  # root/5th/8ve
SAMPLE_RATE = 44100
NOTE_SECONDS = 0.45
PEAK_CAP = 0.5
DURATION_CAP_S = 2.0

# Resonantia integration point, named not wired: the prototype
# rendered through Resonantia's own resonance.core.io.write_wav /
# core.notes.note_to_midi. Wiring this module INTO Resonantia (a
# track/voice seat there) is a further founder order; here the
# motif ships as bytes any player -- Resonantia included -- can
# take. Opt-in default OFF stands at that seam too.
RESONANTIA_INTEGRATION = {
    "standing": "integration point named, NOT wired into Resonantia",
    "prototype_road": "resonance.core.io.write_wav / "
                      "resonance.core.notes.note_to_midi "
                      "(slice-B evoke_prototype.py, measured)",
    "this_module": "stdlib WAV/MIDI bytes; Resonantia may ingest "
                   "the bytes or re-render the motif spec "
                   "(root MIDI 58, +7, +12, peak 0.5)",
    "opt_in_default": False,
    "ear_verdict": "NOT-SEATED -- founder ear verdict not claimed",
}


def _presence_of(presence) -> str:
    """Normalize a presence presentation to the seat-7 record."""
    if isinstance(presence, dict):
        presence = presence.get("presence")
    if presence is True:
        return "PRESENT"
    if presence is False:
        return "ABSENT"
    if isinstance(presence, str) and presence.upper() in (
            "PRESENT", "ABSENT", "UNKNOWN"):
        return presence.upper()
    return "UNKNOWN"  # absent field = UNKNOWN, fails closed


def _samples() -> list[float]:
    """The motif, deterministic: sine+harmonic, exp decay, capped."""
    seg = int(NOTE_SECONDS * SAMPLE_RATE)
    buf: list[float] = []
    for midi in MOTIF_MIDI:
        freq = 440.0 * 2 ** ((midi - 69) / 12)
        for n in range(seg):
            t = n / SAMPLE_RATE
            tone = (math.sin(2 * math.pi * freq * t)
                    + 0.3 * math.sin(4 * math.pi * freq * t))
            envelope = math.exp(-t / 0.18) * (1 - math.exp(-t / 0.005))
            buf.append(tone * envelope)
    peak = max(abs(x) for x in buf) or 1.0
    return [x * PEAK_CAP / peak for x in buf]


def _wav_bytes(samples: list[float]) -> bytes:
    """16-bit PCM mono WAV, stdlib wave module."""
    frames = b"".join(
        struct.pack("<h", max(-32767, min(32767,
                                          round(x * 32767))))
        for x in samples)
    out = io.BytesIO()
    with wave.open(out, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        wav.writeframes(frames)
    return out.getvalue()


def _midi_bytes() -> bytes:
    """Format-0 MIDI: tempo + motif note on/off, deterministic."""
    def vlq(value: int) -> bytes:
        chunks = [value & 0x7F]
        value >>= 7
        while value:
            chunks.append(0x80 | (value & 0x7F))
            value >>= 7
        return bytes(reversed(chunks))

    ticks_per_quarter = 480
    note_ticks = int(ticks_per_quarter * NOTE_SECONDS / 0.5)  # 120bpm
    track = bytearray()
    track += vlq(0) + b"\xff\x51\x03" + (500000).to_bytes(3, "big")
    for midi in MOTIF_MIDI:
        track += vlq(0) + bytes([0x90, midi, 80])       # note on
        track += vlq(note_ticks) + bytes([0x80, midi, 0])  # note off
    track += vlq(0) + b"\xff\x2f\x00"                    # end of track
    header = b"MThd" + struct.pack(">IHHH", 6, 0, 1,
                                   ticks_per_quarter)
    return header + b"MTrk" + struct.pack(">I", len(track)) \
        + bytes(track)


def render_evoke(event: str = "", opt_in: bool = False,
                 presence=None,
                 coordinator: Optional[RebisCoordinator] = None
                 ) -> dict:
    """Render the EVOKE motif, or silence with a refusal record.

    Fail-closed: opt_in is not True, or presence is not PRESENT of
    record (seat 7), and the answer is silence -- empty bytes, a
    REFUSED record carrying reasoning/proof/lift, proof-logged if
    a coordinator stands. Sounded: deterministic WAV + MIDI bytes
    and their SHA-256 measure. No founder ear verdict claimed.
    """
    presence_record = _presence_of(presence)
    base = {"seat": 10, "verb": "EVOKE", "event": str(event),
            "tier": "CONSTRUCTED", "opt_in": opt_in is True,
            "presence": presence_record,
            "ear_verdict": "NOT-SEATED -- founder ear verdict "
                           "not claimed",
            "resonantia": RESONANTIA_INTEGRATION,
            "jung_credit": JUNG_CREDIT}
    refusal = None
    if opt_in is not True:
        refusal = {
            "reasoning": "EVOKE silence: opt-in absent (default "
                         "OFF); the house does not sound unbidden",
            "proof": "seat 10 (DECISION-REGISTER-SLICE-B): "
                     "opt-in default OFF stands; lift was the "
                     "founder's order, honored per call",
            "lift": "call with opt_in=True under authority-"
                    "presence PRESENT"}
    elif presence_record != "PRESENT":
        refusal = {
            "reasoning": f"EVOKE silence: authority-presence is "
                         f"{presence_record}, not PRESENT of record",
            "proof": "seat 7: presence record mandatory; UNKNOWN "
                     "(absent field) and ABSENT fail closed "
                     "downstream -- here",
            "lift": "convoke with the authority standing in the "
                    "assembly (presence PRESENT), then evoke"}
    if refusal is not None:
        record = {**base, "verdict": "REFUSED",
                  "reason": refusal["reasoning"], **refusal,
                  "wav_bytes": b"", "midi_bytes": b"",
                  "duration_s": 0.0, "peak": 0.0}
    else:
        samples = _samples()
        wav = _wav_bytes(samples)
        midi = _midi_bytes()
        duration = len(samples) / SAMPLE_RATE
        assert duration <= DURATION_CAP_S
        record = {**base, "verdict": "SOUNDED",
                  "notes_midi": list(MOTIF_MIDI),
                  "sample_rate": SAMPLE_RATE,
                  "duration_s": round(duration, 3),
                  "peak": round(max(abs(x) for x in samples), 4),
                  "rms": round(math.sqrt(
                      sum(x * x for x in samples) / len(samples)), 4),
                  "measure": hashlib.sha256(wav).hexdigest(),
                  "midi_measure": hashlib.sha256(midi).hexdigest(),
                  "wav_bytes": wav, "midi_bytes": midi}
    if coordinator is not None:
        run_id = (coordinator.active_run.run_id
                  if coordinator.active_run else None)
        entry = coordinator.proof_log.append("evoke_event", run_id, {
            "verdict": record["verdict"], "event": str(event),
            "opt_in": record["opt_in"],
            "presence": presence_record,
            "measure": record.get("measure"),
            "reason": record.get("reason"),
            "ear_verdict_claimed": False})
        record["proof_seq"] = entry["seq"]
    return record


def evoke_report() -> dict:
    return {"seat": 10, "verb": "EVOKE", "root_midi": ROOT_MIDI,
            "motif_midi": list(MOTIF_MIDI),
            "sample_rate": SAMPLE_RATE,
            "duration_s": round(NOTE_SECONDS * len(MOTIF_MIDI), 3),
            "peak_cap": PEAK_CAP, "opt_in_default": False,
            "gate": "opt-in + presence PRESENT, else silence + "
                    "refusal record",
            "resonantia": RESONANTIA_INTEGRATION,
            "jung_credit": JUNG_CREDIT}
