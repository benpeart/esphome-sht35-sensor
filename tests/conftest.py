"""Shared helpers for the repository checks."""
import re
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "sht35-sensor.yaml"
SECRETS_EXAMPLE = ROOT / "secrets.yaml.example"


class _Loader(yaml.SafeLoader):
    """SafeLoader that understands ESPHome's !secret / !include / !lambda tags."""


def _tag(loader, node):
    return f"{node.tag} {loader.construct_scalar(node)}"


for _t in ("!secret", "!include", "!lambda", "!env_var"):
    _Loader.add_constructor(_t, _tag)


def load_yaml(path):
    return yaml.load(Path(path).read_text(encoding="utf-8"), Loader=_Loader)


def tracked_files():
    """Files git would publish: tracked plus untracked-but-not-ignored."""
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.split("\n")
    return [ROOT / p for p in out if p and (ROOT / p).is_file()]


@pytest.fixture(scope="session")
def config():
    return load_yaml(CONFIG)


@pytest.fixture(scope="session")
def files():
    return tracked_files()


def substitute(text, subs):
    return re.sub(r"\$\{(\w+)\}", lambda m: str(subs[m.group(1)]), text)
