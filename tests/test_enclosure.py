"""Sanity checks of the exported enclosure files (they are generated from the .sc design, see docs/enclosure.md)."""
import struct

import pytest

from conftest import ROOT

ENC = ROOT / "enclosure"


def read_binary_stl(path):
    data = path.read_bytes()
    (n,) = struct.unpack_from("<I", data, 80)
    assert len(data) == 84 + 50 * n, f"{path.name} is not a well-formed binary STL"
    lo, hi = [1e9] * 3, [-1e9] * 3
    for i in range(n):
        vals = struct.unpack_from("<12f", data, 84 + 50 * i)
        for v in range(3):
            x, y, z = vals[3 + 3 * v: 6 + 3 * v]
            for a, c in enumerate((x, y, z)):
                lo[a], hi[a] = min(lo[a], c), max(hi[a], c)
    return n, [h - l for l, h in zip(lo, hi)]


@pytest.mark.parametrize("name", ["sht35-enclosure.sc", "sht35-enclosure.step",
                                  "sht35-enclosure-base.stl", "sht35-enclosure-lid.stl"])
def test_files_exist(name):
    assert (ENC / name).stat().st_size > 1000


@pytest.mark.parametrize("name", ["sht35-enclosure-base.stl", "sht35-enclosure-lid.stl"])
def test_stl_is_well_formed_and_printable_size(name):
    n, (dx, dy, dz) = read_binary_stl(ENC / name)
    assert n > 100
    # Box around a 50.5 x 38.5 mm shield plus the sensor bay: well under a typical 150 mm print bed.
    assert 40 < max(dx, dy) < 120, (dx, dy)
    assert 3 < dz < 60, dz


def test_lid_footprint_matches_base():
    _, base = read_binary_stl(ENC / "sht35-enclosure-base.stl")
    _, lid = read_binary_stl(ENC / "sht35-enclosure-lid.stl")
    # Lid is a friction fit: same outer footprint as the base, within a couple of mm (feet and lips differ).
    assert abs(base[0] - lid[0]) < 3 and abs(base[1] - lid[1]) < 3


def test_step_file_header():
    assert (ENC / "sht35-enclosure.step").read_text(errors="ignore").lstrip().startswith("ISO-10303-21")
