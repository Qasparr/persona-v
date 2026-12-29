#!/usr/bin/env python3
# 93
# vocare.py -- VOCARE lifecycle: the six verbs as REBIS run surface.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Classification: Enterprise - Educational - Research & Development
# Method of Science, Aim of Religion
# Date: XXVIII day of December, Dies Lunae, Sol in Capricorn,
#       Anno V:xii e.n. (2026 e.v.)
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# EPIGRAPH: "Method of Science, Aim of Religion."
#
# HYPOTHESIS: the founder's six vocare verbs (dictated 2026-12-28
#   23:42 EST, seated verbatim below) are the REBIS run lifecycle's
#   verbal surface -- ADVOKE seats witnesses beside, INVOKE calls
#   REBIS upon the matter on holding proof and opens the run, EVOKE
#   calls forth a measurable response inside it, DEVOKE unseats a
#   witness between runs, REVOKE calls back the grant and releases,
#   CONVOKE calls the assembly together and seals on JANVS-out.
# METHOD:    a fail-closed state machine over RebisCoordinator; every
#   verb appends a vocare_event to the same hash-chained proof log;
#   INVOKE requires a holding VESTIGATOR verdict (presented or run
#   here) and JANVS-in; CONVOKE requires every advoked witness in
#   the assembly, ends the run, and seals only on JANVS-out.
# OBSERVATION: see tests/test_expansion.py -- every law asserted.
# RESULT:    VocareLifecycle, wired into persona-v (CLI rebis
#   --expansion); tier DECIDED synergy 2026-12-28, CONSTRUCTED
#   wiring around attested founder definitions, founder pen revises.
#
# MECHANISM: stdlib only. Definitions byte-exact; ADVOKE/DEVOKE as
#   English offices are constructed seats under the Flagpole,
#   printed plain (vocare MAGVS 2026-12-28, §II).
# DOCTRINE: synergy, not argument: the verbs do not compete with
#   charter law, they speak it -- mid-run witness change refuses
#   exactly as mid-run reassignment refuses (charter §III analog,
#   reasoning printed); authority is never devoked, permission is
#   revoked; sealed/revoked is terminal, record marked never vanished.
#
# 93 93/93 -- Love is the law, love under will.

"""VOCARE: the six verbs wired as the REBIS run-lifecycle surface.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import hashlib
from typing import Optional

from .rebis import (JUNG_CREDIT, ProofVerdict, RebisCoordinator,
                    RebisRefusal, janvs_gate, seat,
                    vestigator_proof_check)

# -- Founder seating, verbatim (dictated 2026-12-28 23:42 EST) ---------------
# DOCTRINE: byte-exact; the desk adds nothing to this block.
FOUNDER_VERBATIM = """ADVOKE(witness)             = call a voice to stand beside
INVOKE(authority, proof)    = call authority upon the matter
REVOKE(grant)               = call back permission
DEVOKE(principal)           = remove voice from its seat
EVOKE(stimulus) -> response = call forth measurable effect
CONVOKE(assembly)           = call together to witness and seal."""

VERBS = ("ADVOKE", "INVOKE", "REVOKE", "DEVOKE", "EVOKE", "CONVOKE")


def _ordinal(word: str) -> int:
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


# Tabvla, reasoning inline (777 law), English ordinal, correspondence:
# ADVOKE 58 = EVOKE 58 -- witness beside weighs as effect called forth.
# INVOKE 76 = REVOKE 76 -- grant and its recall at one weight.
# DEVOKE 62 -- unseating sits between the pairs, lighter than invoking.
# CONVOKE 85 -- heaviest: assembly + witness + seal outweigh one calling;
#   TACTVS 85 keeps its company (proprioception proposal, printed there).
# VOCARE 64 -- the root, to call.
TABVLA = {w: _ordinal(w) for w in VERBS + ("VOCARE",)}


class VocareRefusal(RebisRefusal):
    """A vocare gate refusal: reasoning, proof, lift -- house law."""


class VocareLifecycle:
    """The six verbs over one coordinator, one run, one proof chain.

    States: idle -> advoked -> invoked (run open) -> sealed|revoked
    (terminal). A terminal lifecycle refuses every verb; seat a new
    lifecycle on the same coordinator, the record stands.
    """

    def __init__(self, coordinator: Optional[RebisCoordinator] = None):
        self.coordinator = coordinator or RebisCoordinator()
        self.witnesses: list[str] = []
        self.devoked: list[str] = []
        self.authority: Optional[str] = None
        self.grant: Optional[str] = None
        self.responses: list[dict] = []
        self.sealed: Optional[str] = None
        self.revoked = False
        self.run_id: Optional[str] = None
        # Seat 7 (built 2026-12-29): authority-presence of record
        # for the convocation; None until CONVOKE states it.
        self.presence: Optional[str] = None

    # -- gates -----------------------------------------------------------------
    def _guard(self, verb: str) -> None:
        if self.sealed:
            raise VocareRefusal(
                reasoning=f"{verb} refused: convocation sealed, "
                          f"record closed",
                proof="CONVOKE seal is terminal (vocare MAGVS §III); "
                      "seal hash is in the proof log head",
                lift="seat a new VocareLifecycle; the sealed record "
                     "stands marked, never rewritten")
        if self.revoked:
            raise VocareRefusal(
                reasoning=f"{verb} refused: grant revoked, calling "
                          f"released",
                proof="REVOKE calls back permission; voices and "
                      "record stand, the grant does not",
                lift="seat a new VocareLifecycle and INVOKE afresh "
                     "on proof")

    def _log(self, verb: str, payload: dict) -> dict:
        return self.coordinator.proof_log.append(
            "vocare_event", self.run_id, {"verb": verb, **payload})

    @property
    def state(self) -> str:
        if self.sealed:
            return "sealed"
        if self.revoked:
            return "revoked"
        if self.authority is not None:
            return "invoked"
        return "advoked" if self.witnesses else "idle"

    # -- the six verbs -----------------------------------------------------------
    def advoke(self, witness: str) -> str:
        """ADVOKE(witness) = call a voice to stand beside.

        Chartered seat refs normalize to the seat name; a named
        external witness stands as named. Duplicate seating refuses;
        advoking inside an invoked run refuses (witness seats, like
        assignments, do not change mid-run -- charter §III analog).
        """
        self._guard("ADVOKE")
        if not witness or not str(witness).strip():
            raise VocareRefusal(
                reasoning="ADVOKE names no witness",
                proof="founder definition: ADVOKE(witness) = call a "
                      "voice to stand beside",
                lift="name the voice to stand beside")
        if self.authority is not None:
            raise VocareRefusal(
                reasoning=f"ADVOKE of {witness!r} refused mid-run: "
                          f"run {self.run_id!r} is invoked and its "
                          f"witness seats stand for its whole course",
                proof="charter §III analog: assignment does not "
                      "change mid-run; witness seating is decided "
                      "the same law in synergy (2026-12-28)",
                lift="CONVOKE or REVOKE this lifecycle, then advoke "
                     "in a fresh one before INVOKE")
        try:
            name = seat(str(witness)).name
        except RebisRefusal:
            name = str(witness).strip()
        if name in self.witnesses:
            raise VocareRefusal(
                reasoning=f"{name} already stands beside; a second "
                          f"seating would forge a proof event",
                proof=f"witnesses seated: {self.witnesses}",
                lift="advoke a voice not yet seated")
        self.witnesses.append(name)
        self._log("ADVOKE", {"witness": name})
        return name

    def invoke(self, authority: str = "REBIS",
               proof=None) -> str:
        """INVOKE(authority, proof) = call authority upon the matter.

        Proof is mandatory and mechanical: a presented ProofVerdict
        must hold, or VESTIGATOR runs here over the standing log and
        must hold; JANVS admits at the in face; only then the run
        opens. Returns the grant seated by the invocation.
        """
        self._guard("INVOKE")
        if not authority or not str(authority).strip():
            raise VocareRefusal(
                reasoning="INVOKE names no authority",
                proof="founder definition: INVOKE(authority, proof)",
                lift="name the authority called upon the matter")
        if self.authority is not None:
            raise VocareRefusal(
                reasoning=f"authority {self.authority!r} already "
                          f"invoked on run {self.run_id!r}",
                proof="one invocation, one run; runs do not nest "
                      "(charter §III)",
                lift="CONVOKE or REVOKE before invoking afresh")
        verdict = proof if isinstance(proof, ProofVerdict) else \
            vestigator_proof_check(self.coordinator.proof_log.entries)
        if not verdict.holds:
            raise VocareRefusal(
                reasoning="INVOKE refused: proof does not hold; "
                          "authority without proof is a claim",
                proof="; ".join(verdict.reasoning),
                lift=verdict.lift)
        gate = janvs_gate("in", verdict,
                          subject=f"vocare invocation of {authority}")
        if not gate.admitted:
            raise VocareRefusal(reasoning=gate.reasoning,
                                proof=gate.proof, lift=gate.lift)
        run = self.coordinator.start_run()
        self.run_id = run.run_id
        self.authority = str(authority)
        self.grant = f"grant:{self.authority}:{self.run_id}"
        self._log("INVOKE", {
            "authority": self.authority, "grant": self.grant,
            "proof_presented": True,
            "proof_form": ("presented verdict" if isinstance(
                proof, ProofVerdict) else
                "vestigator run at invoke" if proof is None else
                "presented proof + vestigator holds"),
            "witnesses": list(self.witnesses)})
        return self.grant

    def evoke(self, stimulus: str) -> dict:
        """EVOKE(stimulus) -> response = call forth measurable effect.

        Measured, not asserted: SHA-256 of the stimulus plus ordinal
        weight; same stimulus, same response, every run.
        """
        self._guard("EVOKE")
        if self.authority is None:
            raise VocareRefusal(
                reasoning="EVOKE before INVOKE: no authority stands "
                          "upon the matter to answer the stimulus",
                proof="lifecycle order decided in synergy: advoke, "
                      "invoke on proof, then evoke inside the run",
                lift="INVOKE(authority, proof) first")
        if not stimulus or not str(stimulus).strip():
            raise VocareRefusal(
                reasoning="EVOKE presents no stimulus",
                proof="founder definition: EVOKE(stimulus) -> response",
                lift="present the stimulus")
        text = str(stimulus)
        response = {
            "stimulus": text,
            "measure": hashlib.sha256(text.encode()).hexdigest(),
            "weight": sum(_ordinal(w) for w in text.split()),
        }
        self.responses.append(response)
        self._log("EVOKE", response)
        return dict(response)

    def devoke(self, principal: str) -> str:
        """DEVOKE(principal) = remove voice from its seat.

        Between runs only (mid-run refusal, charter §III analog);
        the invoked authority is never devoked -- that road is
        REVOKE(grant), named at the gate. Record stands marked.
        """
        self._guard("DEVOKE")
        try:
            name = seat(str(principal)).name
        except RebisRefusal:
            name = str(principal).strip()
        if name == self.authority or principal == self.authority:
            raise VocareRefusal(
                reasoning="the invoked authority holds no witness "
                          "seat to be removed from",
                proof="DEVOKE removes a voice from its seat; "
                      "permission is called back by REVOKE(grant)",
                lift="REVOKE(grant) with the grant seated at INVOKE")
        if self.authority is not None:
            raise VocareRefusal(
                reasoning=f"DEVOKE of {name} refused mid-run: "
                          f"witness seats stand for run "
                          f"{self.run_id!r}'s whole course",
                proof="charter §III analog, decided in synergy: "
                      "no seat change mid-run",
                lift="CONVOKE or REVOKE first, devoke in the "
                     "between-runs window of a fresh lifecycle")
        if name not in self.witnesses:
            raise VocareRefusal(
                reasoning=f"{name} holds no witness seat here",
                proof=f"witnesses seated: {self.witnesses}",
                lift="devoke a seated witness")
        self.witnesses.remove(name)
        self.devoked.append(name)
        self._log("DEVOKE", {"principal": name})
        return name

    def revoke(self, grant: str) -> dict:
        """REVOKE(grant) = call back permission.

        Only the grant seated at INVOKE can be called back. The run
        ends, the lifecycle is terminal, and nothing is destroyed:
        witnesses, responses, and proof all stand.
        """
        self._guard("REVOKE")
        if self.grant is None or grant != self.grant:
            raise VocareRefusal(
                reasoning="grant presented is not the seated grant",
                proof="REVOKE(grant) calls back the permission "
                      "seated at INVOKE, no other",
                lift="present the grant INVOKE returned")
        self._log("REVOKE", {"grant": grant,
                             "witnesses_standing": list(self.witnesses),
                             "responses_standing": len(self.responses)})
        if self.coordinator.active_run is not None:
            self.coordinator.end_run()
        self.revoked = True
        return {"revoked": grant, "state": self.state,
                "witnesses": list(self.witnesses),
                "responses": len(self.responses),
                "jung_credit": JUNG_CREDIT}

    def convoke(self, assembly, presence=None) -> str:
        """CONVOKE(assembly) = call together to witness and seal.

        Assembly must include every advoked witness -- no witness
        sealed outside. Seat 7 (DECIDED synergy 2026-12-29, built
        same day): the authority-presence record is MANDATORY --
        every CONVOKE entry carries presence PRESENT / ABSENT /
        UNKNOWN. Presence is recorded, not required affirmative:
        authority standing in the assembly records PRESENT; an
        explicit presence statement records as stated; unstated
        and not in the assembly records UNKNOWN, which fails
        closed downstream (EVOKE audible response refuses on
        anything but PRESENT, persona_v/evoke.py). A statement
        contradicting the assembly refuses -- the record does not
        lie in either direction. Seal is the proof head after
        JANVS-out; terminal thereafter.
        """
        self._guard("CONVOKE")
        if self.authority is None:
            raise VocareRefusal(
                reasoning="CONVOKE before INVOKE: no run stands to seal",
                proof="lifecycle order: advoke, invoke, evoke, convoke",
                lift="INVOKE(authority, proof) first")
        assembly = [str(a) for a in (assembly or [])]
        # Normalize chartered refs so RSV-2 witnesses as VISVS.
        normalized = []
        for a in assembly:
            try:
                normalized.append(seat(a).name)
            except RebisRefusal:
                normalized.append(a)
        missing = [w for w in self.witnesses if w not in normalized]
        if missing:
            raise VocareRefusal(
                reasoning=f"seated witnesses outside the assembly: "
                          f"{missing}; no witness is sealed outside",
                proof="founder definition: CONVOKE(assembly) = call "
                      "together to witness and seal",
                lift="call together every advoked witness")
        if not normalized:
            raise VocareRefusal(
                reasoning="empty assembly witnesses nothing",
                proof="CONVOKE seals an assembly, not a vacancy",
                lift="name the assembly")
        # Seat 7 mechanism: resolve the mandatory presence record.
        # MECHANISM: explicit statement normalized; assembly
        # membership is evidence; contradiction refuses fail-closed.
        stated = {True: "PRESENT", False: "ABSENT"}.get(
            presence, str(presence).upper() if presence is not None
            else None)
        if stated is not None and stated not in (
                "PRESENT", "ABSENT", "UNKNOWN"):
            raise VocareRefusal(
                reasoning=f"presence {presence!r} is not a seated "
                          f"presence value",
                proof="seat 7 record values are PRESENT / ABSENT / "
                      "UNKNOWN (DECISION-REGISTER-SLICE-B, seat 7)",
                lift="state presence True/False, or PRESENT / "
                     "ABSENT / UNKNOWN, or leave unstated for "
                     "UNKNOWN")
        in_assembly = self.authority in normalized
        if stated == "PRESENT" and not in_assembly:
            raise VocareRefusal(
                reasoning="presence stated PRESENT but the "
                          f"authority {self.authority!r} does not "
                          f"stand in the assembly {normalized}",
                proof="seat 7: the presence record is evidence, "
                      "not assertion; assembly membership is the "
                      "evidence of record",
                lift="call the authority into the assembly, or "
                     "record ABSENT / UNKNOWN honestly")
        if stated == "ABSENT" and in_assembly:
            raise VocareRefusal(
                reasoning="presence stated ABSENT but the "
                          f"authority {self.authority!r} stands in "
                          f"the assembly {normalized}",
                proof="seat 7: the record does not lie in either "
                      "direction",
                lift="record PRESENT, or convoke without the "
                     "authority in the assembly")
        resolved_presence = stated or (
            "PRESENT" if in_assembly else "UNKNOWN")
        self.presence = resolved_presence
        self._log("CONVOKE", {
            "assembly": normalized,
            "presence": resolved_presence,
            "authority": self.authority,
            "authority_present": resolved_presence == "PRESENT",
            "authority_presence_standing": "seat 7 DECIDED synergy "
                                           "2026-12-29: record "
                                           "mandatory, affirmative "
                                           "not required; UNKNOWN "
                                           "fails closed downstream "
                                           "(EVOKE refuses)"})
        if self.coordinator.active_run is not None:
            self.coordinator.end_run()
        verdict = vestigator_proof_check(
            self.coordinator.proof_log.entries)
        gate = janvs_gate("out", verdict,
                          subject="vocare convocation seal")
        if not gate.admitted:
            raise VocareRefusal(reasoning=gate.reasoning,
                                proof=gate.proof, lift=gate.lift)
        self.sealed = self.coordinator.proof_log.entries[-1]["hash"]
        return self.sealed

    def report(self) -> dict:
        return {
            "state": self.state, "witnesses": list(self.witnesses),
            "devoked": list(self.devoked), "authority": self.authority,
            "grant": self.grant, "run_id": self.run_id,
            "responses": [dict(r) for r in self.responses],
            "sealed": self.sealed, "presence": self.presence,
            "tabvla": dict(TABVLA),
            "founder_verbatim": FOUNDER_VERBATIM,
            "jung_credit": JUNG_CREDIT,
        }
