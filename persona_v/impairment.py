#!/usr/bin/env python3
# 93
# impairment.py -- REBIS SINVSYSV impairment model, prototype.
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
# EPIGRAPH: "The persona is tuned, not worn." -- CHORUS tenet, persona-v
#
# HYPOTHESIS: impairment is not one mechanism but two, and confusing them
#   is the modelling error. Sensory impairment is a tuner at zero: input
#   mass is lost at one sense and the survivors recruit it (cross-modal
#   plasticity). Motor impairment is a constraint on the response side,
#   after tuning: the tuners are untouched, the exits are narrowed.
# METHOD:    founder design leads, filed 2026-10-13 in the goal record
#   (sensory = tuner at zero + reweighting; motor = response-side, NOT a
#   tuner loss). This module makes both mechanical and testable.
# OBSERVATION: see tests/test_impairment.py -- every law below is asserted.
# RESULT:    TunerBank (sensory) + MotorGate (response) + ImpairmentProfile
#   (the two composed, provably independent).
#
# CONSERVATION LAW (chosen, with reasoning):
#   TOTAL ATTENTIONAL MASS IS CONSERVED. allocated + reserve = baseline
#   total, always. Freed mass from a zeroed/attenuated tuner is
#   redistributed to survivors PROPORTIONALLY to their surviving weights.
#   Reasoning: (1) plasticity recruits existing capacity, it does not
#   create mass ex nihilo -- an unconserved boost would let impairment
#   manufacture attention, which is the opposite of the phenomenon;
#   (2) proportional redistribution preserves the relative hierarchy among
#   survivors, so the personality (specialist stays specialist) survives
#   the loss -- equal split would erase the tuning the system exists to
#   carry; (3) proportional is scale-invariant and order-independent for
#   simultaneous losses, so the result does not depend on bookkeeping.
#   Rejected: equal split (erases hierarchy), winner-take-all (one sense
#   swallows the loss; no neuroscience, no personality), uncapped absolute
#   boost (mass drifts upward with every loss -- impairment as amplifier).
#   Two honest refinements: `plasticity` in [0,1] is the fraction of freed
#   mass recruited NOW (acute loss recruits partially; the rest sits in
#   `reserve`, still counted -- conservation holds with the reserve named,
#   never vanished); `max_weight` caps any single tuner, excess spilling
#   to the remaining survivors by water-filling, and if the cap makes
#   conservation impossible the model FAILS CLOSED rather than quietly
#   destroying mass.
#
# MECHANISM: pure stdlib, frozen dataclasses, every transition returns a
#   new bank plus a ReweightingEvent for VESTIGATOR's ledger. No mutation,
#   no silent coercion: unknown senses, negative/NaN/inf/bool weights,
#   all-zero banks, and impossible caps raise ImpairmentError before any
#   state exists.
# DOCTRINE: fail-closed, dispositions marked never vanished (the reserve
#   is printed, the event is logged), sensory and motor never conflated --
#   the independence is asserted by test, not merely intended.
#
# 93 93/93 -- Love is the law, love under will.

"""REBIS SINVSYSV impairment model: tuner loss (sensory) vs response
constraint (motor), composed but provably independent.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

# -- The roster ---------------------------------------------------------------
# DOCTRINE: the five senses are the charter's (REBIS-SINVSYSV-CHARTER.md
#   S.III), inscriptional spelling. VESTIGATOR and JANVS are NOT tuners --
#   proof and gate do not lose mass when a sense does; REBIS coordinates.
#   PEN SEAT: VOCALIS is expressive (talking/singing) where the other four
#   are receptive, so zeroing VOCALIS sits on the sensory/motor seam
#   (aphonia). It is modelled here as a tuner because the charter seats it
#   among the five; the founder's pen may move its loss to the motor gate.

SENSES = ("AUDITVS", "VISVS", "ODORATVS", "GVSTVS", "VOCALIS")
OFFICES = {
    "AUDITVS": "Hearing",
    "VISVS": "Seeing",
    "ODORATVS": "Smelling",
    "GVSTVS": "Tasting",
    "VOCALIS": "Talking / Singing",
}
# MECHANISM: CHORUS parity -- persona_v/chorus.py DOMINANT_WEIGHT/OPEN_WEIGHT.
DOMINANT_WEIGHT = 2.0
OPEN_WEIGHT = 1.0

RESPONSE_CHANNELS = ("speech", "text", "tool_call", "gesture", "display")


class ImpairmentError(Exception):
    """Fail-closed: the model refuses a state it cannot justify."""


def _check_number(value, what: str) -> float:
    """MECHANISM: reject bool (an int in disguise), non-numbers, NaN, inf."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ImpairmentError(f"{what} must be a number, got {value!r}")
    v = float(value)
    if not math.isfinite(v):
        raise ImpairmentError(f"{what} must be finite, got {value!r}")
    return v


# -- The audit event ------------------------------------------------------------

@dataclass(frozen=True)
class ReweightingEvent:
    """One sensory transition, on the record for VESTIGATOR.

    DOCTRINE: dispositions marked, never vanished -- freed mass, recruited
    mass, and reserve are all printed; before/after are complete snapshots.
    """
    sense: str
    attenuation: float        # 1.0 = zeroed outright, 0.5 = halved
    freed: float
    recruited: float
    reserve_after: float
    before: tuple             # ((sense, weight), ...) in SENSES order
    after: tuple


# -- The sensory side: tuner bank ------------------------------------------------

@dataclass(frozen=True)
class TunerBank:
    """Weights per sense + reserve. Frozen: transitions return new banks.

    INVARIANT (the conservation law): sum(weights) + reserve == total,
    where total is fixed at construction and never changes thereafter.
    """
    weights: tuple            # ((sense, weight), ...) in SENSES order
    reserve: float = 0.0
    total: float = field(default=0.0)  # set in __post_init__ if 0 sentinel
    events: tuple = ()

    def __post_init__(self):
        names = tuple(s for s, _ in self.weights)
        if names != SENSES:
            raise ImpairmentError(
                f"tuner bank must carry exactly {SENSES} in order, got {names}")
        for sense, w in self.weights:
            _check_number(w, f"weight[{sense}]")
            if w < 0:
                raise ImpairmentError(f"weight[{sense}] negative: {w}")
        _check_number(self.reserve, "reserve")
        if self.reserve < 0:
            raise ImpairmentError(f"reserve negative: {self.reserve}")
        allocated = sum(w for _, w in self.weights)
        if allocated <= 0:
            raise ImpairmentError(
                "all tuners at zero: no surviving sense to recruit mass -- "
                "the bank refuses to exist rather than fake a personality")
        total = self.total if self.total else allocated + self.reserve
        _check_number(total, "total")
        if not math.isclose(allocated + self.reserve, total,
                            rel_tol=1e-9, abs_tol=1e-12):
            raise ImpairmentError(
                f"conservation violated: allocated {allocated} + reserve "
                f"{self.reserve} != total {total}")
        object.__setattr__(self, "total", float(total))

    # -- constructors ---------------------------------------------------------
    @classmethod
    def uniform(cls, weight: float = OPEN_WEIGHT) -> "TunerBank":
        w = _check_number(weight, "uniform weight")
        return cls(weights=tuple((s, w) for s in SENSES))

    @classmethod
    def from_dominant(cls, sense: str) -> "TunerBank":
        """MECHANISM: CHORUS parity -- specialist at 2.0, the rest open 1.0."""
        if sense not in SENSES:
            raise ImpairmentError(f"unknown sense {sense!r}; want one of {SENSES}")
        return cls(weights=tuple(
            (s, DOMINANT_WEIGHT if s == sense else OPEN_WEIGHT) for s in SENSES))

    @classmethod
    def from_weights(cls, weights: dict) -> "TunerBank":
        if set(weights) != set(SENSES):
            raise ImpairmentError(
                f"weights must name exactly {SENSES}, got {tuple(weights)}")
        return cls(weights=tuple((s, _check_number(weights[s], f"weight[{s}]"))
                                 for s in SENSES))

    # -- reads ------------------------------------------------------------------
    def weight(self, sense: str) -> float:
        if sense not in SENSES:
            raise ImpairmentError(f"unknown sense {sense!r}; want one of {SENSES}")
        return dict(self.weights)[sense]

    def as_dict(self) -> dict:
        return dict(self.weights)

    def shares(self) -> dict:
        """MECHANISM: normalized share of ALLOCATED mass (reserve excluded,
        and named as excluded -- a share is of what is tuned, not of total)."""
        allocated = sum(w for _, w in self.weights)
        return {s: w / allocated for s, w in self.weights}

    def impaired(self) -> tuple:
        """Senses at exactly zero -- the loss, named."""
        return tuple(s for s, w in self.weights if w == 0.0)

    # -- the transition -----------------------------------------------------------
    def attenuate(self, sense: str, fraction: float = 1.0, *,
                  plasticity: float = 1.0,
                  max_weight: float | None = None) -> "TunerBank":
        """Lose `fraction` of one tuner; survivors recruit proportionally.

        fraction=1.0 is the founder's case: a tuner at zero (blindness).
        plasticity<1.0 models acute loss: unrecruited mass waits in reserve.
        max_weight caps any tuner; spill water-fills to the rest; a cap
        that makes conservation impossible raises (fail-closed).
        """
        if sense not in SENSES:
            raise ImpairmentError(f"unknown sense {sense!r}; want one of {SENSES}")
        fraction = _check_number(fraction, "fraction")
        plasticity = _check_number(plasticity, "plasticity")
        if not 0.0 < fraction <= 1.0:
            raise ImpairmentError(f"fraction must be in (0, 1], got {fraction}")
        if not 0.0 <= plasticity <= 1.0:
            raise ImpairmentError(f"plasticity must be in [0, 1], got {plasticity}")
        if max_weight is not None:
            max_weight = _check_number(max_weight, "max_weight")
            if max_weight <= 0:
                raise ImpairmentError(f"max_weight must be positive, got {max_weight}")

        current = dict(self.weights)
        freed = current[sense] * fraction
        if freed == 0.0:
            raise ImpairmentError(
                f"{sense} already at zero: a second loss of nothing is a "
                "bookkeeping error, refused rather than logged as an event")
        current[sense] -= freed
        to_recruit = freed * plasticity
        reserve_after = self.reserve + (freed - to_recruit)

        # MECHANISM: proportional recruitment with cap water-filling.
        # Survivors = the OTHER tuners still above zero. The impaired
        # sense never recruits its own loss back, even partially --
        # plasticity is cross-modal, and attenuation must mean net loss
        # or the fraction printed in the event would be a lie.
        remaining = to_recruit
        while remaining > 1e-12:
            survivors = {s: w for s, w in current.items()
                         if s != sense and w > 0
                         and (max_weight is None or w < max_weight - 1e-12)}
            if not survivors:
                if max_weight is not None and any(w > 0 for w in current.values()):
                    raise ImpairmentError(
                        f"max_weight {max_weight} makes conservation impossible: "
                        f"{remaining} of mass has nowhere lawful to go -- "
                        "refused, mass not destroyed")
                raise ImpairmentError(
                    "no surviving tuner to recruit freed mass: total sensory "
                    "loss is outside this model and is refused, not faked")
            base = sum(survivors.values())
            placed = 0.0
            for s, w in survivors.items():
                share = remaining * (w / base)
                if max_weight is not None:
                    share = min(share, max_weight - w)
                current[s] += share
                placed += share
            if placed <= 1e-15:  # pragma: no cover - numerical guard
                raise ImpairmentError("recruitment stalled; refused")
            remaining -= placed

        after = tuple((s, current[s]) for s in SENSES)
        event = ReweightingEvent(
            sense=sense, attenuation=fraction, freed=freed,
            recruited=to_recruit, reserve_after=reserve_after,
            before=self.weights, after=after)
        return TunerBank(weights=after, reserve=reserve_after,
                         total=self.total, events=self.events + (event,))

    def zero(self, sense: str, **kw) -> "TunerBank":
        """The founder's case by name: a tuner at zero."""
        return self.attenuate(sense, 1.0, **kw)


# -- The motor side: response gate ------------------------------------------------

@dataclass(frozen=True)
class MotorGate:
    """Response-side constraint. Capacities per channel in [0, 1].

    DOCTRINE: this gate sits AFTER tuning. It cannot read or alter tuner
    weights -- it has no reference to them. Paraplegia in the founder's
    example narrows the exits; it does not dim the senses.
    """
    capacities: tuple  # ((channel, capacity), ...) in RESPONSE_CHANNELS order

    def __post_init__(self):
        names = tuple(c for c, _ in self.capacities)
        if names != RESPONSE_CHANNELS:
            raise ImpairmentError(
                f"motor gate must carry exactly {RESPONSE_CHANNELS}, got {names}")
        for channel, cap in self.capacities:
            _check_number(cap, f"capacity[{channel}]")
            if not 0.0 <= cap <= 1.0:
                raise ImpairmentError(
                    f"capacity[{channel}] must be in [0, 1], got {cap}")

    @classmethod
    def unconstrained(cls) -> "MotorGate":
        return cls(capacities=tuple((c, 1.0) for c in RESPONSE_CHANNELS))

    @classmethod
    def from_capacities(cls, capacities: dict) -> "MotorGate":
        if set(capacities) != set(RESPONSE_CHANNELS):
            raise ImpairmentError(
                f"capacities must name exactly {RESPONSE_CHANNELS}, "
                f"got {tuple(capacities)}")
        return cls(capacities=tuple(
            (c, _check_number(capacities[c], f"capacity[{c}]"))
            for c in RESPONSE_CHANNELS))

    def capacity(self, channel: str) -> float:
        if channel not in RESPONSE_CHANNELS:
            raise ImpairmentError(
                f"unknown response channel {channel!r}; want {RESPONSE_CHANNELS}")
        return dict(self.capacities)[channel]

    def check(self, channel: str, required: float = 1.0) -> tuple:
        """(allowed, reason). Fail-closed: unknown channel raises; a denied
        response is a named disposition with its numbers, never silence."""
        cap = self.capacity(channel)
        required = _check_number(required, "required")
        if not 0.0 < required <= 1.0:
            raise ImpairmentError(f"required must be in (0, 1], got {required}")
        if cap >= required:
            return True, f"{channel} capacity {cap} >= required {required}"
        return False, (f"{channel} capacity {cap} < required {required}: "
                       "response constrained motor-side; tuners untouched")

    def constrained_channels(self) -> tuple:
        return tuple(c for c, cap in self.capacities if cap < 1.0)


# -- The composition ---------------------------------------------------------------

@dataclass(frozen=True)
class ImpairmentProfile:
    """Sensory bank + motor gate, composed. Independence is structural:
    each transition rebuilds one side and passes the other through
    byte-identical (asserted in tests)."""
    tuners: TunerBank
    motor: MotorGate = field(default_factory=MotorGate.unconstrained)

    def with_sensory_loss(self, sense: str, **kw) -> "ImpairmentProfile":
        return ImpairmentProfile(tuners=self.tuners.zero(sense, **kw),
                                 motor=self.motor)

    def with_motor(self, motor: MotorGate) -> "ImpairmentProfile":
        if not isinstance(motor, MotorGate):
            raise ImpairmentError(f"motor must be a MotorGate, got {motor!r}")
        return ImpairmentProfile(tuners=self.tuners, motor=motor)

    def report(self) -> dict:
        """The whole standing, printable for the ledger."""
        return {
            "tuners": self.tuners.as_dict(),
            "shares": self.tuners.shares(),
            "reserve": self.tuners.reserve,
            "total": self.tuners.total,
            "sensory_loss": list(self.tuners.impaired()),
            "motor_constrained": list(self.motor.constrained_channels()),
            "events": len(self.tuners.events),
        }
