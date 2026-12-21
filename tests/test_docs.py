"""Documentation stays in step with the repository."""
import re

import pytest

from conftest import CONFIG, ROOT

MD_FILES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
LINK = re.compile(r"\]\(([^)\s]+)\)|<img[^>]+src=\"([^\"]+)\"")


@pytest.mark.parametrize("md", MD_FILES, ids=lambda p: p.name)
def test_relative_links_and_images_exist(md):
    for m in LINK.finditer(md.read_text(encoding="utf-8")):
        target = m.group(1) or m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = (md.parent / target.split("#")[0]).resolve()
        assert path.exists(), f"{md.name}: broken link {target}"


def test_every_markdown_anchor_link_in_readme_resolves():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    headings = {re.sub(r"[^a-z0-9 -]", "", h.lower()).strip().replace(" ", "-")
                for h in re.findall(r"^#+\s+(.*)$", text, re.M)}
    for anchor in re.findall(r"\]\(#([^)]+)\)", text):
        assert anchor in headings, f"README anchor #{anchor} has no heading"


def test_docs_name_the_real_config_file():
    assert CONFIG.exists()
    for md in MD_FILES:
        text = md.read_text(encoding="utf-8")
        assert "sht30-probe.yaml" not in text, f"{md.name} still names the old config file"


def test_readme_substitutions_match_yaml(config):
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for key, value in config["substitutions"].items():
        assert f"`{key}`" in readme, f"substitution {key} is undocumented"
        assert f"`{value}`" in readme, f"default value {value} of {key} is out of date in README"


def test_docs_do_not_claim_the_repo_is_not_git():
    for md in MD_FILES:
        assert "Not yet a git repository" not in md.read_text(encoding="utf-8")


def test_license_is_mit():
    assert (ROOT / "LICENSE").read_text(encoding="utf-8").startswith("MIT License")
