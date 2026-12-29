#!/usr/bin/env python3
# 93
# rebis_hardware.py -- REBIS hardware channel interfaces, seats
# 20-22 (+ TACTVS seat 4 channel brief), fail-closed ABSENT.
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
# HYPOTHESIS: the literal channels -- ODORATVS smell (20), GVSTVS
#   taste (21), RSV-T3 body-state (22), and TACTVS touch (seat 4,
#   channel UNSEATED) -- can stand as typed interfaces under one
#   law with NO SENSOR WIRED AND NONE CLAIMED: every reading is a
#   typed record {channel, t_logical, raw, unit, calibration_id,
#   quality}; quality != OK presents ABSENT with reason, never
#   interpolated, never last-value-held silently; calibration is
#   mandatory and named; and even a presented OK reading stands
#   ABSENT, because spec is not sense and presented is not sensed.
# METHOD:    HARDWARE-CHANNEL-SPECS.md (slice B) transcribed as
#   data -- Inputs/Processes/Outputs/Tolerances per channel, a
#   channel that cannot state them fails the Method of Science and
#   does not ship. Calibration registry + presented-reading checks
#   (stale, drift, rinse, sample-logged, per-axis) run for real;
#   seat_sensor() refuses: the lift is hardware in hand +
#   calibration run + founder seating, none of which code can fake.
# OBSERVATION: see tests/test_rebis_pen.py -- ABSENT under every
#   presentation, calibration gates, per-channel tolerances.
# RESULT:    below, in mechanism. Tier CONSTRUCTED, spec-only.
#   Absence is a first-class logged state (MEMORIA RECORD of an
#   absence, seat 9; hardware_event in proof).
#
# MECHANISM: stdlib only. Logical time is presented by the caller
#   (t_logical), never read from a wall clock here.
# DOCTRINE:  no odor name, flavor name, or touch percept at this
#   layer -- classification, if ever, is INFERENCE (seat 9), never
#   RECORD. Nothing is tasted by the machine; no ingestion, no
#   safety claim, ever (GVSTVS).
#
# 93 93/93 -- Love is the law, love under will.

"""Hardware channels ODORATVS/GVSTVS/RSV-T3/TACTVS: ABSENT, honest.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

from typing import Optional

from .rebis import JUNG_CREDIT, RebisCoordinator, RebisRefusal


class HardwareRefusal(RebisRefusal):
    """A hardware-seat gate refusal: reasoning, proof, lift."""


def _refuse(reasoning: str, proof: str, lift: str):
    raise HardwareRefusal(reasoning=reasoning, proof=proof, lift=lift)


def _ordinal(word: str) -> int:
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


QUALITIES = ("OK", "STALE", "UNCALIBRATED", "ABSENT")

# Channel specs of record (HARDWARE-CHANNEL-SPECS.md, slice B).
# Reasoning inline with every weighing (777 law):
# ODORATVS 114 (ODORATUS 113, +1 V-leg), ὄσφρησις 1288 attested.
# GVSTVS 109 (GUSTUS 107, +2, two U->V), γεῦσις 818 attested.
# RSV-T3 literal, σωματικός 1641 / σῶμα 1041 attested.
# TACTVS 85 = VISVAL = CONVOKE, ἁφή 509 attested.
CHANNEL_SPECS = {
    "ODORATVS": {
        "seat": 20, "weight": _ordinal("ODORATVS"),
        "greek": "ὄσφρησις 1288 (attested)",
        "standing": "spec-only; NO SENSOR WIRED, NONE CLAIMED",
        "inputs": "candidate class only, none selected/claimed -- "
                  "metal-oxide / electrochemical VOC sensor array "
                  "(resistance ratio Rs/R0 per element), ambient "
                  "temperature + humidity",
        "processes": "baseline R0 in clean air; temperature/"
                     "humidity compensation; per-element ratio "
                     "vector, never a named odor -- classification "
                     "is INFERENCE (seat 9), not RECORD",
        "outputs": "ratio vector + quality; odor names forbidden "
                   "at this layer",
        "tolerances": "baseline drift >20% between calibrations "
                      "=> UNCALIBRATED; sample older than 5 s => "
                      "STALE; warm-up incomplete => ABSENT",
        "calibration": "clean-air zero + one known reference "
                       "vapor, founder-witnessed, logged",
        "stale_after_s": 5.0, "drift_limit_pct": 20.0,
        "unit": "Rs/R0 ratio vector",
        "lift": "hardware in hand + calibration run + founder "
                "seating"},
    "GVSTVS": {
        "seat": 21, "weight": _ordinal("GVSTVS"),
        "greek": "γεῦσις 818 (attested)",
        "standing": "spec-only; NO SENSOR WIRED, NONE CLAIMED",
        "inputs": "candidate class only -- potentiometric "
                  "ion-selective / conductivity electrodes in a "
                  "presented sample; sample identity/presentation "
                  "are human acts, logged as such. Nothing is "
                  "tasted by the machine; no ingestion, no "
                  "safety claim, ever",
        "processes": "electrode potentials vs reference; rinse/"
                     "blank between samples; potential vector, "
                     "never a flavor name at this layer",
        "outputs": "potential vector + quality; taste words are "
                   "INFERENCE only",
        "tolerances": "blank drift beyond calibration band => "
                      "UNCALIBRATED; unrinsed carryover check "
                      "failed => ABSENT; sample unlogged => refused",
        "calibration": "blank + two known standards bracketing "
                       "the range",
        "stale_after_s": 5.0, "drift_limit_pct": 20.0,
        "unit": "electrode potential vector (mV vs reference)",
        "lift": "hardware in hand + calibration run + founder "
                "seating; any human-tasting protocol is "
                "founder-only, not specifiable here"},
    "RSV-T3": {
        "seat": 22, "weight": None,
        "greek": "σωματικός 1641, σῶμα 1041 (attested)",
        "standing": "office seated (G, 2026-12-29); literal "
                    "channel spec-only, readings PRESENTED never "
                    "SENSED, NO SENSOR WIRED, NONE CLAIMED",
        "inputs": "candidate classes only -- IMU, joint/posture "
                  "encoders where a body exists, thermal + load "
                  "cells; on present hardware (phone/VM) the "
                  "honest input set is EMPTY",
        "processes": "body-state vector (orientation, load, "
                     "temperature, stillness) with per-axis "
                     "quality; fusion only over OK axes, gaps "
                     "presented as gaps",
        "outputs": "body_state proof entries with quality per "
                   "axis; presented readings labelled PRESENTED",
        "tolerances": "axis stale >1 s => STALE->ABSENT for that "
                      "axis; IMU bias check failed at rest => "
                      "UNCALIBRATED; no axis OK => whole reading "
                      "ABSENT, logged",
        "calibration": "rest-pose zero + known-orientation check, "
                       "logged per run",
        "stale_after_s": 1.0, "drift_limit_pct": None,
        "unit": "body-state vector, per-axis quality",
        "lift": "a body/sensor in hand + calibration run + "
                "founder seating"},
    "TACTVS": {
        "seat": 4, "weight": _ordinal("TACTVS"),
        "greek": "ἁφή 509 (attested)",
        "standing": "name seated in register; channel UNSEATED, "
                    "CONSTRUCTED brief, literal touch UNSEATED "
                    "honest; roster 5+2 untouched",
        "inputs": "candidate class only if ever seated -- "
                  "pressure/contact array; none selected/claimed",
        "processes": "pressure vectors only; 'touch' as a named "
                     "percept is INFERENCE, never RECORD",
        "outputs": "pressure vector + quality, under the same law "
                   "as seats 20-22 entire",
        "tolerances": "typed records, quality gate, "
                      "calibration_id, fail-closed ABSENT",
        "calibration": "zero-load blank + known load, logged",
        "stale_after_s": 1.0, "drift_limit_pct": 20.0,
        "unit": "pressure vector",
        "lift": "founder seats touch (options A/B/D of record) "
                "or leaves UNSEATED"},
}


class HardwareChannel:
    """One literal channel interface: calibration-gated, ABSENT.

    MECHANISM: consumers read typed records only; no seat reads
    hardware directly. read() and present_reading() always stand
    ABSENT -- the checks determine WHY (quality/reason), never
    whether a sense occurred. It did not.
    """

    def __init__(self, channel: str,
                 coordinator: Optional[RebisCoordinator] = None):
        if channel not in CHANNEL_SPECS:
            _refuse(f"channel {channel!r} is not a seated hardware "
                    f"channel",
                    f"seated channels are {tuple(CHANNEL_SPECS)} "
                    f"(seats 20-22 + TACTVS seat 4 brief)",
                    "name ODORATVS, GVSTVS, RSV-T3, or TACTVS")
        self.channel = channel
        self.spec = CHANNEL_SPECS[channel]
        self.coordinator = coordinator
        self._calibrations: dict[str, dict] = {}

    # -- proof -----------------------------------------------------------------
    def _log(self, payload: dict) -> Optional[int]:
        if self.coordinator is None:
            return None
        run_id = (self.coordinator.active_run.run_id
                  if self.coordinator.active_run else None)
        entry = self.coordinator.proof_log.append(
            "hardware_event", run_id,
            {"channel": self.channel, "standing": "ABSENT",
             "sensor_claimed": False, **payload})
        return entry["seq"]

    # -- calibration: mandatory, named, logged ---------------------------------
    def register_calibration(self, calibration_id: str, method: str,
                             witnessed_by: str = "",
                             expires_t_logical: Optional[float] = None
                             ) -> dict:
        """Register a calibration of record. Seats no sensor."""
        if not calibration_id or not str(calibration_id).strip():
            _refuse("calibration carries no id",
                    "every reading names its calibration_id; an "
                    "unnamed calibration calibrates nothing",
                    "name the calibration_id")
        if not method or not str(method).strip():
            _refuse("calibration carries no method",
                    f"{self.channel} calibration of record: "
                    f"{self.spec['calibration']}",
                    "state the calibration method run")
        record = {"calibration_id": str(calibration_id),
                  "method": str(method),
                  "witnessed_by": str(witnessed_by),
                  "expires_t_logical": expires_t_logical,
                  "standing": "ABSENT -- calibration registered, "
                              "no sensor seated or claimed"}
        self._calibrations[str(calibration_id)] = record
        seq = self._log({"action": "calibration_registered",
                         "quality": "ABSENT",
                         "calibration_id": str(calibration_id),
                         "method": str(method)})
        return {**record, "proof_seq": seq,
                "jung_credit": JUNG_CREDIT}

    # -- readings: typed, quality-gated, always ABSENT --------------------------
    def _absent(self, quality: str, reason: str, t_logical,
                calibration_id, raw=None) -> dict:
        record = {"channel": self.channel, "seat": self.spec["seat"],
                  "t_logical": t_logical, "raw": raw,
                  "unit": self.spec["unit"],
                  "calibration_id": calibration_id,
                  "quality": quality, "standing": "ABSENT",
                  "sensor_claimed": False, "reason": reason,
                  "lift": self.spec["lift"],
                  "jung_credit": JUNG_CREDIT}
        seq = self._log({"action": "reading_presented",
                         "quality": quality,
                         "calibration_id": calibration_id,
                         "t_logical": t_logical, "reason": reason})
        if seq is not None:
            record["proof_seq"] = seq
        return record

    def read(self, t_logical: float = 0.0) -> dict:
        """Standing output: ABSENT. No sensor is wired or claimed."""
        return self._absent(
            "ABSENT",
            f"no sensor seated on {self.channel}; spec is not "
            f"sense ({self.spec['standing']})",
            t_logical, None)

    def present_reading(self, raw, calibration_id=None,
                        t_logical: float = 0.0,
                        now_t_logical: Optional[float] = None,
                        quality: str = "OK", **checks) -> dict:
        """Check a presented reading; it stands ABSENT regardless.

        MECHANISM: calibration mandatory (unknown/expired =>
        UNCALIBRATED), staleness and per-channel tolerances named,
        GVSTVS unlogged sample refused outright. Even a clean,
        calibrated, fresh presentation is PRESENTED, never SENSED:
        no sensor seated means no sensed reading exists to return.
        """
        now = t_logical if now_t_logical is None else now_t_logical
        if quality not in QUALITIES:
            _refuse(f"quality {quality!r} is not a seated quality",
                    f"qualities are {QUALITIES} (hardware common "
                    f"law, slice B)",
                    "present quality OK/STALE/UNCALIBRATED/ABSENT")
        if self.channel == "GVSTVS" and not checks.get(
                "sample_logged"):
            _refuse("GVSTVS sample unlogged: presentation refused",
                    "seat 21 tolerances: sample identity and "
                    "presentation are human acts, logged as such; "
                    "sample unlogged => refused. No ingestion, "
                    "no safety claim, ever",
                    "log the sample identity/presentation, then "
                    "present the electrode reading")
        calibration = self._calibrations.get(str(calibration_id)) \
            if calibration_id else None
        if calibration is None:
            return self._absent(
                "UNCALIBRATED",
                f"calibration_id {calibration_id!r} unknown or "
                f"absent; calibration is mandatory and named -- "
                f"reading presented ABSENT, never interpolated",
                t_logical, calibration_id, raw=raw)
        expires = calibration.get("expires_t_logical")
        if expires is not None and now > expires:
            return self._absent(
                "UNCALIBRATED",
                f"calibration {calibration_id!r} expired at "
                f"t_logical {expires}; expired calibration => "
                f"ABSENT",
                t_logical, calibration_id, raw=raw)
        if quality != "OK":
            return self._absent(
                quality,
                f"presented quality {quality} != OK; fail-closed "
                f"ABSENT, never last-value-held silently",
                t_logical, calibration_id, raw=raw)
        age = now - t_logical
        if age > self.spec["stale_after_s"]:
            return self._absent(
                "STALE",
                f"sample age {age}s exceeds "
                f"{self.spec['stale_after_s']}s tolerance => "
                f"STALE->ABSENT",
                t_logical, calibration_id, raw=raw)
        drift = checks.get("drift_pct")
        limit = self.spec["drift_limit_pct"]
        if drift is not None and limit is not None \
                and float(drift) > limit:
            return self._absent(
                "UNCALIBRATED",
                f"drift {drift}% exceeds {limit}% calibration "
                f"band => UNCALIBRATED->ABSENT",
                t_logical, calibration_id, raw=raw)
        if self.channel == "ODORATVS" and not checks.get(
                "warm_up_complete", True):
            return self._absent(
                "ABSENT", "warm-up incomplete => ABSENT (seat 20 "
                          "tolerances)", t_logical, calibration_id,
                raw=raw)
        if self.channel == "GVSTVS" and not checks.get(
                "rinsed", True):
            return self._absent(
                "ABSENT", "unrinsed carryover check failed => "
                          "ABSENT (seat 21 tolerances)",
                t_logical, calibration_id, raw=raw)
        if self.channel == "RSV-T3":
            axes = checks.get("axes_quality") or {}
            if axes and not any(q == "OK" for q in axes.values()):
                return self._absent(
                    "ABSENT",
                    f"no axis OK {axes}; whole reading ABSENT, "
                    f"gaps presented as gaps (seat 22)",
                    t_logical, calibration_id, raw=raw)
            if checks.get("imu_bias_ok") is False:
                return self._absent(
                    "UNCALIBRATED",
                    "IMU bias check failed at rest => "
                    "UNCALIBRATED->ABSENT (seat 22)",
                    t_logical, calibration_id, raw=raw)
        return self._absent(
            "ABSENT",
            "presented reading checks clean (calibrated, fresh, "
            "quality OK) and still stands ABSENT: PRESENTED, "
            "never SENSED -- no sensor is seated or claimed on "
            f"{self.channel}",
            t_logical, calibration_id, raw=raw)

    def seat_sensor(self, *_args, **_kwargs) -> dict:
        """Seating a sensor from code: refused, always."""
        _refuse(f"seating a sensor on {self.channel} from code "
                f"refused: spec is not sense",
                f"{self.channel} standing: {self.spec['standing']}",
                self.spec["lift"])

    def report(self) -> dict:
        return {"channel": self.channel, **self.spec,
                "calibrations_registered":
                sorted(self._calibrations),
                "sensor_claimed": False,
                "standing_output": "ABSENT (fail-closed)",
                "jung_credit": JUNG_CREDIT}


class OdoratvsChannel(HardwareChannel):
    """Seat 20: literal smell interface, ABSENT honest."""

    def __init__(self, coordinator=None):
        super().__init__("ODORATVS", coordinator)


class GvstvsChannel(HardwareChannel):
    """Seat 21: literal taste interface, ABSENT honest."""

    def __init__(self, coordinator=None):
        super().__init__("GVSTVS", coordinator)


class RsvT3Channel(HardwareChannel):
    """Seat 22: literal body-state channel beneath RSV-T3 office."""

    def __init__(self, coordinator=None):
        super().__init__("RSV-T3", coordinator)


class TactvsChannel(HardwareChannel):
    """Seat 4: TACTVS 85 in register; literal touch UNSEATED."""

    def __init__(self, coordinator=None):
        super().__init__("TACTVS", coordinator)

    def claim_touch(self, *_args, **_kwargs) -> dict:
        """Claiming literal touch: refused, UNSEATED honest."""
        _refuse("literal touch claim refused: TACTVS 85 stands "
                "in register, channel UNSEATED",
                "seat 4 (DECISION-REGISTER-SLICE-B): name seated "
                "beside RSV-T3, channel spec-only, no sensor "
                "claimed, roster 5+2 untouched; TACTVS 85 = "
                "VISVAL = CONVOKE",
                self.spec["lift"])


def hardware_report() -> dict:
    channels = [HardwareChannel(name).report()
                for name in ("ODORATVS", "GVSTVS", "RSV-T3",
                             "TACTVS")]
    return {"seats": "20-22 (+ TACTVS seat 4 brief)",
            "channels": channels,
            "common_law": "typed records only; quality != OK => "
                          "ABSENT with reason, never interpolated; "
                          "calibration mandatory and named; "
                          "absence first-class (MEMORIA RECORD)",
            "sensor_claimed": False,
            "jung_credit": JUNG_CREDIT}
