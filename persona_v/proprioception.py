#!/usr/bin/env python3
# 93
# proprioception.py -- the proprioception seat PROPOSAL, not seated.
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
# HYPOTHESIS: proprioception -- the body's knowledge of its own
#   position and effort -- is the missing seat the touch/VOCALIS
#   seam has been pointing at: chorus touch is input (tool-contact),
#   VOCALIS is output (talking/singing), and neither knows where
#   the body stands. A proposal can price every seating road
#   without seating any of them.
# METHOD:    candidate names weighed with reasoning inline; options
#   A-E carried from the CHORUS seam (chorus.py) plus F/G/H priced
#   against roster counts, tuner conservation, and the motor gate;
#   a measurable channel spec stated so the seat, if seated, is
#   falsifiable from its first reading.
# OBSERVATION: ROSTER stands 5 + 2 and SENSE_TO_SEAT touch stands
#   UNSEATED before and after this module -- asserted in tests.
# RESULT:    proprioception_proposal() wired into persona-v as a
#   proposal surface; seat_proprioception() refuses fail-closed.
#   Tier PROPOSAL (CONSTRUCTED), founder pen seats or strikes it.
#
# MECHANISM: pure data + refusal; no roster mutation exists here.
# DOCTRINE: synergy, not argument: the recommendation (option G,
#   body-state office beside the twins) is the road that breaks
#   nothing seated -- 5 + 2 counts, tuner conservation, and the
#   sensory/motor seam all stand -- and it is still only a
#   recommendation. The founder's pen seats the seat.
#
# 93 93/93 -- Love is the law, love under will.

"""Proprioception seat proposal: priced roads, none seated here.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

from .rebis import JUNG_CREDIT, ROSTER, RebisRefusal


def _ordinal(word: str) -> int:
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


# Candidate names, reasoning inline with every weighing (777 law),
# English ordinal bank, correspondence tier:
# TACTVS 85 -- touch in inscriptional dress; = CONVOKE 85, the seal:
#   the hand that touches weighs as the assembly that seals. Short,
#   chartered in form beside AUDITVS/VISVS. Names touch, though, not
#   body-position -- a touch seat wearing proprioception's office
#   would blur the very seam this proposal exists to price.
# PROPRIOCEPTIO 175 -- the office named whole, Latin-formed; heaviest
#   candidate by far, no seated seat keeps its company (VESTIGATOR
#   136 is nearest below). Honest name, unwieldy seat-name.
# PROPRIOCEPTVS 192 -- inscriptional participle dress; heavier still,
#   and a participle (having perceived oneself) claims a completed
#   act where the office is continuous sensing. Printed, not chosen.
# SENSVS 98 -- sense itself; too broad, would swallow the five.
# Recommendation on names, proposal tier: PROPRIOCEPTIO for the
# office in prose, TACTVS only if the founder seats touch itself.
CANDIDATE_NAMES = {
    name: _ordinal(name) for name in
    ("TACTVS", "PROPRIOCEPTIO", "PROPRIOCEPTVS", "SENSVS", "CONVOKE",
     "VESTIGATOR", "VOCALIS")
}

# Options A-E are the CHORUS seam options of record (chorus.py,
# 2026-12-25), carried with their breakage; F-H are this proposal's.
OPTIONS = (
    {"id": "A", "name": "substitution (touch re-seated as VOCALIS)",
     "breaks": "pinned chorus counts; VOCALIS output office lost",
     "gain": "no new seat", "standing": "founder pen (of record)"},
    {"id": "B", "name": "sixth axis (VOCALIS alongside touch)",
     "breaks": "tuner conservation invariant (6 tuners, new total)",
     "gain": "touch and voice both seated",
     "standing": "founder pen (of record)"},
    {"id": "C", "name": "VOCALIS output-only overlay (wired)",
     "breaks": "nothing; touch stays UNSEATED",
     "gain": "standing wiring today", "standing": "WIRED 2026-12-25"},
    {"id": "D", "name": "dual-tag overlay (touch tagged VOCALIS)",
     "breaks": "input/output seam blurred by tag",
     "gain": "no count change", "standing": "founder pen (of record)"},
    {"id": "E", "name": "twins-only gating (wired)",
     "breaks": "nothing; senses untouched",
     "gain": "standing wiring today", "standing": "WIRED 2026-12-25"},
    {"id": "F", "name": "proprioception as sixth sense seat (RSV-6)",
     "breaks": "5 + 2 roster counts; tuner bank gains a sixth "
               "tuner, conservation total must be re-seated; "
               "DECIDED personality table gains a row",
     "gain": "body-position perceives like a sense, impairment "
             "recruitment applies",
     "standing": "PROPOSAL -- founder pen"},
    {"id": "G", "name": "proprioception as body-state office beside "
                       "the twins (RSV-T3, proposed)",
     "breaks": "nothing seated: 5 + 2 senses/twins stand, tuner "
               "conservation untouched, sensory/motor seam kept -- "
               "the office reads body state and feeds the motor "
               "gate, it does not perceive stimuli",
     "gain": "where-the-body-stands becomes proof-logged state; "
             "VOCALIS voicing and tool-contact gain a position "
             "witness; touch seam stays honestly UNSEATED",
     "standing": "PROPOSAL, RECOMMENDED in synergy -- founder pen"},
    {"id": "H", "name": "fold into VOCALIS motor feedback",
     "breaks": "sensory/motor seam inside one seat (aphonia lesson: "
               "the two sides must stay separately named)",
     "gain": "no new seat", "standing": "PROPOSAL -- founder pen"},
)

CHANNEL_SPEC = {
    "input": "body-state vector: joint/tool position, effort, and "
             "contact, each component seated in [0, 1]",
    "reading": "perceived body-state with drift from last reading; "
               "standing clear/faint/missed on the sim thresholds",
    "proof": "readings enter the hash-chained proof log inside a "
             "run, VESTIGATOR-replayed, JANVS-gated -- same law as "
             "every seat",
    "impairment": "option G: no tuner, so no recruitment; a zeroed "
                  "body-state channel reads missed and the motor "
                  "gate narrows -- named, never conflated. Option "
                  "F: sixth tuner, conservation re-seated by pen.",
    "falsifier": "a seated channel whose readings do not move when "
                 "the presented body state moves kills the seating",
}


def proprioception_proposal() -> dict:
    """The priced proposal. Standing NOT-SEATED; pen decides."""
    return {
        "standing": "NOT-SEATED -- proposal tier (CONSTRUCTED)",
        "office": "proprioception: the body's knowledge of its own "
                  "position and effort",
        "candidate_names": dict(CANDIDATE_NAMES),
        "name_recommendation": "PROPRIOCEPTIO for the office; TACTVS "
                               "only if touch itself is seated",
        "options": [dict(o) for o in OPTIONS],
        "recommendation": "G -- body-state office beside the twins "
                          "(RSV-T3 proposed): breaks nothing seated",
        "channel_spec": dict(CHANNEL_SPEC),
        "roster_unchanged": [s.name for s in ROSTER],
        "lift": "the founder seats one option (F, G, or H -- or A, "
                "B, D of record) and its name/gender/lettering; "
                "the desk then wires it under the same proof law",
        "jung_credit": JUNG_CREDIT,
    }


def seat_proprioception(*_args, **_kwargs):
    """Refuse: seating this seat is the founder's pen, not the desk's."""
    raise RebisRefusal(
        reasoning="proprioception seat is NOT-SEATED; this module "
                  "proposes and prices, it does not seat",
        proof="charter §III roster stands 5 + 2 "
              f"({[s.name for s in ROSTER]}); touch/VOCALIS seam "
              "and any sixth seat are founder pen seats of record "
              "(chorus.py options A-E, 2026-12-25)",
        lift="the founder seats an option from "
             "proprioception_proposal(); then it wires in one strike")
