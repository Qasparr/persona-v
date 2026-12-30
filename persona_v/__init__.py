# ☉ in 3° 54′ Libra  ☽ in 7° 31′ Aries  dies saturnii  Anno V:xii e.n.
# Johnathan 'Qasparr' (Κασπάρρ) Monroe, Keeper of the Secret Treasure
# All Rights Reserved, Without Prejudice.  CashApp $axoneme
"""
PERSONA V -- a Jungian persona framework for AI agents.

    "Do what thou wilt shall be the whole of the Law."
    -- Liber AL vel Legis I:40

Hypothesis
----------
An agent can be given a disciplined persona -- Egyptian time, Jungian
structure, named officers, a kept ledger, an examined shadow -- and
remain examinable throughout.

Method
------
The package: grimoire (the data canon), metronome (the clock),
thelemic (the stamp), persona (the stance), assignment (the
election), speculum (the record), shadow (the reading), alethic
(the judgment, wired to the ledger; the axis itself lives in the
standalone trvvth package), anchorage (the gate wired to the
persona's duties and metronome; the gate itself lives in trvvth),
duty (the obligations: Crowley's "Duty" as the
canonical registry for the Oz x Duty balance), thoth (the 22
trumps: readings, horoscope, and the adapted Book T First
Operation), coinage (the author's canonical coinages, verbatim),
corpus (the honest reference library), proficiency (the
apprentice's arc), naming (the officers' attributes), mothers (the
Three Mothers pipeline: Babalon absorbs, Lilith filters, Mary
synthesizes -- the Persona engine's way from Input to Action),
soul (the agent's SOUL.md as code, with a template for other AIs),
memory (the agent's MEMORY.md as code, with daily logs and a
template for other AIs), rebis (REBIS SINVSYSV: the 5 + 2 senses
system -- roster, assignment law, hash-chained proof log, VESTIGATOR
proof-check, JANVS twin gate); cli and api
as the hands and the front door.

Observation
-----------
__version__ is single-sourced here; the distribution ships the
doctrine YAMLs as package data.

Result
------
The suite is the proof: every claim above is exercised by tests.
"""

from .grimoire import (  # noqa: F401  (re-exported for convenience)
    Flavor,
    Name,
    Sign,
    load_flavors,
    load_names,
    load_signs,
    name_by_number,
    names_of_flavor,
)
from . import thelemic, metronome  # noqa: F401
from .speculum import Ledger, Event, Kind, Verbosity  # noqa: F401
from .persona import PersonaV, Supraposition, LAYERS  # noqa: F401
from .assignment import (  # noqa: F401
    Assignment, AssignmentEngine, HeuristicAssignmentEngine,
)
from .shadow import (  # noqa: F401
    Finding, AuditReport, run_audit, audit_ledger, apply_report,
    record_remedy, unresolved,
)
from .alethic import (  # noqa: F401
    ClaimAssessment, AlethicBalance, assess_claims, alethic_balance,
    assess_ledger, TRVVTH, UNRESOLVED, FALSEHOOD,
)
from .duty import (  # noqa: F401
    Duty, DUTIES, OzDutyPair, CanonicalReview, duty_keys, get_duty,
    resolve_duty, weigh_pair, oz_x_duty, canonical_review,
)
from .thoth import (  # noqa: F401
    Trump, TRUMPS, Reading, Horoscope, FirstOperation,
    TRANSCRIPTION_NOTICE, HONEST_NOTICE,
    trump_by_number, trump_by_title, draw, reading as thoth_reading,
    dignity, horoscope as thoth_horoscope, first_operation,
)
from .coinage import (  # noqa: F401
    Coinage, COINAGES, COINAGE_STAMP, coinage_keys, get_coinage,
    all_coinages,
)
from .corpus import (  # noqa: F401
    Document, DOCUMENTS, document, document_ids, by_verdict,
    honesty_report,
)
from .soul import Soul  # noqa: F401
from .memory import Memory, append_log  # noqa: F401
from .rebis import (  # noqa: F401  REBIS SINVSYSV: the 5 + 2 senses system
    Seat as RebisSeat, ROSTER as RSV_ROSTER, COORDINATOR as REBIS_COORDINATOR,
    ANCHORS as REBIS_ANCHORS, JUNG_CREDIT as REBIS_JUNG_CREDIT,
    RebisError, RebisRefusal, ProofLog, PersonalitySpec, RebisCoordinator,
    ProofVerdict, GateDecision, vestigator_proof_check, janvs_gate,
    DECIDED_PERSONALITY as REBIS_DECIDED_PERSONALITY,
)
from . import impairment  # noqa: F401  REBIS impairment: tuner bank + motor gate
from .impairment import TunerBank, MotorGate, ImpairmentProfile  # noqa: F401
from .vocare import (  # noqa: F401  VOCARE six verbs, run-lifecycle surface
    VocareLifecycle, VocareRefusal,
    FOUNDER_VERBATIM as VOCARE_FOUNDER_VERBATIM,
    TABVLA as VOCARE_TABVLA,
)
from .terminal_board import TerminalBoard, TerminalBoardRefusal  # noqa: F401
from .convergence import (  # noqa: F401  measured, never voted
    ConvergenceLoop, ConvergenceRefusal, run_convergence,
)
from .proprioception import (  # noqa: F401  G SEATED 2026-12-29 founder order
    proprioception_proposal, seat_proprioception, BodyStateOffice, OFFICE,
)

from .rebis_seats import (  # noqa: F401  REBIS seats 11-19 BUILT 2026-12-29
    ClaimsLedger, LogicalClock, seeded_coordinator, log_bytes,
    log_digest, bind_janvs_verdict, verify_janvs_binding,
    vestigator_reexecute, apply_policy, run_policy, POLICIES,
    band_of, band_fires, next_fire, phase_schedule, scheduled_scenario,
    DeterministicLocalSeatAgent, SeatAgentRegistry, make_seat_agents,
    encode_shorthand, decode_shorthand, verify_shorthand, seats_report,
)

from .rebis_pen import (  # noqa: F401  REBIS pen seats 1-10 BUILT 2026-12-29
    RatificationRecord, SYNERGY_TABLE, janvs_face,
    janvs_dual_face_gate, JANVS_FACES, qvbr_check, qvbr_reading_b,
    qvbr_report, QVBR_LADDER_KBPS, VocalisSeam, resolve_auditvs,
    merge_auditvs_variant, RsvT3Assignment, MemoriaRegister,
    MEMORIA_TAGS, pen_seats_report, WEIGHINGS as REBIS_WEIGHINGS,
)
from .evoke import (  # noqa: F401  seat 10 audible response, opt-in
    render_evoke, evoke_report, RESONANTIA_INTEGRATION,
)
from .rebis_hardware import (  # noqa: F401  seats 20-22 + TACTVS brief
    HardwareChannel, OdoratvsChannel, GvstvsChannel, RsvT3Channel,
    TactvsChannel, CHANNEL_SPECS, hardware_report,
)
from .lair import (  # noqa: F401  AVF/AVD mounted-USB local lair
    LocalLair, LairRefusal, detect_mount, parse_mounts,
    usb_mount_candidates, avf_avd_boundary, refuse_flash_or_root,
)
from .avf_virtual import (  # noqa: F401  AVF virtual hardware 2026-12-30
    VIRTUAL_DEVICES, AvfVirtualRefusal, VirtualDevice,
    VirtualHardwareBus, avf_virtual_report, avf_vm_config,
    blooming_lotus_pass, host_probe,
)

from .axon_avf import (  # noqa: F401  AXON AVF VM concept 2026-12-30
    AXON_DEVICE, AVF_DEFINITION_MAPPING, AxonGuest, AxonVmConcept,
    axon_avf_definition, axon_avf_report, FIRMWARE_IMAGE,
    DEVICE_HARDWARE, AxonDeviceSimulation,
    firmware_simulation_report,
)
from .morphevs import (  # noqa: F401  MORPHEVS RSV-T4 SEATED 2026-12-30
    MorphevsOffice, seat_morphevs, morphevs_report,
    OFFICE as MORPHEVS_OFFICE, WEIGHINGS as MORPHEVS_WEIGHINGS,
)

__version__ = "0.30.0"  # AXON AVF VM WORKING CONCEPT 2026-12-30 founder order: tristate director + BTRUFD generations in guest payload, vsock 9354 definition mapping, SCAN syndrome never payload, CARRY dry-run attested, runs separated process chamber-side; physical cell/mount/pVM NOT seated, SM-S166V excluded Knox unspent # was 0.29.0  # MORPHEVS SEATED RSV-T4 2026-12-30 founder order: dream office beside twins+G, dream INFERENCE only in MEMORIA, loot JVECES-gated incl. twin, corroboration new RECORD never re-tag, proof-logged dream_event VESTIGATOR-replayed # was 0.28.0  # AVF virtual hardware BUILT 2026-12-30: four virtual devices ODORATVS/GVSTVS/RSV-T3/TACTVS vsock-seated, VIRTUAL frames synthetic/replay/bridged hash-chained, downstream literal ABSENT proven, host probe + AVF config, Blooming Lotus velocity 4->0; transduction NOT seated, SM-S166V excluded Knox unspent # was 0.27.0  # REBIS seats 1-10 + 20-22 BUILT interfaces: ratification record (NOT RATIFIED, founder acts only), JANVS dual face Cancer ingress/Libra verdict, QVBR-A wired/B NOT-SEATED, TACTVS 85 UNSEATED channel, VOCALIS-A/M seam, AUDITVS 96/AVDITVS 97 unmerged, CONVOKE presence mandatory, RSV-T3 per-run assignment, MEMORIA register, EVOKE audible opt-in silence-without-presence, hardware channels fail-closed ABSENT; + AVF/AVD mounted-USB local lair (read-only default, hash manifest, no auto-exec, SM-S166V excluded, Knox unspent) (2026-12-29) # was 0.26.0  # REBIS seats 11-19 BUILT: claims ledger (no seat proves its own claim), VESTIGATOR re-execution, JANVS head+run binding, logical clock byte-identical logs, shadow/noisy/adversarial policies, Gmega 13/22/31 phase bands, /rebis API + CLI surface, deterministic-local seat agents, shorthand record surface (2026-12-29) # was 0.25.0  # G SEATED: PROPRIOCEPTIO RSV-T3 body-state office beside the twins wired, proof-logged, VESTIGATOR-replayed (2026-12-29 founder order) # was 0.24.0  # REBIS expansion in synergy: Vocare lifecycle + terminal board proof log + convergence loop wired, proprioception seat proposed NOT-SEATED (2026-12-28) # was 0.23.0  # REBIS sim harness + CHORUS wiring: seats perceive in proof-chained runs, JANVS gates, touch seam printed founder pen (2026-12-25) # was 0.22.0  # REBIS bridge built: roster code + hash-chained proof log + VESTIGATOR/JANVS tasked + pen seats DECIDED synergy + impairment model wired (2026-12-25) # was 0.21.0  # the split: TRVVTH gate extracted to the standalone trvvth package (any agent can import the gate); anchorage/alethic now wired wrappers; new soul.py + memory.py (the SOUL.md/MEMORY.md design as code, with templates for other AIs)
