"""Nothing private or oversized may be published (the repository is public)."""
import re

import pytest
from PIL import Image

from conftest import ROOT

TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".example", ".txt", ".py", ".ini", ".sc", ".gitignore"}
FORBIDDEN_PATHS = ("secrets.yaml", "CLAUDE.local.md")
FORBIDDEN_SUFFIXES = {".bin", ".elf"}
MAX_FILE_MB = 10


def _text_files(files):
    for f in files:
        if f.suffix in TEXT_SUFFIXES or f.name in {".gitignore", "LICENSE"}:
            # The .sc design file is a large serialized model: scan it, ignoring undecodable bytes.
            yield f, f.read_text(encoding="utf-8", errors="ignore")


def test_private_files_are_not_publishable(files):
    rel = {f.relative_to(ROOT).as_posix() for f in files}
    assert not (rel & set(FORBIDDEN_PATHS))
    assert not [r for r in rel if r.startswith(("backups/", ".esphome-fw/", ".esphome/"))]
    assert not [r for r in rel if any(r.endswith(s) for s in FORBIDDEN_SUFFIXES)]


def test_no_ip_or_mac_addresses(files):
    ip = re.compile(r"\b(?!0\.0\.0\.0)(?:\d{1,3}\.){3}\d{1,3}\b")
    mac = re.compile(r"\b[0-9a-f]{2}(?::[0-9a-f]{2}){5}\b", re.I)
    # Version-like strings (e.g. 2026.12.1.0) are not addresses; only flag plausible IPv4 octets.
    bad = []
    for f, text in _text_files(files):
        if f.suffix == ".sc":
            continue
        for m in ip.finditer(text):
            if all(int(o) <= 255 for o in m.group().split(".")):
                bad.append((f.name, m.group()))
        bad += [(f.name, m.group()) for m in mac.finditer(text)]
    assert not bad, bad


def test_no_private_hostnames_or_credentials(files):
    pat = re.compile(r"mediacenter|home-assistant\.local|HA_TOKEN|BEGIN (RSA|OPENSSH|PRIVATE)|gh[pousr]_[A-Za-z0-9]{20,}", re.I)
    bad = [(f.name, m.group()) for f, t in _text_files(files) for m in pat.finditer(t) if f.name != "test_repo_hygiene.py"]
    assert not bad, bad


def test_images_have_no_gps_metadata(files):
    for f in files:
        if f.suffix.lower() in {".jpg", ".jpeg"}:
            exif = Image.open(f).getexif()
            assert 34853 not in exif, f"{f.name} contains GPS EXIF data; strip it before publishing"


def test_no_huge_files(files):
    big = [(f.name, f.stat().st_size) for f in files if f.stat().st_size > MAX_FILE_MB * 1024 * 1024]
    assert not big, big


def test_gitignore_covers_secrets():
    text = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for entry in ("secrets.yaml", "CLAUDE.local.md", "*.bin", "backups/", ".esphome-fw/"):
        assert entry in text.split(), f".gitignore should list {entry}"
