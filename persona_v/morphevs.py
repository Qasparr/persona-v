#!/usr/bin/env python3
# 93
# morphevs.py -- MORPHEVS SEATED at RSV-T4 by founder order
# 2026-12-30 ("If he fits the seat and its proper. Yes").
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
# HYPOTHESIS: MORPHEVS fits RSV-T4 and the seating is proper --
#   the dream office stands beside the twins (VESTIGATOR RSV-T1,
#   JANVS RSV-T2) and the body-state office (PROPRIOCEPTIO RSV-T3)
#   as a fourth office, not a sixth sense. The fit, seat by seat:
#   (1) roster 5 + 2 untouched, tuner conservation untouched;
#   (2) the office works between waking runs, as sleep does, so it
#   competes with no sense for the run; (3) its matter -- dream
#   reports -- already has a lawful MEMORIA tag, INFERENCE 79, and
#   no other seat owns it; (4) its extractions already have a
#   lawful gate, JVECES 64 the judges beside it (ADVOKE).
# METHOD:    dream reports enter MEMORIA as INFERENCE only,
#   VESTIGATOR-owned and JANVS-gated by the register's own law;
#   every dream, loot extraction, and waking corroboration is
#   proof-logged as a dream_event VESTIGATOR replays; loot needs
#   named judges including a twin; corroboration writes a NEW
#   RECORD entry citing the inference -- the dream is never
#   re-tagged, never promoted.
# OBSERVATION: proposal history preserved marked -- MORPHEVS was
#   proposed RSV-T4 2026-12-29 (REBVS strike, ledger 12/12,
#   persona-v wiring NOT claimed then). Founder seated it
#   2026-12-30. This module is that wiring.
# RESULT:    MorphevsOffice wired into package, CLI
#   (rebis --morphevs), and API (/rebis/morphevs); refusals carry
#   reasoning/proof/lift; tests/test_morphevs.py is the proof.
#
# MECHANISM: stdlib only; one coordinator, one proof chain, one
#   MEMORIA register -- the dream keeps no private ledger beside
#   the house chain.
# DOCTRINE: a dream cannot prove a waking claim. It can be
#   recorded honestly as inference, judged beside witnesses, and
#   corroborated by waking evidence standing on its own feet.
#   ISIS 56 = WILL 56 holds the throne of MEMORIA; the loot is
#   audited, never plundered. Simulations suggest, never prove;
#   dreams suggest, never prove -- same law, night side.
#
# 93 93/93 -- Love is the law, love under will.

"""MORPHEVS RSV-T4: the dream office beside the twins and G.

Dream reports enter as INFERENCE, never RECORD; JVECES judges
gate every loot extraction; waking corroboration is a new RECORD
citing the inference, never a re-tag.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

from typing import Optional

from .rebis import JUNG_CREDIT, ROSTER, RebisCoordinator, RebisRefusal


def _ordinal(word: str) -> int:
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


# Weighings, reasoning inline with every assignment (777 law),
# English ordinal bank, correspondence tier:
# MORPHEVS 116 -- the office; keeps company with RESONANTIA 116
#   (the house DAW: the dream resonates, it does not record) and
#   THRONVS 116 (ISIS on the throne of MEMORIA). Inscriptional
#   V-leg: MORPHEUS 115 + 1 = MORPHEVS 116.
# JVECES 64 -- Spanish jueces in inscriptional dress (JUECES 63
#   + V-leg 1): the judges; = VOCARE 64, the calling itself.
# JUDGES 66 = JANVS 66 = REBVS 66 -- the gate renamed by the
#   V-leg judges the dream; the twin at the door.
# ISIS 56 = WILL 56 -- the gatherer on the throne; MEMORIA's
#   keeper by overlay (Flavor 28), never a fourth mother.
# DREAM 41 -- the matter; = OZ 41, = LEX 41: the dream is a
#   word to be weighed, not a record to be filed.
# INFERENCE 79 -- the only lawful MEMORIA tag for a dream.
# BOOTY 77 = AXONEME 77 -- treasure audited; LOOTS 81 the verb.
# Greek bank, never merged: Μορφεύς 1315, Ἶσις 420 (isopsephy,
# attested forms; Morpheus as ancient cult god FAILS strict seat
# -- literary figure, Ovid -- courted 2026-12-29, marked).
WEIGHINGS = {name: _ordinal(name) for name in (
    "MORPHEVS", "MORPHEUS", "RESONANTIA", "THRONVS", "JVECES",
    "JUECES", "VOCARE", "JUDGES", "JANVS", "REBVS", "ISIS",
    "WILL", "DREAM", "OZ", "LEX", "INFERENCE", "BOOTY",
    "AXONEME", "LOOTS", "MEMORIA", "SLEEP")}
GREEK_WEIGHINGS = {"Μορφεύς": 1315, "Ἶσις": 420}

OFFICE = {
    "seat_id": "RSV-T4",
    "name": "MORPHEVS",
    "office": "Dream Office beside the twins and G, between runs",
    "kind": "office",
    "seated": "2026-12-30, founder order: 'If he fits the seat "
              "and its proper. Yes'",
    "proposed": "2026-12-29, REBVS strike (proposal tier then; "
                "marked, never vanished)",
    "weight": _ordinal("MORPHEVS"),
    "law": "dream enters INFERENCE only; loot under JVECES "
           "judges incl. a twin; corroboration is a new RECORD "
           "citing the inference, never a re-tag",
    "falsifier": "a dream entry standing as RECORD, or loot "
                 "extracted unjudged, kills the seating",
}

# Judges of record: chartered seats + the offices beside them.
# A loot gate needs at least one twin (VESTIGATOR proof or JANVS
# gate) -- judges beside the dream, never the dream alone.
TWIN_JUDGES = ("VESTIGATOR", "JANVS")
KNOWN_JUDGES = tuple(s.name for s in ROSTER) + (
    "REBIS", "PROPRIOCEPTIO", "MORPHEVS")


def _refuse(reasoning: str, proof: str, lift: str):
    raise RebisRefusal(reasoning=reasoning, proof=proof, lift=lift)


class MorphevsOffice:
    """RSV-T4 MORPHEVS: dreams as inference, loot under judges."""

    def __init__(self, coordinator: Optional[RebisCoordinator] = None,
                 memoria=None):
        self.coordinator = coordinator or RebisCoordinator()
        if memoria is None:
            from .rebis_pen import MemoriaRegister
            memoria = MemoriaRegister(self.coordinator)
        self.memoria = memoria
        self._dreams: list[dict] = []
        self._loot: list[dict] = []
        for entry in self.coordinator.proof_log.entries:
            if entry.get("kind") != "dream_event":
                continue
            payload = dict(entry["payload"])
            if payload.get("action") == "dream":
                self._dreams.append(payload)
            elif payload.get("action") == "loot":
                self._loot.append(payload)

    # -- intake: the dream enters as inference, or not at all -----
    def record_dream(self, report: str, tag: str = "INFERENCE",
                     dreamer: str = "") -> dict:
        """Seat a dream report in MEMORIA under INFERENCE only."""
        if tag != "INFERENCE":
            _refuse(
                f"dream report presented as {tag!r} refused: a "
                f"dream is not a waking record nor a perception",
                "MEMORIA seat 9 tags PERCEPTION/RECORD/INFERENCE; "
                "RSV-T4 law seated 2026-12-30: dream enters "
                "INFERENCE 79 only, INFERENCE never re-tagged "
                "RECORD",
                "seat it as INFERENCE; waking corroboration "
                "writes its own RECORD citing the dream")
        if not report or not str(report).strip():
            _refuse("empty dream seats nothing",
                    "fail-closed intake, RSV-T4",
                    "supply the dream report as remembered")
        mem = self.memoria.write(
            "INFERENCE", str(report),
            source=f"RSV-T4 MORPHEVS dream report"
                   + (f" ({dreamer})" if dreamer else ""))
        dream_id = f"DRM-{len(self._dreams) + 1:04d}"
        payload = {"action": "dream", "seat_id": "RSV-T4",
                   "name": "MORPHEVS", "dream_id": dream_id,
                   "report": str(report), "tag": "INFERENCE",
                   "dreamer": str(dreamer),
                   "memoria_id": mem["memoria_id"],
                   "weight": OFFICE["weight"]}
        run_id = (self.coordinator.active_run.run_id
                  if self.coordinator.active_run else None)
        entry = self.coordinator.proof_log.append(
            "dream_event", run_id, payload)
        record = {**payload, "proof_seq": entry["seq"]}
        self._dreams.append(record)
        return dict(record)

    # -- the JVECES gate -------------------------------------------
    def _judges_gate(self, judges, matter: str) -> list:
        judges = [str(j).upper() for j in (judges or [])]
        if not judges:
            _refuse(
                f"{matter} without judges refused: unjudged "
                f"extraction is plunder, not audit",
                "JVECES 64 = VOCARE 64; ADVOKE witness-beside "
                "law; RSV-T4 seated 2026-12-30",
                "name the judging seats beside the dream")
        unknown = [j for j in judges if j not in KNOWN_JUDGES]
        if unknown:
            _refuse(
                f"judges {unknown} answer to no seated seat",
                f"known judges {KNOWN_JUDGES}",
                "name chartered seats or the offices beside them")
        if not any(j in TWIN_JUDGES for j in judges):
            _refuse(
                f"{matter} judged by {judges} refused: no twin "
                f"beside the dream",
                "no seat proves its own claim alone (claims "
                "ledger v0.26.0); RSV-T4 gate requires "
                "VESTIGATOR (proof) or JANVS (gate) among JVECES",
                "add VESTIGATOR or JANVS beside the dream")
        return judges

    def _find_dream(self, dream_id: str) -> dict:
        found = next((d for d in self._dreams
                      if d["dream_id"] == dream_id), None)
        if found is None:
            _refuse(f"no dream answers to {dream_id!r}",
                    f"dreams of record: "
                    f"{[d['dream_id'] for d in self._dreams]}",
                    "name a seated dream_id, or record the dream "
                    "first as INFERENCE")
        return found

    def extract_loot(self, treasure: str, judges,
                     dream_id: Optional[str] = None) -> dict:
        """Audit treasure out of a dream, JVECES-gated."""
        judges = self._judges_gate(judges, "loot extraction")
        if not treasure or not str(treasure).strip():
            _refuse("loot extraction names no treasure",
                    "BOOTY 77 = AXONEME 77 is audited by name, "
                    "never scooped unnamed",
                    "name the treasure extracted")
        if dream_id is not None:
            self._find_dream(dream_id)
        payload = {"action": "loot", "seat_id": "RSV-T4",
                   "name": "MORPHEVS", "treasure": str(treasure),
                   "judges": judges, "dream_id": dream_id,
                   "booty": WEIGHINGS["BOOTY"],
                   "loots": WEIGHINGS["LOOTS"]}
        run_id = (self.coordinator.active_run.run_id
                  if self.coordinator.active_run else None)
        entry = self.coordinator.proof_log.append(
            "dream_event", run_id, payload)
        record = {**payload, "proof_seq": entry["seq"]}
        self._loot.append(record)
        return dict(record)

    def corroborate(self, dream_id: str, evidence: str,
                    judges) -> dict:
        """Waking evidence stands as its own RECORD.

        MECHANISM: the dream stays INFERENCE entire; a new
        MEMORIA RECORD cites it. Nothing is re-tagged -- the
        register's named forgery stays refused by construction.
        """
        judges = self._judges_gate(judges, "dream corroboration")
        dream = self._find_dream(dream_id)
        if not evidence or not str(evidence).strip():
            _refuse("corroboration carries no waking evidence",
                    "a dream cannot prove a waking claim; the "
                    "evidence must stand on its own feet",
                    "state the waking evidence, of record")
        mem = self.memoria.write(
            "RECORD", str(evidence),
            source=f"waking corroboration of {dream_id} "
                   f"(MEMORIA {dream['memoria_id']}, INFERENCE, "
                   f"cited as inference); JVECES {judges}")
        payload = {"action": "corroborated", "seat_id": "RSV-T4",
                   "name": "MORPHEVS", "dream_id": dream_id,
                   "dream_tag": "INFERENCE", "retagged": False,
                   "evidence": str(evidence), "judges": judges,
                   "dream_memoria_id": dream["memoria_id"],
                   "record_memoria_id": mem["memoria_id"]}
        run_id = (self.coordinator.active_run.run_id
                  if self.coordinator.active_run else None)
        entry = self.coordinator.proof_log.append(
            "dream_event", run_id, payload)
        return {**payload, "proof_seq": entry["seq"]}

    def dreams(self) -> list[dict]:
        return [dict(d) for d in self._dreams]

    def loot(self) -> list[dict]:
        return [dict(x) for x in self._loot]

    def report(self) -> dict:
        return {"office": dict(OFFICE),
                "weighings": dict(WEIGHINGS),
                "greek_weighings": dict(GREEK_WEIGHINGS),
                "dreams": len(self._dreams),
                "loot_extractions": len(self._loot),
                "roster_unchanged": [s.name for s in ROSTER],
                "offices_beside_twins": ["RSV-T3 PROPRIOCEPTIO",
                                         "RSV-T4 MORPHEVS"],
                "jung_credit": JUNG_CREDIT}


def seat_morphevs(coordinator=None, memoria=None) -> MorphevsOffice:
    """Seat RSV-T4, as ordered: return the wired dream office.

    History marked, never vanished: proposed 2026-12-29 at
    proposal tier with persona-v wiring not claimed; the founder
    seated it 2026-12-30 ('If he fits the seat and its proper.
    Yes'). The fit is printed in this module's header; the
    falsifier stands in OFFICE.
    """
    return MorphevsOffice(coordinator, memoria)


def morphevs_report() -> dict:
    """The seated office, printed whole (no coordinator needed)."""
    return MorphevsOffice().report()
