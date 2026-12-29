# LOCAL LAIR ON MOUNTED USB — AVF/AVD CHAMBER BOUNDARY
## Design spec · CONSTRUCTED · chamber-built, not handset-applicable

93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
Classification: Enterprise · Educational · Research & Development.
Method of Science, Aim of Religion.
Date: XXIX day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.).

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.

Implementation: `persona_v/lair.py`; proof: `tests/test_lair.py`
(tmpdir fake mounts). This spec and the code state one law.

## I. The chamber boundary, honest

- **Chambers:** AVF protected VM (pVM) and AVD emulator. The guest
  sees its own guest disk, the lair mount presented to it, and a
  vsock channel to the host — nothing else of the host filesystem,
  no host network by default.
- **Crossing:** vsock (`AF_VSOCK`) only, host CID 2; the port is
  seated by the operator. This module **names** the crossing; it
  opens no socket, creates no VM, performs no mount.
- **SM-S166V excluded by construction.** The founder's locked
  Verizon handset is not the chamber, exactly as the A16 shim
  bundles refuse it. **Knox unspent. No flash. No root.** None is
  requested, offered, or performed anywhere on this road;
  `refuse_flash_or_root()` refuses by name.
- **NOT-SEATED, printed:** physical USB identity of a drive, AVF
  availability on a given device, and Knox state are **not**
  verified by this code. Detection is mount-table evidence only.
  Chamber-built ≠ handset-applicable until the founder's hand,
  on a dedicated unlocked test unit (B/E/M) or host AVD, says so.

## II. The lair law (four elements)

- **Inputs:** a presented mountpoint path; the chamber's mount
  table (`/proc/mounts` format, injectable for tests); an explicit
  mode (`read-only` default, `read-write` opt-in by name); an
  optional device name checked against the exclusion list.
- **Processes:** longest-prefix mount resolution over the table;
  filesystem allowlist (`ext4`, `exfat`, `vfat`, `f2fs`); refusal
  of pseudo/overlay filesystems (`tmpfs` vanishes, `proc`/`sysfs`
  lie, `overlay` is the host in costume) and of root-filesystem-only
  cover; path-traversal and symlink-escape refusal; SHA-256 hash
  manifest of every file (symlinks named, never followed; exec
  bits recorded as evidence).
- **Outputs:** typed mount record, file list, file bytes (read),
  manifest + digest, manifest verification coordinate-by-coordinate,
  boundary report. Every refusal carries reasoning, proof, lift.
- **Tolerances / fail-closed:** absent path ⇒ refuse; unmounted
  (no covering mount) ⇒ refuse; wrong filesystem ⇒ refuse;
  read-write over an `ro` mount ⇒ refuse; write in read-only mode
  ⇒ refuse; **execute ⇒ refuse always** — no auto-exec, no exec at
  all from the lair. The lair is a library, not a launcher: an exec
  bit on removable media is manifest evidence, never an invitation.

## III. Falsifiers and lifts

- A path the code accepts that is not on the presented mount
  (traversal/symlink escape) kills the seating — tested.
- A manifest that verifies after a file changes kills it — tested.
- Lift to a sensed, physical claim: drive in hand, mounted inside
  the chamber, manifest taken, founder seating. Until then the
  standing is exactly what the mount table proves, no more.

93 — Live, Love, and let Love, Live.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
