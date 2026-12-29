#!/usr/bin/env python3
# 93
# lair.py -- local lair on mounted USB, AVF/AVD chamber boundary.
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
# HYPOTHESIS: a "local lair" -- house files on a mounted USB drive,
#   read from inside an AVF protected VM / AVD emulator chamber --
#   can stand as honest mechanism with the boundary stated entire:
#   detect the mount from the mount table, default READ-ONLY,
#   hash-manifest everything, fail closed if absent / unmounted /
#   wrong filesystem, NEVER auto-exec anything found there, and
#   cross the chamber wall only by vsock naming. The founder's
#   handset SM-S166V is EXCLUDED by construction, Knox unspent,
#   no flash, no root -- this module asks for none and does none.
# METHOD:    mount-table parsing (injectable for tests: tmpdir
#   fake mounts), longest-prefix mount resolution, filesystem
#   allowlist, symlink-escape refusal, SHA-256 manifest build +
#   verify, path-traversal refusal, write only on explicit
#   read-write opt-in over an rw mount, exec refused always.
# OBSERVATION: see tests/test_lair.py -- fake-mount tmpdir tests:
#   absent, unmounted, wrong-fs, ro/rw, manifest tamper, traversal,
#   symlink escape, no-exec, SM-S166V exclusion.
# RESULT:    below, in mechanism; design spec LOCAL-LAIR-AVF-AVD.md.
#   HONEST BOUNDARY: mount-table evidence is not physical proof --
#   this code cannot verify a drive is truly USB, that AVF is
#   available on a given device, or Knox state. Those stand
#   NOT-SEATED, printed, never claimed. Chamber-built is not
#   handset-applicable until the founder's hand says so.
#
# MECHANISM: stdlib only (hashlib, os, pathlib). No subprocess, no
#   socket opened, no mount performed: detection reads, never acts
#   on the host.
# DOCTRINE:  fail-closed throughout; every refusal carries
#   reasoning, proof, and lift. The lair is a library, not a
#   launcher: nothing found there ever runs from here.
#
# 93 93/93 -- Love is the law, love under will.

"""Local lair on mounted USB: detect, read-only, manifest, no-exec.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
"""

from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from .rebis import JUNG_CREDIT, RebisRefusal


class LairRefusal(RebisRefusal):
    """A lair gate refusal: reasoning, proof, lift."""


def _refuse(reasoning: str, proof: str, lift: str):
    raise LairRefusal(reasoning=reasoning, proof=proof, lift=lift)


# -- The chamber boundary, stated entire -------------------------------------
# DOCTRINE: AVF (Android Virtualization Framework, protected VM)
# and AVD (emulator) are chambers: the guest sees its own disk,
# the lair mount presented to it, and a vsock channel to the host
# -- nothing else of the host filesystem. This module names that
# boundary; it does not create VMs, open vsock, flash, or root.
# SM-S166V (the founder's locked Verizon handset) is excluded by
# construction, as in the A16 shim bundles: chamber work targets
# unlocked/test contexts, Knox fuse unspent, always.

EXCLUDED_DEVICES = ("SM-S166V",)
ALLOWED_FILESYSTEMS = ("ext4", "exfat", "vfat", "f2fs")
# Pseudo / host-overlay filesystems are not a USB lair, however
# convenient: a lair on tmpfs vanishes, on proc/sysfs lies.
REFUSED_FILESYSTEMS = ("tmpfs", "proc", "sysfs", "devtmpfs",
                       "overlay", "ramfs", "cgroup", "cgroup2")


def avf_avd_boundary(device: Optional[str] = None) -> dict:
    """The chamber boundary of record; excluded device refuses."""
    if device is not None and str(device).upper() in EXCLUDED_DEVICES:
        _refuse(f"device {device!r} is excluded from lair/chamber "
                f"work by construction",
                "SM-S166V is the founder's locked Verizon handset; "
                "chamber bundles refuse it by construction and "
                "Knox stands unspent (A16 shim law, 2026-12-22)",
                "run the chamber on a dedicated unlocked test "
                "unit (B/E/M) or host AVD; the handset is not "
                "the chamber")
    return {
        "chambers": ["AVF protected VM (pVM)", "AVD emulator"],
        "guest_sees": ["its own guest disk",
                       "the lair mount presented to it",
                       "a vsock channel to the host (named, "
                       "not opened by this module)"],
        "guest_never_sees": ["host filesystem beyond the lair "
                             "mount", "host network by default"],
        "crossing": "vsock (AF_VSOCK) only, host CID 2; port "
                    "seated by the operator, not here",
        "lair_default": "read-only; write only on explicit "
                        "read-write opt-in over an rw mount",
        "auto_exec": "never -- nothing on the lair executes "
                     "from this module, exec bit or not",
        "excluded_devices": list(EXCLUDED_DEVICES),
        "knox": "unspent; no flash, no root, none requested",
        "not_seated": "physical USB identity, AVF availability "
                      "on a given device, and Knox state are "
                      "NOT verified by this code -- mount-table "
                      "evidence only",
        "jung_credit": JUNG_CREDIT,
    }


def refuse_flash_or_root(action: str) -> dict:
    """Flash/root requests: refused, always, with the boundary."""
    _refuse(f"{action!r} refused: the lair/chamber road flashes "
            f"nothing and roots nothing",
            "boundary of record: SM-S166V excluded, Knox "
            "unspent, chamber-built != handset-applicable",
            "dedicated unlocked test unit by founder decision, "
            "outside this module")


# -- Mount detection ------------------------------------------------------------
# MECHANISM: parse /proc/mounts format (source mountpoint fstype
# options ...), octal escapes decoded. Injectable text so tests
# stand on tmpdir fake mounts, never on the host's real table.

@dataclass(frozen=True)
class Mount:
    source: str
    mountpoint: str
    fstype: str
    options: tuple

    @property
    def read_only_mount(self) -> bool:
        return "ro" in self.options

    @property
    def looks_usb(self) -> bool:
        """Mount-table hint only -- NOT physical proof (printed)."""
        src = self.source
        return (src.startswith("/dev/sd") or "/usb" in src
                or src.startswith("/dev/bus/usb"))


def parse_mounts(mounts_text: str) -> list[Mount]:
    mounts = []
    for line in str(mounts_text).splitlines():
        parts = line.split()
        if len(parts) < 4:
            continue
        source, mountpoint, fstype, options = parts[:4]
        mountpoint = mountpoint.replace("\\040", " ") \
            .replace("\\011", "\t").replace("\\134", "\\")
        mounts.append(Mount(source, mountpoint, fstype,
                            tuple(options.split(","))))
    return mounts


def detect_mount(path, mounts_text: Optional[str] = None,
                 mounts_path: str = "/proc/mounts") -> Mount:
    """Resolve the mount carrying path, or refuse fail-closed.

    Absent path, no covering mount, root-filesystem-only cover,
    and wrong filesystem all refuse with reasoning/proof/lift:
    a lair that cannot prove its mount is not a lair.
    """
    target = Path(path)
    if not target.exists() or not target.is_dir():
        _refuse(f"lair path {str(path)!r} is absent or not a "
                f"directory",
                "fail-closed: absent/unmounted lair presents "
                "nothing, invents nothing",
                "mount the USB drive and present its mountpoint, "
                "or name the directory it is mounted at")
    if mounts_text is None:
        try:
            mounts_text = Path(mounts_path).read_text(
                encoding="utf-8", errors="replace")
        except OSError as exc:
            _refuse(f"mount table {mounts_path!r} unreadable: {exc}",
                    "detection is mount-table evidence; without "
                    "the table there is no evidence",
                    "present mounts_text, or run where /proc/mounts "
                    "reads")
    resolved = str(target.resolve())
    covering = [m for m in parse_mounts(mounts_text)
                if resolved == m.mountpoint
                or resolved.startswith(m.mountpoint.rstrip("/") + "/")]
    if not covering:
        _refuse(f"no mount covers lair path {resolved!r}",
                "mount table names no mountpoint at or above the "
                "path -- unmounted, or the table is not this "
                "chamber's",
                "mount the drive inside the chamber and present "
                "the mounted path")
    mount = max(covering, key=lambda m: len(m.mountpoint))
    if mount.mountpoint == "/":
        _refuse(f"lair path {resolved!r} is covered only by the "
                f"root filesystem ({mount.source} {mount.fstype})",
                "a directory on the root fs is not a mounted USB "
                "lair, however it is named",
                "mount the USB drive at its own mountpoint and "
                "present that")
    if mount.fstype in REFUSED_FILESYSTEMS \
            or mount.fstype not in ALLOWED_FILESYSTEMS:
        _refuse(f"lair mount {mount.mountpoint!r} is {mount.fstype}"
                f", not a seated lair filesystem",
                f"allowed {ALLOWED_FILESYSTEMS}; refused "
                f"{REFUSED_FILESYSTEMS} -- tmpfs vanishes, proc/"
                f"sysfs lie, overlay is the host in costume",
                "present the drive formatted ext4/exfat/vfat/f2fs "
                "and mounted as such")
    return mount


def usb_mount_candidates(mounts_text: str) -> list[dict]:
    """Mounts whose source hints USB. Hint, not proof -- printed."""
    return [{"source": m.source, "mountpoint": m.mountpoint,
             "fstype": m.fstype, "read_only_mount": m.read_only_mount,
             "evidence": "mount-table source hint only; physical "
                         "USB identity NOT-SEATED"}
            for m in parse_mounts(mounts_text) if m.looks_usb
            and m.fstype in ALLOWED_FILESYSTEMS]


# -- The lair -------------------------------------------------------------------

class LocalLair:
    """A mounted-USB lair: read-only default, manifest, no-exec."""

    def __init__(self, path, mounts_text: Optional[str] = None,
                 mode: str = "read-only",
                 device: Optional[str] = None):
        avf_avd_boundary(device)  # excluded device refuses first
        if mode not in ("read-only", "read-write"):
            _refuse(f"lair mode {mode!r} is not seated",
                    "modes are read-only (default) and read-write "
                    "(explicit opt-in only)",
                    "open read-only, or opt in to read-write by "
                    "name")
        self.mount = detect_mount(path, mounts_text)
        self.root = Path(path).resolve()
        self.mode = mode
        if mode == "read-write" and self.mount.read_only_mount:
            _refuse(f"read-write lair over read-only mount "
                    f"{self.mount.mountpoint!r} refused",
                    f"mount options {self.mount.options} carry ro; "
                    f"the chamber presented it read-only",
                    "open read-only (default), or re-present the "
                    "mount rw by operator act outside this module")

    # -- path law ----------------------------------------------------------------
    def _inside(self, relpath: str) -> Path:
        candidate = (self.root / str(relpath)).resolve()
        if candidate != self.root \
                and self.root not in candidate.parents:
            _refuse(f"path {relpath!r} escapes the lair root",
                    f"resolved {candidate} is outside {self.root}; "
                    f"traversal and symlink escape refuse alike",
                    "name a path inside the lair")
        return candidate

    def list_files(self) -> list[str]:
        """Relative file paths, sorted; symlinks named, not followed."""
        found = []
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames.sort()
            for name in sorted(filenames):
                full = Path(dirpath) / name
                found.append(str(full.relative_to(self.root)))
        return sorted(found)

    def read_file(self, relpath: str) -> bytes:
        target = self._inside(relpath)
        if not target.is_file():
            _refuse(f"lair file {relpath!r} is absent",
                    f"files of record: {self.list_files()}",
                    "name a file the manifest carries")
        return target.read_bytes()

    def write_file(self, relpath: str, data: bytes) -> dict:
        """Write only on explicit read-write opt-in over rw mount."""
        if self.mode != "read-write":
            _refuse("lair write refused: opened read-only "
                    "(the default)",
                    "read-only default is the lair law; writes "
                    "are an explicit opt-in, never a side effect",
                    "reopen with mode='read-write' over an rw "
                    "mount, by deliberate operator act")
        target = self._inside(relpath)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(bytes(data))
        return {"written": str(relpath), "bytes": len(data),
                "sha256": hashlib.sha256(bytes(data)).hexdigest(),
                "jung_credit": JUNG_CREDIT}

    def execute(self, relpath: str) -> dict:
        """Executing anything from the lair: refused, always."""
        _refuse(f"executing lair file {relpath!r} refused: no "
                f"auto-exec, no exec at all from the lair",
                "the lair is a library, not a launcher; an exec "
                "bit on removable media is evidence to record "
                "in the manifest, never an invitation",
                "copy the file out by operator act and judge it "
                "in the chamber under proof -- outside this "
                "module")

    # -- hash manifest -------------------------------------------------------------
    def manifest(self) -> dict:
        """SHA-256 manifest of the lair entire, deterministic."""
        entries = []
        for rel in self.list_files():
            full = self.root / rel
            if full.is_symlink():
                entries.append({"path": rel, "kind": "symlink",
                                "target": os.readlink(full),
                                "sha256": None, "bytes": None,
                                "executable": False})
                continue
            data = full.read_bytes()
            entries.append({
                "path": rel, "kind": "file",
                "sha256": hashlib.sha256(data).hexdigest(),
                "bytes": len(data),
                "executable": bool(full.stat().st_mode & 0o111)})
        digest = hashlib.sha256(
            "\n".join(f"{e['path']} {e['sha256']}"
                      for e in entries).encode()).hexdigest()
        return {"lair_root": str(self.root),
                "mount": {"source": self.mount.source,
                          "mountpoint": self.mount.mountpoint,
                          "fstype": self.mount.fstype,
                          "read_only_mount":
                          self.mount.read_only_mount,
                          "looks_usb_hint": self.mount.looks_usb},
                "mode": self.mode, "entries": entries,
                "manifest_digest": digest,
                "auto_exec": "never",
                "jung_credit": JUNG_CREDIT}

    def verify_manifest(self, manifest: dict) -> dict:
        """Manifest against the lair now, coordinate by coordinate."""
        current = self.manifest()
        then = {e["path"]: e for e in manifest.get("entries", [])}
        now = {e["path"]: e for e in current["entries"]}
        mismatches = []
        for path in sorted(set(then) | set(now)):
            if path not in then:
                mismatches.append(f"{path}: present now, absent "
                                  f"from manifest")
            elif path not in now:
                mismatches.append(f"{path}: in manifest, absent now")
            elif then[path].get("sha256") != now[path].get("sha256"):
                mismatches.append(
                    f"{path}: sha256 parts -- manifest "
                    f"{then[path].get('sha256')} vs now "
                    f"{now[path].get('sha256')}")
        return {"holds": not mismatches,
                "entries_checked": len(now),
                "mismatches": mismatches,
                "manifest_digest": current["manifest_digest"],
                "reasoning": ("every manifest entry recomputes "
                              "against the lair" if not mismatches
                              else "lair parts from its manifest "
                                   f"at {len(mismatches)} "
                                   "coordinate(s); marked, never "
                                   "papered over"),
                "lift": ("none needed" if not mismatches else
                         "restore from a sound copy or re-manifest "
                         "by operator act; tamper stands marked"),
                "jung_credit": JUNG_CREDIT}

    def report(self) -> dict:
        return {"lair_root": str(self.root), "mode": self.mode,
                "mount": {"source": self.mount.source,
                          "mountpoint": self.mount.mountpoint,
                          "fstype": self.mount.fstype,
                          "options": list(self.mount.options),
                          "looks_usb_hint": self.mount.looks_usb},
                "files": self.list_files(),
                "boundary": avf_avd_boundary(),
                "jung_credit": JUNG_CREDIT}
