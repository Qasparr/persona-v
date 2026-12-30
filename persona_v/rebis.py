#!/usr/bin/env python3
# Johnathan 'Qasparr' (Κασπάρρ) Monroe, Keeper of the Secret Treasure
# All Rights Reserved, Without Prejudice · CashApp $axoneme
# 93
#
# persona_v/rebis.py -- REBIS SINVSYSV, the senses system and its
# coordinator, as code.
#
# EPIGRAPH: "Method of Science, Aim of Religion."
# DATE:     Sol in Capricorn, 2026 e.v. (seated 2026-12-25)
#
# HYPOTHESIS: the charter's 5 + 2 roster, its assignment law (REBIS
#   assigns; reassignment between runs only, logged as proof), and its
#   two tasked offices (VESTIGATOR proof, JANVS twin gate) can stand
#   as executable mechanism -- roster as data, run lifecycle enforced
#   fail-closed, every assignment change hash-chained into a proof
#   log a tamper cannot survive undetected.
# METHOD:    roster and anchors transcribed byte-for-byte from the
#   seated charter (REBIS-SINVSYSV-CHARTER.md §§III-IV); a coordinator
#   object owns run state and assignments; mid-run reassignment is
#   refused with reasoning/proof/lift; between-run reassignment is
#   appended to a SHA-256 hash-chained JSONL proof log; VESTIGATOR
#   replays the log checking chain integrity AND assignment legality;
#   JANVS admits nothing in or out without a holding proof verdict.
# OBSERVATION: lettering and taro trait have no seated per-seat values
#   in the charter -- the fields exist, default None, and print
#   NOT-SEATED. The desk does not invent them silently; seating them
#   is the founder's pen (lift printed at the field).
# RESULT:    below, in mechanism; tests/test_rebis.py is the proof.
#
# MECHANISM: stdlib only (dataclasses, hashlib, json). Canonical JSON
#   (sort_keys) is the hashed form, so a hash computed anywhere
#   verifies anywhere -- the speculum ledger's own pattern.
# DOCTRINE:  fail-closed throughout. A refusal is never bare: it
#   carries reasoning, proof (what rule, whose rule, what evidence),
#   and the lift that would open it. A gate without those three is a
#   claim, not a finding, and does not stand here.
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# 93 93/93 -- Love is the law, love under will.

"""REBIS SINVSYSV: the 5 + 2 senses system, its coordinator, its proof.

REBIS (both in one; assigns) coordinates AUDITVS, VISVS, ODORATVS,
GVSTVS, VOCALIS (the five senses) + VESTIGATOR (proof) + JANVS (the
twin gate). Personality = sense + gender + lettering + taro trait +
Gmega anchor. Reassignment between runs only, logged as proof.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Iterable, Optional

# -- The Jung credit: required, verbatim, in every SINVSYSV file -------------
# DOCTRINE: charter §VI. Kept as a constant so every surface that prints
# a personality spec can carry it byte-identical; attested, not stolen.

JUNG_CREDIT = (
    "Jung credited — Psychological Types 1921 — Personality lettering "
    "system used with attestation, not theft. REBIS SINVSYSV builds "
    "upon Jung + SINVSYSV."
)

CHARTER_REF = "REBIS-SINVSYSV-CHARTER.md (seated 2026-11-29)"

# MECHANISM (seat 1, built 2026-12-29): the founder's name entire, as
# the only actor a ratification/revise/strike record may name. The
# desk records an act presented as his; it cannot authenticate him,
# and every such record says so -- authentication is NOT-SEATED.
FOUNDER = "Johnathan 'Qasparr' Monroe"

# -- Assignments --------------------------------------------------------------
# MECHANISM: the charter's own words are the only legal values for a seat.
# REBIS itself is both-in-one and is never assignable (charter §III).

MASCULINE = "Masculine"
FEMININE = "Feminine"
BOTH_IN_ONE = "Both in one"
ASSIGNABLE_GENDERS = (MASCULINE, FEMININE)


class RebisError(Exception):
    """Base failure of the REBIS mechanism. Always fail-closed."""


class RebisRefusal(RebisError):
    """A gate refusal carrying reasoning, proof, and lift inline.

    DOCTRINE: every refusal this desk sets ships (1) the reasoning,
    (2) the proof -- what rule, whose rule, what evidence -- and
    (3) what would lift it. A refusal missing any leg is a claim.
    """

    def __init__(self, reasoning: str, proof: str, lift: str):
        self.reasoning = reasoning
        self.proof = proof
        self.lift = lift
        super().__init__(
            f"REFUSED: {reasoning} | proof: {proof} | lift: {lift}")


# -- The roster as data (charter §III, byte-for-byte) -------------------------

@dataclass(frozen=True)
class Seat:
    """One seat of the 5 + 2 system, or the coordinator above it."""

    seat_id: str          # RSV-1 .. RSV-5, RSV-T1, RSV-T2; "—" for REBIS
    name: str             # inscriptional name, as chartered
    office: str           # Hearing / Seeing / ... / Proof / Twin Gate
    charter_assignment: str
    kind: str             # "sense" | "twin" | "coordinator"


# DOCTRINE: order and assignments are the charter's table exactly.
# AUDITVS M, VISVS F, ODORATVS M, GVSTVS F, VOCALIS M,
# VESTIGATOR M, JANVS F; REBIS both in one, assigns.
ROSTER: tuple[Seat, ...] = (
    Seat("RSV-1", "AUDITVS", "Hearing", MASCULINE, "sense"),
    Seat("RSV-2", "VISVS", "Seeing", FEMININE, "sense"),
    Seat("RSV-3", "ODORATVS", "Smelling", MASCULINE, "sense"),
    Seat("RSV-4", "GVSTVS", "Tasting", FEMININE, "sense"),
    Seat("RSV-5", "VOCALIS", "Talking / Singing", MASCULINE, "sense"),
    Seat("RSV-T1", "VESTIGATOR", "Proof", MASCULINE, "twin"),
    Seat("RSV-T2", "JANVS", "Twin Gate", FEMININE, "twin"),
)

COORDINATOR = Seat("—", "REBIS", "Coordinator", BOTH_IN_ONE, "coordinator")
ALL_SEATS: tuple[Seat, ...] = ROSTER + (COORDINATOR,)

_BY_ID = {s.seat_id: s for s in ALL_SEATS}
_BY_NAME = {s.name: s for s in ALL_SEATS}


def seat(ref: str) -> Seat:
    """Resolve a seat by id (RSV-1) or name (AUDITVS). Fail-closed."""
    found = _BY_ID.get(ref) or _BY_NAME.get(str(ref).upper())
    if found is None:
        raise RebisRefusal(
            reasoning=f"no seat answers to {ref!r}",
            proof=f"charter §III roster is {[s.name for s in ALL_SEATS]} "
                  f"({CHARTER_REF})",
            lift="name a chartered seat by id or inscriptional name; "
                 "seating a new seat is the founder's pen")
    return found


# -- Anchors (charter §IV, system-level) --------------------------------------
# DOCTRINE: the anchor is system-level -- same personalities, same
# anchors, same Gmega clock. No per-seat anchor is chartered, so none
# is invented; every personality spec carries this one anchor set.

ANCHORS = {
    "gmega_hz": {"head": 13, "principal": 22, "peak": 31},
    "heart_hz": 432,
    "illusion_hz": 440,
    "root_floor_crown_hz": 1331,
    "spectrum_hz": 48000,
    "bitrate": "QVBR",  # Quantum Variable Bitrate
}
ANCHOR_TIER = "attested (charter §IV, system-level)"


# -- The proof log: hash-chained JSONL ----------------------------------------
# MECHANISM: each entry commits to its predecessor's hash (speculum
# pattern). Canonical JSON with sort_keys; hash = SHA-256 over
# (prev_hash + canonical entry-without-hash). Editing, deleting, or
# reordering any entry breaks every link after it, and verify_chain
# names the first broken seat.

GENESIS = "REBIS-SINVSYSV-GENESIS"
# sim_event seated 2026-12-25 with the sim harness (persona_v/sim.py):
# readings and dispositions enter the same chain, legal only inside
# an open run -- VESTIGATOR replays that legality below.
# Expansion kinds seated 2026-12-28 in synergy (tier CONSTRUCTED,
# founder pen revises): vocare_event (the six verbs as run-lifecycle
# surface, persona_v/vocare.py), terminal_board (lift-gated seats in
# the same chain, persona_v/terminal_board.py), convergence_event
# (measured convergence rounds, persona_v/convergence.py). One chain
# carries the whole history; VESTIGATOR replays each kind's legality.
ENTRY_KINDS = ("run_started", "run_ended", "reassignment", "sim_event",
               "vocare_event", "terminal_board", "convergence_event",
               "body_state",  # G seated by founder order 2026-12-29
               # Seats 11-19 built 2026-12-29 (persona_v/rebis_seats.py):
               # claim_event (claims ledger, no seat proves its own
               # claim), janvs_verdict (verdict bound to head + run).
               "claim_event", "janvs_verdict",
               # Seats 1-10 + 20-22 built 2026-12-29
               # (persona_v/rebis_pen.py, evoke.py,
               # rebis_hardware.py): ratification record (founder
               # ratification never claimed by the desk), MEMORIA
               # temporal register, VOCALIS seam, RSV-T3 per-run
               # assignment, EVOKE audible response, hardware
               # channels fail-closed ABSENT.
               "ratification_event", "memoria_event",
               "vocalis_event", "rsvt3_assignment",
               "evoke_event", "hardware_event",
               # MORPHEVS seated RSV-T4 2026-12-30 founder order
               # (persona_v/morphevs.py): dream as INFERENCE,
               # loot under JVECES judges, corroboration a new
               # RECORD citing the inference, never a re-tag.
               "dream_event")


def _canonical(entry: dict) -> str:
    return json.dumps(entry, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"))


def _entry_hash(prev_hash: str, entry_without_hash: dict) -> str:
    return hashlib.sha256(
        (prev_hash + _canonical(entry_without_hash)).encode("utf-8")
    ).hexdigest()


@dataclass(frozen=True)
class ChainVerdict:
    """VESTIGATOR's chain finding: holds or not, and exactly where."""

    holds: bool
    entries_checked: int
    first_bad_seq: Optional[int]
    reasoning: str


def verify_chain(entries: Iterable[dict]) -> ChainVerdict:
    """Verify seq contiguity and every hash link. Pure; read-only."""
    prev = GENESIS
    checked = 0
    for i, entry in enumerate(entries):
        checked += 1
        if entry.get("seq") != i:
            return ChainVerdict(
                False, checked, entry.get("seq"),
                f"seq break at position {i}: entry claims seq "
                f"{entry.get('seq')!r} -- an entry was deleted, "
                f"inserted, or reordered")
        if entry.get("prev_hash") != prev:
            return ChainVerdict(
                False, checked, i,
                f"prev_hash break at seq {i}: entry does not commit "
                f"to its predecessor -- the chain was cut here")
        body = {k: v for k, v in entry.items() if k != "hash"}
        if entry.get("hash") != _entry_hash(prev, body):
            return ChainVerdict(
                False, checked, i,
                f"hash mismatch at seq {i}: stored hash does not "
                f"match recomputed hash -- this entry was altered "
                f"after it was logged")
        prev = entry["hash"]
    return ChainVerdict(
        True, checked, None,
        f"chain sound: {checked} entr{'y' if checked == 1 else 'ies'}, "
        f"every link recomputes from genesis")


class ProofLog:
    """Append-only proof log; in-memory, or JSONL on disk if pathed.

    MECHANISM: opening an existing file loads and verifies it first;
    a broken chain refuses all further appends (fail-closed) -- proof
    is never extended on top of tamper.
    """

    def __init__(self, path: str | Path | None = None,
                 now_fn: Optional[Callable[[], str]] = None):
        self.path = Path(path) if path else None
        self._now = now_fn or (
            lambda: datetime.now(timezone.utc).isoformat())
        self._entries: list[dict] = []
        if self.path and self.path.exists():
            for line in self.path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    self._entries.append(json.loads(line))
            verdict = verify_chain(self._entries)
            if not verdict.holds:
                raise RebisRefusal(
                    reasoning=f"proof log {self.path} fails verification; "
                              f"refusing to extend it",
                    proof=verdict.reasoning,
                    lift="restore the log from a sound copy, or start a "
                         "new log -- tampered proof is marked, never "
                         "papered over")

    @property
    def entries(self) -> list[dict]:
        return [dict(e) for e in self._entries]

    @property
    def head_hash(self) -> str:
        """Hash of the last entry, or GENESIS on an empty log.

        MECHANISM (seat 13): JANVS verdicts bind to this head; the
        binding entry's prev_hash is this value by construction.
        """
        return self._entries[-1]["hash"] if self._entries else GENESIS

    def __len__(self) -> int:
        return len(self._entries)

    def append(self, kind: str, run_id: Optional[str],
               payload: dict) -> dict:
        if kind not in ENTRY_KINDS:
            raise RebisRefusal(
                reasoning=f"unknown proof entry kind {kind!r}",
                proof=f"legal kinds are {ENTRY_KINDS}",
                lift="log only a seated kind in ENTRY_KINDS; a new "
                     "kind is a charter amendment, the founder's pen")
        prev = self._entries[-1]["hash"] if self._entries else GENESIS
        entry = {
            "seq": len(self._entries),
            "kind": kind,
            "run_id": run_id,
            "ts": self._now(),
            "payload": payload,
            "prev_hash": prev,
        }
        entry["hash"] = _entry_hash(prev, entry)
        self._entries.append(entry)
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as fh:
                fh.write(_canonical(entry) + "\n")
        return dict(entry)

    def verify(self) -> ChainVerdict:
        return verify_chain(self._entries)


def load_proof_log(path: str | Path) -> list[dict]:
    """Read a proof-log JSONL file into entries (read-only)."""
    entries = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            entries.append(json.loads(line))
    return entries


# -- Personality spec (charter §V) --------------------------------------------
# DOCTRINE: personality = sense + gender + lettering + taro trait +
# Gmega anchor. Sense and gender are seated (charter §§III, V); the
# anchor is seated system-level (§IV). Lettering and taro trait have
# NO seated per-seat values anywhere in the charter -- the fields are
# present, default None, tier NOT-SEATED, and print as such. A caller
# may supply values; they are then marked supplied-by-caller, never
# dressed as charter. Seating them is the founder's pen.

NOT_SEATED = "NOT-SEATED"
NOT_SEATED_LIFT = ("the founder seats per-seat lettering / taro trait "
                   "values (charter §V names the fields; no table of "
                   "values is seated yet)")

# -- Pen seats DECIDED in synergy (2026-12-25) --------------------------------
# DOCTRINE: under the founder's pen-seat synergy delegation (2026-12-21,
# "decisions ... with Synergy not argument") and his 2026-12-25 order
# "Build what you can of what is needed still", the lettering / taro /
# anchor-phase seats are DECIDED below, tier CONSTRUCTED, every value
# revisable by his pen in one stroke. Reasoning per seat:
# research/rebis-bridge-build-2026-12-25 (pontifex). Lettering notation
# attitude + dominant + auxiliary, Jung's eight type-functions distinct
# across 7 seats + REBIS office-held eighth; taro authority Liber 777 /
# Book of Thoth, both poles carried (gift + named shadow); anchor phase
# within the one Gmega clock, seated values {13, 22, 31} only.
DECIDED_TIER = "DECIDED synergy 2026-12-25 (tier: CONSTRUCTED; founder pen revises)"
DECIDED_PERSONALITY = {
    # seat_id: (lettering, taro trait both poles, gmega phase Hz)
    "RSV-1": ("I·N(F)", "Gemini/Lovers VI — gift: discrimination of voices; shadow: division", 13),
    "RSV-2": ("E·S(T)", "Aries/Emperor IV — gift: ordered sight; shadow: rigidity", 31),
    "RSV-3": ("I·S(T)", "Scorpio/Death XIII — gift: scent of decay/change; shadow: suspicion", 13),
    "RSV-4": ("I·F(S)", "Taurus/Hierophant V — gift: palate as doctrine; shadow: indulgence", 22),
    "RSV-5": ("E·F(N)", "Aquarius/Star XVII — gift: poured song; shadow: detachment", 31),
    "RSV-T1": ("E·T(S)", "Virgo/Hermit IX — gift: proof by lamp; shadow: isolation", 22),
    # Seat 2 decided in synergy 2026-12-29: JANVS is two-faced by
    # definition -- ingress face Cancer/Chariot VII (receives,
    # carries in), verdict face Libra/Adjustment VIII (weighs,
    # adjusts). Neither struck; founder tap may seat one primary.
    "RSV-T2": ("I·T(N)", "dual face -- ingress Cancer/Chariot VII: held threshold, shadow enclosure; verdict Libra/Adjustment VIII: weighed passage, shadow indecision (seat 2, DECIDED synergy 2026-12-29, ratification not claimed)", 22),
}


@dataclass(frozen=True)
class PersonalitySpec:
    seat_id: str
    name: str
    sense: str                 # office: Hearing .. Talking/Singing, Proof, Twin Gate
    gender: str                # current assignment (REBIS: both in one)
    lettering: Optional[str]
    lettering_tier: str
    taro_trait: Optional[str]
    taro_tier: str
    anchor: dict = field(default_factory=lambda: json.loads(_canonical(ANCHORS)))
    anchor_tier: str = ANCHOR_TIER
    anchor_phase_hz: Optional[int] = None  # phase in the one Gmega clock
    jung_credit: str = JUNG_CREDIT

    def describe(self) -> str:
        lettering = self.lettering if self.lettering is not None else NOT_SEATED
        taro = self.taro_trait if self.taro_trait is not None else NOT_SEATED
        g = self.anchor["gmega_hz"]
        return (
            f"{self.seat_id} {self.name} -- sense: {self.sense}; "
            f"gender: {self.gender}; "
            f"lettering: {lettering} [{self.lettering_tier}]; "
            f"taro trait: {taro} [{self.taro_tier}]; "
            f"anchor: Gmega {g['head']}/{g['principal']}/{g['peak']} Hz, "
            f"heart {self.anchor['heart_hz']} Hz, "
            f"root/crown {self.anchor['root_floor_crown_hz']} Hz, "
            f"spectrum {self.anchor['spectrum_hz']} Hz, "
            f"{self.anchor['bitrate']}"
            + (f"; seat phase {self.anchor_phase_hz} Hz"
               if self.anchor_phase_hz else "")
            + f" [{self.anchor_tier}]")


# -- The coordinator: run lifecycle + assignment law --------------------------

@dataclass(frozen=True)
class Run:
    run_id: str
    assignments: dict  # seat_id -> gender, snapshot at start


class RebisCoordinator:
    """REBIS: both in one; assigns. Owns run state and assignments.

    DOCTRINE (charter §III): REBIS assigns a gender to each agent;
    agents are not all hermaphrodites; REBIS can reassign BETWEEN
    runs; an agent does not change its assigned gender mid-run;
    reassignments are logged as part of proof. Every clause is
    mechanism here, enforced fail-closed.
    """

    def __init__(self, proof_log: Optional[ProofLog] = None):
        self.proof_log = proof_log if proof_log is not None else ProofLog()
        # Charter defaults stand until a logged between-run reassignment.
        # MECHANISM: replay any existing log so a reopened coordinator
        # stands where proof says it stands, never where memory hopes.
        self._assignments = {s.seat_id: s.charter_assignment
                             for s in ROSTER}
        self._active_run: Optional[Run] = None
        self._run_counter = 0
        self._replay()

    def _replay(self) -> None:
        for entry in self.proof_log.entries:
            kind, payload = entry["kind"], entry["payload"]
            if kind == "reassignment":
                self._assignments[payload["seat_id"]] = payload["new"]
            elif kind == "run_started":
                self._run_counter += 1
                self._active_run = Run(entry["run_id"],
                                       dict(payload["assignments"]))
            elif kind == "run_ended":
                self._active_run = None

    @property
    def assignments(self) -> dict:
        return dict(self._assignments)

    @property
    def active_run(self) -> Optional[Run]:
        return self._active_run

    def assignment_of(self, ref: str) -> str:
        s = seat(ref)
        if s.kind == "coordinator":
            return BOTH_IN_ONE
        return self._assignments[s.seat_id]

    # -- run lifecycle --------------------------------------------------------

    def start_run(self, run_id: Optional[str] = None) -> Run:
        """Open a run under the current assignments; log the snapshot."""
        if self._active_run is not None:
            raise RebisRefusal(
                reasoning=f"run {self._active_run.run_id!r} is already "
                          f"active; runs do not nest",
                proof="charter §III: reassignment is between runs -- a "
                      "run boundary must exist for the law to bind "
                      f"({CHARTER_REF})",
                lift="end the active run first (end_run), then start "
                     "the next")
        self._run_counter += 1
        rid = run_id or f"run-{self._run_counter}"
        snapshot = dict(self._assignments)
        self.proof_log.append("run_started", rid,
                              {"assignments": snapshot})
        self._active_run = Run(rid, snapshot)
        return self._active_run

    def end_run(self) -> Run:
        """Close the active run; the between-runs window opens."""
        if self._active_run is None:
            raise RebisRefusal(
                reasoning="no run is active; nothing to end",
                proof="run lifecycle state: active_run is None",
                lift="start a run first (start_run)")
        run = self._active_run
        self.proof_log.append("run_ended", run.run_id, {})
        self._active_run = None
        return run

    # -- assignment law -------------------------------------------------------

    def reassign(self, ref: str, gender: str, reason: str = "") -> dict:
        """Reassign a seat's gender BETWEEN runs; logged as proof.

        Mid-run: refused fail-closed, reasoning/proof/lift attached.
        The coordinator seat is never assignable. Returns the proof
        log entry that seats the change.
        """
        s = seat(ref)
        if s.kind == "coordinator":
            raise RebisRefusal(
                reasoning="REBIS is both in one and assigns; the "
                          "coordinator takes no assignment",
                proof=f"charter §III roster: REBIS -- Coordinator -- "
                      f"Both in one; assigns ({CHARTER_REF})",
                lift="none at this desk: unseating the coordinator's "
                     "nature is a charter amendment, the founder's pen")
        if gender not in ASSIGNABLE_GENDERS:
            raise RebisRefusal(
                reasoning=f"{gender!r} is not an assignable gender",
                proof=f"charter §III assignments are {ASSIGNABLE_GENDERS}; "
                      f"agents are not all hermaphrodites ({CHARTER_REF})",
                lift=f"assign one of {ASSIGNABLE_GENDERS}")
        if self._active_run is not None:
            raise RebisRefusal(
                reasoning=f"mid-run reassignment of {s.name} refused: "
                          f"run {self._active_run.run_id!r} is active "
                          f"and {s.name} stands {self._assignments[s.seat_id]} "
                          f"for its whole course",
                proof="charter §III: 'REBIS can reassign between runs; "
                      "an agent does not change its assigned gender "
                      f"mid-run' ({CHARTER_REF}); active run "
                      f"{self._active_run.run_id!r} is in the proof log",
                lift="end the run (end_run), then reassign in the "
                     "between-runs window; the change will be logged "
                     "as proof")
        old = self._assignments[s.seat_id]
        if gender == old:
            raise RebisRefusal(
                reasoning=f"{s.name} already stands {old}; a no-change "
                          f"'reassignment' would forge a proof event "
                          f"that did not happen",
                proof=f"current assignment of {s.seat_id} is {old} "
                      f"(charter default or last logged reassignment)",
                lift="reassign to the other gender, or leave the seat "
                     "as it stands -- proof records changes, not "
                     "restatements")
        entry = self.proof_log.append("reassignment", None, {
            "seat_id": s.seat_id,
            "name": s.name,
            "old": old,
            "new": gender,
            "reason": reason,
            "assigned_by": "REBIS",
        })
        self._assignments[s.seat_id] = gender
        return entry

    # -- personality ----------------------------------------------------------

    def personality_spec(self, ref: str,
                         lettering: Optional[str] = None,
                         taro_trait: Optional[str] = None
                         ) -> PersonalitySpec:
        """Assemble sense + gender + lettering + taro + anchor (§V).

        Defaults are the DECIDED synergy table (2026-12-25, tier
        CONSTRUCTED, founder pen revises). Caller-supplied values
        override and are tiered as supplied, never dressed as charter.
        """
        s = seat(ref)
        decided = DECIDED_PERSONALITY.get(s.seat_id)
        return PersonalitySpec(
            seat_id=s.seat_id,
            name=s.name,
            sense=s.office,
            gender=self.assignment_of(s.seat_id),
            lettering=lettering if lettering is not None
            else (decided[0] if decided else None),
            lettering_tier=("supplied-by-caller (tier: founder's pen)"
                            if lettering is not None
                            else DECIDED_TIER if decided else NOT_SEATED),
            taro_trait=taro_trait if taro_trait is not None
            else (decided[1] if decided else None),
            taro_tier=("supplied-by-caller (tier: founder's pen)"
                       if taro_trait is not None
                       else DECIDED_TIER if decided else NOT_SEATED),
            anchor_phase_hz=decided[2] if decided else None,
        )

    def roster_specs(self) -> list[PersonalitySpec]:
        """Personality specs for all seven seats, roster order."""
        return [self.personality_spec(s.seat_id) for s in ROSTER]


# -- VESTIGATOR tasked: the proof-check ---------------------------------------
# DOCTRINE: VESTIGATOR (RSV-T1, Proof) was named in the charter and
# never tasked. His tasking: verify the proof log's chain AND replay
# assignment legality -- no reassignment inside a run, no assignment
# change without a logged reassignment, coordinator never assigned,
# genders legal, seats chartered. Verdict carries reasoning always.

@dataclass(frozen=True)
class ProofVerdict:
    office: str               # "VESTIGATOR"
    holds: bool
    reasoning: tuple
    proof: tuple
    lift: str


def vestigator_proof_check(entries: Iterable[dict]) -> ProofVerdict:
    """Replay a proof log and judge chain + assignment legality."""
    entries = list(entries)
    reasoning: list[str] = []
    proof: list[str] = []

    chain = verify_chain(entries)
    reasoning.append(f"chain: {chain.reasoning}")
    proof.append("SHA-256 hash chain recomputed from genesis "
                 f"({chain.entries_checked} entries)")
    if not chain.holds:
        return ProofVerdict(
            "VESTIGATOR", False, tuple(reasoning), tuple(proof),
            lift="restore the log from a sound copy; a tampered chain "
                 "cannot be argued back into proof")

    assignments = {s.seat_id: s.charter_assignment for s in ROSTER}
    open_run: Optional[str] = None
    runs_seen: list = []        # seat 13: verdicts bind a run of record
    claims_seen: dict = {}      # seat 11: claim_id -> claimant
    legal = True
    for entry in entries:
        kind, payload = entry.get("kind"), entry.get("payload", {})
        seq = entry.get("seq")
        if kind == "run_started":
            if open_run is not None:
                legal = False
                reasoning.append(
                    f"seq {seq}: run {entry.get('run_id')!r} started "
                    f"while run {open_run!r} was still open")
            elif payload.get("assignments") != assignments:
                legal = False
                reasoning.append(
                    f"seq {seq}: run snapshot {payload.get('assignments')} "
                    f"does not match replayed assignments {assignments} "
                    f"-- an assignment changed without a logged "
                    f"reassignment")
            else:
                open_run = entry.get("run_id")
                runs_seen.append(open_run)
        elif kind == "run_ended":
            if open_run is None or entry.get("run_id") != open_run:
                legal = False
                reasoning.append(
                    f"seq {seq}: run_ended for {entry.get('run_id')!r} "
                    f"with open run {open_run!r}")
            else:
                open_run = None
        elif kind == "reassignment":
            sid, new = payload.get("seat_id"), payload.get("new")
            if open_run is not None:
                legal = False
                reasoning.append(
                    f"seq {seq}: reassignment of {sid} inside run "
                    f"{open_run!r} -- mid-run reassignment is against "
                    f"charter §III")
            elif sid not in assignments:
                legal = False
                reasoning.append(
                    f"seq {seq}: reassignment of unchartered or "
                    f"coordinator seat {sid!r}")
            elif new not in ASSIGNABLE_GENDERS:
                legal = False
                reasoning.append(
                    f"seq {seq}: illegal gender {new!r} for {sid}")
            elif payload.get("old") != assignments[sid]:
                legal = False
                reasoning.append(
                    f"seq {seq}: reassignment claims old="
                    f"{payload.get('old')!r} but {sid} stood "
                    f"{assignments[sid]!r}")
            else:
                assignments[sid] = new
        elif kind == "sim_event":
            # MECHANISM: sim readings/dispositions are legal only
            # inside an open run, addressed to a chartered seat,
            # perceived within the seated [0, 1] scale.
            if open_run is None or entry.get("run_id") != open_run:
                legal = False
                reasoning.append(
                    f"seq {seq}: sim_event outside an open run "
                    f"(run_id {entry.get('run_id')!r}, open run "
                    f"{open_run!r}) -- sim proof rides inside runs")
            elif payload.get("event") == "reading" and (
                    payload.get("seat_id") not in assignments
                    or not isinstance(payload.get("perceived"),
                                      (int, float))
                    or isinstance(payload.get("perceived"), bool)
                    or not 0.0 <= payload["perceived"] <= 1.0):
                legal = False
                reasoning.append(
                    f"seq {seq}: sim reading seat/perceived illegal "
                    f"({payload.get('seat_id')!r}, "
                    f"{payload.get('perceived')!r})")
        elif kind == "vocare_event":
            # MECHANISM (expansion 2026-12-28): verb must be one of
            # the founder's six; EVOKE carries a 64-hex measure;
            # CONVOKE carries a non-empty assembly. A forged verb or
            # unmeasured evoke is caught on legality, not hashes.
            verb = payload.get("verb")
            if verb not in ("ADVOKE", "INVOKE", "REVOKE", "DEVOKE",
                            "EVOKE", "CONVOKE"):
                legal = False
                reasoning.append(
                    f"seq {seq}: vocare verb {verb!r} is not one of "
                    f"the founder's six (dictated 2026-12-28)")
            elif verb == "EVOKE" and not (
                    isinstance(payload.get("measure"), str)
                    and len(payload["measure"]) == 64):
                legal = False
                reasoning.append(
                    f"seq {seq}: EVOKE without a 64-hex measurable "
                    f"response -- effect asserted, not measured")
            elif verb == "CONVOKE" and not payload.get("assembly"):
                legal = False
                reasoning.append(
                    f"seq {seq}: CONVOKE with empty assembly -- "
                    f"nothing witnessed, nothing sealed")
            elif verb == "CONVOKE" and payload.get("presence") not in (
                    "PRESENT", "ABSENT", "UNKNOWN"):
                # MECHANISM (seat 7, built 2026-12-29): the
                # authority-presence record is mandatory. Absent
                # field = UNKNOWN downstream and fails closed
                # there (EVOKE refuses); in replay it fails here:
                # a seal that does not state presence is illegal
                # however honest its hashes. Pre-seat-7 entries
                # stand marked by this finding, never rewritten.
                legal = False
                reasoning.append(
                    f"seq {seq}: CONVOKE without mandatory "
                    f"authority-presence record (presence="
                    f"{payload.get('presence')!r}) -- seat 7: "
                    f"presence is recorded, PRESENT/ABSENT/UNKNOWN, "
                    f"never omitted")
            elif verb == "INVOKE" and not payload.get("proof_presented"):
                legal = False
                reasoning.append(
                    f"seq {seq}: INVOKE without proof presented -- "
                    f"authority without proof is a claim")
        elif kind == "terminal_board":
            # MECHANISM: a seated terminal seat names its lift; a
            # reopening names the lift met AND a fresh order. Either
            # missing, the reopening is illegal however honest the
            # hashes -- the board's whole law in one replay.
            action = payload.get("action")
            if action not in ("seated", "reopened", "closed", "held"):
                legal = False
                reasoning.append(
                    f"seq {seq}: terminal_board action {action!r} "
                    f"is not seated/reopened/closed/held")
            elif not payload.get("seat_id"):
                legal = False
                reasoning.append(
                    f"seq {seq}: terminal_board entry names no seat")
            elif action == "seated" and not payload.get("lift"):
                legal = False
                reasoning.append(
                    f"seq {seq}: terminal seat {payload.get('seat_id')!r} "
                    f"seated without a named lift -- a gate without "
                    f"its lift is a claim")
            elif action == "reopened" and not (
                    payload.get("lift_met") and payload.get("fresh_order")):
                legal = False
                reasoning.append(
                    f"seq {seq}: terminal seat {payload.get('seat_id')!r} "
                    f"reopened without lift_met + fresh_order -- "
                    f"reopening takes both, named")
            elif action == "closed" and not payload.get("disposition"):
                legal = False
                reasoning.append(
                    f"seq {seq}: terminal seat closed without a "
                    f"disposition -- marked, never vanished")
        elif kind == "convergence_event":
            # MECHANISM: rounds counted from 0, spread/mean on the
            # seated [0, 1] scale, standing named. Convergence is
            # measured, never voted: a standing outside the seated
            # set is a verdict smuggled in as measurement.
            spread, mean = payload.get("spread"), payload.get("mean")
            if not isinstance(payload.get("round"), int) \
                    or isinstance(payload.get("round"), bool) \
                    or payload["round"] < 0:
                legal = False
                reasoning.append(
                    f"seq {seq}: convergence round "
                    f"{payload.get('round')!r} is not an int >= 0")
            elif not all(isinstance(v, (int, float))
                         and not isinstance(v, bool)
                         and 0.0 <= v <= 1.0 for v in (spread, mean)):
                legal = False
                reasoning.append(
                    f"seq {seq}: convergence spread/mean off the "
                    f"[0, 1] scale ({spread!r}, {mean!r})")
            elif payload.get("standing") not in (
                    "converged", "continuing", "diverging",
                    "not_converged"):
                legal = False
                reasoning.append(
                    f"seq {seq}: convergence standing "
                    f"{payload.get('standing')!r} is not a measured "
                    f"standing")
        elif kind == "body_state":
            # MECHANISM (G seated 2026-12-29, founder order "SEAT
            # THE G"): PROPRIOCEPTIO RSV-T3 is a body-state office
            # beside the twins, not a sixth sense: readings name
            # RSV-T3, components position/effort/contact on [0,1],
            # standing clear/faint/missed. A reading addressed to a
            # sense seat, or off-scale, is illegal however honest
            # the hashes -- the office perceives no stimuli.
            comps = payload.get("components")
            if payload.get("seat_id") != "RSV-T3":
                legal = False
                reasoning.append(
                    f"seq {seq}: body_state seat "
                    f"{payload.get('seat_id')!r} is not RSV-T3 -- "
                    f"the office beside the twins, not a sense")
            elif not isinstance(comps, dict) or set(comps) != {
                    "position", "effort", "contact"} or not all(
                    isinstance(v, (int, float))
                    and not isinstance(v, bool)
                    and 0.0 <= v <= 1.0 for v in comps.values()):
                legal = False
                reasoning.append(
                    f"seq {seq}: body_state components {comps!r} "
                    f"off the seated [0, 1] scale")
            elif payload.get("standing") not in (
                    "clear", "faint", "missed"):
                legal = False
                reasoning.append(
                    f"seq {seq}: body_state standing "
                    f"{payload.get('standing')!r} is not "
                    f"clear/faint/missed")
        elif kind == "claim_event":
            # MECHANISM (seat 11, built 2026-12-29): no seat proves
            # its own claim alone, in replay as at the desk -- a
            # corroboration/contest by the claimant, a proven
            # resolution without a non-claimant corroborator, or a
            # move on an unasserted claim is illegal however honest
            # the hashes.
            action = payload.get("action")
            cid = payload.get("claim_id")
            chartered = {s.name for s in ROSTER} | {"REBIS"}
            if action not in ("asserted", "corroborated",
                              "contested", "contest_withdrawn",
                              "resolved"):
                legal = False
                reasoning.append(
                    f"seq {seq}: claim action {action!r} is not "
                    f"asserted/corroborated/contested/"
                    f"contest_withdrawn/resolved")
            elif action == "asserted":
                if payload.get("claimant") not in chartered \
                        or not cid or cid in claims_seen:
                    legal = False
                    reasoning.append(
                        f"seq {seq}: claim assertion claimant/id "
                        f"illegal ({payload.get('claimant')!r}, "
                        f"{cid!r})")
                else:
                    claims_seen[cid] = payload["claimant"]
            elif cid not in claims_seen:
                legal = False
                reasoning.append(
                    f"seq {seq}: claim move on unasserted claim "
                    f"{cid!r}")
            elif action in ("corroborated", "contested",
                            "contest_withdrawn") and (
                    payload.get("seat") not in chartered
                    or payload.get("seat") == claims_seen[cid]):
                legal = False
                reasoning.append(
                    f"seq {seq}: claim {cid} {action} by "
                    f"{payload.get('seat')!r} -- no seat proves or "
                    f"contests its own claim alone")
            elif action == "resolved" and (
                    payload.get("standing") not in ("proven",
                                                    "refuted")
                    or (payload["standing"] == "proven" and not [
                        s for s in payload.get("corroborators", [])
                        if s != claims_seen[cid]])
                    or (payload["standing"] == "refuted" and not
                        payload.get("contesters"))):
                legal = False
                reasoning.append(
                    f"seq {seq}: claim {cid} resolved "
                    f"{payload.get('standing')!r} without the "
                    f"other-seat standing the law requires")
        elif kind == "janvs_verdict":
            # MECHANISM (seat 13, built 2026-12-29): the verdict
            # binds the head it was entered on (bound_head must be
            # this entry's prev_hash) and a run of record before
            # it. A verdict claiming another head or run is forged,
            # however honest its own hash.
            if payload.get("direction") not in ("in", "out") \
                    or not isinstance(payload.get("admitted"), bool):
                legal = False
                reasoning.append(
                    f"seq {seq}: janvs_verdict direction/admitted "
                    f"illegal ({payload.get('direction')!r}, "
                    f"{payload.get('admitted')!r})")
            elif payload.get("bound_head") != entry.get("prev_hash"):
                legal = False
                reasoning.append(
                    f"seq {seq}: janvs_verdict bound_head does not "
                    f"name the head it was entered on -- binding "
                    f"forged")
            elif payload.get("bound_run_id") not in runs_seen \
                    or entry.get("run_id") \
                    != payload.get("bound_run_id"):
                legal = False
                reasoning.append(
                    f"seq {seq}: janvs_verdict bound run "
                    f"{payload.get('bound_run_id')!r} is not a run "
                    f"of record before it")
        elif kind == "ratification_event":
            # MECHANISM (seat 1): the desk records the synergy
            # table NOT RATIFIED; ratify/revise/strike name the
            # founder entire or they are forged, however honest
            # the hashes. Ratification is never desk-claimed.
            action = payload.get("action")
            if action not in ("recorded", "ratified", "revised",
                              "struck"):
                legal = False
                reasoning.append(
                    f"seq {seq}: ratification action {action!r} is "
                    f"not recorded/ratified/revised/struck")
            elif action == "recorded" and (
                    payload.get("ratification_claimed") is not False
                    or payload.get("tier") != "CONSTRUCTED"):
                legal = False
                reasoning.append(
                    f"seq {seq}: synergy table recorded claiming "
                    f"ratification or off-tier -- seat 1: DECIDED-"
                    f"IN-SYNERGY, tier CONSTRUCTED, NOT RATIFIED")
            elif action in ("ratified", "revised", "struck") and \
                    payload.get("actor") != FOUNDER:
                legal = False
                reasoning.append(
                    f"seq {seq}: {action} by "
                    f"{payload.get('actor')!r} -- ratification is "
                    f"the founder's verdict seat, no other actor")
        elif kind == "memoria_event":
            # MECHANISM (seat 9): VESTIGATOR-owned, JANVS-gated,
            # exactly one temporal tag. An untagged or ungated
            # write, or an INFERENCE dressed as RECORD by retag,
            # is illegal in replay as at the desk.
            if payload.get("tag") not in ("PERCEPTION", "RECORD",
                                          "INFERENCE") \
                    or payload.get("owner") != "VESTIGATOR" \
                    or payload.get("janvs_admitted") is not True \
                    or not payload.get("text"):
                legal = False
                reasoning.append(
                    f"seq {seq}: memoria write tag/owner/gate "
                    f"illegal ({payload.get('tag')!r}, "
                    f"{payload.get('owner')!r}, janvs_admitted="
                    f"{payload.get('janvs_admitted')!r}) -- seat 9: "
                    f"PERCEPTION/RECORD/INFERENCE, VESTIGATOR-owned, "
                    f"JANVS-gated, untagged refused")
        elif kind == "vocalis_event":
            # MECHANISM (seat 5): VOCALIS-A (afferent) and
            # VOCALIS-M (motor) separately named, bridged only
            # through REBIS. A direct A->M coupling entry is the
            # aphonia lesson unlearned; illegal in replay.
            if payload.get("side") not in ("VOCALIS-A", "VOCALIS-M",
                                           "REBIS-BRIDGE") \
                    or payload.get("direct_coupling") is not False:
                legal = False
                reasoning.append(
                    f"seq {seq}: vocalis side/coupling illegal "
                    f"({payload.get('side')!r}, direct_coupling="
                    f"{payload.get('direct_coupling')!r}) -- seat 5: "
                    f"seam separately named, REBIS bridges, never "
                    f"direct")
        elif kind == "rsvt3_assignment":
            # MECHANISM (seat 8): per-run assignment only, made
            # between runs, expires with the run. A standing
            # assignment claim is illegal; the office stands
            # unassigned between runs.
            action = payload.get("action")
            if action not in ("assigned", "activated", "expired") \
                    or payload.get("standing_claimed") is not False \
                    or (action in ("assigned", "activated") and
                        payload.get("gender")
                        not in ASSIGNABLE_GENDERS):
                legal = False
                reasoning.append(
                    f"seq {seq}: rsvt3 assignment illegal "
                    f"({action!r}, gender={payload.get('gender')!r}, "
                    f"standing_claimed="
                    f"{payload.get('standing_claimed')!r}) -- seat 8: "
                    f"per-run, between runs only, expires with run")
        elif kind == "evoke_event":
            # MECHANISM (seat 10): sounded only on opt-in +
            # PRESENT authority-presence (seat 7), measured by
            # 64-hex digest; refusal carries its reason. A
            # sounded entry without either gate is forged.
            verdict = payload.get("verdict")
            if verdict == "SOUNDED" and not (
                    payload.get("opt_in") is True
                    and payload.get("presence") == "PRESENT"
                    and isinstance(payload.get("measure"), str)
                    and len(payload["measure"]) == 64):
                legal = False
                reasoning.append(
                    f"seq {seq}: EVOKE SOUNDED without opt-in + "
                    f"PRESENT presence + measure -- seat 10 fails "
                    f"closed to silence")
            elif verdict == "REFUSED" and not payload.get("reason"):
                legal = False
                reasoning.append(
                    f"seq {seq}: EVOKE REFUSED without reason -- a "
                    f"refusal carries reasoning/proof/lift")
            elif verdict not in ("SOUNDED", "REFUSED"):
                legal = False
                reasoning.append(
                    f"seq {seq}: evoke verdict {verdict!r} is not "
                    f"SOUNDED/REFUSED")
        elif kind == "hardware_event":
            # MECHANISM (seats 20-22 + TACTVS seat 4): no sensor
            # is seated or claimed; standing is ABSENT, quality
            # named, calibration named where a reading was
            # presented. A hardware entry claiming a sensed
            # reading is illegal however honest its hashes.
            if payload.get("channel") not in (
                    "ODORATVS", "GVSTVS", "RSV-T3", "TACTVS") \
                    or payload.get("standing") != "ABSENT" \
                    or payload.get("sensor_claimed") is not False \
                    or payload.get("quality") not in (
                        "OK", "STALE", "UNCALIBRATED", "ABSENT"):
                legal = False
                reasoning.append(
                    f"seq {seq}: hardware channel/standing/quality "
                    f"illegal ({payload.get('channel')!r}, "
                    f"{payload.get('standing')!r}, "
                    f"{payload.get('quality')!r}, sensor_claimed="
                    f"{payload.get('sensor_claimed')!r}) -- seats "
                    f"20-22: fail-closed ABSENT, no sensor claimed")
        elif kind == "dream_event":
            # MECHANISM (RSV-T4 seated 2026-12-30): MORPHEVS is
            # the dream office beside the twins and G. A dream
            # stands INFERENCE only; loot needs JVECES judges
            # including a twin; corroboration cites the dream
            # as inference and never re-tags it. A dream dressed
            # as RECORD, or loot unjudged, is illegal however
            # honest its hashes.
            action = payload.get("action")
            judges = payload.get("judges") or []
            if payload.get("seat_id") != "RSV-T4":
                legal = False
                reasoning.append(
                    f"seq {seq}: dream_event seat "
                    f"{payload.get('seat_id')!r} is not RSV-T4 -- "
                    f"the dream office beside the twins and G")
            elif action == "dream" and (
                    payload.get("tag") != "INFERENCE"
                    or not payload.get("report")
                    or not payload.get("memoria_id")):
                legal = False
                reasoning.append(
                    f"seq {seq}: dream tag/report/memoria illegal "
                    f"({payload.get('tag')!r}) -- RSV-T4: dream "
                    f"enters INFERENCE only, MEMORIA-seated")
            elif action == "loot" and (
                    not payload.get("treasure")
                    or not any(j in ("VESTIGATOR", "JANVS")
                               for j in judges)):
                legal = False
                reasoning.append(
                    f"seq {seq}: loot without treasure or twin "
                    f"judge ({judges!r}) -- JVECES gate: judges "
                    f"beside the dream, never the dream alone")
            elif action == "corroborated" and (
                    payload.get("dream_tag") != "INFERENCE"
                    or payload.get("retagged") is not False
                    or not payload.get("record_memoria_id")
                    or not any(j in ("VESTIGATOR", "JANVS")
                               for j in judges)):
                legal = False
                reasoning.append(
                    f"seq {seq}: corroboration illegal -- the "
                    f"dream stays INFERENCE, retagged False, "
                    f"waking RECORD cited entire, twin judged")
            elif action not in ("dream", "loot", "corroborated"):
                legal = False
                reasoning.append(
                    f"seq {seq}: dream action {action!r} is not "
                    f"dream/loot/corroborated")
        else:
            legal = False
            reasoning.append(f"seq {seq}: unknown entry kind {kind!r}")
        if not legal:
            break

    proof.append("assignment legality replayed against charter §III "
                 f"({CHARTER_REF}): between-runs only, coordinator "
                 "unassignable, snapshot must match replay")
    if legal:
        reasoning.append(
            f"legality: {len(entries)} entries replay clean; final "
            f"assignments {assignments}; "
            f"{'run ' + repr(open_run) + ' still open' if open_run else 'no run open'}")
    return ProofVerdict(
        "VESTIGATOR", legal, tuple(reasoning), tuple(proof),
        lift=("none needed: proof holds" if legal else
              "the log records an illegal history; it stands marked "
              "as evidence -- begin a fresh log under charter law, "
              "do not edit this one into compliance"))


# -- JANVS tasked: the twin gate ----------------------------------------------
# DOCTRINE: JANVS (RSV-T2, Twin Gate) was named and never tasked. Her
# tasking: the in/out gate. Nothing enters a run and nothing leaves
# as proven result except through her, and she opens only on a
# holding VESTIGATOR verdict. No verdict, no passage -- fail-closed,
# reasoning/proof/lift on every decision, admitted or refused.

@dataclass(frozen=True)
class GateDecision:
    office: str               # "JANVS"
    direction: str            # "in" | "out"
    admitted: bool
    reasoning: str
    proof: str
    lift: str


def janvs_gate(direction: str,
               verdict: Optional[ProofVerdict] = None,
               subject: str = "") -> GateDecision:
    """Twin-gate decision: admit in / release out, or refuse.

    MECHANISM: direction must be 'in' or 'out'; a VESTIGATOR verdict
    must be presented and must hold. Anything else refuses closed.
    """
    subject = subject or "the matter presented"
    if direction not in ("in", "out"):
        return GateDecision(
            "JANVS", str(direction), False,
            reasoning=f"{direction!r} is not a gate direction; JANVS "
                      f"faces two ways only",
            proof="charter §III: JANVS -- Twin Gate; directions are "
                  "'in' (admission) and 'out' (release)",
            lift="present the matter at the 'in' face or the 'out' face")
    if verdict is None:
        return GateDecision(
            "JANVS", direction, False,
            reasoning=f"{subject} presented at the {direction!r} face "
                      f"with no proof verdict; the gate does not open "
                      f"on presentation alone",
            proof="JANVS tasking: passage requires a holding "
                  "VESTIGATOR proof-check (chain + assignment "
                  "legality); none was presented",
            lift="run vestigator_proof_check over the proof log and "
                 "present its verdict")
    if verdict.office != "VESTIGATOR" or not verdict.holds:
        return GateDecision(
            "JANVS", direction, False,
            reasoning=f"{subject} refused at the {direction!r} face: "
                      f"proof does not hold",
            proof="; ".join(verdict.reasoning) or
                  "verdict carries no reasoning -- a claim, not proof",
            lift=verdict.lift)
    return GateDecision(
        "JANVS", direction, True,
        reasoning=f"{subject} admitted {direction}: proof holds",
        proof="; ".join(verdict.reasoning),
        lift="none needed: the gate stands open on holding proof")
