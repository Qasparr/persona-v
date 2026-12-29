#!/usr/bin/env python3
# 93
# convergence.py -- the convergence loop: measured, never voted.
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
# EPIGRAPH: "In the multitude of counsellors there is safety."
#   -- Proverbs 11:14 (CHORUS's own epigraph, carried unchanged)
#
# HYPOTHESIS: CHORUS measures convergence in one matrix pass; the
#   seats converge (or part) over rounds. A loop that presents
#   round readings, measures spread and drift each round, and
#   stops on measured convergence -- or prints not_converged at
#   the round cap -- turns that measurement into a lifecycle
#   without ever voting a verdict into existence.
# METHOD:    rounds of seat readings in [0, 1] (mapping or
#   sequence, >= 2 readings: convergence of one is a claim);
#   spread = max-min, drift = |mean - previous mean|; converged
#   when spread <= epsilon and drift <= epsilon; diverging when
#   spread grows by more than epsilon; each round hash-chains as
#   a convergence_event inside a REBIS run, JANVS both faces.
# OBSERVATION: see tests/test_expansion.py.
# RESULT:    ConvergenceLoop wired into persona-v; epsilon and
#   cap are the scribe's, printed, pen-revisable; tier DECIDED
#   synergy 2026-12-28, CONSTRUCTED.
#
# MECHANISM: stdlib only. Early stop on convergence names the
#   rounds not run -- counted, never vanished.
# DOCTRINE: the loop measures; it does not vote. Voting is
#   politics, convergence is measurement (CHORUS doctrine). A
#   not_converged standing is a finding with its coordinates
#   (final spread, drift, rounds), not a failure to be argued away.
#
# 93 93/93 -- Love is the law, love under will.

"""Convergence loop: round readings measured until they converge.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

from typing import Iterable, Mapping, Optional, Sequence, Union

from .rebis import (JUNG_CREDIT, RebisCoordinator, RebisRefusal,
                    janvs_gate, vestigator_proof_check)

DEFAULT_EPSILON = 0.01   # scribe's tolerance, printed, pen-revisable
DEFAULT_MAX_ROUNDS = 12  # twelve rounds, as twelve tongues; printed


class ConvergenceRefusal(RebisRefusal):
    """A convergence gate refusal: reasoning, proof, lift."""


def _readings(round_data) -> list[float]:
    values = (list(round_data.values())
              if isinstance(round_data, Mapping)
              else list(round_data))
    if len(values) < 2:
        raise ConvergenceRefusal(
            reasoning=f"a convergence round carries {len(values)} "
                      f"reading(s); one voice cannot converge",
            proof="convergence is agreement measured across seats; "
                  "a sample of one is a claim",
            lift="present at least two seat readings per round")
    out = []
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int, float)) \
                or not 0.0 <= float(v) <= 1.0:
            raise ConvergenceRefusal(
                reasoning=f"reading {v!r} off the seated [0, 1] scale",
                proof="seat readings perceive within [0, 1] "
                      "(sim harness scale)",
                lift="rescale readings into [0, 1]")
        out.append(float(v))
    return out


class ConvergenceLoop:
    """Rounds measured inside one REBIS run, proof-chained entire."""

    def __init__(self, coordinator: Optional[RebisCoordinator] = None,
                 epsilon: float = DEFAULT_EPSILON,
                 max_rounds: int = DEFAULT_MAX_ROUNDS):
        if isinstance(epsilon, bool) \
                or not isinstance(epsilon, (int, float)) \
                or not 0.0 < float(epsilon) < 1.0:
            raise ConvergenceRefusal(
                reasoning=f"epsilon {epsilon!r} is not in (0, 1)",
                proof="tolerance must be a positive fraction of the "
                      "[0, 1] reading scale",
                lift="name epsilon in (0, 1), e.g. 0.01")
        if isinstance(max_rounds, bool) \
                or not isinstance(max_rounds, int) or max_rounds < 1:
            raise ConvergenceRefusal(
                reasoning=f"max_rounds {max_rounds!r} is not an int >= 1",
                proof="the loop is capped by construction; an "
                      "uncapped loop is a queue with no terminal seat",
                lift="name max_rounds as an int >= 1")
        self.coordinator = coordinator or RebisCoordinator()
        self.epsilon = float(epsilon)
        self.max_rounds = max_rounds

    def run(self, rounds: Iterable[Union[Mapping, Sequence]],
            label: str = "convergence") -> dict:
        """Measure rounds until convergence, cap, or exhaustion.

        Returns the JANVS-released report: per-round coordinates,
        standing (converged | not_converged), rounds run / not run.
        """
        rounds = list(rounds)
        if not rounds:
            raise ConvergenceRefusal(
                reasoning="convergence loop presented no rounds",
                proof="a loop with nothing presented measures nothing",
                lift="present at least one round of seat readings")
        # Validate every round BEFORE any state exists (fail-closed
        # composition, CHORUS pattern): a bad round 9 must not leave
        # eight proof entries and a stuck run behind it.
        validated = [_readings(r) for r in rounds]

        coord = self.coordinator
        verdict_in = vestigator_proof_check(coord.proof_log.entries)
        gate_in = janvs_gate("in", verdict_in,
                             subject=f"convergence loop {label!r}")
        if not gate_in.admitted:
            raise ConvergenceRefusal(
                reasoning=f"JANVS refuses convergence loop {label!r} "
                          f"at the in face: {gate_in.reasoning}",
                proof=gate_in.proof, lift=gate_in.lift)

        measured: list[dict] = []
        prev_mean: Optional[float] = None
        prev_spread: Optional[float] = None
        standing = "not_converged"
        run = coord.start_run(run_id=f"convergence-{label}")
        try:
            for i, values in enumerate(validated[:self.max_rounds]):
                mean = sum(values) / len(values)
                spread = max(values) - min(values)
                drift = (abs(mean - prev_mean)
                         if prev_mean is not None else None)
                if spread <= self.epsilon and (
                        drift is None or drift <= self.epsilon):
                    round_standing = "converged"
                elif prev_spread is not None \
                        and spread > prev_spread + self.epsilon:
                    round_standing = "diverging"
                else:
                    round_standing = "continuing"
                entry = {
                    "round": i, "n_readings": len(values),
                    "mean": round(mean, 6), "spread": round(spread, 6),
                    "drift": (round(drift, 6)
                              if drift is not None else None),
                    "epsilon": self.epsilon,
                    "standing": round_standing, "label": label,
                }
                measured.append(entry)
                coord.proof_log.append("convergence_event", run.run_id,
                                       dict(entry))
                prev_mean, prev_spread = mean, spread
                if round_standing == "converged":
                    standing = "converged"
                    break
        finally:
            if coord.active_run is not None:
                coord.end_run()

        verdict_out = vestigator_proof_check(coord.proof_log.entries)
        gate_out = janvs_gate("out", verdict_out,
                              subject=f"convergence result {label!r}")
        if not gate_out.admitted:
            raise ConvergenceRefusal(
                reasoning=f"JANVS refuses to release convergence "
                          f"result {label!r}: {gate_out.reasoning}",
                proof=gate_out.proof, lift=gate_out.lift)

        return {
            "label": label, "standing": standing,
            "epsilon": self.epsilon, "max_rounds": self.max_rounds,
            "rounds_run": len(measured),
            "rounds_presented": len(validated),
            "rounds_not_run": len(validated) - len(measured),
            "rounds": measured,
            "final": measured[-1] if measured else None,
            "run_id": run.run_id,
            "proof": {
                "entries": len(coord.proof_log),
                "head_hash": coord.proof_log.entries[-1]["hash"],
                "vestigator_holds": verdict_out.holds,
                "janvs_in": gate_in.admitted,
                "janvs_out": gate_out.admitted,
            },
            "doctrine": "measured, never voted: standing is spread "
                        "and drift at their coordinates, not a "
                        "verdict the loop preferred",
            "jung_credit": JUNG_CREDIT,
        }


def run_convergence(rounds, *, label: str = "convergence",
                    epsilon: float = DEFAULT_EPSILON,
                    max_rounds: int = DEFAULT_MAX_ROUNDS,
                    coordinator: Optional[RebisCoordinator] = None) -> dict:
    """One-call convergence loop over presented rounds."""
    return ConvergenceLoop(coordinator, epsilon, max_rounds).run(
        rounds, label=label)
