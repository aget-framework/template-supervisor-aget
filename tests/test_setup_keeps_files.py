"""setup.sh runs once, keeps an unsaved README.md, and validate.sh does not send people back to it."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

ANSWERS = "Ann\nann-AGET\nA project\nShort line\nPrivate\nGovernance\n"
FILES = ("setup.sh", "validate.sh", "README.md", "AGENTS.md", "CUSTOMIZATION_GUIDE.md",
         "templates/README.md.template", "templates/AGENTS.md.template")
OWNERS = ("README.md", "AGENTS.md")  # in an agent these belong to its owner and may say anything
VERSION = ROOT / ".aget" / "version.json"
IS_TEMPLATE = VERSION.is_file() and '"agent_name": "template-' in VERSION.read_text()
pytestmark = pytest.mark.skipif(not all((ROOT / f).is_file() for f in FILES if f not in OWNERS),
                                reason="an agent whose owner removed the setup files")


def _project(root):
    for rel in FILES:
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes((ROOT / rel).read_bytes() if IS_TEMPLATE or rel not in OWNERS else b"# My agent\n")
    return root


def _setup(root):
    return subprocess.run(["bash", "setup.sh"], cwd=root, input=ANSWERS, capture_output=True, text=True)


def test_second_setup_changes_nothing(tmp_path):
    p = _project(tmp_path)
    first = _setup(p)
    assert first.returncode == 0, first.stderr
    record = next((p / ".aget/evolution").glob("INIT-*-setup.md"))
    for f in (p / "README.md", record):
        f.write_text(f.read_text() + "\nmy own addition\n")
    second = _setup(p)
    assert "my own addition" in (p / "README.md").read_text()
    assert "my own addition" in record.read_text()
    assert second.returncode == 1 and "Nothing was changed" in second.stdout


def test_readme_written_before_the_first_setup_is_kept(tmp_path):
    p = _project(tmp_path)
    (p / "README.md").write_text("what I wrote first\n")
    (p / "README.before-setup.md").write_text("an older copy\n")
    assert _setup(p).returncode == 0
    assert (p / "README.before-setup.md").read_text() == "an older copy\n"
    assert (p / "README.before-setup.2.md").read_text() == "what I wrote first\n"
    assert "ann-AGET" in (p / "README.md").read_text()


def test_a_committed_readme_needs_no_copy(tmp_path):
    p = _project(tmp_path)
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
           "-c", "core.hooksPath=/dev/null"]
    for args in (["init", "-q"], ["add", "."], ["commit", "-q", "-m", "x"]):
        subprocess.run([*git, *args], cwd=p, check=True)
    assert _setup(p).returncode == 0
    assert not list(p.glob("README.before-setup*"))


def test_validate_does_not_ask_for_setup_after_a_complete_setup(tmp_path):
    p = _project(tmp_path)
    _setup(p)
    out = subprocess.run(["bash", "validate.sh"], cwd=p, capture_output=True, text=True).stdout
    assert "setup.sh" not in out, out


def test_a_linked_readme_is_set_aside_and_its_file_stays(tmp_path):
    p = _project(tmp_path / "agent")
    mine = tmp_path / "my-notes.md"
    mine.write_text("my own overview\n")
    (p / "README.md").unlink()
    (p / "README.md").symlink_to("../my-notes.md")
    (p / "CLAUDE.md").symlink_to("not-there.md")
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
           "-c", "core.hooksPath=/dev/null"]
    for args in (["init", "-q"], ["add", "."], ["commit", "-q", "-m", "x"]):
        subprocess.run([*git, *args], cwd=p, check=True)
    first = _setup(p)
    assert first.returncode == 0, first.stdout + first.stderr
    assert mine.read_text() == "my own overview\n"
    assert (p / "README.before-setup.md").read_text() == "my own overview\n"
    assert not (p / "README.md").is_symlink() and "ann-AGET" in (p / "README.md").read_text()
