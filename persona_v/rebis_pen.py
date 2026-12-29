#!/usr/bin/env python3
# 93
# rebis_pen.py -- REBIS pen seats 1-10, BUILT as interfaces.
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
# HYPOTHESIS: the ten founder pen seats of record (UNBUILT board
#   2026-12-29, seats 1-10), synergy-decided CONSTRUCTED in
#   DECISION-REGISTER-SLICE-B, can stand as wired mechanism WITHOUT
#   usurping the pen: (1) a ratification record that records the
#   synergy table NOT RATIFIED and accepts ratify/revise/strike
#   only as founder acts, (2) JANVS dual-face -- ingress
#   Cancer/Chariot, verdict Libra/Adjustment, (3) QVBR Reading A
#   wired as a quantized-bitrate check, Reading B NOT-SEATED
#   behind a named gate, (4) TACTVS 85 seated in register, channel
#   UNSEATED (persona_v/rebis_hardware.py), (5) VOCALIS-A /
#   VOCALIS-M seam separately named, bridged only through REBIS,
#   (6) AUDITVS 96 charter / AVDITVS 97 variant flagged, never
#   merged, (7) CONVOKE authority-presence mandatory (vocare.py;
#   UNKNOWN fails closed at EVOKE), (8) RSV-T3 per-run assignment
#   between runs only, expiring with the run, (9) MEMORIA temporal
#   register PERCEPTION/RECORD/INFERENCE, VESTIGATOR-owned,
#   JANVS-gated, (10) EVOKE audible response (persona_v/evoke.py).
# METHOD:    every seat writes into the SAME hash-chained proof log
#   (new kinds ratification_event, memoria_event, vocalis_event,
#   rsvt3_assignment seated in rebis.py); VESTIGATOR legality
#   replay judges the new kinds too, so a forged desk ratification
#   or untagged memoria write fails even with honest hashes.
#   Fail-closed throughout: every refusal carries reasoning, proof,
#   and lift -- a gate without them is a claim, not a finding.
# OBSERVATION: see tests/test_rebis_pen.py -- every law asserted,
#   including forged-entry legality catches.
# RESULT:    below, in mechanism. Tier CONSTRUCTED wiring under the
#   founder's build order 2026-12-29 ("Build UNBUILT 22 REBIS
#   seats"); his pen revises, ratifies, or strikes. NO founder
#   ratification is claimed anywhere in this module.
#
# MECHANISM: stdlib only. Weighings are computed (English ordinal
#   A=1..Z=26), never asserted: AUDITVS 96, AVDITVS 97, TACTVS 85,
#   VOCALIS 81, MEMORIA 74, JANVS 66, QVBR 59, EVOKE 58.
# DOCTRINE:  synergy, not argument: these interfaces extend charter
#   law, they do not compete with it. Roster 5 + 2 (+ RSV-T3
#   office) untouched; touch literal UNSEATED honest.
#
# 93 93/93 -- Love is the law, love under will.

"""REBIS pen seats 1-10: ratification record, JANVS dual face, QVBR,
VOCALIS seam, AUDITVS alias law, RSV-T3 per-run assignment, MEMORIA.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

from typing import Optional

from .rebis import (ANCHORS, ASSIGNABLE_GENDERS, DECIDED_PERSONALITY,
                    FOUNDER, JUNG_CREDIT, ROSTER, RebisCoordinator,
                    RebisRefusal, janvs_gate, seat,
                    vestigator_proof_check)


class PenSeatRefusal(RebisRefusal):
    """A pen-seat gate refusal: reasoning, proof, lift."""


def _refuse(reasoning: str, proof: str, lift: str):
    raise PenSeatRefusal(reasoning=reasoning, proof=proof, lift=lift)


def ordinal(word: str) -> int:
    """English ordinal weighing A=1..Z=26, computed not asserted."""
    return sum(ord(c) - 64 for c in str(word).upper() if c.isalpha())


# Weighings of record, reasoning inline (777 law), correspondence tier:
# AUDITVS 96 charter (one U kept by charter, deliberate -1);
# AVDITVS 97 strict longlegged of AUDITUS 95 (two U->V, +2).
# TACTVS 85 = VISVAL = CONVOKE: touch weighs with sight and summons.
# VOCALIS 81; MEMORIA 74; JANVS 66 (JANUS 65, +1 V-leg); QVBR 59;
# EVOKE 58 = ADVOKE = LVX = TABVLA = STAR.
WEIGHINGS = {w: ordinal(w) for w in (
    "AUDITVS", "AVDITVS", "TACTVS", "VOCALIS", "MEMORIA", "JANVS",
    "QVBR", "EVOKE", "CONVOKE", "PERCEPTION", "RECORD", "INFERENCE")}


# -- Seat 1: ratification record mechanism -----------------------------------
# DOCTRINE: delegation decides below verdict seats; ratification IS
# the verdict seat. So the synergy table is recorded standing as a
# working instrument, tier CONSTRUCTED, ratification_claimed=False
# in proof itself. Ratify/revise/strike accept only an act naming
# the founder entire; the desk cannot authenticate him and the
# record says so (authentication NOT-SEATED, printed, not hidden).
# A desk actor attempting any of the three refuses fail-closed.

SYNERGY_TABLE = {
    "personality": {sid: {"lettering": v[0], "taro_trait": v[1],
                          "gmega_phase_hz": v[2]}
                    for sid, v in DECIDED_PERSONALITY.items()},
    "anchors": dict(ANCHORS),
    "qvbr_reading": "A (quantized bitrate, fail-closed); "
                    "Reading B NOT-SEATED",
    "janvs_faces": "ingress Cancer/Chariot VII; verdict "
                   "Libra/Adjustment VIII (seat 2)",
    "tier": "CONSTRUCTED",
    "standing": "DECIDED-IN-SYNERGY, NOT RATIFIED",
    "decided": "2026-12-25 personality table; 2026-12-29 slice B "
               "seats 1-10, 20-22 (DECISION-REGISTER-SLICE-B)",
    "lift": "founder ratifies, revises, or strikes",
}


class RatificationRecord:
    """Seat 1: the synergy table of record; founder acts only."""

    def __init__(self, coordinator: Optional[RebisCoordinator] = None):
        self.coordinator = coordinator or RebisCoordinator()
        self.standing = "decided_in_synergy_not_ratified"
        self.revisions: list[dict] = []
        self._recorded = False
        for entry in self.coordinator.proof_log.entries:
            if entry.get("kind") == "ratification_event":
                self._apply(entry["payload"])

    def _apply(self, p: dict) -> None:
        action = p.get("action")
        if action == "recorded":
            self._recorded = True
        elif action == "ratified":
            self.standing = "ratified"
        elif action == "revised":
            self.standing = "revised"
            self.revisions.append(dict(p.get("changes") or {}))
        elif action == "struck":
            self.standing = "struck"

    def _log(self, payload: dict) -> dict:
        run_id = (self.coordinator.active_run.run_id
                  if self.coordinator.active_run else None)
        return self.coordinator.proof_log.append(
            "ratification_event", run_id, payload)

    def record_table(self) -> dict:
        """Enter the synergy table into proof, NOT RATIFIED."""
        if self._recorded:
            _refuse("the synergy table already stands recorded; a "
                    "second recording would forge a proof event",
                    "ratification_event action=recorded is already "
                    "in the chain",
                    "ratify, revise, or strike the table of record")
        entry = self._log({
            "action": "recorded", "tier": "CONSTRUCTED",
            "ratification_claimed": False,
            "standing": SYNERGY_TABLE["standing"],
            "table": SYNERGY_TABLE})
        self._recorded = True
        return {"recorded_seq": entry["seq"], **self.report()}

    def _founder_act(self, action: str, actor: str) -> None:
        if actor != FOUNDER:
            _refuse(f"{action} by {actor!r} refused: ratification "
                    f"is the founder's verdict seat alone",
                    "seat 1 (DECISION-REGISTER-SLICE-B): synergy "
                    "adopts-without-ratifying; claiming or "
                    "performing ratification at the desk falsifies "
                    "the register",
                    f"the founder ({FOUNDER}) ratifies, revises, "
                    f"or strikes by his own act, recorded here")
        if self.standing == "struck":
            _refuse(f"{action} refused: the table stands struck; "
                    f"the disposition is marked, never vanished",
                    "a struck table is terminal in this record; "
                    "revival is a new seating, not an edit",
                    "seat a fresh table/record by founder order")
        if not self._recorded:
            self.record_table()

    def ratify(self, actor: str, note: str = "") -> dict:
        """Record a founder ratification act. Desk cannot claim it."""
        self._founder_act("ratify", actor)
        if self.standing == "ratified":
            _refuse("already ratified of record; a second "
                    "ratification forges a proof event",
                    "standing is ratified in the chain",
                    "revise or strike, or leave it standing")
        entry = self._log({
            "action": "ratified", "actor": actor, "note": str(note),
            "authentication": "presented as founder act; desk "
                              "authentication NOT-SEATED, not "
                              "claimed"})
        self.standing = "ratified"
        return {"ratified_seq": entry["seq"], **self.report()}

    def revise(self, actor: str, changes: dict,
               note: str = "") -> dict:
        """Record a founder revision: named changes, never silent."""
        self._founder_act("revise", actor)
        if not isinstance(changes, dict) or not changes:
            _refuse("revision names no changes",
                    "a revision without coordinates is a claim, "
                    "not a red pen",
                    "name the seats/fields revised and their new "
                    "values")
        entry = self._log({
            "action": "revised", "actor": actor,
            "changes": {str(k): str(v) for k, v in changes.items()},
            "note": str(note),
            "authentication": "presented as founder act; desk "
                              "authentication NOT-SEATED, not "
                              "claimed"})
        self.standing = "revised"
        self.revisions.append(dict(changes))
        return {"revised_seq": entry["seq"], **self.report()}

    def strike(self, actor: str, reason: str) -> dict:
        """Record a founder strike. Marked, never vanished."""
        self._founder_act("strike", actor)
        if not reason or not str(reason).strip():
            _refuse("strike carries no reason",
                    "dispositions are marked with their grounds, "
                    "never vanished",
                    "state the grounds of the strike")
        entry = self._log({
            "action": "struck", "actor": actor,
            "reason": str(reason),
            "authentication": "presented as founder act; desk "
                              "authentication NOT-SEATED, not "
                              "claimed"})
        self.standing = "struck"
        return {"struck_seq": entry["seq"], **self.report()}

    @property
    def ratification_claimed(self) -> bool:
        """True only on a logged founder ratification. Never else."""
        return self.standing == "ratified"

    def report(self) -> dict:
        return {"seat": 1, "standing": self.standing,
                "ratification_claimed": self.ratification_claimed,
                "founder_ratification": (
                    "of record (founder act logged)"
                    if self.ratification_claimed else
                    "NOT CLAIMED -- synergy-decided CONSTRUCTED "
                    "working instrument, revisable by founder pen"),
                "table": SYNERGY_TABLE,
                "revisions": [dict(r) for r in self.revisions],
                "lift": SYNERGY_TABLE["lift"],
                "jung_credit": JUNG_CREDIT}


# -- Seat 2: JANVS dual face --------------------------------------------------
# DOCTRINE: Janus is two-faced by definition, so the synergy is
# structural, not a compromise: ingress Cancer/Chariot receives and
# carries in; verdict Libra/Adjustment weighs and adjusts (Ma'at
# balance). Neither struck. Falsifier: a run where ingress and
# verdict must be the same act -- then founder tap.

JANVS_FACES = {
    "in": {"face": "ingress", "sign": "Cancer",
           "trump": "Chariot VII", "office": "receives, carries in",
           "greek": "Καρκίνος 471, ἅρμα 142 (attested)"},
    "out": {"face": "verdict", "sign": "Libra",
            "trump": "Adjustment VIII",
            "office": "weighs, adjusts; Ma'at balance",
            "greek": "Ζυγός 680, δίκη 42 (attested)"},
}


def janvs_face(direction: str) -> dict:
    """The face JANVS presents in a direction. Fail-closed."""
    face = JANVS_FACES.get(str(direction))
    if face is None:
        _refuse(f"{direction!r} is not a gate direction; JANVS "
                f"faces two ways only",
                "seat 2: ingress face Cancer/Chariot ('in'), "
                "verdict face Libra/Adjustment ('out')",
                "present at the 'in' face or the 'out' face")
    return {"seat": 2, "direction": direction, **face,
            "weight": WEIGHINGS["JANVS"], "tier": "CONSTRUCTED "
            "(DECIDED synergy 2026-12-29; ratification not claimed)",
            "lift": "founder tap seats one face primary, or "
                    "confirms dual-face",
            "jung_credit": JUNG_CREDIT}


def janvs_dual_face_gate(direction: str, verdict=None,
                         subject: str = "") -> dict:
    """janvs_gate with its face named: Cancer in, Libra out."""
    face = janvs_face(direction)  # refuses bad direction first
    gate = janvs_gate(direction, verdict,
                      subject=subject or "the matter presented")
    return {"office": "JANVS", "direction": gate.direction,
            "face": face["face"], "sign": face["sign"],
            "trump": face["trump"], "admitted": gate.admitted,
            "reasoning": gate.reasoning, "proof": gate.proof,
            "lift": gate.lift, "jung_credit": JUNG_CREDIT}


# -- Seat 3: QVBR Reading A wired, Reading B NOT-SEATED -----------------------
# DOCTRINE: Reading A (quantized bitrate, fail-closed) stands
# wired; Reading B (literal quantum) held NOT-SEATED, named, never
# vanished. The ladder is CONSTRUCTED wiring: seated kbps quanta
# doubling-ish from 16 to 512; an off-ladder bitrate refuses with
# its nearest quanta named -- quantization is checked, not fudged.

QVBR_LADDER_KBPS = (16, 24, 32, 48, 64, 96, 128, 192, 256, 320, 512)


def qvbr_check(bitrate_kbps, reading: str = "A") -> dict:
    """Reading A check: bitrate seated exactly on the QVBR ladder."""
    if str(reading).upper() != "A":
        return qvbr_reading_b()
    if isinstance(bitrate_kbps, bool) \
            or not isinstance(bitrate_kbps, (int, float)) \
            or float(bitrate_kbps) != int(bitrate_kbps):
        _refuse(f"bitrate {bitrate_kbps!r} is not a whole kbps "
                f"quantum",
                "QVBR Reading A: quantized bitrate, fail-closed; "
                f"seated ladder {QVBR_LADDER_KBPS} kbps",
                "present a whole-kbps bitrate on the ladder")
    kbps = int(bitrate_kbps)
    if kbps not in QVBR_LADDER_KBPS:
        below = max((q for q in QVBR_LADDER_KBPS if q < kbps),
                    default=None)
        above = min((q for q in QVBR_LADDER_KBPS if q > kbps),
                    default=None)
        _refuse(f"bitrate {kbps} kbps is off the QVBR ladder",
                f"Reading A quanta {QVBR_LADDER_KBPS}; nearest "
                f"seated quanta below={below} above={above} -- "
                f"quantization checked, never rounded silently",
                f"quantize to a seated quantum (below {below} / "
                f"above {above}) by deliberate choice")
    return {"seat": 3, "reading": "A", "standing": "WIRED",
            "bitrate_kbps": kbps, "ladder_kbps": QVBR_LADDER_KBPS,
            "weight": WEIGHINGS["QVBR"],
            "reasoning": "quantized bitrate seated exactly on the "
                         "ladder; fail-closed off it",
            "jung_credit": JUNG_CREDIT}


def qvbr_reading_b(*_args, **_kwargs) -> dict:
    """Reading B gate: literal quantum NOT-SEATED. Always refuses."""
    _refuse("QVBR Reading B (literal quantum) is NOT-SEATED; no "
            "literal-quantum mechanism stands wired",
            "seat 3 (DECISION-REGISTER-SLICE-B): Reading A "
            "quantized bitrate stands wired; Reading B held "
            "NOT-SEATED, named, never vanished. QVBR 59; "
            "QUANTUM 107, QVANTVM 109",
            "a seated literal-quantum mechanism with measured "
            "behaviour distinct from Reading A, founder-seated")


def qvbr_report() -> dict:
    return {"seat": 3, "weight": WEIGHINGS["QVBR"],
            "reading_a": "quantized bitrate, WIRED, fail-closed "
                         f"ladder {QVBR_LADDER_KBPS} kbps",
            "reading_b": "literal quantum, NOT-SEATED (gate: "
                         "qvbr_reading_b refuses with lift)",
            "lift": "founder-seated literal-quantum mechanism, "
                    "measured distinct from Reading A",
            "jung_credit": JUNG_CREDIT}


# -- Seat 5: VOCALIS sensory/motor seam ---------------------------------------
# DOCTRINE: seam seated as two named sides -- VOCALIS-A (afferent,
# heard voice) and VOCALIS-M (motor, produced voice) -- bridged
# only through REBIS, never direct; the aphonia lesson preserved
# structurally: either side may stand zeroed while the other works.

class VocalisSeam:
    """VOCALIS-A hears, VOCALIS-M produces, REBIS bridges."""

    SIDES = ("VOCALIS-A", "VOCALIS-M")

    def __init__(self, coordinator: Optional[RebisCoordinator] = None):
        self.coordinator = coordinator
        self.afferent_enabled = True
        self.motor_enabled = True
        self.heard: list[dict] = []
        self.produced: list[dict] = []
        self.bridged: list[dict] = []

    def _log(self, side: str, payload: dict) -> None:
        if self.coordinator is not None:
            run_id = (self.coordinator.active_run.run_id
                      if self.coordinator.active_run else None)
            self.coordinator.proof_log.append(
                "vocalis_event", run_id,
                {"side": side, "direct_coupling": False, **payload})

    def hear(self, stimulus: str) -> dict:
        """VOCALIS-A: heard voice enters, named afferent."""
        if not self.afferent_enabled:
            _refuse("VOCALIS-A stands zeroed; nothing is heard",
                    "seat 5 seam: afferent side separately named "
                    "and separately zeroable (aphonia lesson)",
                    "re-enable VOCALIS-A, or produce on VOCALIS-M "
                    "which stands independent")
        if not stimulus or not str(stimulus).strip():
            _refuse("VOCALIS-A presented no stimulus",
                    "heard voice is a presented stimulus, named",
                    "present the stimulus")
        record = {"side": "VOCALIS-A", "stimulus": str(stimulus),
                  "heard_id": f"heard-{len(self.heard) + 1}"}
        self.heard.append(record)
        self._log("VOCALIS-A", {"stimulus": str(stimulus),
                                "heard_id": record["heard_id"]})
        return dict(record)

    def produce(self, text: str) -> dict:
        """VOCALIS-M: produced voice originates on the motor side."""
        if not self.motor_enabled:
            _refuse("VOCALIS-M stands zeroed; nothing is produced",
                    "seat 5 seam: motor side separately named and "
                    "separately zeroable (aphonia lesson)",
                    "re-enable VOCALIS-M, or hear on VOCALIS-A "
                    "which stands independent")
        if not text or not str(text).strip():
            _refuse("VOCALIS-M presented no text to produce",
                    "produced voice originates named, on the "
                    "motor side",
                    "present the text")
        record = {"side": "VOCALIS-M", "text": str(text),
                  "produced_id": f"produced-{len(self.produced) + 1}"}
        self.produced.append(record)
        self._log("VOCALIS-M", {"text": str(text),
                                "produced_id": record["produced_id"]})
        return dict(record)

    def direct_echo(self, heard_id: str) -> dict:
        """Direct A->M coupling: refused, always. REBIS bridges."""
        _refuse(f"direct VOCALIS-A -> VOCALIS-M echo of "
                f"{heard_id!r} refused: the seam is never direct",
                "seat 5 (DECISION-REGISTER-SLICE-B): sides "
                "bridged only through REBIS, never direct; "
                "aphonia lesson preserved structurally",
                "bridge through REBIS (rebis_bridge), which "
                "records the crossing in proof")

    def rebis_bridge(self, heard_id: str, text: Optional[str] = None
                     ) -> dict:
        """REBIS carries a heard record across to production."""
        heard = next((h for h in self.heard
                      if h["heard_id"] == heard_id), None)
        if heard is None:
            _refuse(f"no heard record answers to {heard_id!r}",
                    f"heard of record: "
                    f"{[h['heard_id'] for h in self.heard]}",
                    "hear on VOCALIS-A first, then bridge")
        produced = self.produce(
            text if text is not None else heard["stimulus"])
        record = {"side": "REBIS-BRIDGE", "heard_id": heard_id,
                  "produced_id": produced["produced_id"],
                  "direct_coupling": False}
        self.bridged.append(record)
        self._log("REBIS-BRIDGE", {"heard_id": heard_id,
                                   "produced_id":
                                   produced["produced_id"]})
        return dict(record)

    def report(self) -> dict:
        return {"seat": 5, "sides": list(self.SIDES),
                "afferent": "VOCALIS-A (heard voice)",
                "motor": "VOCALIS-M (produced voice)",
                "bridge": "REBIS only; direct A->M refused",
                "weight": WEIGHINGS["VOCALIS"],
                "afferent_enabled": self.afferent_enabled,
                "motor_enabled": self.motor_enabled,
                "heard": len(self.heard),
                "produced": len(self.produced),
                "bridged": len(self.bridged),
                "lift": "founder gloss merges, renames, or "
                        "confirms the seam",
                "jung_credit": JUNG_CREDIT}


# -- Seat 6: AUDITVS 96 charter / AVDITVS 97 variant, never merged ------------
# DOCTRINE: charter spelling AUDITVS 96 governs in code; AVDITVS 97
# registered as flagged variant, never merged, both weighed. Proof:
# strict longlegged of AUDITUS 95 is AVDITVS 97 (two U->V, +2, no
# final vowel to drop); AUDITVS keeps one U by charter -- a
# deliberate -1, not an error. The resolver returns the variant
# flagged; canonicalizing/merging it refuses.

AUDITVS_CHARTER = {"name": "AUDITVS", "weight": WEIGHINGS["AUDITVS"],
                   "standing": "charter spelling, governs in code",
                   "seat_id": "RSV-1"}
AVDITVS_VARIANT = {"name": "AVDITVS", "weight": WEIGHINGS["AVDITVS"],
                   "standing": "flagged variant, never merged",
                   "seat_id": None}


def resolve_auditvs(name: str) -> dict:
    """Resolve a hearing-seat spelling without merging the variant."""
    key = str(name).strip().upper()
    if key == "AUDITVS":
        return {**AUDITVS_CHARTER, "merged": False,
                "variant_flagged": "AVDITVS 97 stands flagged, "
                                   "unmerged",
                "jung_credit": JUNG_CREDIT}
    if key == "AVDITVS":
        return {**AVDITVS_VARIANT, "merged": False,
                "canonical": None,
                "reasoning": "AVDITVS 97 is the strict longlegged "
                             "of AUDITUS 95; AUDITVS 96 keeps one "
                             "U by charter, a deliberate -1. The "
                             "variant is flagged, never merged "
                             "into the charter seat",
                "lift": "founder pen picks one spelling as sole "
                        "form",
                "jung_credit": JUNG_CREDIT}
    _refuse(f"{name!r} is neither AUDITVS nor its flagged variant",
            "seat 6 register: AUDITVS 96 charter, AVDITVS 97 "
            "variant, no third spelling seated",
            "name AUDITVS (charter) or AVDITVS (flagged variant)")


def merge_auditvs_variant(*_args, **_kwargs) -> dict:
    """Merging AVDITVS into AUDITVS: refused, always."""
    _refuse("merging AVDITVS 97 into AUDITVS 96 refused: the "
            "variant is flagged, never merged",
            "seat 6 (DECISION-REGISTER-SLICE-B): both weighed, "
            "charter governs in code, variant stands of record; "
            "seat() likewise refuses AVDITVS as unchartered",
            "founder pen picks one spelling as sole form; until "
            "then both stand, unmerged")


# -- Seat 8: RSV-T3 per-run assignment, between runs only ---------------------
# DOCTRINE: office stands unassigned between runs; REBIS may assign
# per-run, assignment logged in proof, expires with the run. No
# standing gender/lettering claimed. Mechanism owns the run
# boundary it binds to: assign in the between-runs window, activate
# at run start, expire at run end -- all three proof-logged.

class RsvT3Assignment:
    """PROPRIOCEPTIO RSV-T3 assignment: per-run, never standing."""

    def __init__(self, coordinator: Optional[RebisCoordinator] = None):
        self.coordinator = coordinator or RebisCoordinator()
        self._pending: Optional[dict] = None   # assigned, next run
        self._active: Optional[dict] = None    # bound to open run
        for entry in self.coordinator.proof_log.entries:
            if entry.get("kind") == "rsvt3_assignment":
                self._apply(entry["payload"])
            elif entry.get("kind") == "run_ended" and self._active:
                # A run ended outside this mechanism still expires
                # the assignment: expiry rides the run, not us.
                self._active = None

    def _apply(self, p: dict) -> None:
        if p.get("action") == "assigned":
            self._pending = {"gender": p.get("gender"),
                             "lettering": p.get("lettering")}
        elif p.get("action") == "activated":
            self._active = {"gender": p.get("gender"),
                            "lettering": p.get("lettering"),
                            "run_id": p.get("run_id")}
            self._pending = None
        elif p.get("action") == "expired":
            self._active = None

    def _log(self, payload: dict) -> dict:
        run_id = payload.get("run_id") or (
            self.coordinator.active_run.run_id
            if self.coordinator.active_run else None)
        return self.coordinator.proof_log.append(
            "rsvt3_assignment", run_id,
            {"seat_id": "RSV-T3", "standing_claimed": False,
             **payload})

    @property
    def current(self) -> Optional[dict]:
        """Assignment bound to the open run, else None (unassigned)."""
        if self.coordinator.active_run is None:
            return None
        return dict(self._active) if self._active else None

    def assign_next_run(self, gender: str,
                        lettering: Optional[str] = None) -> dict:
        """REBIS assigns RSV-T3 for the next run, between runs only."""
        if self.coordinator.active_run is not None:
            _refuse(f"RSV-T3 assignment refused mid-run: run "
                    f"{self.coordinator.active_run.run_id!r} is "
                    f"active and the office stands "
                    f"{self.current} for its whole course",
                    "seat 8 + charter §III analog: assignment "
                    "between runs only, per-run, expires with "
                    "the run",
                    "end the run, then assign in the between-runs "
                    "window")
        if gender not in ASSIGNABLE_GENDERS:
            _refuse(f"{gender!r} is not an assignable gender",
                    f"assignable genders are {ASSIGNABLE_GENDERS}; "
                    f"no standing assignment is claimed either way",
                    f"assign one of {ASSIGNABLE_GENDERS} for the "
                    f"next run, or leave the office unassigned")
        entry = self._log({"action": "assigned", "gender": gender,
                           "lettering": lettering,
                           "assigned_by": "REBIS"})
        self._pending = {"gender": gender, "lettering": lettering}
        return {"seat": 8, "pending": dict(self._pending),
                "proof_seq": entry["seq"],
                "standing": "per-run assignment pending; office "
                            "unassigned until the run opens, "
                            "expires when it ends",
                "jung_credit": JUNG_CREDIT}

    def start_run(self, run_id: Optional[str] = None) -> dict:
        """Open a run; a pending assignment activates bound to it."""
        run = self.coordinator.start_run(run_id)
        activated = None
        if self._pending is not None:
            entry = self._log({"action": "activated",
                               "run_id": run.run_id,
                               **self._pending})
            self._active = {**self._pending, "run_id": run.run_id}
            self._pending = None
            activated = {"assignment": dict(self._active),
                         "proof_seq": entry["seq"]}
        return {"run_id": run.run_id, "activated": activated,
                "assignment": self.current,
                "jung_credit": JUNG_CREDIT}

    def end_run(self) -> dict:
        """Close the run; the per-run assignment expires with it."""
        run = self.coordinator.end_run()
        expired = None
        if self._active is not None:
            entry = self._log({"action": "expired",
                               "run_id": run.run_id,
                               "gender": self._active["gender"],
                               "lettering":
                               self._active.get("lettering")})
            expired = {"assignment": dict(self._active),
                       "proof_seq": entry["seq"]}
            self._active = None
        return {"run_id": run.run_id, "expired": expired,
                "assignment": None,
                "standing": "office unassigned between runs; no "
                            "standing gender/lettering claimed",
                "jung_credit": JUNG_CREDIT}

    def set_standing(self, *_args, **_kwargs) -> dict:
        """A standing RSV-T3 assignment: refused, always."""
        _refuse("standing RSV-T3 assignment refused: the office "
                "stands unassigned between runs",
                "seat 8 (DECISION-REGISTER-SLICE-B): per-run "
                "assignment only, logged, expires with the run; "
                "no standing gender/lettering claimed",
                "founder seating of a standing assignment")

    def report(self) -> dict:
        return {"seat": 8, "office": "RSV-T3 PROPRIOCEPTIO",
                "current": self.current,
                "pending": dict(self._pending)
                if self._pending else None,
                "standing_assignment": None,
                "standing": "unassigned between runs; per-run "
                            "assignment between runs only",
                "lift": "founder seating of a standing assignment",
                "jung_credit": JUNG_CREDIT}


# -- Seat 9: MEMORIA temporal register -----------------------------------------
# DOCTRINE: seated VESTIGATOR-owned, JANVS-gated writes; every
# entry tagged exactly one of PERCEPTION 121 / RECORD 63 /
# INFERENCE 79; untagged write refused fail-closed; INFERENCE may
# never be re-tagged RECORD. Entries immutable: correction is a
# new entry, marked, never an edit.

MEMORIA_TAGS = ("PERCEPTION", "RECORD", "INFERENCE")


class MemoriaRegister:
    """MEMORIA 74: temporal register, owner VESTIGATOR, JANVS gate."""

    def __init__(self, coordinator: Optional[RebisCoordinator] = None):
        self.coordinator = coordinator or RebisCoordinator()
        self.owner = "VESTIGATOR"
        self._entries: list[dict] = []
        for entry in self.coordinator.proof_log.entries:
            if entry.get("kind") == "memoria_event":
                self._entries.append(dict(entry["payload"]))

    def write(self, tag: Optional[str], text: str,
              source: str = "") -> dict:
        """JANVS-gated write under exactly one temporal tag."""
        if tag not in MEMORIA_TAGS:
            _refuse(f"memoria write tag {tag!r} refused: untagged "
                    f"or off-register memory does not enter",
                    f"seat 9: every entry tagged exactly one of "
                    f"{MEMORIA_TAGS} (PERCEPTION 121 / RECORD 63 / "
                    f"INFERENCE 79); untagged write refused "
                    f"fail-closed",
                    "tag the entry PERCEPTION (sensed now), RECORD "
                    "(of record), or INFERENCE (inferred, never "
                    "later RECORD)")
        if not text or not str(text).strip():
            _refuse("memoria write carries no text",
                    "the register records what is remembered, "
                    "named",
                    "state the entry")
        verdict = vestigator_proof_check(
            self.coordinator.proof_log.entries)
        gate = janvs_gate("in", verdict,
                          subject=f"memoria {tag} write")
        if not gate.admitted:
            _refuse(f"JANVS refuses memoria write at the ingress "
                    f"face (Cancer/Chariot): {gate.reasoning}",
                    gate.proof, gate.lift)
        memoria_id = f"MEM-{len(self._entries) + 1:04d}"
        payload = {"memoria_id": memoria_id, "tag": tag,
                   "text": str(text), "source": str(source),
                   "owner": self.owner, "janvs_admitted": True,
                   "janvs_face": "ingress Cancer/Chariot VII"}
        run_id = (self.coordinator.active_run.run_id
                  if self.coordinator.active_run else None)
        entry = self.coordinator.proof_log.append(
            "memoria_event", run_id, payload)
        record = {**payload, "proof_seq": entry["seq"]}
        self._entries.append(record)
        return dict(record)

    def record_absence(self, channel: str, reason: str) -> dict:
        """Absence is a first-class RECORD (hardware seats 20-22)."""
        return self.write(
            "RECORD",
            f"ABSENT: {channel} -- {reason}",
            source=f"hardware channel {channel} fail-closed")

    def retag(self, memoria_id: str, new_tag: str) -> dict:
        """Re-tagging refused; INFERENCE->RECORD named expressly."""
        found = next((e for e in self._entries
                      if e["memoria_id"] == memoria_id), None)
        if found is None:
            _refuse(f"no memoria entry answers to {memoria_id!r}",
                    f"entries of record: "
                    f"{[e['memoria_id'] for e in self._entries]}",
                    "name a seated memoria_id")
        if found["tag"] == "INFERENCE" and new_tag == "RECORD":
            _refuse(f"{memoria_id} is INFERENCE and may never be "
                    f"re-tagged RECORD",
                    "seat 9 law: inference dressed as record is "
                    "the register's named forgery; VESTIGATOR "
                    "replay enforces tag/owner/gate on every entry",
                    "write a new RECORD entry on its own evidence, "
                    "citing the inference as inference")
        _refuse(f"memoria entries are immutable; {memoria_id} "
                f"stands {found['tag']}",
                "correction is a new entry, marked, never an "
                "edit of the temporal register",
                "write a correcting entry under its true tag")

    def entries(self, tag: Optional[str] = None) -> list[dict]:
        if tag is not None and tag not in MEMORIA_TAGS:
            _refuse(f"tag {tag!r} is not a memoria tag",
                    f"seated tags are {MEMORIA_TAGS}",
                    "query PERCEPTION, RECORD, or INFERENCE")
        return [dict(e) for e in self._entries
                if tag is None or e["tag"] == tag]

    def report(self) -> dict:
        counts = {t: len(self.entries(t)) for t in MEMORIA_TAGS}
        return {"seat": 9, "name": "MEMORIA",
                "weight": WEIGHINGS["MEMORIA"], "owner": self.owner,
                "gate": "JANVS ingress (Cancer/Chariot)",
                "tags": list(MEMORIA_TAGS), "counts": counts,
                "law": "untagged refused; INFERENCE never "
                       "re-tagged RECORD; entries immutable",
                "lift": "founder seats otherwise or strikes",
                "jung_credit": JUNG_CREDIT}


# -- The board, printed ---------------------------------------------------------
SEATS_1_10 = (
    (1, "ratification record -- synergy table NOT RATIFIED, "
        "founder ratify/revise/strike API", "RatificationRecord"),
    (2, "JANVS dual face -- ingress Cancer/Chariot, verdict "
        "Libra/Adjustment", "janvs_face / janvs_dual_face_gate"),
    (3, "QVBR Reading A wired check; Reading B NOT-SEATED gate",
     "qvbr_check / qvbr_reading_b"),
    (4, "TACTVS 85 seat in register, channel CONSTRUCTED brief, "
        "literal touch UNSEATED", "rebis_hardware.TactvsChannel"),
    (5, "VOCALIS-A sensory / VOCALIS-M motor seam, REBIS bridge",
     "VocalisSeam"),
    (6, "AUDITVS 96 charter / AVDITVS 97 variant flagged, "
        "never merged", "resolve_auditvs / merge_auditvs_variant"),
    (7, "CONVOKE authority-presence mandatory, UNKNOWN fails "
        "closed downstream", "vocare.VocareLifecycle.convoke"),
    (8, "RSV-T3 per-run assignment, between runs only, expires "
        "with run", "RsvT3Assignment"),
    (9, "MEMORIA temporal register, VESTIGATOR-owned, JANVS-gated",
     "MemoriaRegister"),
    (10, "EVOKE audible response, opt-in, silence without "
         "presence", "evoke.render_evoke"),
)


def pen_seats_report() -> dict:
    return {"seats": [{"seat": n, "name": name, "surface": surface,
                       "standing": "BUILT 2026-12-29 interface "
                                   "(tier CONSTRUCTED synergy-"
                                   "decided; founder ratification "
                                   "NOT claimed; pen revises)"}
                      for n, name, surface in SEATS_1_10],
            "weighings": dict(WEIGHINGS),
            "roster_unchanged": [s.name for s in ROSTER],
            "jung_credit": JUNG_CREDIT}
