#!/usr/bin/env python3
# 93
# terminal_board.py -- terminal board seats in the REBIS proof log.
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
# HYPOTHESIS: the terminal board -- lift-gated seats at the end of a
#   queue (the 167-seat board of record, 2026-12-14) -- belongs in
#   the same hash-chained proof log as runs and reassignments, so a
#   seat's hold and any reopening are proof, not memory.
# METHOD:    seat_terminal names the lift at seating; reopen
#   requires BOTH the lift met (named) AND a fresh order (named);
#   close requires a disposition. Every act appends a
#   terminal_board entry; the board replays from the log on
#   construction, standing where proof says it stands.
# OBSERVATION: see tests/test_expansion.py; forged reopenings with
#   honest hashes are caught by VESTIGATOR legality replay.
# RESULT:    TerminalBoard wired into persona-v; tier DECIDED
#   synergy 2026-12-28, CONSTRUCTED, founder pen revises.
#
# MECHANISM: stdlib only, over RebisCoordinator's ProofLog.
# DOCTRINE: a gate without its lift is a claim, not a finding
#   (2026-12-14); reopening takes the named lift plus a fresh
#   order -- either alone refuses, reasoning/proof/lift inline.
#   Seats are marked, never vanished: closed and reopened seats
#   keep their whole history in the chain.
#
# 93 93/93 -- Love is the law, love under will.

"""Terminal board: lift-gated seats, proof-chained, reopening law.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

from typing import Optional

from .rebis import JUNG_CREDIT, RebisCoordinator, RebisRefusal


class TerminalBoardRefusal(RebisRefusal):
    """A terminal-board gate refusal: reasoning, proof, lift."""


class TerminalBoard:
    """Lift-gated terminal seats over the REBIS proof log.

    Standings: held (seated, lift unmet) -> reopened (lift met +
    fresh order) -> closed (disposition named). A closed seat may
    be re-seated only under a new seat_id; history never rewrites.
    """

    def __init__(self, coordinator: Optional[RebisCoordinator] = None):
        self.coordinator = coordinator or RebisCoordinator()
        self._seats: dict[str, dict] = {}
        self._replay()

    def _replay(self) -> None:
        for entry in self.coordinator.proof_log.entries:
            if entry["kind"] != "terminal_board":
                continue
            p = entry["payload"]
            sid, action = p.get("seat_id"), p.get("action")
            if action == "seated":
                self._seats[sid] = {
                    "seat_id": sid, "title": p.get("title", ""),
                    "lift": p.get("lift", ""), "standing": "held",
                    "history": ["seated"]}
            elif sid in self._seats:
                self._seats[sid]["history"].append(action)
                if action == "reopened":
                    self._seats[sid]["standing"] = "reopened"
                    self._seats[sid]["lift_met"] = p.get("lift_met")
                    self._seats[sid]["fresh_order"] = p.get("fresh_order")
                elif action == "closed":
                    self._seats[sid]["standing"] = "closed"
                    self._seats[sid]["disposition"] = p.get("disposition")
                elif action == "held":
                    self._seats[sid]["standing"] = "held"

    def _log(self, action: str, seat_id: str, **payload) -> dict:
        return self.coordinator.proof_log.append(
            "terminal_board", None,
            {"action": action, "seat_id": seat_id, **payload})

    def seat_terminal(self, seat_id: str, title: str, lift: str,
                      reason: str = "") -> dict:
        """Seat a lift-gated terminal seat; the lift is named now."""
        if not seat_id or not str(seat_id).strip():
            raise TerminalBoardRefusal(
                reasoning="terminal seat names no seat_id",
                proof="a board seat without an address cannot be "
                      "reopened, held, or audited",
                lift="name the seat_id")
        if not lift or not str(lift).strip():
            raise TerminalBoardRefusal(
                reasoning=f"terminal seat {seat_id!r} seated without "
                          f"a named lift",
                proof="house law 2026-12-14: a gate without "
                      "reasoning, proof, and lift is a claim, not "
                      "a finding, and does not stand",
                lift="name the lift that would reopen this seat")
        if seat_id in self._seats:
            raise TerminalBoardRefusal(
                reasoning=f"terminal seat {seat_id!r} already stands "
                          f"({self._seats[seat_id]['standing']}); "
                          f"re-seating would vanish its history",
                proof=f"history in proof log: "
                      f"{self._seats[seat_id]['history']}",
                lift="seat under a new seat_id, or reopen/close "
                     "the standing seat by its law")
        self._log("seated", seat_id, title=title, lift=lift,
                  reason=reason)
        self._seats[seat_id] = {
            "seat_id": seat_id, "title": title, "lift": lift,
            "standing": "held", "history": ["seated"]}
        return dict(self._seats[seat_id])

    def reopen(self, seat_id: str, lift_met: str = "",
               fresh_order: str = "") -> dict:
        """Reopen a held seat: named lift met AND fresh order, both."""
        seat_rec = self._seats.get(seat_id)
        if seat_rec is None:
            raise TerminalBoardRefusal(
                reasoning=f"no terminal seat answers to {seat_id!r}",
                proof=f"board seats: {sorted(self._seats)}",
                lift="seat it first (seat_terminal, lift named)")
        if seat_rec["standing"] != "held":
            raise TerminalBoardRefusal(
                reasoning=f"terminal seat {seat_id!r} stands "
                          f"{seat_rec['standing']}, not held; only a "
                          f"held seat reopens",
                proof=f"history: {seat_rec['history']}",
                lift="close it with a disposition, or seat a new "
                     "terminal seat")
        if not lift_met or not str(lift_met).strip():
            raise TerminalBoardRefusal(
                reasoning=f"reopening {seat_id!r} names no lift met",
                proof=f"seated lift: {seat_rec['lift']!r}; reopening "
                      f"takes the named lift plus a fresh order",
                lift=f"show the lift met: {seat_rec['lift']}")
        if not fresh_order or not str(fresh_order).strip():
            raise TerminalBoardRefusal(
                reasoning=f"reopening {seat_id!r} carries no fresh "
                          f"order; a met lift alone does not reopen "
                          f"the board on queue momentum",
                proof="terminal board law of record: reopening takes "
                      "the named lift plus a fresh order",
                lift="present the fresh order naming this seat")
        self._log("reopened", seat_id, lift_met=lift_met,
                  fresh_order=fresh_order)
        seat_rec["standing"] = "reopened"
        seat_rec["lift_met"] = lift_met
        seat_rec["fresh_order"] = fresh_order
        seat_rec["history"].append("reopened")
        return dict(seat_rec)

    def hold(self, seat_id: str, reason: str = "") -> dict:
        """Return a reopened seat to held, reason named, marked."""
        seat_rec = self._seats.get(seat_id)
        if seat_rec is None or seat_rec["standing"] != "reopened":
            raise TerminalBoardRefusal(
                reasoning=f"terminal seat {seat_id!r} is not reopened; "
                          f"only a reopened seat returns to held",
                proof=f"standing: "
                      f"{seat_rec['standing'] if seat_rec else 'absent'}",
                lift="reopen it by its law first, or leave it standing")
        self._log("held", seat_id, reason=reason)
        seat_rec["standing"] = "held"
        seat_rec["history"].append("held")
        return dict(seat_rec)

    def close(self, seat_id: str, disposition: str) -> dict:
        """Close a seat with a named disposition; never vanished."""
        seat_rec = self._seats.get(seat_id)
        if seat_rec is None:
            raise TerminalBoardRefusal(
                reasoning=f"no terminal seat answers to {seat_id!r}",
                proof=f"board seats: {sorted(self._seats)}",
                lift="seat it first")
        if not disposition or not str(disposition).strip():
            raise TerminalBoardRefusal(
                reasoning=f"closing {seat_id!r} names no disposition",
                proof="dispositions are marked, never vanished "
                      "(standing delegation law)",
                lift="name the disposition")
        self._log("closed", seat_id, disposition=disposition)
        seat_rec["standing"] = "closed"
        seat_rec["disposition"] = disposition
        seat_rec["history"].append("closed")
        return dict(seat_rec)

    def board(self) -> dict:
        seats = [dict(s) for s in self._seats.values()]
        return {
            "n_seats": len(seats),
            "held": [s["seat_id"] for s in seats
                     if s["standing"] == "held"],
            "reopened": [s["seat_id"] for s in seats
                         if s["standing"] == "reopened"],
            "closed": [s["seat_id"] for s in seats
                       if s["standing"] == "closed"],
            "seats": seats,
            "proof_entries": len(self.coordinator.proof_log),
            "jung_credit": JUNG_CREDIT,
        }
