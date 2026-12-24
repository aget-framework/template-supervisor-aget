"""A hand-over note stays until a wake has shown it, and is not thrown away after that."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SCRIPT = ROOT / "scripts" / "session_protocol.py"


def _run(root, *args):
    r = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], cwd=root, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout


def test_note_survives_sign_off(tmp_path):
    _run(tmp_path, "note", "call Ben first")
    _run(tmp_path, "sign-off")
    assert "call Ben first" in _run(tmp_path, "wake")


def test_second_note_does_not_replace_the_first(tmp_path):
    _run(tmp_path, "note", "call Ben first")
    _run(tmp_path, "note", "then file the form")
    out = _run(tmp_path, "wake")
    assert "call Ben first" in out and "then file the form" in out


def test_a_shown_note_is_not_repeated_but_can_be_read_again(tmp_path):
    _run(tmp_path, "note", "call Ben first")
    _run(tmp_path, "wake")
    assert "call Ben first" not in _run(tmp_path, "wake")
    assert "call Ben first" in _run(tmp_path, "status")
