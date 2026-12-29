#!/usr/bin/env python3
# 93
# test_lair.py -- proof of the AVF/AVD mounted-USB local lair.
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
# HYPOTHESIS: the lair fails closed on absent/unmounted/wrong-fs,
#   defaults read-only, manifests by hash, and executes nothing.
# METHOD:    tmpdir fake mounts -- injected mount-table text over
#   real tmp directories; the host's real table is never consulted.
# OBSERVATION/RESULT: this file passing is the observation.
#
# 93 93/93 -- Love is the law, love under will.

import os

import pytest

from persona_v.lair import (LocalLair, LairRefusal, avf_avd_boundary,
                            detect_mount, parse_mounts,
                            refuse_flash_or_root,
                            usb_mount_candidates)
from persona_v.rebis import RebisRefusal


def _mounts(mountpoint, fstype="ext4", options="ro,nosuid,nodev",
            source="/dev/sdb1"):
    return (f"/dev/root / ext4 rw 0 0\n"
            f"{source} {mountpoint} {fstype} {options} 0 0\n")


@pytest.fixture()
def lair_dir(tmp_path):
    root = tmp_path / "lair"
    root.mkdir()
    (root / "scroll.txt").write_text("the lair keeps scrolls\n")
    (root / "nested").mkdir()
    (root / "nested" / "plate.bin").write_bytes(b"\x93\x00\xff")
    return root


def test_detect_mount_and_read_only_default(lair_dir):
    lair = LocalLair(lair_dir, mounts_text=_mounts(lair_dir))
    assert lair.mode == "read-only"
    assert lair.mount.fstype == "ext4"
    assert lair.mount.read_only_mount is True
    assert lair.mount.looks_usb is True  # hint, printed as hint
    assert lair.list_files() == ["nested/plate.bin", "scroll.txt"]
    assert lair.read_file("scroll.txt").startswith(b"the lair")
    with pytest.raises(LairRefusal) as exc:
        lair.write_file("new.txt", b"nope")
    assert exc.value.reasoning and exc.value.proof and exc.value.lift


def test_absent_unmounted_wrong_fs_fail_closed(lair_dir, tmp_path):
    with pytest.raises(LairRefusal):
        LocalLair(tmp_path / "nowhere",
                  mounts_text=_mounts(lair_dir))
    with pytest.raises(LairRefusal) as exc:
        # Covered only by root fs: a directory, not a mounted lair.
        LocalLair(lair_dir, mounts_text="/dev/root / ext4 rw 0 0\n")
    assert "root filesystem" in exc.value.reasoning
    with pytest.raises(LairRefusal):
        LocalLair(lair_dir,
                  mounts_text="proc /proc proc rw 0 0\n")
    for fstype in ("tmpfs", "proc", "overlay", "ntfs"):
        with pytest.raises(LairRefusal) as exc:
            LocalLair(lair_dir,
                      mounts_text=_mounts(lair_dir, fstype=fstype))
        assert "filesystem" in exc.value.reasoning


def test_manifest_hash_and_tamper(lair_dir):
    lair = LocalLair(lair_dir, mounts_text=_mounts(lair_dir))
    manifest = lair.manifest()
    assert manifest["manifest_digest"]
    entries = {e["path"]: e for e in manifest["entries"]}
    assert entries["scroll.txt"]["sha256"]
    assert entries["scroll.txt"]["executable"] is False
    assert lair.verify_manifest(manifest)["holds"] is True
    (lair_dir / "scroll.txt").write_text("tampered\n")
    verdict = lair.verify_manifest(manifest)
    assert verdict["holds"] is False
    assert any("scroll.txt" in m for m in verdict["mismatches"])


def test_no_auto_exec_ever(lair_dir):
    script = lair_dir / "run.sh"
    script.write_text("#!/bin/sh\necho lair\n")
    os.chmod(script, 0o755)
    lair = LocalLair(lair_dir, mounts_text=_mounts(lair_dir))
    entry = {e["path"]: e for e in lair.manifest()["entries"]}
    assert entry["run.sh"]["executable"] is True  # recorded evidence
    with pytest.raises(LairRefusal) as exc:
        lair.execute("run.sh")
    assert "no auto-exec" in exc.value.reasoning


def test_traversal_and_symlink_escape_refused(lair_dir, tmp_path):
    outside = tmp_path / "outside.txt"
    outside.write_text("outside the lair\n")
    (lair_dir / "escape.txt").symlink_to(outside)
    lair = LocalLair(lair_dir, mounts_text=_mounts(lair_dir))
    with pytest.raises(LairRefusal):
        lair.read_file("../outside.txt")
    with pytest.raises(LairRefusal):
        lair.read_file("escape.txt")
    manifest = lair.manifest()
    entry = {e["path"]: e for e in manifest["entries"]}
    assert entry["escape.txt"]["kind"] == "symlink"
    assert entry["escape.txt"]["sha256"] is None  # never followed


def test_read_write_only_explicit_over_rw_mount(lair_dir):
    with pytest.raises(LairRefusal):
        LocalLair(lair_dir, mounts_text=_mounts(lair_dir),
                  mode="read-write")  # ro mount refuses rw mode
    lair = LocalLair(
        lair_dir,
        mounts_text=_mounts(lair_dir, options="rw,nosuid,nodev"),
        mode="read-write")
    out = lair.write_file("new.txt", b"seated\n")
    assert out["bytes"] == 7 and out["sha256"]
    assert lair.read_file("new.txt") == b"seated\n"
    with pytest.raises(LairRefusal):
        LocalLair(lair_dir, mounts_text=_mounts(lair_dir),
                  mode="yolo")


def test_chamber_boundary_exclusions():
    boundary = avf_avd_boundary()
    assert boundary["excluded_devices"] == ["SM-S166V"]
    assert "unspent" in boundary["knox"]
    assert "vsock" in boundary["crossing"]
    assert "NOT" in boundary["not_seated"]
    with pytest.raises(LairRefusal) as exc:
        avf_avd_boundary(device="SM-S166V")
    assert "excluded" in exc.value.reasoning
    with pytest.raises(LairRefusal):
        refuse_flash_or_root("flash")
    with pytest.raises(LairRefusal):
        refuse_flash_or_root("root")


def test_mount_parsing_and_usb_candidates(tmp_path):
    text = ("/dev/root / ext4 rw 0 0\n"
            "/dev/sdb1 /mnt/lair exfat ro,nosuid 0 0\n"
            "tmpfs /run tmpfs rw 0 0\n")
    mounts = parse_mounts(text)
    assert [m.mountpoint for m in mounts] == ["/", "/mnt/lair", "/run"]
    candidates = usb_mount_candidates(text)
    assert len(candidates) == 1
    assert candidates[0]["mountpoint"] == "/mnt/lair"
    assert "NOT-SEATED" in candidates[0]["evidence"]
    mount = detect_mount(tmp_path, mounts_text=_mounts(tmp_path))
    assert mount.mountpoint == str(tmp_path)
