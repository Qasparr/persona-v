#!/usr/bin/env python3
# 93
# sim.py -- REBIS SINVSYSV simulation harness: the seats run.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Classification: Enterprise - Educational - Research & Development
# Method of Science, Aim of Religion
# Date: XXV day of December, Dies Veneris, Sol in Capricorn,
#       Anno V:xii e.n. (2026 e.v.)
#
# Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
#
# EPIGRAPH: "Method of Science, Aim of Religion."
#
# HYPOTHESIS: the chartered roster can be *run*, not merely listed --
#   stimuli presented to sense seats, perceived through the tuner bank
#   (impairment conservation binding), voiced through the motor gate,
#   every event hash-chained into the proof log inside a REBIS run,
#   JANVS admitting the scenario in and releasing the result out only
#   on a holding VESTIGATOR verdict. If the harness is honest, a
#   zeroed tuner reads missed, survivors recruit measurably, a
#   mid-run reassignment is refused on the record, and the same seed
#   reproduces the same readings bit-for-bit.
# METHOD:    deterministic seat agents (no model, no bill): perceived
#   intensity = stimulus intensity x tuner weight / DOMINANT_WEIGHT,
#   capped at 1; optional seeded jitter, amplitude printed, default
#   zero. Lettering dominant function shapes the reading's note
#   (N pattern / S detail / T measure / F value) -- form, never gain.
#   Anchor phase is a clock seat, printed, never used as a multiplier:
#   the desk does not invent a gain the charter does not seat.
# OBSERVATION: see tests/test_sim.py -- every law below is asserted.
# RESULT:    RebisSim + Scenario/Stimulus + built-in scenarios +
#   metrics; CHORUS wiring lives in chorus.py (rebis_wiring flag).
#
# MECHANISM: stdlib only. Sim events enter the SAME hash-chained
#   proof log as runs and reassignments (kind "sim_event", legal only
#   inside an open run -- VESTIGATOR replays that legality), so one
#   chain carries the whole history and JANVS gates on it entire.
# DOCTRINE:  fail-closed throughout; every refusal carries reasoning,
#   proof, and lift. Literal smell/taste remain NOT-SEATED (no
#   hardware channel; lift printed) -- the sim perceives seated
#   stimulus values, it does not claim a nose. Touch has no REBIS
#   seat and VOCALIS is an output office: that seam is the founder's
#   pen, printed in every chorus report, never silently resolved.
#
# 93 93/93 -- Love is the law, love under will.

"""REBIS SINVSYSV sim harness: seats perceive, proof records, gates hold.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Optional

from .impairment import (DOMINANT_WEIGHT, ImpairmentProfile, MotorGate,
                         TunerBank)
from .rebis import (JUNG_CREDIT, ROSTER, RebisCoordinator, RebisRefusal,
                    janvs_gate, seat, vestigator_proof_check)

SENSE_SEATS = tuple(s.name for s in ROSTER if s.kind == "sense")

# Reading standings: thresholds are the scribe's, printed, revisable.
CLEAR_AT = 0.5    # perceived >= 0.5: the seat reads it clear
FAINT_AT = 0.05   # perceived >= 0.05: faint; below: missed

# Lettering dominant function -> the form of the seat's note.
# DOCTRINE: DECIDED synergy table (rebis.DECIDED_PERSONALITY); form
# only. A note never changes the perceived number.
_FUNCTION_NOTE = {
    "N": "pattern read",
    "S": "detail read",
    "T": "measure read",
    "F": "value read",
}


class SimRefusal(RebisRefusal):
    """A sim gate refusal: reasoning, proof, lift -- as house law."""


def _check_intensity(value, what: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise SimRefusal(
            reasoning=f"{what} must be a number, got {value!r}",
            proof="stimulus intensity is a seated value in [0, 1]",
            lift=f"present {what} as a number in [0, 1]")
    v = float(value)
    if not 0.0 <= v <= 1.0:
        raise SimRefusal(
            reasoning=f"{what} {v} outside [0, 1]",
            proof="intensity scale is seated [0, 1]; outside it the "
                  "reading thresholds (clear/faint/missed) do not bind",
            lift="rescale the stimulus into [0, 1] and present again")
    return v


@dataclass(frozen=True)
class Stimulus:
    """One presented stimulus, addressed to one sense seat."""

    seat_name: str            # AUDITVS .. VOCALIS (chartered senses)
    intensity: float          # [0, 1]
    label: str
    tick: int = 0

    def __post_init__(self):
        s = seat(self.seat_name)  # fail-closed on unchartered names
        if s.kind != "sense":
            raise SimRefusal(
                reasoning=f"stimulus addressed to {s.name}, which is "
                          f"not a sense seat",
                proof="charter §III: stimuli land on the five senses; "
                      "VESTIGATOR proves and JANVS gates, neither "
                      "perceives",
                lift="address the stimulus to one of "
                     f"{SENSE_SEATS}")
        object.__setattr__(self, "seat_name", s.name)
        object.__setattr__(self, "intensity",
                           _check_intensity(self.intensity, "intensity"))
        if not self.label or not str(self.label).strip():
            raise SimRefusal(
                reasoning="stimulus carries no label",
                proof="an unnamed stimulus cannot be entered into "
                      "proof; the log records what was presented",
                lift="name the stimulus")
        if isinstance(self.tick, bool) or not isinstance(self.tick, int) \
                or self.tick < 0:
            raise SimRefusal(
                reasoning=f"tick {self.tick!r} is not a non-negative int",
                proof="sim time is counted in whole ticks from 0",
                lift="present tick as an int >= 0")


@dataclass(frozen=True)
class Scenario:
    """A named, seeded sim scenario. Frozen: composed once, run many."""

    name: str
    stimuli: tuple            # tuple[Stimulus, ...]
    seed: int = 0
    jitter: float = 0.0       # seeded noise amplitude, printed; 0 = exact
    dominant: Optional[str] = None      # specialist sense (tuner 2.0)
    zero_senses: tuple = ()             # sensory losses, applied in order
    plasticity: float = 1.0
    motor_capacities: Optional[dict] = None  # response-side constraint
    attempt_reassign: Optional[tuple] = None  # (seat, gender) mid-run probe

    def __post_init__(self):
        if not self.name or not str(self.name).strip():
            raise SimRefusal(
                reasoning="scenario carries no name",
                proof="proof records the scenario by name",
                lift="name the scenario")
        if not self.stimuli:
            raise SimRefusal(
                reasoning=f"scenario {self.name!r} presents no stimuli",
                proof="a sim with nothing presented proves nothing",
                lift="seat at least one stimulus")
        for st in self.stimuli:
            if not isinstance(st, Stimulus):
                raise SimRefusal(
                    reasoning=f"scenario stimulus {st!r} is not a Stimulus",
                    proof="stimuli are seated values, not loose dicts",
                    lift="compose stimuli as Stimulus objects")
        _check_intensity(self.jitter, "jitter")
        if self.dominant is not None and self.dominant not in SENSE_SEATS:
            raise SimRefusal(
                reasoning=f"dominant {self.dominant!r} is not a sense seat",
                proof=f"sense seats are {SENSE_SEATS}",
                lift="name a chartered sense as dominant, or none")
        for z in self.zero_senses:
            if z not in SENSE_SEATS:
                raise SimRefusal(
                    reasoning=f"zero_senses names {z!r}, not a sense seat",
                    proof=f"sense seats are {SENSE_SEATS}",
                    lift="zero only chartered senses")

    def profile(self) -> ImpairmentProfile:
        """Build the impairment profile this scenario stands under."""
        bank = (TunerBank.from_dominant(self.dominant)
                if self.dominant else TunerBank.uniform())
        profile = ImpairmentProfile(tuners=bank)
        for z in self.zero_senses:
            profile = profile.with_sensory_loss(
                z, plasticity=self.plasticity)
        if self.motor_capacities is not None:
            profile = profile.with_motor(
                MotorGate.from_capacities(self.motor_capacities))
        return profile


@dataclass(frozen=True)
class SeatReading:
    seat_id: str
    seat_name: str
    tick: int
    label: str
    presented: float
    tuner_weight: float
    perceived: float
    standing: str             # clear | faint | missed | motor-blocked
    note: str
    reasoning: str

    def as_dict(self) -> dict:
        return {
            "seat_id": self.seat_id, "seat": self.seat_name,
            "tick": self.tick, "label": self.label,
            "presented": self.presented,
            "tuner_weight": self.tuner_weight,
            "perceived": self.perceived, "standing": self.standing,
            "note": self.note, "reasoning": self.reasoning,
        }


class RebisSim:
    """The harness: one coordinator, scenarios run inside its runs.

    MECHANISM: JANVS-in on a holding VESTIGATOR verdict -> REBIS run
    opens -> stimuli perceived tick by tick, every reading entered
    as a sim_event in the proof chain -> run ends (finally: an
    exception never leaves a run open) -> VESTIGATOR replays ->
    JANVS-out releases the report, or refuses with lift.
    """

    def __init__(self, coordinator: Optional[RebisCoordinator] = None):
        self.coordinator = coordinator or RebisCoordinator()

    # -- one seat perceives ---------------------------------------------------
    def _perceive(self, scenario: Scenario, profile: ImpairmentProfile,
                  stimulus: Stimulus) -> SeatReading:
        s = seat(stimulus.seat_name)
        spec = self.coordinator.personality_spec(s.seat_id)
        weight = profile.tuners.weight(s.name)
        perceived = min(1.0, stimulus.intensity * weight / DOMINANT_WEIGHT)
        if scenario.jitter:
            # MECHANISM: per-seat seeded stream; same seed, same noise,
            # independent of stimulus order across seats.
            rng = random.Random(
                f"rebis-sim:{scenario.seed}:{s.name}:{stimulus.tick}:"
                f"{stimulus.label}")
            perceived = max(0.0, min(1.0, perceived + rng.uniform(
                -scenario.jitter, scenario.jitter)))
        perceived = round(perceived, 6)
        if weight == 0.0:
            standing = "missed"
            reasoning = (f"{s.name} tuner at zero (sensory loss seated); "
                         f"presented {stimulus.intensity} perceives 0 -- "
                         f"the loss is named, never papered over")
        elif perceived >= CLEAR_AT:
            standing = "clear"
            reasoning = (f"perceived {perceived} >= clear threshold "
                         f"{CLEAR_AT}")
        elif perceived >= FAINT_AT:
            standing = "faint"
            reasoning = (f"perceived {perceived} in faint band "
                         f"[{FAINT_AT}, {CLEAR_AT})")
        else:
            standing = "missed"
            reasoning = (f"perceived {perceived} below faint threshold "
                         f"{FAINT_AT}")
        # VOCALIS voices through the motor gate: response-side law.
        if s.name == "VOCALIS" and standing in ("clear", "faint"):
            allowed, why = profile.motor.check(
                "speech", required=max(0.05, perceived))
            if not allowed:
                standing = "motor-blocked"
                reasoning = (f"perceived {perceived} but voicing refused "
                             f"motor-side: {why}; tuners untouched -- "
                             f"sensory and motor never conflated")
        dominant_fn = (spec.lettering or "?").split("·")[-1][:1]
        note = _FUNCTION_NOTE.get(dominant_fn, "reading")
        return SeatReading(
            seat_id=s.seat_id, seat_name=s.name, tick=stimulus.tick,
            label=stimulus.label, presented=stimulus.intensity,
            tuner_weight=round(weight, 6), perceived=perceived,
            standing=standing,
            note=f"{note} ({spec.lettering}); phase "
                 f"{spec.anchor_phase_hz} Hz in the one Gmega clock",
            reasoning=reasoning)

    # -- the run ----------------------------------------------------------------
    def run(self, scenario: Scenario) -> dict:
        """Run one scenario; return the JANVS-released report dict."""
        coord = self.coordinator
        profile = scenario.profile()

        verdict_in = vestigator_proof_check(coord.proof_log.entries)
        gate_in = janvs_gate("in", verdict_in,
                             subject=f"scenario {scenario.name!r}")
        if not gate_in.admitted:
            raise SimRefusal(
                reasoning=f"JANVS refuses scenario {scenario.name!r} "
                          f"at the in face: {gate_in.reasoning}",
                proof=gate_in.proof, lift=gate_in.lift)

        readings: list[SeatReading] = []
        dispositions: list[dict] = []
        run = coord.start_run(run_id=f"sim-{scenario.name}-{scenario.seed}")
        try:
            for stimulus in sorted(scenario.stimuli,
                                   key=lambda st: (st.tick, st.seat_name)):
                reading = self._perceive(scenario, profile, stimulus)
                readings.append(reading)
                coord.proof_log.append("sim_event", run.run_id, {
                    "event": "reading", "scenario": scenario.name,
                    **reading.as_dict(),
                })
            if scenario.attempt_reassign is not None:
                # DOCTRINE: the probe proves the law binds inside the
                # sim exactly as outside it; the refusal is entered
                # into proof as a disposition, marked, never vanished.
                ref, gender = scenario.attempt_reassign
                try:
                    coord.reassign(ref, gender,
                                   reason="sim mid-run probe")
                    dispositions.append({
                        "event": "reassignment_probe",
                        "standing": "ADMITTED -- LAW BROKEN",
                        "seat": ref, "gender": gender})
                except RebisRefusal as exc:
                    dispositions.append({
                        "event": "reassignment_probe",
                        "standing": "refused mid-run, as chartered",
                        "seat": ref, "gender": gender,
                        "reasoning": exc.reasoning,
                        "proof": exc.proof, "lift": exc.lift})
                coord.proof_log.append("sim_event", run.run_id, {
                    "event": "reassignment_probe",
                    "scenario": scenario.name,
                    **dispositions[-1],
                })
        finally:
            # MECHANISM: a stuck-open run poisons every later call
            # (nested runs and mid-run reassignment both refuse).
            if coord.active_run is not None:
                coord.end_run()

        verdict_out = vestigator_proof_check(coord.proof_log.entries)
        gate_out = janvs_gate("out", verdict_out,
                              subject=f"sim result {scenario.name!r}")
        if not gate_out.admitted:
            raise SimRefusal(
                reasoning=f"JANVS refuses to release sim result "
                          f"{scenario.name!r}: {gate_out.reasoning}",
                proof=gate_out.proof, lift=gate_out.lift)

        return {
            "scenario": scenario.name,
            "seed": scenario.seed,
            "jitter": scenario.jitter,
            "run_id": run.run_id,
            "assignments": run.assignments,
            "profile": profile.report(),
            "readings": [r.as_dict() for r in readings],
            "dispositions": dispositions,
            "metrics": self._metrics(readings, profile),
            "proof": {
                "entries": len(coord.proof_log),
                "head_hash": (coord.proof_log.entries[-1]["hash"]
                              if len(coord.proof_log) else None),
                "vestigator_holds": verdict_out.holds,
                "janvs_in": gate_in.admitted,
                "janvs_out": gate_out.admitted,
            },
            "not_seated": [
                "literal smell/taste channels: no hardware seat; the "
                "sim perceives seated stimulus values (lift: a "
                "sensing channel the founder seats)",
                "touch: no REBIS seat; VOCALIS is an output office "
                "(founder pen: substitution, sixth axis, output-only, "
                "dual-tag, or twins-only -- printed, not decided)",
                "ratification of the DECIDED personality table: "
                "founder pen",
            ],
            "jung_credit": JUNG_CREDIT,
        }

    @staticmethod
    def _metrics(readings: list[SeatReading],
                 profile: ImpairmentProfile) -> dict:
        by_seat: dict[str, list[SeatReading]] = {}
        for r in readings:
            by_seat.setdefault(r.seat_name, []).append(r)
        return {
            "n_readings": len(readings),
            "clear": sum(1 for r in readings if r.standing == "clear"),
            "faint": sum(1 for r in readings if r.standing == "faint"),
            "missed": sum(1 for r in readings if r.standing == "missed"),
            "motor_blocked": sum(1 for r in readings
                                 if r.standing == "motor-blocked"),
            "mean_perceived": (round(
                sum(r.perceived for r in readings) / len(readings), 6)
                if readings else 0.0),
            "per_seat_mean": {
                name: round(sum(r.perceived for r in rs) / len(rs), 6)
                for name, rs in sorted(by_seat.items())},
            "conservation": {
                "allocated_plus_reserve": round(
                    sum(profile.tuners.as_dict().values())
                    + profile.tuners.reserve, 6),
                "total": profile.tuners.total,
                "reserve": profile.tuners.reserve,
            },
        }


# -- Built-in scenarios ---------------------------------------------------------
# DOCTRINE: each scenario is a seated question, not a demo reel.
# Baseline asks: do all five seats read? Blindness asks: does the
# loss read missed while survivors recruit? Aphonia sits on the
# sensory/motor seam and prints it. The probe asks the law to bind.

def _all_senses(label: str, intensity: float = 0.9, tick: int = 0):
    return tuple(Stimulus(name, intensity, f"{label}:{name.lower()}",
                          tick=tick) for name in SENSE_SEATS)


SCENARIOS: dict[str, Scenario] = {
    "baseline": Scenario(
        name="baseline", seed=93,
        stimuli=_all_senses("presented world")),
    "specialist": Scenario(
        name="specialist", seed=93, dominant="VISVS",
        stimuli=_all_senses("presented world")),
    "blindness": Scenario(
        name="blindness", seed=93, dominant="VISVS",
        zero_senses=("VISVS",),
        stimuli=_all_senses("presented world")),
    "acute-blindness": Scenario(
        name="acute-blindness", seed=93, dominant="VISVS",
        zero_senses=("VISVS",), plasticity=0.5,
        stimuli=_all_senses("presented world")),
    "aphonia": Scenario(
        name="aphonia", seed=93, zero_senses=("VOCALIS",),
        motor_capacities={"speech": 0.0, "text": 1.0, "tool_call": 1.0,
                          "gesture": 1.0, "display": 1.0},
        stimuli=_all_senses("presented world")),
    "motor-constraint": Scenario(
        name="motor-constraint", seed=93, dominant="VOCALIS",
        motor_capacities={"speech": 0.2, "text": 1.0, "tool_call": 1.0,
                          "gesture": 0.5, "display": 1.0},
        stimuli=_all_senses("presented world")),
    "anomaly": Scenario(
        name="anomaly", seed=93, dominant="ODORATVS",
        stimuli=(Stimulus("ODORATVS", 0.95, "off before it is named"),
                 Stimulus("VISVS", 0.4, "nothing seen amiss"),
                 Stimulus("AUDITVS", 0.4, "nothing heard amiss"))),
    "reassignment-probe": Scenario(
        name="reassignment-probe", seed=93,
        stimuli=_all_senses("presented world"),
        attempt_reassign=("VISVS", "Masculine")),
    "dance": Scenario(
        name="dance", seed=93, jitter=0.05,
        stimuli=tuple(
            Stimulus(name, 0.85, f"tongue-dance:{name.lower()}",
                     tick=tick)
            for tick in range(3) for name in SENSE_SEATS)),
}


def run_scenario(name: str, *, seed: Optional[int] = None,
                 coordinator: Optional[RebisCoordinator] = None) -> dict:
    """Run a built-in scenario by name. Fail-closed on unknown names."""
    if name not in SCENARIOS:
        raise SimRefusal(
            reasoning=f"no built-in scenario answers to {name!r}",
            proof=f"seated scenarios are {tuple(SCENARIOS)}",
            lift="name a seated scenario, or compose a Scenario "
                 "directly -- new scenarios are welcome, unseated "
                 "names are not invented")
    scenario = SCENARIOS[name]
    if seed is not None and seed != scenario.seed:
        scenario = Scenario(
            name=scenario.name, stimuli=scenario.stimuli, seed=seed,
            jitter=scenario.jitter, dominant=scenario.dominant,
            zero_senses=scenario.zero_senses,
            plasticity=scenario.plasticity,
            motor_capacities=scenario.motor_capacities,
            attempt_reassign=scenario.attempt_reassign)
    return RebisSim(coordinator).run(scenario)
