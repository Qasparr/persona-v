# ☉ in 3° 54′ Libra  ☽ in 7° 37′ Aries  dies saturnii  Anno V:xii e.n.
# Johnathan 'Qasparr' (Κασπάρρ) Monroe, Keeper of the Secret Treasure
# All Rights Reserved, Without Prejudice.  CashApp $axoneme
"""
cli -- the command line of PERSONA V.

Hypothesis
----------
Twenty-one commands, each doing one thing, put the whole system in
the operator's hands.

Method
------
stamp -- the current Thelemic stamp (for headers). reading -- the
full Metronome reading, described. anchor -- the Zero-Trust
Anchorage status. duty [name] -- Crowley's four duties. mothers
[text] -- the Three Mothers pipeline (Babalon -> Lilith -> Mary). assign
"task" -- which flavor and officers for this task? verify FILE --
is this ledger's hash chain sound? (read-only). audit FILE -- run
the shadow audit over a ledger file. alethic FILE -- weigh the
ledger's claims: the balance. practice -- record an apprentice's
deliberate practice. promote -- a Master promotes an apprentice,
with grounds. standing -- a flavor's proficiency standing. name
NUMBER -- inspect one of the 72 names. naming [--binary|--fluid]
-- the naming policy: show it, or write the user's fluid/binary
decision to ~/.persona-v/config.yaml. thoth -- the 22 trumps, with
their transcription notice. thoth-reading [1|3|5] [--seed] -- a
seeded 1-, 3-, or 5-card reading. thoth-horoscope -- the computed
horoscope stamp (the heavens stamp the moment but never vote).
thoth-operation --significator -- the adapted Book T First
Operation: significator, four piles, horseshoe, count by trump
number (Fool as 22), elemental dignities. coinage [key] -- the
author's canonical coinages, verbatim and attributed. corpus
[id] -- the honest reference library and its verdicts. rebis
[--verify FILE] [--sim SCENARIO] [--seed N] [--log FILE] -- REBIS
SINVSYSV: the 5 + 2 roster and personality specs, VESTIGATOR's
proof-check of a REBIS proof log, or a sim-harness scenario run
(seats perceive, proof records, JANVS gates). chorus "prompt"
[--mode] [--seed] [--ledger-dir] [--rebis-wiring] -- the CHORUS
matrix, optionally REBIS-wired (off/twins_only/overlay).
audit --apply resumes the ledger and writes the findings into it
(flags as shadow_flag, watches as observations) -- accountability,
on the record. Everything else is read-only: inspecting a ledger
must never mutate it.

Observation
-----------
python3 -m persona_v.cli <command> [args]

Result
------
The library is the system; this module is its hands.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from . import grimoire, metronome, thelemic
from .alethic import alethic_balance
from .assignment import AptitudeAssignmentEngine
from .naming import (NamingPolicy, inspect_name, render_officer,
                     pair_polarity_reading, write_binary_setting)
from .proficiency import ProficiencyLedger
from .shadow import apply_report, run_audit
from .speculum import Event, Ledger


def read_ledger_file(path: str) -> list[Event]:
    """Parse a ledger JSONL file into Events (read-only)."""
    events = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                events.append(Event.from_json(line))
    if not events:
        raise ValueError(f"{path}: no events found")
    return events


def cmd_stamp(_args) -> int:
    now = datetime.now(ZoneInfo("America/New_York"))
    print(thelemic.thelemic_moment(now).stamp)
    return 0


def cmd_reading(_args) -> int:
    print(metronome.Metronome.now().describe())
    return 0


def cmd_anchor(_args) -> int:
    from .anchorage import admit, cardinal_rules
    reading = metronome.Metronome.now()
    print(reading.moment.stamp)
    who = " and ".join(n for n, f in (("Sun", reading.sun_in_anchorage),
                                      ("Moon", reading.moon_in_anchorage)) if f)
    print("anchorage: %s" % (who + " in the Anchorage" if who
                             else "moment outside the Anchorage"))
    print("cardinal rules of the gate:")
    for rule in cardinal_rules():
        print(f"  - {rule}")
    return 0


def cmd_duty(args) -> int:
    from .duty import DUTIES, resolve_duty
    wanted = args.name
    duties = [resolve_duty(wanted)] if wanted else list(DUTIES.values())
    if wanted and duties[0] is None:
        print(f"duty: no canonical duty resolves {wanted!r}")
        print("known: " + ", ".join(d.title for d in DUTIES.values()))
        return 1
    for d in duties:
        print(f"{d.title}  [{d.key}]")
        for line in d.crowley:
            print(f'  "{line}"')
        print(f"  {d.obligation}")
        print()
    return 0


def cmd_mothers(args) -> int:
    from .mothers import MOTHERS, mother_keys, run_pipeline
    if not args.text:
        for m in (MOTHERS[k] for k in mother_keys()):
            print(f"{m.order}. {m.title}  [{m.key}]")
            print(f"   office: {m.office}")
            print(f"   {m.doctrine}")
            print()
        return 0
    result = run_pipeline(args.text, duty=args.duty)
    print(f"Input ({result.fuel.mass} chars, {len(result.fuel.segments)} segments):")
    for s in result.fuel.segments:
        print(f"  [Babalon absorbs] {s}")
    print(f"Lilith filters (duty={result.filtrate.duty_key!r}):")
    for s in result.filtrate.admitted:
        print(f"  [admitted] {s}")
    for r in result.filtrate.refused:
        print(f"  [refused] {r.segment}")
        print(f"    reason: {r.reason}")
    print(f"Mary synthesizes -> {'restraint' if result.verdict.restraint else 'action'}:")
    print(f"  {result.verdict.action}")
    print(f"  note: {result.verdict.note}")
    return 0


def cmd_assign(args) -> int:
    engine = AptitudeAssignmentEngine()
    flavors = {f.number: f for f in grimoire.load_flavors()}
    demands = None
    if args.demands:
        import json
        try:
            demands = json.loads(args.demands)
        except json.JSONDecodeError as exc:
            print(f"bad --demands JSON: {exc}")
            return 2
    job = args.job
    if job is not None:
        try:
            job = int(job)
        except (TypeError, ValueError):
            pass  # trade name, resolved by the engine
    try:
        assignment = engine.assign(args.task, seed=args.seed,
                                   n_officers=args.n, demands=demands,
                                   job=job)
    except ValueError as exc:
        print(f"assign refused: {exc}")
        return 2
    print(assignment.describe(flavors, ProficiencyLedger()))
    # The officers, under the user's naming policy.
    policy = NamingPolicy.load()
    names = {n.number: n for n in grimoire.load_names()}
    cast = [names[n] for n in
            list(assignment.names) + list(assignment.apprentice_names)]
    print("Officers:")
    for officer in cast:
        print(f"  {render_officer(officer, policy)}")
    print(f"  {policy.describe()}")
    # The polarity reading: legible under the binary policy, never
    # enforced. Fluid policy reads nothing.
    polarity = pair_polarity_reading(
        list(assignment.names), list(assignment.apprentice_names),
        names, policy)
    if polarity is not None:
        print(polarity)
    return 0


def cmd_verify(args) -> int:
    ok, msg = Ledger.verify_file(args.file)
    print(msg)
    return 0 if ok else 1


def cmd_audit(args) -> int:
    events = read_ledger_file(args.file)
    report = run_audit(events, working_id=events[0].working_id)
    print(report.summary())
    if args.apply:
        path = Path(args.file)
        ledger = Ledger.open(events[0].working_id,
                             ledger_dir=str(path.parent), resume=True)
        written = apply_report(ledger, report)
        print(f"Applied: {len(written)} event(s) written to the ledger.")
        ok, msg = ledger.verify()
        print(msg)
        return 0 if ok else 1
    return 0


def cmd_alethic(args) -> int:
    events = read_ledger_file(args.file)
    print(alethic_balance(events).report())
    return 0


def cmd_practice(args) -> int:
    """Record intentional, focus-driven practice for an apprentice."""
    ledger = ProficiencyLedger(args.registry)
    flavors = {f.number: f for f in grimoire.load_flavors()}
    try:
        event = ledger.record_practice(args.flavor, args.hours,
                                       args.working, args.note,
                                       master=args.under_master)
    except ValueError as exc:
        print(f"practice refused: {exc}")
        return 2
    print(ledger.describe(args.flavor, flavors))
    if event["kind"] == "mastery_attained":
        print("The apex is attained: 1200 hours. Mastery by attainment, "
              "on the record.")
    return 0


def cmd_promote(args) -> int:
    """The working's Master promotes the apprentice, with grounds."""
    ledger = ProficiencyLedger(args.registry)
    flavors = {f.number: f for f in grimoire.load_flavors()}
    try:
        ledger.promote(args.apprentice, args.by_master, args.working,
                       args.grounds)
    except ValueError as exc:
        print(f"promotion refused: {exc}")
        return 2
    print(ledger.describe(args.apprentice, flavors))
    print(f"Master {args.by_master} ({flavors[args.by_master].name}) "
          f"has promoted apprentice {args.apprentice} "
          f"({flavors[args.apprentice].name}). Mastery by promotion, "
          f"on the record.")
    return 0


def cmd_standing(args) -> int:
    """Show a flavor's proficiency standing."""
    ledger = ProficiencyLedger(args.registry)
    flavors = {f.number: f for f in grimoire.load_flavors()}
    try:
        print(ledger.describe(args.flavor, flavors))
    except ValueError as exc:
        print(f"standing refused: {exc}")
        return 2
    return 0


def cmd_name(args) -> int:
    """Inspect one of the 72 names: office, duty, gender, sexuality."""
    names = {n.number: n for n in grimoire.load_names()}
    if args.number not in names:
        print(f"name refused: no officer numbered {args.number} "
              f"(the names run 1-72)")
        return 2
    policy = NamingPolicy.load()
    print(inspect_name(names[args.number], policy))
    return 0


def cmd_naming(args) -> int:
    """Show the naming policy -- or, with a flag, write the user's
    decision to ~/.persona-v/config.yaml."""
    if args.binary and args.fluid:
        print("naming refused: --binary and --fluid contradict; "
              "choose one")
        return 2
    if args.binary or args.fluid:
        value = bool(args.binary)
        path = write_binary_setting(value)
        print(f"naming policy written to {path}: "
              f"{'BINARY' if value else 'FLUID'}")
    policy = NamingPolicy.load()
    print(policy.describe())
    if not (args.binary or args.fluid):
        print("Use --binary to make the assessed binary assignments "
              "operative, or --fluid to keep the names nonlinear.")
    return 0


def cmd_thoth(_args) -> int:
    """List the 22 Thoth trumps (titles, Hebrew letters, attributions)."""
    from .thoth import TRUMPS, TRANSCRIPTION_NOTICE
    for tr in TRUMPS:
        trad = f" (trad. {tr.hebrew_traditional})" if tr.hebrew_traditional else ""
        print(f"{tr.number:2d}  {tr.title} -- {tr.hebrew} {tr.hebrew_glyph}"
              f"{trad}, {tr.attribution} [{tr.kind}]")
    print()
    print(TRANSCRIPTION_NOTICE)
    return 0


def cmd_thoth_reading(args) -> int:
    """Deal a 1-, 3-, or 5-card Thoth reading (seeded, reproducible)."""
    from .thoth import reading
    try:
        r = reading(args.spread, seed=args.seed)
    except ValueError as exc:
        print(f"thoth-reading refused: {exc}")
        return 2
    print(f"Thoth reading -- {r.spread} cards"
          + (f" (seed {args.seed})" if args.seed is not None else ""))
    for i, card in enumerate(r.cards, 1):
        print(f"  {i}. {card.title} -- {card.hebrew} {card.hebrew_glyph}, "
              f"{card.attribution}: {card.working}")
    print()
    print(r.notice)
    return 0


def cmd_thoth_horoscope(_args) -> int:
    """Print the current horoscope stamp (computed, non-voting)."""
    from .thoth import horoscope
    h = horoscope()
    print(h.thelemic_date)
    print(f"Sun {h.sun_lon:.2f} -- {h.sun_sign}; "
          f"Moon {h.moon_lon:.2f} -- {h.moon_sign}; {h.latin_weekday}")
    print(h.stamp)
    print(h.notice)
    return 0


def cmd_thoth_operation(args) -> int:
    """Run the adapted Book T First Operation over the 22 trumps."""
    from .thoth import first_operation
    key = (int(args.significator) if args.significator.strip().isdigit()
           else args.significator)
    try:
        fo = first_operation(key, seed=args.seed)
    except ValueError as exc:
        print(f"thoth-operation refused: {exc}")
        return 2
    print(f"First Operation -- significator: {fo.significator.title} "
          f"({fo.significator.hebrew} {fo.significator.hebrew_glyph})")
    print(f"Pile retained: {fo.retained_name} "
          f"({len(fo.retained)} cards)")
    for name, pile in fo.piles.items():
        if name != fo.retained_name:
            titles = ", ".join(c.title for c in pile)
            print(f"  discarded {name}: {titles}")
    print("Horseshoe: " + " | ".join(c.title for c in fo.retained))
    print(f"Count {fo.count} from the significator -> {fo.counted.title}; "
          f"paired with {fo.paired.title}")
    for pair in fo.pairs:
        print(f"  {pair.first.title} + {pair.second.title}: "
              f"{pair.status} ({pair.reason})")
    print()
    print(fo.notice)
    return 0


def cmd_coinage(args) -> int:
    """Print the author's canonical coinages (verbatim, attributed)."""
    from .coinage import COINAGES, get_coinage
    wanted = args.key
    entries = [get_coinage(wanted)] if wanted else list(COINAGES.values())
    if wanted and entries[0] is None:
        print(f"coinage: no canonical coinage resolves {wanted!r}")
        print("known: " + ", ".join(COINAGES.keys()))
        return 1
    for cg in entries:
        print(f"{cg.title}  [{cg.key}]")
        print(f'  "{cg.text}"')
        print(f"  {cg.note}")
        print(f"  {cg.stamp}")
        print()
    return 0


def cmd_corpus(args) -> int:
    """Print the honest reference library (or one document's verdict)."""
    from .corpus import DOCUMENTS, document, honesty_report
    if args.id is None:
        print(honesty_report())
        return 0
    d = document(args.id)
    if d is None:
        print(f"corpus: no document resolves {args.id!r}")
        print("known: " + ", ".join(d.id for d in DOCUMENTS))
        return 1
    print(f"{d.title}  [{d.id}]")
    print(f"  file: {d.filename} ({d.pages} pp) -- verdict: {d.verdict}")
    print(f"  {d.summary}")
    print(f"  author note: {d.author_note}")
    print("  caveats:")
    for cav in d.caveats:
        print(f"    - {cav}")
    return 0


def cmd_rebis(args) -> int:
    """REBIS SINVSYSV: the 5 + 2 roster, or VESTIGATOR on a proof log.

    Read-only: listing seats and checking proof never mutate anything.
    Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
    """
    from .rebis import (JUNG_CREDIT, ProofLog, RebisCoordinator,
                        RebisRefusal, load_proof_log,
                        vestigator_proof_check)
    if args.sim:
        from .sim import SCENARIOS, run_scenario
        coord = RebisCoordinator(
            ProofLog(args.log) if args.log else None)
        try:
            report = run_scenario(args.sim, seed=args.seed,
                                  coordinator=coord)
        except RebisRefusal as exc:
            print(f"REFUSED: {exc.reasoning}")
            print(f"  proof: {exc.proof}")
            print(f"  lift: {exc.lift}")
            print(f"  seated scenarios: {tuple(SCENARIOS)}")
            return 1
        print(f"REBIS SIM {report['scenario']} seed={report['seed']} "
              f"run={report['run_id']}")
        for r in report["readings"]:
            print(f"  {r['seat']:<10} tick {r['tick']} {r['label']}: "
                  f"presented {r['presented']} tuner {r['tuner_weight']} "
                  f"perceived {r['perceived']} [{r['standing']}]")
        for d in report["dispositions"]:
            print(f"  disposition: {d['event']} -- {d['standing']}")
        m = report["metrics"]
        print(f"  metrics: {m['n_readings']} readings, clear {m['clear']}, "
              f"faint {m['faint']}, missed {m['missed']}, "
              f"motor-blocked {m['motor_blocked']}, "
              f"mean perceived {m['mean_perceived']}")
        print(f"  conservation: allocated+reserve "
              f"{m['conservation']['allocated_plus_reserve']} = total "
              f"{m['conservation']['total']} (reserve "
              f"{m['conservation']['reserve']})")
        print(f"  proof: {report['proof']['entries']} entries, "
              f"VESTIGATOR holds={report['proof']['vestigator_holds']}, "
              f"JANVS in={report['proof']['janvs_in']} "
              f"out={report['proof']['janvs_out']}")
        for ns in report["not_seated"]:
            print(f"  NOT-SEATED: {ns}")
        print(JUNG_CREDIT)
        return 0
    if args.verify:
        verdict = vestigator_proof_check(load_proof_log(args.verify))
        print(f"VESTIGATOR proof-check of {args.verify}: "
              f"{'HOLDS' if verdict.holds else 'FAILS'}")
        for line in verdict.reasoning:
            print(f"  reasoning: {line}")
        for line in verdict.proof:
            print(f"  proof: {line}")
        print(f"  lift: {verdict.lift}")
        return 0 if verdict.holds else 1
    if args.proprioception:
        from .proprioception import proprioception_proposal
        p = proprioception_proposal()
        print(f"PROPRIOCEPTION SEAT -- {p['standing']}")
        print(f"  office: {p['office']}")
        print(f"  candidate names: {p['candidate_names']}")
        for o in p["options"]:
            print(f"  option {o['id']}: {o['name']} "
                  f"[{o['standing']}] breaks: {o['breaks']}")
        print(f"  recommendation: {p['recommendation']}")
        from .proprioception import seat_proprioception
        office = seat_proprioception()
        demo = office.read({"position": 0.9, "effort": 0.8,
                            "contact": 1.0})
        print(f"  RSV-T3 reading: standing {demo['standing']}, "
              f"mean {demo['mean']}, motor gate "
              f"{demo['motor_gate_width']}")
        print(JUNG_CREDIT)
        return 0
    if args.seats:
        # Seats 11-19 built 2026-12-29: one seeded chain exercises
        # claims, policies, phase bands, agents, binding,
        # re-execution, shorthand -- printed, proof-chained.
        from .rebis import vestigator_proof_check as _vpc2
        from .rebis_seats import (ClaimsLedger, apply_policy,
                                  bind_janvs_verdict, encode_shorthand,
                                  log_digest, make_seat_agents,
                                  phase_schedule, seats_report,
                                  seeded_coordinator, verify_shorthand,
                                  vestigator_reexecute)
        from .sim import SCENARIOS, RebisSim
        coord = seeded_coordinator(93)
        for row in seats_report()["seats"]:
            print(f"  seat {row['seat']}: {row['name']} "
                  f"[{row['surface']}]")
        ledger = ClaimsLedger(coord)
        claim = ledger.assert_claim(
            "VISVS", "the presented world reads clear",
            evidence="baseline scenario")
        try:
            ledger.corroborate(claim.claim_id, "VISVS")
            print("  claims: SELF-CORROBORATION ADMITTED -- LAW BROKEN")
        except RebisRefusal as exc:
            print(f"  claims: self-corroboration refused -- "
                  f"{exc.reasoning}")
        ledger.corroborate(claim.claim_id, "AUDITVS")
        ledger.resolve(claim.claim_id, "proven")
        print(f"  claims: {claim.claim_id} proven on AUDITVS "
              f"corroboration (no seat proves its own claim)")
        derived = apply_policy(SCENARIOS["baseline"], "shadow")
        report = RebisSim(coord).run(derived)
        print(f"  policy: shadow run {report['run_id']} readings "
              f"{report['metrics']['n_readings']} "
              f"(base + shadow seats)")
        sched = phase_schedule(SCENARIOS["baseline"].stimuli)
        print(f"  phase: Gmega {sched['bands_hz']} max delay "
              f"{sched['max_delay']} ticks")
        agents = make_seat_agents()
        agent_run = agents.run_perception(
            coord, SCENARIOS["baseline"].stimuli, label="cli")
        print(f"  agents: {agents.seats()} deterministic-local, "
              f"external=False, readings "
              f"{len(agent_run['readings'])}")
        bound = bind_janvs_verdict(coord, "out",
                                   subject="seats demonstration")
        print(f"  janvs: admitted={bound['admitted']} bound to "
              f"head {bound['bound_head'][:16]}... run "
              f"{bound['bound_run_id']}")
        reexec = vestigator_reexecute(coord.proof_log.entries,
                                      derived)
        print(f"  vestigator re-execution: holds={reexec['holds']} "
              f"({reexec['readings_compared']} readings compared)")
        text = encode_shorthand(coord.proof_log.entries)
        check = verify_shorthand(text, coord.proof_log.entries)
        print(f"  shorthand: {check['lines']} lines, "
              f"holds={check['holds']}; log digest "
              f"{log_digest(coord.proof_log.entries)[:16]}... "
              f"(logical clock, byte-identical per seed)")
        verdict = _vpc2(coord.proof_log.entries)
        print(f"  proof: {len(coord.proof_log)} entries, "
              f"VESTIGATOR holds={verdict.holds}")
        print(JUNG_CREDIT)
        return 0 if verdict.holds and reexec["holds"] else 1
    if args.expansion:
        from .convergence import run_convergence
        from .proprioception import proprioception_proposal
        from .rebis import vestigator_proof_check as _vpc
        from .terminal_board import TerminalBoard
        from .vocare import VocareLifecycle
        coord = RebisCoordinator(
            ProofLog(args.log) if args.log else None)
        voc = VocareLifecycle(coord)
        voc.advoke("VESTIGATOR")
        voc.advoke("JANVS")
        grant = voc.invoke("REBIS")
        resp = voc.evoke("the seats are called")
        seal = voc.convoke(["VESTIGATOR", "JANVS", "REBIS"])
        print(f"VOCARE lifecycle: advoked VESTIGATOR+JANVS, invoked "
              f"REBIS on proof ({grant}), evoked measure "
              f"{resp['measure'][:16]}... weight {resp['weight']}, "
              f"convoked, seal {seal[:16]}...")
        board = TerminalBoard(coord)
        board.seat_terminal(
            "EXPANSION-DEMO", "expansion demonstration seat",
            lift="demonstration complete + fresh order")
        try:
            board.reopen("EXPANSION-DEMO", lift_met="demonstration "
                         "complete")
            print("  terminal board: reopened WITHOUT fresh order "
                  "-- LAW BROKEN")
        except RebisRefusal as exc:
            print(f"  terminal board: reopen without fresh order "
                  f"refused -- lift: {exc.lift}")
        board.reopen("EXPANSION-DEMO",
                     lift_met="demonstration complete",
                     fresh_order="rebis --expansion (operator order)")
        print(f"  terminal board: {board.board()['reopened']} "
              f"reopened on lift + fresh order, proof-chained")
        conv = run_convergence(
            [{"AUDITVS": 0.40, "VISVS": 0.90},
             {"AUDITVS": 0.55, "VISVS": 0.75},
             {"AUDITVS": 0.64, "VISVS": 0.66},
             {"AUDITVS": 0.65, "VISVS": 0.655}],
            label="expansion-demo", coordinator=coord)
        print(f"  convergence loop: {conv['standing']} in "
              f"{conv['rounds_run']} rounds, final spread "
              f"{conv['final']['spread']}, drift "
              f"{conv['final']['drift']} (measured, never voted)")
        p = proprioception_proposal()
        print(f"  proprioception: {p['standing']} -- "
              f"{p['recommendation']}")
        verdict = _vpc(coord.proof_log.entries)
        print(f"  proof: {len(coord.proof_log)} entries, "
              f"VESTIGATOR holds={verdict.holds}")
        print(JUNG_CREDIT)
        return 0 if verdict.holds else 1
    if args.morphevs:
        from .morphevs import seat_morphevs
        from .rebis import vestigator_proof_check as _vpc4
        coord = RebisCoordinator()
        office = seat_morphevs(coord)
        dream = office.record_dream(
            "the throne by the strait, booty counted twice",
            dreamer="cli demonstration")
        print(f"MORPHEVS RSV-T4 SEATED 2026-12-30 -- dream "
              f"{dream['dream_id']} seated INFERENCE "
              f"(MEMORIA {dream['memoria_id']}), never RECORD")
        try:
            office.extract_loot("unjudged treasure", [])
            print("  loot: UNJUDGED EXTRACTION ADMITTED -- LAW BROKEN")
        except RebisRefusal as exc:
            print(f"  loot: unjudged refused -- {exc.reasoning}")
        loot = office.extract_loot(
            "REBVS 66 = JANVS 66", ["VESTIGATOR", "JANVS"],
            dream_id=dream["dream_id"])
        print(f"  loot: {loot['treasure']} audited under JVECES "
              f"{loot['judges']}")
        corr = office.corroborate(
            dream["dream_id"],
            "waking count of record: REBVS 66 = JANVS 66",
            ["VESTIGATOR"])
        print(f"  corroboration: RECORD {corr['record_memoria_id']} "
              f"cites dream INFERENCE entire, retagged="
              f"{corr['retagged']}")
        verdict = _vpc4(coord.proof_log.entries)
        print(f"  proof: {len(coord.proof_log)} entries, "
              f"VESTIGATOR holds={verdict.holds}; roster 5+2 "
              f"untouched, offices RSV-T3 + RSV-T4 beside twins")
        print(JUNG_CREDIT)
        return 0 if verdict.holds else 1
    if args.avf_virtual:
        from .avf_virtual import avf_virtual_report
        rep = avf_virtual_report()
        print(f"AVF VIRTUAL HARDWARE velocity "
              f"{rep['first_pass']['velocity']}->"
              f"{rep['second_pass_velocity']} (Blooming Lotus)")
        for name, dev in rep["bus"]["devices"].items():
            print(f"  {name} seat {dev['seat']} vsock "
                  f"{dev['vsock_port']}: VIRTUAL frames="
                  f"{dev['frames']} chain_ok={dev['chain']['ok']}")
        print(f"  host: {rep['first_pass']['host']['applicability']}")
        print("  literal channels stand ABSENT; transduction "
              "NOT seated; SM-S166V excluded, Knox unspent")
        print(JUNG_CREDIT)
        return 0
    if args.axon_avf:
        from .axon_avf import axon_avf_report
        rep = axon_avf_report()
        print("AXON AVF VM WORKING CONCEPT (tristate x BTRUFD)")
        print(f"  transport: {rep['transport']}")
        print(f"  impulse 0.25 seat {rep['impulse_hold_centre']['seat']}"
              f" (holds centre); 0.8 seat "
              f"{rep['impulse_seats_carry']['seat']} CARRY, "
              f"transmission "
              f"{rep['impulse_seats_carry']['transmission']}")
        print(f"  COOL snapshot generation "
              f"{rep['snapshot_cool']['generation']}; SCAN "
              f"syndrome payload={rep['scan_syndrome']['payload']}; "
              f"weak drive seat "
              f"{rep['weak_drive_hysteresis']['seat']} (hysteresis)")
        print(f"  CARRY rollback dry-run executed="
              f"{rep['rollback_dry_run']['executed']}; chain ok="
              f"{rep['status']['chain']['ok']}")
        print(f"  {rep['standing']}")
        print(JUNG_CREDIT)
        return 0
    if args.lair:
        # AVF/AVD local lair: detection is mount-table evidence;
        # refusal prints reasoning/proof/lift entire, exit 1.
        from .lair import LocalLair
        try:
            lair = LocalLair(args.lair)
        except RebisRefusal as exc:
            print(f"LAIR REFUSED: {exc.reasoning}")
            print(f"  proof: {exc.proof}")
            print(f"  lift: {exc.lift}")
            return 1
        manifest = lair.manifest()
        print(f"LOCAL LAIR {manifest['lair_root']} on "
              f"{manifest['mount']['source']} "
              f"({manifest['mount']['fstype']}, read-only "
              f"default, no auto-exec)")
        for e in manifest["entries"]:
            print(f"  {e['path']} sha256={str(e['sha256'])[:16]}... "
                  f"bytes={e['bytes']} executable={e['executable']}")
        print(f"  manifest digest "
              f"{manifest['manifest_digest'][:16]}...; boundary: "
              f"SM-S166V excluded, Knox unspent, vsock crossing "
              f"named not opened")
        print(JUNG_CREDIT)
        return 0
    if args.pen:
        # Pen seats 1-10 + hardware 20-22 built 2026-12-29: one
        # seeded chain exercises every interface; founder
        # ratification NOT claimed, hardware ABSENT, EVOKE gated.
        from .evoke import render_evoke
        from .rebis import vestigator_proof_check as _vpc3
        from .rebis_hardware import TactvsChannel, hardware_report
        from .rebis_pen import (MemoriaRegister, RatificationRecord,
                                RsvT3Assignment, VocalisSeam,
                                janvs_face, pen_seats_report,
                                qvbr_check, resolve_auditvs)
        from .rebis_seats import seeded_coordinator
        from .vocare import VocareLifecycle
        coord = seeded_coordinator(93)
        for row in pen_seats_report()["seats"]:
            print(f"  seat {row['seat']}: {row['name']} "
                  f"[{row['surface']}]")
        rat = RatificationRecord(coord)
        rat.record_table()
        print(f"  ratification: {rat.standing}; founder "
              f"ratification NOT CLAIMED")
        print(f"  janvs faces: in={janvs_face('in')['sign']}/"
              f"{janvs_face('in')['trump']}, out="
              f"{janvs_face('out')['sign']}/"
              f"{janvs_face('out')['trump']}")
        print(f"  qvbr: {qvbr_check(128)['bitrate_kbps']} kbps "
              f"Reading A wired; Reading B NOT-SEATED")
        print(f"  tactvs: {TactvsChannel(coord).read()['standing']}"
              f" (85, channel UNSEATED, literal touch honest)")
        seam = VocalisSeam(coord)
        heard = seam.hear("a voice at the threshold")
        seam.rebis_bridge(heard["heard_id"])
        print(f"  vocalis: VOCALIS-A heard, REBIS bridged to "
              f"VOCALIS-M; direct echo refused by law")
        print(f"  auditvs: charter 96 governs; AVDITVS "
              f"{resolve_auditvs('AVDITVS')['weight']} flagged, "
              f"merged={resolve_auditvs('AVDITVS')['merged']}")
        voc = VocareLifecycle(coord)
        voc.advoke("JANVS")
        voc.invoke("REBIS")
        voc.convoke(["JANVS", "REBIS"])
        print(f"  convoke: presence={voc.presence} recorded "
              f"mandatory (seat 7)")
        silence = render_evoke("cli-probe", coordinator=coord)
        sounded = render_evoke("cli-probe", opt_in=True,
                               presence=voc.presence,
                               coordinator=coord)
        print(f"  evoke: no opt-in => {silence['verdict']} "
              f"(silence); opt-in+presence => "
              f"{sounded['verdict']} {sounded['duration_s']}s "
              f"peak {sounded['peak']} (ear verdict NOT-SEATED)")
        rsv = RsvT3Assignment(coord)
        rsv.assign_next_run("Feminine")
        rsv.start_run()
        ended = rsv.end_run()
        print(f"  rsv-t3: per-run assignment expired with run "
              f"{ended['run_id']}; standing assignment None")
        memoria = MemoriaRegister(coord)
        memoria.write("RECORD", "pen seats demonstration run",
                      source="cli rebis --pen")
        memoria.record_absence("ODORATVS", "no sensor seated")
        print(f"  memoria: {memoria.report()['counts']} "
              f"(VESTIGATOR-owned, JANVS-gated)")
        for ch in hardware_report()["channels"]:
            print(f"  hardware seat {ch['seat']} {ch['channel']}: "
                  f"{ch['standing_output']}, sensor claimed="
                  f"{ch['sensor_claimed']}")
        verdict = _vpc3(coord.proof_log.entries)
        print(f"  proof: {len(coord.proof_log)} entries, "
              f"VESTIGATOR holds={verdict.holds}")
        print(JUNG_CREDIT)
        return 0 if verdict.holds else 1
    coord = RebisCoordinator()
    print("REBIS SINVSYSV -- the 5 + 2 senses system; REBIS coordinates "
          "(both in one; assigns).")
    for spec in coord.roster_specs():
        print(f"  {spec.describe()}")
    print(f"  — REBIS -- Coordinator -- Both in one; assigns "
          f"(reassignment between runs only, logged as proof)")
    print(JUNG_CREDIT)
    return 0


def cmd_chorus(args) -> int:
    """CHORUS matrix run, optionally REBIS-wired.

    Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
    """
    from .chorus import ChorusError, find_balance, run_chorus
    from .rebis import ProofLog, RebisCoordinator
    coord = None
    if args.rebis_wiring != "off":
        coord = RebisCoordinator(
            ProofLog(args.log) if args.log else None)
    try:
        report = run_chorus(args.prompt, mode=args.mode, seed=args.seed,
                            ledger_dir=args.ledger_dir,
                            rebis_wiring=args.rebis_wiring,
                            coordinator=coord)
    except ChorusError as exc:
        print(str(exc))
        return 1
    balance = find_balance(report)
    print(f"CHORUS {args.mode} seed={args.seed}: {report['n_agents']} "
          f"agents, {balance['n_justified']} justified, balance "
          f"{balance['balance']!r}")
    for c in balance["clusters"]:
        print(f"  cluster {c['verdict']!r}: n={c['n']} "
              f"senses={c['senses']}")
    rebis = report["rebis"]
    print(f"  REBIS wiring: {rebis['wiring']} -- {rebis['standing']}")
    print(f"  seat map: {rebis['seat_map']}")
    if "proof_head_hash" in rebis:
        print(f"  proof: {rebis['proof_entries']} entries, head "
              f"{rebis['proof_head_hash'][:16]}..., VESTIGATOR "
              f"holds={rebis['vestigator_holds']}, JANVS "
              f"in={rebis['janvs_in']} out={rebis['janvs_out']}, "
              f"gender mismatches named: {rebis['gender_mismatches']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="persona-v",
        description="PERSONA V -- the Jungian persona engine: time, "
                    "mask, record, and reckoning.")
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("stamp", help="print the current Thelemic stamp")
    sub.add_parser("reading", help="print the full Metronome reading")
    sub.add_parser("anchor", help="print the Zero-Trust Anchorage status")
    pd = sub.add_parser("duty", help="print Crowley's four duties (the obligations pan)")
    pd.add_argument("name", nargs="?", default=None,
                    help="a duty to show: key, title, or alias (e.g. self, 'duty to others', c)")

    pm = sub.add_parser("mothers", help="the Three Mothers pipeline (Babalon -> Lilith -> Mary)")
    pm.add_argument("text", nargs="?", default=None,
                    help="input text to run through the pipeline; omit to list the Three Mothers")
    pm.add_argument("--duty", default=None,
                    help="the duty under which Lilith admits segments (e.g. self, others)")

    pa = sub.add_parser("assign", help="assign a flavor and officers to a task")
    pa.add_argument("task", help="the task description, in plain words")
    pa.add_argument("--seed", type=int, default=None,
                    help="sortition seed (reproducible lots)")
    pa.add_argument("--n", type=int, default=2,
                    help="officers to draw from the choir (default 2)")
    pa.add_argument("--demands", default=None,
                    help='explicit demand vector as JSON, e.g. '
                         '\'{"Ti":2,"shadow":1}\' (used verbatim)')
    pa.add_argument("--job", default=None,
                    help="trade number 0-21 or trade name (its charter "
                         "supplies the demands)")

    pv = sub.add_parser("verify", help="verify a ledger file's hash chain")
    pv.add_argument("file", help="path to the .jsonl ledger")

    pu = sub.add_parser("audit", help="run the shadow audit over a ledger")
    pu.add_argument("file", help="path to the .jsonl ledger")
    pu.add_argument("--apply", action="store_true",
                    help="write the findings into the ledger (accountability)")

    pl = sub.add_parser("alethic", help="weigh the ledger's claims")
    pl.add_argument("file", help="path to the .jsonl ledger")

    pr = sub.add_parser("practice",
                        help="record an apprentice's deliberate practice")
    pr.add_argument("flavor", type=int, help="flavor number 0-30")
    pr.add_argument("hours", type=float, help="practice hours (> 0)")
    pr.add_argument("--working", required=True,
                    help="the working the practice belongs to")
    pr.add_argument("--note", required=True,
                    help="what was practiced (intentionality, attested)")
    pr.add_argument("--under-master", dest="under_master", type=int,
                    default=None,
                    help="the working's Master flavor (0-30) under whom "
                         "the practice was performed; recorded as the "
                         "witness on the apex event if this practice "
                         "crosses the mastery threshold")
    pr.add_argument("--registry", default=None,
                    help="proficiency registry path "
                         "(default ~/.persona-v/proficiency.json)")

    pm = sub.add_parser("promote",
                        help="a Master promotes an apprentice, with grounds")
    pm.add_argument("apprentice", type=int, help="flavor number 0-30")
    pm.add_argument("--by-master", dest="by_master", type=int, required=True,
                    help="the promoting Master's flavor number")
    pm.add_argument("--working", required=True, help="the working")
    pm.add_argument("--grounds", required=True,
                    help="what the Master saw that warrants it")
    pm.add_argument("--registry", default=None,
                    help="proficiency registry path")

    ps = sub.add_parser("standing",
                        help="show a flavor's proficiency standing")
    ps.add_argument("flavor", type=int, help="flavor number 0-30")
    ps.add_argument("--registry", default=None,
                    help="proficiency registry path")

    pn = sub.add_parser("name",
                        help="inspect one of the 72 names")
    pn.add_argument("number", type=int, help="name number 1-72")

    pg = sub.add_parser("naming",
                        help="show the naming policy (fluid or binary)")
    pg.add_argument("--binary", action="store_true",
                    help="write naming.binary: true to "
                         "~/.persona-v/config.yaml")
    pg.add_argument("--fluid", action="store_true",
                    help="write naming.binary: false to "
                         "~/.persona-v/config.yaml")

    sub.add_parser("thoth", help="list the 22 Thoth trumps")
    pt = sub.add_parser("thoth-reading",
                        help="deal a 1-, 3-, or 5-card Thoth reading")
    pt.add_argument("spread", type=int, default=3, nargs="?",
                    help="cards to draw: 1, 3, or 5 (default 3)")
    pt.add_argument("--seed", type=int, default=None,
                    help="shuffle seed (reproducible reading)")
    sub.add_parser("thoth-horoscope",
                   help="print the current horoscope stamp")
    po = sub.add_parser("thoth-operation",
                        help="run the adapted Book T First Operation")
    po.add_argument("--significator", required=True,
                    help="the querent's significator: trump number or "
                         "title (e.g. 17 or 'The Star')")
    po.add_argument("--seed", type=int, default=None,
                    help="shuffle seed (reproducible operation)")
    pc = sub.add_parser("coinage",
                        help="print the author's canonical coinages")
    pc.add_argument("key", nargs="?", default=None,
                    help="a coinage key (e.g. dictum_star, murphy)")
    pco = sub.add_parser("corpus",
                         help="print the honest reference library")
    pco.add_argument("id", nargs="?", default=None,
                     help="a document id (e.g. codex, magisk)")
    prb = sub.add_parser("rebis",
                         help="REBIS SINVSYSV: the 5 + 2 roster and "
                              "personality specs")
    prb.add_argument("--verify", default=None, metavar="FILE",
                     help="VESTIGATOR proof-check a REBIS proof log "
                          "(.jsonl): chain + assignment legality")
    prb.add_argument("--sim", default=None, metavar="SCENARIO",
                     help="run a REBIS sim scenario (baseline, "
                          "specialist, blindness, acute-blindness, "
                          "aphonia, motor-constraint, anomaly, "
                          "reassignment-probe, dance)")
    prb.add_argument("--seed", type=int, default=None,
                     help="sim seed (reproducible readings)")
    prb.add_argument("--log", default=None, metavar="FILE",
                     help="proof log .jsonl to append the sim run to")
    prb.add_argument("--expansion", action="store_true",
                     help="REBIS expansion (2026-12-28): Vocare "
                          "lifecycle + terminal board + convergence "
                          "loop run in proof; proprioception proposal")
    prb.add_argument("--seats", action="store_true",
                     help="REBIS seats 11-19 built (2026-12-29): "
                          "claims ledger, re-execution, JANVS "
                          "binding, logical clock, policies, phase "
                          "bands, seat agents, shorthand record")
    prb.add_argument("--pen", action="store_true",
                     help="REBIS pen seats 1-10 + hardware 20-22 "
                          "built (2026-12-29): ratification record "
                          "NOT RATIFIED, JANVS dual face, QVBR, "
                          "TACTVS UNSEATED, VOCALIS seam, AUDITVS "
                          "alias law, CONVOKE presence, RSV-T3 "
                          "per-run, MEMORIA, EVOKE, hardware ABSENT")
    prb.add_argument("--lair", default=None, metavar="PATH",
                     help="AVF/AVD mounted-USB local lair at PATH: "
                          "detect mount, read-only, hash manifest, "
                          "no auto-exec (SM-S166V excluded)")
    prb.add_argument("--avf-virtual", action="store_true",
                     help="AVF virtual hardware (2026-12-30): four "
                          "virtual devices, VIRTUAL frames, literal "
                          "channels ABSENT, Blooming Lotus pass")
    prb.add_argument("--axon-avf", action="store_true",
                     help="AXON tristate x BTRUFD AVF VM working "
                          "concept (2026-12-30): guest payload, "
                          "vsock 9354 mapping, syndrome scan, "
                          "dry-run rollback")
    prb.add_argument("--morphevs", action="store_true",
                     help="MORPHEVS RSV-T4 seated (2026-12-30): "
                          "dream INFERENCE only, loot JVECES-"
                          "gated, corroboration never re-tag")
    prb.add_argument("--proprioception", action="store_true",
                     help="print the proprioception office (G seated) "
                          "(NOT-SEATED, founder pen)")
    pch = sub.add_parser("chorus",
                         help="CHORUS matrix run, optionally "
                              "REBIS-wired")
    pch.add_argument("prompt", help="the prompt, in plain words")
    pch.add_argument("--mode", default="representative",
                     choices=("representative", "cartesian"))
    pch.add_argument("--seed", type=int, default=0)
    pch.add_argument("--ledger-dir", default="ledger")
    pch.add_argument("--rebis-wiring", default="off",
                     help="off | twins_only | overlay (seam options "
                          "are the founder's pen)")
    pch.add_argument("--log", default=None, metavar="FILE",
                     help="REBIS proof log .jsonl for wired runs")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return {
        "stamp": cmd_stamp,
        "reading": cmd_reading,
        "anchor": cmd_anchor,
        "duty": cmd_duty,
        "mothers": cmd_mothers,
        "assign": cmd_assign,
        "verify": cmd_verify,
        "audit": cmd_audit,
        "alethic": cmd_alethic,
        "practice": cmd_practice,
        "promote": cmd_promote,
        "standing": cmd_standing,
        "name": cmd_name,
        "naming": cmd_naming,
        "thoth": cmd_thoth,
        "thoth-reading": cmd_thoth_reading,
        "thoth-horoscope": cmd_thoth_horoscope,
        "thoth-operation": cmd_thoth_operation,
        "coinage": cmd_coinage,
        "corpus": cmd_corpus,
        "rebis": cmd_rebis,
        "chorus": cmd_chorus,
    }[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
