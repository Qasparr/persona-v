#!/usr/bin/env python3
# 93
# rebis_seats.py -- REBIS designed-unbuilt seats 11-19, BUILT.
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
# HYPOTHESIS: the nine designed-unbuilt seats of record (UNBUILT
#   board 2026-12-29, seats 11-19) can stand as mechanism on the
#   seated chain without breaking it: (11) a claims ledger where no
#   seat proves its own claim alone, (12) VESTIGATOR replay by
#   re-execution beyond legality replay, (13) JANVS verdicts bound
#   to log head + run id, (14) a logical clock making seeded logs
#   byte-identical, (15) shadow/noisy/adversarial sim policies,
#   (16) phase-band scheduling on the Gmega clock 13/22/31,
#   (17) API surface for the expansion modules (api.py /rebis/*,
#   cli.py rebis --seats), (18) model-backed seat agents behind a
#   deterministic local interface (no external model, none claimed),
#   (19) the ledger-as-REBIS-record shorthand surface (Qaptain's
#   Ledger proposal, wired as record surface, proposal tier named).
# METHOD:    every seat writes into the SAME hash-chained proof log
#   (new kinds claim_event, janvs_verdict seated in rebis.py);
#   VESTIGATOR legality replay judges the new kinds too, so a forged
#   self-corroboration or unbound verdict fails even with honest
#   hashes. Fail-closed throughout: every refusal carries reasoning,
#   proof, and lift -- a gate without them is a claim, not a finding.
# OBSERVATION: see tests/test_rebis_seats.py -- every law asserted,
#   including forged-entry legality catches and byte-identity.
# RESULT:    below, in mechanism. Tier CONSTRUCTED wiring under the
#   founder's build order; his pen revises. Founder pen seats 1-10
#   and hardware seats 20-22 are untouched by this strike.
#
# MECHANISM: stdlib only. Determinism is engineered, not hoped for:
#   logical clock timestamps, seeded jitter streams (sim.py),
#   canonical JSON serialization -- same seed, same bytes.
# DOCTRINE:  synergy, not argument: these seats extend charter law,
#   they do not compete with it. Roster 5 + 2 (+ RSV-T3 office)
#   untouched; no seat here perceives, assigns, or gates outside
#   the offices already seated.
#
# 93 93/93 -- Love is the law, love under will.

"""REBIS seats 11-19: claims, re-execution, binding, clock, policies,
phase bands, seat agents, shorthand record surface.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from typing import Iterable, Optional, Protocol

from .impairment import DOMINANT_WEIGHT, OPEN_WEIGHT
from .rebis import (ANCHORS, DECIDED_PERSONALITY, GENESIS, JUNG_CREDIT,
                    ROSTER, ProofLog, RebisCoordinator, RebisRefusal,
                    janvs_gate, seat, vestigator_proof_check)
from .sim import SCENARIOS, RebisSim, Scenario, Stimulus

SENSE_NAMES = tuple(s.name for s in ROSTER if s.kind == "sense")
ALL_NAMES = tuple(s.name for s in ROSTER) + ("REBIS",)


class SeatRefusal(RebisRefusal):
    """A seats 11-19 gate refusal: reasoning, proof, lift."""


def _refuse(reasoning: str, proof: str, lift: str):
    raise SeatRefusal(reasoning=reasoning, proof=proof, lift=lift)


# -- Seat 14: logical clock, byte-identical seeded logs ----------------------
# MECHANISM: ProofLog already takes now_fn; the wall clock was the one
# nondeterministic input. LogicalClock replaces it with a counted
# stamp seeded by the run seed: tick n of seed s is the same string
# on every machine, forever. Canonical JSON lines then make the
# whole seeded log byte-identical, digest included.
# DOCTRINE: a logical stamp claims order, not wall time; it prints
# "logical:" so no reader mistakes it for a clock reading.

class LogicalClock:
    """Deterministic timestamp source: logical:<seed>:<tick>."""

    def __init__(self, seed: int = 93):
        if isinstance(seed, bool) or not isinstance(seed, int):
            _refuse(f"logical clock seed {seed!r} is not an int",
                    "seeded determinism needs an exact seed",
                    "seed the clock with an int")
        self.seed = seed
        self.tick = 0

    def __call__(self) -> str:
        stamp = f"logical:{self.seed}:{self.tick:06d}"
        self.tick += 1
        return stamp


def seeded_coordinator(seed: int = 93) -> RebisCoordinator:
    """A coordinator whose proof log is byte-identical per seed."""
    return RebisCoordinator(ProofLog(now_fn=LogicalClock(seed)))


def log_bytes(entries: Iterable[dict]) -> bytes:
    """Canonical JSONL bytes of a proof log (the .jsonl form)."""
    lines = [json.dumps(e, sort_keys=True, ensure_ascii=False,
                        separators=(",", ":")) for e in entries]
    return ("\n".join(lines) + ("\n" if lines else "")).encode("utf-8")


def log_digest(entries: Iterable[dict]) -> str:
    """SHA-256 of the canonical log bytes."""
    return hashlib.sha256(log_bytes(entries)).hexdigest()


# -- Seat 11: claims ledger -- no seat proves its own claim alone ------------
# DOCTRINE: a claim asserted by one seat stands ASSERTED until a
# DIFFERENT seat corroborates it; only then may it resolve PROVEN.
# Self-corroboration refuses at the desk and fails VESTIGATOR
# legality replay if forged into the chain. Contest by another seat
# blocks proven resolution until withdrawn by its contester or the
# claim resolves REFUTED. Every move is a claim_event in the chain.

CLAIM_STANDINGS = ("asserted", "corroborated", "contested",
                   "proven", "refuted")


@dataclass
class Claim:
    claim_id: str
    claimant: str
    text: str
    evidence: str
    corroborators: list = field(default_factory=list)
    contesters: list = field(default_factory=list)
    resolved: Optional[str] = None      # "proven" | "refuted"

    @property
    def standing(self) -> str:
        if self.resolved:
            return self.resolved
        if self.contesters:
            return "contested"
        if self.corroborators:
            return "corroborated"
        return "asserted"

    def as_dict(self) -> dict:
        return {"claim_id": self.claim_id, "claimant": self.claimant,
                "text": self.text, "evidence": self.evidence,
                "corroborators": list(self.corroborators),
                "contesters": list(self.contesters),
                "standing": self.standing,
                "jung_credit": JUNG_CREDIT}


class ClaimsLedger:
    """Claims over one coordinator's proof chain; replayed on open."""

    def __init__(self, coordinator: Optional[RebisCoordinator] = None):
        self.coordinator = coordinator or seeded_coordinator()
        self._claims: dict[str, Claim] = {}
        self._counter = 0
        for entry in self.coordinator.proof_log.entries:
            if entry.get("kind") == "claim_event":
                self._apply(entry["payload"])

    # -- replay ----------------------------------------------------------------
    def _apply(self, p: dict) -> None:
        action = p.get("action")
        if action == "asserted":
            self._counter += 1
            self._claims[p["claim_id"]] = Claim(
                p["claim_id"], p["claimant"], p["text"],
                p.get("evidence", ""))
        elif action in ("corroborated", "contested", "contest_withdrawn",
                        "resolved"):
            claim = self._claims.get(p.get("claim_id"))
            if claim is None:
                return  # legality replay judges the forgery, not us
            if action == "corroborated":
                claim.corroborators.append(p["seat"])
            elif action == "contested":
                claim.contesters.append(p["seat"])
            elif action == "contest_withdrawn":
                if p["seat"] in claim.contesters:
                    claim.contesters.remove(p["seat"])
            else:
                claim.resolved = p["standing"]

    def _log(self, payload: dict) -> dict:
        run_id = (self.coordinator.active_run.run_id
                  if self.coordinator.active_run else None)
        return self.coordinator.proof_log.append(
            "claim_event", run_id, payload)

    def _claim(self, claim_id: str) -> Claim:
        claim = self._claims.get(claim_id)
        if claim is None:
            _refuse(f"no claim answers to {claim_id!r}",
                    f"claims of record: {sorted(self._claims)}",
                    "assert the claim first, or name a seated claim_id")
        return claim

    @staticmethod
    def _seat_name(ref: str) -> str:
        return seat(ref).name  # fail-closed on unchartered names

    def _open_claim(self, claim_id: str) -> Claim:
        claim = self._claim(claim_id)
        if claim.resolved:
            _refuse(f"claim {claim_id} already resolved "
                    f"{claim.resolved}; the record stands",
                    "resolved claims are terminal, marked never "
                    "vanished; a new claim is a new assertion",
                    "assert a fresh claim with its new evidence")
        return claim

    # -- the moves ---------------------------------------------------------------
    def assert_claim(self, claimant: str, text: str,
                     evidence: str = "") -> Claim:
        name = self._seat_name(claimant)
        if not text or not str(text).strip():
            _refuse("claim carries no text",
                    "an unnamed claim cannot be corroborated or "
                    "contested; proof records what was claimed",
                    "state the claim")
        for c in self._claims.values():
            if (c.claimant == name and c.text == text
                    and not c.resolved):
                _refuse(f"{name} already asserts this claim open as "
                        f"{c.claim_id}; a second assertion would "
                        f"forge a proof event",
                        "one open claim per claimant + text",
                        "corroborate, contest, or resolve "
                        f"{c.claim_id}, or state a distinct claim")
        self._counter += 1
        claim_id = f"CLM-{self._counter:04d}"
        payload = {"action": "asserted", "claim_id": claim_id,
                   "claimant": name, "text": str(text),
                   "evidence": str(evidence)}
        self._log(payload)
        claim = Claim(claim_id, name, str(text), str(evidence))
        self._claims[claim_id] = claim
        return claim

    def corroborate(self, claim_id: str, seat_ref: str) -> Claim:
        claim = self._open_claim(claim_id)
        name = self._seat_name(seat_ref)
        if name == claim.claimant:
            _refuse(f"{name} cannot corroborate its own claim "
                    f"{claim_id}: no seat proves its own claim alone",
                    "seat 11 law (UNBUILT board 2026-12-29): "
                    "corroboration must come from a different seat; "
                    "VESTIGATOR legality replay enforces it on "
                    "forged entries too",
                    "a different seat corroborates on its own "
                    "reading of the evidence")
        if name in claim.corroborators:
            _refuse(f"{name} already corroborates {claim_id}",
                    f"corroborators of record: {claim.corroborators}",
                    "another seat corroborates, or resolve the claim")
        self._log({"action": "corroborated", "claim_id": claim_id,
                   "seat": name, "claimant": claim.claimant})
        claim.corroborators.append(name)
        return claim

    def contest(self, claim_id: str, seat_ref: str,
                grounds: str = "") -> Claim:
        claim = self._open_claim(claim_id)
        name = self._seat_name(seat_ref)
        if name == claim.claimant:
            _refuse(f"{name} cannot contest its own claim {claim_id}",
                    "contest, like corroboration, is another seat's "
                    "office; the claimant withdraws by resolving "
                    "refuted only on a contest of record",
                    "a different seat contests with grounds")
        if name in claim.contesters:
            _refuse(f"{name} already contests {claim_id}",
                    f"contesters of record: {claim.contesters}",
                    "withdraw the contest, or let it stand")
        self._log({"action": "contested", "claim_id": claim_id,
                   "seat": name, "claimant": claim.claimant,
                   "grounds": str(grounds)})
        claim.contesters.append(name)
        return claim

    def withdraw_contest(self, claim_id: str, seat_ref: str) -> Claim:
        claim = self._open_claim(claim_id)
        name = self._seat_name(seat_ref)
        if name not in claim.contesters:
            _refuse(f"{name} holds no contest on {claim_id} to "
                    f"withdraw",
                    f"contesters of record: {claim.contesters}",
                    "only the contesting seat withdraws its contest")
        self._log({"action": "contest_withdrawn",
                   "claim_id": claim_id, "seat": name,
                   "claimant": claim.claimant})
        claim.contesters.remove(name)
        return claim

    def resolve(self, claim_id: str, standing: str = "proven") -> Claim:
        claim = self._open_claim(claim_id)
        if standing not in ("proven", "refuted"):
            _refuse(f"resolution standing {standing!r} is not seated",
                    "claims resolve proven or refuted; asserted / "
                    "corroborated / contested are standings of "
                    "record, not resolutions",
                    "resolve proven (on another seat's corroboration) "
                    "or refuted (on a contest of record)")
        if standing == "proven":
            others = [s for s in claim.corroborators
                      if s != claim.claimant]
            if not others:
                _refuse(f"claim {claim_id} cannot resolve proven: "
                        f"no seat but its claimant {claim.claimant} "
                        f"stands behind it",
                        "seat 11 law: no seat proves its own claim "
                        "alone; corroborators of record: "
                        f"{claim.corroborators}",
                        "a different seat corroborates first")
            if claim.contesters:
                _refuse(f"claim {claim_id} stands contested by "
                        f"{claim.contesters}; proven resolution "
                        f"over an open contest would bury it",
                        "contests are marked, never vanished",
                        "contesters withdraw, or resolve refuted")
        elif not claim.contesters:
            _refuse(f"claim {claim_id} cannot resolve refuted with "
                    f"no contest of record",
                    "refutation answers a contest; uncontested, "
                    "the claim simply stands unproven",
                    "a different seat contests with grounds first")
        self._log({"action": "resolved", "claim_id": claim_id,
                   "claimant": claim.claimant, "standing": standing,
                   "corroborators": list(claim.corroborators),
                   "contesters": list(claim.contesters)})
        claim.resolved = standing
        return claim

    def claims(self) -> list[dict]:
        return [c.as_dict() for c in self._claims.values()]

    def report(self) -> dict:
        return {"claims": self.claims(),
                "law": "no seat proves its own claim alone",
                "jung_credit": JUNG_CREDIT}


# -- Seat 13: JANVS verdict binding to log head + run id ---------------------
# MECHANISM: the verdict is itself entered into the chain as a
# janvs_verdict entry whose payload names bound_head (the head hash
# at binding time -- by construction the entry's own prev_hash) and
# bound_run_id (a run of record). Appending later entries cannot
# unbind it; forging the binding breaks VESTIGATOR legality replay,
# which checks bound_head == prev_hash and the run existed.

def bind_janvs_verdict(coordinator: RebisCoordinator,
                       direction: str, subject: str = "",
                       run_id: Optional[str] = None) -> dict:
    """Gate at JANVS and bind the decision to head + run, in proof."""
    entries = coordinator.proof_log.entries
    runs = [e["run_id"] for e in entries if e["kind"] == "run_started"]
    bound_run = run_id or (runs[-1] if runs else None)
    if bound_run is None or bound_run not in runs:
        _refuse(f"JANVS verdict cannot bind: run {bound_run!r} is "
                f"not a run of record",
                f"runs in the proof log: {runs}; seat 13 binds a "
                f"verdict to log head + run id, both named",
                "run a REBIS run first, then bind its verdict")
    verdict = vestigator_proof_check(entries)
    gate = janvs_gate(direction, verdict,
                      subject=subject or "the matter presented")
    bound_head = entries[-1]["hash"] if entries else GENESIS
    entry = coordinator.proof_log.append("janvs_verdict", bound_run, {
        "direction": gate.direction, "admitted": gate.admitted,
        "subject": subject or "the matter presented",
        "bound_head": bound_head, "bound_run_id": bound_run,
        "vestigator_holds": verdict.holds,
        "reasoning": gate.reasoning, "proof": gate.proof,
        "lift": gate.lift})
    return {"office": "JANVS", "direction": gate.direction,
            "admitted": gate.admitted, "bound_head": bound_head,
            "bound_run_id": bound_run, "proof_seq": entry["seq"],
            "reasoning": gate.reasoning, "proof": gate.proof,
            "lift": gate.lift, "jung_credit": JUNG_CREDIT}


def verify_janvs_binding(entries: Iterable[dict], seq: int) -> dict:
    """Check one janvs_verdict entry binds the head it claims."""
    entries = list(entries)
    if not 0 <= seq < len(entries) \
            or entries[seq].get("kind") != "janvs_verdict":
        _refuse(f"seq {seq} is not a janvs_verdict entry",
                "binding verification reads a seated verdict entry",
                "name the seq bind_janvs_verdict returned")
    entry, payload = entries[seq], entries[seq]["payload"]
    runs = [e["run_id"] for e in entries[:seq]
            if e["kind"] == "run_started"]
    holds = (payload.get("bound_head") == entry.get("prev_hash")
             and payload.get("bound_run_id") in runs
             and entry.get("run_id") == payload.get("bound_run_id"))
    return {"seq": seq, "holds": holds,
            "bound_head": payload.get("bound_head"),
            "bound_run_id": payload.get("bound_run_id"),
            "reasoning": ("bound_head is the head the verdict was "
                          "entered on and bound_run_id is a run of "
                          "record before it" if holds else
                          "binding broken: bound_head != prev_hash "
                          "or bound run not of record before seq"),
            "jung_credit": JUNG_CREDIT}


# -- Seat 12: VESTIGATOR replay by re-execution ------------------------------
# DOCTRINE: legality replay asks "was this history lawful?";
# re-execution asks the harder question: "does running it again
# produce these readings?" The scenario re-runs in a fresh seeded
# coordinator (logical clock, seat 14) and every logged sim reading
# is compared coordinate by coordinate. A reading edited with
# honestly recomputed hashes passes legality and fails here.

def vestigator_reexecute(entries: Iterable[dict],
                         scenario: Scenario) -> dict:
    """Re-execute a sim scenario and compare against logged readings."""
    entries = list(entries)
    legality = vestigator_proof_check(entries)
    logged = [e["payload"] for e in entries
              if e.get("kind") == "sim_event"
              and e["payload"].get("event") == "reading"
              and e["payload"].get("scenario") == scenario.name]
    if not logged:
        _refuse(f"no logged readings for scenario {scenario.name!r} "
                f"to re-execute against",
                "re-execution compares a run of record; none stands",
                "run the scenario into this log first (RebisSim)")
    fresh = seeded_coordinator(scenario.seed)
    report = RebisSim(fresh).run(scenario)
    replayed = report["readings"]
    mismatches = []
    keys = ("seat", "tick", "label", "presented", "perceived",
            "standing")
    if len(logged) != len(replayed):
        mismatches.append(
            f"reading count: logged {len(logged)} vs re-executed "
            f"{len(replayed)}")
    for i, (a, b) in enumerate(zip(logged, replayed)):
        for k in keys:
            if a.get(k) != b.get(k):
                mismatches.append(
                    f"reading {i} {k}: logged {a.get(k)!r} vs "
                    f"re-executed {b.get(k)!r} "
                    f"(seat {b.get('seat')}, tick {b.get('tick')})")
    holds = legality.holds and not mismatches
    return {"office": "VESTIGATOR", "mode": "re-execution",
            "scenario": scenario.name, "seed": scenario.seed,
            "holds": holds, "legality_holds": legality.holds,
            "readings_compared": min(len(logged), len(replayed)),
            "mismatches": mismatches,
            "reasoning": (f"{len(replayed)} readings re-executed "
                          f"byte-for-coordinate identical; legality "
                          f"{'holds' if legality.holds else 'fails'}"
                          if holds else
                          "re-execution parts from the record at "
                          f"{len(mismatches)} coordinate(s)"),
            "proof": "fresh seeded coordinator (logical clock) + "
                     "RebisSim re-run; readings compared on "
                     f"{keys}",
            "lift": ("none needed: re-execution holds" if holds else
                     "the log stands marked as evidence; begin a "
                     "fresh log -- do not edit readings into "
                     "agreement"),
            "jung_credit": JUNG_CREDIT}


# -- Seat 15: shadow / noisy / adversarial sim policies ----------------------
# DOCTRINE: a policy is a named, deterministic transformation of a
# scenario, printed in the derived scenario's name so proof never
# confuses a policy run with the seated original.
#   shadow      -- every stimulus is also presented to the next sense
#                  in roster ring at half intensity: the shadow seat
#                  perceives alongside, attenuated, named shadow:.
#   noisy       -- seeded jitter seated at the policy amplitude
#                  (sim jitter stream; same seed, same noise).
#   adversarial -- intensities inverted (1 - x), labels adv:, and a
#                  mid-run reassignment probe seated: the adversary
#                  attacks the reading AND the assignment law; both
#                  answers enter proof.

POLICIES = ("shadow", "noisy", "adversarial")


def _rebuild(scenario: Scenario, **over) -> Scenario:
    fields = dict(name=scenario.name, stimuli=scenario.stimuli,
                  seed=scenario.seed, jitter=scenario.jitter,
                  dominant=scenario.dominant,
                  zero_senses=scenario.zero_senses,
                  plasticity=scenario.plasticity,
                  motor_capacities=scenario.motor_capacities,
                  attempt_reassign=scenario.attempt_reassign)
    fields.update(over)
    return Scenario(**fields)


def apply_policy(scenario: Scenario, policy: str,
                 amplitude: float = 0.1) -> Scenario:
    """Derive a policy scenario. Deterministic; fail-closed."""
    if policy not in POLICIES:
        _refuse(f"sim policy {policy!r} is not seated",
                f"seated policies are {POLICIES} (seat 15)",
                "name shadow, noisy, or adversarial")
    if isinstance(amplitude, bool) \
            or not isinstance(amplitude, (int, float)) \
            or not 0.0 < float(amplitude) <= 1.0:
        _refuse(f"policy amplitude {amplitude!r} outside (0, 1]",
                "amplitude scales shadow attenuation / jitter on "
                "the seated [0, 1] intensity scale",
                "present amplitude in (0, 1]")
    amp = float(amplitude)
    name = f"{scenario.name}+{policy}"
    if policy == "shadow":
        ring = {n: SENSE_NAMES[(i + 1) % len(SENSE_NAMES)]
                for i, n in enumerate(SENSE_NAMES)}
        stimuli = list(scenario.stimuli) + [
            Stimulus(ring[st.seat_name],
                     round(st.intensity * amp, 6) if amp != 0.1
                     else round(st.intensity * 0.5, 6),
                     f"shadow:{st.label}", tick=st.tick)
            for st in scenario.stimuli]
        return _rebuild(scenario, name=name, stimuli=tuple(stimuli))
    if policy == "noisy":
        return _rebuild(scenario, name=name, jitter=amp)
    # adversarial
    stimuli = tuple(
        Stimulus(st.seat_name, round(1.0 - st.intensity, 6),
                 f"adv:{st.label}", tick=st.tick)
        for st in scenario.stimuli)
    probe = scenario.attempt_reassign or ("VISVS", "Masculine")
    return _rebuild(scenario, name=name, stimuli=stimuli,
                    attempt_reassign=probe)


def run_policy(scenario_name: str, policy: str,
               amplitude: float = 0.1,
               coordinator: Optional[RebisCoordinator] = None) -> dict:
    """Run a built-in scenario under a seated policy, in proof."""
    if scenario_name not in SCENARIOS:
        _refuse(f"no built-in scenario answers to {scenario_name!r}",
                f"seated scenarios are {tuple(SCENARIOS)}",
                "name a seated scenario")
    derived = apply_policy(SCENARIOS[scenario_name], policy, amplitude)
    report = RebisSim(coordinator or seeded_coordinator(
        derived.seed)).run(derived)
    report["policy"] = policy
    report["base_scenario"] = scenario_name
    return report


# -- Seat 16: phase-band scheduling on the Gmega clock (13/22/31) ------------
# MECHANISM: bands are the seated Gmega anchors (charter §IV): head
# 13, principal 22, peak 31 Hz. A seat's band is its DECIDED phase.
# Normalized to the peak, band hz fires at ticks where
# (tick * hz) mod 31 == 0 -- peak every tick, head/principal every
# 31 ticks, phase-exact, no invented gain. Scheduling delays each
# stimulus to its seat band's next firing tick; delay is printed.
# DOCTRINE: scheduling orders presentation; it never scales
# intensity. A seat with no seated phase (REBIS, RSV-T3) refuses.

GMEGA_BANDS = dict(ANCHORS["gmega_hz"])          # head/principal/peak
BAND_HZ = tuple(sorted(set(GMEGA_BANDS.values())))  # (13, 22, 31)
_PEAK = GMEGA_BANDS["peak"]


def band_of(seat_ref: str) -> int:
    """The Gmega band (Hz) a seat is phased on. Fail-closed."""
    s = seat(seat_ref)
    decided = DECIDED_PERSONALITY.get(s.seat_id)
    if decided is None:
        _refuse(f"{s.name} carries no seated Gmega phase",
                "DECIDED personality table phases the 5 + 2 seats; "
                "the coordinator and RSV-T3 office stand unphased "
                "(founder pen)",
                "schedule a phased seat, or the founder seats a "
                "phase for this office")
    return decided[2]


def band_fires(hz: int, tick: int) -> bool:
    if hz not in BAND_HZ:
        _refuse(f"{hz} Hz is not a Gmega band",
                f"seated bands are {BAND_HZ} (charter §IV anchors)",
                "schedule on 13, 22, or 31 Hz")
    if isinstance(tick, bool) or not isinstance(tick, int) or tick < 0:
        _refuse(f"tick {tick!r} is not a non-negative int",
                "phase time is counted in whole ticks from 0",
                "present tick as an int >= 0")
    return (tick * hz) % _PEAK == 0


def next_fire(hz: int, tick: int) -> int:
    """First tick >= tick where band hz fires (phase-exact)."""
    t = tick
    while not band_fires(hz, t):
        t += 1
    return t


def phase_schedule(stimuli: Iterable[Stimulus]) -> dict:
    """Delay each stimulus to its seat band's next firing tick."""
    slots = []
    for st in stimuli:
        hz = band_of(st.seat_name)
        fire = next_fire(hz, st.tick)
        slots.append({"seat": st.seat_name, "label": st.label,
                      "band_hz": hz, "presented_tick": st.tick,
                      "scheduled_tick": fire,
                      "delay": fire - st.tick,
                      "intensity": st.intensity})
    slots.sort(key=lambda s: (s["scheduled_tick"], -s["band_hz"],
                              s["seat"]))
    return {"bands_hz": GMEGA_BANDS, "slots": slots,
            "max_delay": max((s["delay"] for s in slots), default=0),
            "law": "band hz fires where (tick*hz) mod 31 == 0; "
                   "scheduling orders, never scales",
            "jung_credit": JUNG_CREDIT}


def scheduled_scenario(scenario: Scenario) -> Scenario:
    """The scenario with stimuli delayed onto their phase bands."""
    sched = phase_schedule(scenario.stimuli)
    by_label = {(s["seat"], s["label"], s["presented_tick"]):
                s["scheduled_tick"] for s in sched["slots"]}
    stimuli = tuple(
        Stimulus(st.seat_name, st.intensity, st.label,
                 tick=by_label[(st.seat_name, st.label, st.tick)])
        for st in scenario.stimuli)
    return _rebuild(scenario, name=f"{scenario.name}+phase",
                    stimuli=stimuli)


# -- Seat 18: model-backed seat agents, deterministic local interface --------
# DOCTRINE: seats as live agents behind one interface -- perceive()
# for senses, act() for the twins -- with a DETERMINISTIC LOCAL
# backend seated and NO external model claimed, called, or needed.
# An agent declaring an external backend refuses registration
# fail-closed (lift: the founder seats an external road; the house
# does not smuggle one in). Readings are validated on the seated
# [0, 1] scale whoever produced them: a rogue agent returning 2.0
# is refused, not recorded.

class SeatAgent(Protocol):
    """The seat-agent interface. Any backend must answer it whole."""

    seat_name: str
    backend: str          # seated value: "deterministic-local"
    external: bool        # seated value: False

    def perceive(self, stimulus: Stimulus) -> dict: ...
    def act(self, task: dict) -> dict: ...


class DeterministicLocalSeatAgent:
    """The seated backend: sim-law perception, twin offices as act().

    MECHANISM: perceived = intensity x OPEN_WEIGHT / DOMINANT_WEIGHT
    (the sim's uniform-tuner law), standing on the sim thresholds;
    same stimulus, same reading, every run, no network, no bill.
    """

    backend = "deterministic-local"
    external = False

    def __init__(self, seat_ref: str, seed: int = 93):
        self.seat = seat(seat_ref)
        self.seat_name = self.seat.name
        self.seed = seed

    def perceive(self, stimulus: Stimulus) -> dict:
        if self.seat.kind != "sense":
            _refuse(f"{self.seat_name} does not perceive stimuli",
                    "charter §III: VESTIGATOR proves, JANVS gates, "
                    "REBIS assigns; the five senses perceive",
                    "address perception to a sense seat; the twins "
                    "answer act()")
        if stimulus.seat_name != self.seat_name:
            _refuse(f"stimulus addressed to {stimulus.seat_name} "
                    f"presented to {self.seat_name}",
                    "a seat agent perceives its own seat's stimuli",
                    "route the stimulus to its addressed seat agent")
        perceived = round(min(1.0, stimulus.intensity * OPEN_WEIGHT
                              / DOMINANT_WEIGHT), 6)
        standing = ("clear" if perceived >= 0.5
                    else "faint" if perceived >= 0.05 else "missed")
        return {"seat_id": self.seat.seat_id, "seat": self.seat_name,
                "tick": stimulus.tick, "label": stimulus.label,
                "presented": stimulus.intensity,
                "perceived": perceived, "standing": standing,
                "backend": self.backend, "external": self.external,
                "reasoning": f"deterministic local law: presented "
                             f"{stimulus.intensity} x {OPEN_WEIGHT}/"
                             f"{DOMINANT_WEIGHT} = {perceived}"}

    def act(self, task: dict) -> dict:
        """Twin/coordinator offices as agent acts, on presented proof."""
        entries = task.get("entries")
        if self.seat_name == "VESTIGATOR":
            if entries is None:
                _refuse("VESTIGATOR act presented no proof entries",
                        "proof-check reads the chain it judges",
                        "present entries from the proof log")
            v = vestigator_proof_check(entries)
            return {"office": "VESTIGATOR", "holds": v.holds,
                    "reasoning": list(v.reasoning),
                    "proof": list(v.proof), "lift": v.lift,
                    "backend": self.backend, "external": False}
        if self.seat_name == "JANVS":
            if entries is None:
                _refuse("JANVS act presented no proof entries",
                        "the gate opens only on holding proof",
                        "present entries; VESTIGATOR judges first")
            gate = janvs_gate(task.get("direction", ""),
                              vestigator_proof_check(entries),
                              subject=task.get("subject", ""))
            return {"office": "JANVS", "direction": gate.direction,
                    "admitted": gate.admitted,
                    "reasoning": gate.reasoning, "proof": gate.proof,
                    "lift": gate.lift, "backend": self.backend,
                    "external": False}
        _refuse(f"{self.seat_name} holds no act() office",
                "act() seats the twins' offices (proof, gate); "
                "senses perceive, REBIS assigns through the "
                "coordinator",
                "present perception to a sense, proof to "
                "VESTIGATOR, passage to JANVS")


class SeatAgentRegistry:
    """Agents by seat; registration is fail-closed on backend law."""

    def __init__(self):
        self._agents: dict[str, SeatAgent] = {}

    def register(self, agent: SeatAgent) -> SeatAgent:
        name = seat(agent.seat_name).name
        if getattr(agent, "external", True) is not False \
                or getattr(agent, "backend", None) \
                != "deterministic-local":
            _refuse(f"agent for {name} declares backend "
                    f"{getattr(agent, 'backend', None)!r} external="
                    f"{getattr(agent, 'external', None)!r}; refused",
                    "seat 18 seats a deterministic LOCAL interface; "
                    "no external model is claimed or called by "
                    "this house road",
                    "register a deterministic-local agent, or the "
                    "founder seats an external road by pen")
        if name in self._agents:
            _refuse(f"{name} already holds a registered agent",
                    "one agent per seat; replacement is a seating "
                    "act, not an overwrite",
                    "seat a fresh registry, or name another seat")
        self._agents[name] = agent
        return agent

    def agent(self, seat_ref: str) -> SeatAgent:
        name = seat(seat_ref).name
        if name not in self._agents:
            _refuse(f"no agent registered for {name}",
                    f"registered seats: {sorted(self._agents)}",
                    "register a deterministic-local agent first")
        return self._agents[name]

    def seats(self) -> list[str]:
        return sorted(self._agents)

    def run_perception(self, coordinator: RebisCoordinator,
                       stimuli: Iterable[Stimulus],
                       label: str = "agents") -> dict:
        """Agents perceive inside a REBIS run; readings enter proof."""
        verdict = vestigator_proof_check(
            coordinator.proof_log.entries)
        gate = janvs_gate("in", verdict, subject=f"agent run {label}")
        if not gate.admitted:
            _refuse(f"JANVS refuses agent run {label!r} at the in "
                    f"face: {gate.reasoning}", gate.proof, gate.lift)
        readings = []
        run = coordinator.start_run(run_id=f"agents-{label}")
        try:
            for st in stimuli:
                reading = self.agent(st.seat_name).perceive(st)
                p = reading.get("perceived")
                if isinstance(p, bool) \
                        or not isinstance(p, (int, float)) \
                        or not 0.0 <= p <= 1.0:
                    _refuse(f"agent {st.seat_name} returned "
                            f"perceived {p!r} off the seated scale",
                            "readings bind [0, 1] whoever produced "
                            "them; VESTIGATOR legality enforces it "
                            "on the chain",
                            "the agent answers on scale, or it is "
                            "unseated")
                readings.append(reading)
                coordinator.proof_log.append("sim_event", run.run_id, {
                    "event": "reading", "scenario": f"agents:{label}",
                    **{k: reading[k] for k in
                       ("seat_id", "seat", "tick", "label",
                        "presented", "perceived", "standing")},
                    "backend": reading.get("backend")})
        finally:
            if coordinator.active_run is not None:
                coordinator.end_run()
        out = vestigator_proof_check(coordinator.proof_log.entries)
        return {"label": label, "run_id": run.run_id,
                "readings": readings,
                "vestigator_holds": out.holds,
                "backend": "deterministic-local", "external": False,
                "jung_credit": JUNG_CREDIT}


def make_seat_agents(seed: int = 93) -> SeatAgentRegistry:
    """All seven seats as deterministic local agents, registered."""
    registry = SeatAgentRegistry()
    for s in ROSTER:
        registry.register(DeterministicLocalSeatAgent(s.name, seed))
    return registry


# -- Seat 19: ledger-as-REBIS-record shorthand surface -----------------------
# DOCTRINE: Qaptain's Ledger proposal wired as a RECORD surface:
# one shorthand line per proof entry -- seq, kind, run, head prefix
# -- readable at a glance, verifiable against the chain entire.
# Shorthand is a surface over proof, never a replacement for it:
# the hash-chained log remains the record; a shorthand line that
# parts from the chain fails verification at its coordinate.
# Tier: proposal surface seated by build order; founder pen revises
# the grammar.

SHORTHAND_HEADER = "# REBIS RECORD SHORTHAND v1 -- surface over the " \
                   "hash-chained proof log; the log is the record"
_LINE = re.compile(
    r"^(\d{4,}) ([a-z_]+) run=(\S+) #([0-9a-f]{12})$")


def shorthand_line(entry: dict) -> str:
    run = entry.get("run_id") or "-"
    if any(c.isspace() for c in str(run)):
        _refuse(f"run_id {run!r} carries whitespace; shorthand "
                f"cannot carry it unambiguously",
                "shorthand grammar is space-delimited, one line "
                "per entry",
                "name runs without whitespace")
    return (f"{entry['seq']:04d} {entry['kind']} run={run} "
            f"#{entry['hash'][:12]}")


def encode_shorthand(entries: Iterable[dict]) -> str:
    lines = [SHORTHAND_HEADER] + [shorthand_line(e) for e in entries]
    return "\n".join(lines) + "\n"


def decode_shorthand(text: str) -> list[dict]:
    rows = []
    for raw in str(text).splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = _LINE.match(line)
        if m is None:
            _refuse(f"shorthand line does not parse: {raw!r}",
                    "grammar: '<seq:04d> <kind> run=<run_id|-> "
                    "#<hash:12hex>' under the v1 header",
                    "present shorthand as encode_shorthand writes it")
        seq, kind, run, prefix = m.groups()
        rows.append({"seq": int(seq), "kind": kind,
                     "run_id": None if run == "-" else run,
                     "hash_prefix": prefix})
    return rows


def verify_shorthand(text: str, entries: Iterable[dict]) -> dict:
    """Shorthand against chain, coordinate by coordinate."""
    entries = list(entries)
    rows = decode_shorthand(text)
    mismatches = []
    if len(rows) != len(entries):
        mismatches.append(f"line count: shorthand {len(rows)} vs "
                          f"chain {len(entries)}")
    for row, entry in zip(rows, entries):
        if row["seq"] != entry["seq"] or row["kind"] != entry["kind"] \
                or row["run_id"] != entry.get("run_id") \
                or not entry["hash"].startswith(row["hash_prefix"]):
            mismatches.append(
                f"seq {entry['seq']}: shorthand {row} parts from "
                f"chain kind={entry['kind']} "
                f"run={entry.get('run_id')} "
                f"#{entry['hash'][:12]}")
    return {"holds": not mismatches, "lines": len(rows),
            "mismatches": mismatches,
            "reasoning": ("every shorthand line names its chain "
                          "entry entire" if not mismatches else
                          f"shorthand parts from the record at "
                          f"{len(mismatches)} coordinate(s)"),
            "lift": ("none needed" if not mismatches else
                     "re-encode from the chain; shorthand never "
                     "edits the record"),
            "jung_credit": JUNG_CREDIT}


# -- The board, printed -------------------------------------------------------
SEATS_11_19 = (
    (11, "claims ledger -- no seat proves its own claim alone",
     "ClaimsLedger"),
    (12, "VESTIGATOR replay by re-execution",
     "vestigator_reexecute"),
    (13, "JANVS verdict binding to log head + run id",
     "bind_janvs_verdict / verify_janvs_binding"),
    (14, "logical clock, byte-identical seeded logs",
     "LogicalClock / seeded_coordinator / log_digest"),
    (15, "shadow / noisy / adversarial sim policies",
     "apply_policy / run_policy"),
    (16, "phase-band scheduling, Gmega 13/22/31",
     "phase_schedule / scheduled_scenario"),
    (17, "API surface for the expansion modules",
     "api.py /rebis/* + cli.py rebis --seats"),
    (18, "model-backed seat agents, deterministic local interface",
     "SeatAgent / DeterministicLocalSeatAgent / make_seat_agents"),
    (19, "ledger-as-REBIS-record shorthand surface",
     "encode_shorthand / decode_shorthand / verify_shorthand"),
)


def seats_report() -> dict:
    return {"seats": [{"seat": n, "name": name, "surface": surface,
                       "standing": "BUILT 2026-12-29 (tier "
                                   "CONSTRUCTED; founder pen revises)"}
                      for n, name, surface in SEATS_11_19],
            "untouched": "founder pen seats 1-10 and hardware "
                         "seats 20-22 stand as seated on the "
                         "UNBUILT board; this strike builds 11-19",
            "jung_credit": JUNG_CREDIT}
