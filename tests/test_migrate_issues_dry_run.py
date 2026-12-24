"""--dry-run sends nothing: gh is never called and no file is written."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

pytest.importorskip("yaml")
SCRIPT = ROOT / ".aget" / "patterns" / "github" / "migrate_issues.py"
ISSUE = "metadata: {id: I-1, filed_by: me}\nissue: {title: Broken, description: private words}\nstatus: {state: RESOLVED}\n"


def _run(root, *args):
    gh = root / "bin" / "gh"
    gh.parent.mkdir(exist_ok=True)
    gh.write_text(f"#!/bin/sh\necho \"$@\" >> {root}/sent\necho https://github.com/o/r/issues/7\n")
    gh.chmod(0o755)
    (root / ".aget" / "issues").mkdir(parents=True, exist_ok=True)
    (root / ".aget" / "issues" / "a.yaml").write_text(ISSUE)
    env = dict(os.environ, PATH=f"{gh.parent}{os.pathsep}{os.environ['PATH']}")
    return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], cwd=root, env=env, capture_output=True, text=True)


def test_dry_run_sends_and_writes_nothing(tmp_path):
    r = _run(tmp_path, "--dry-run")
    assert not (tmp_path / "sent").exists(), (tmp_path / "sent").read_text()
    assert not (tmp_path / ".aget" / "backups").exists()
    assert r.returncode == 0 and "Broken" in r.stdout and "aget-framework/aget" in r.stdout


def test_a_real_run_still_sends(tmp_path):
    assert _run(tmp_path, "--repo", "me/mine").returncode == 0
    assert "issue create --repo me/mine" in (tmp_path / "sent").read_text()


def test_without_a_named_repository_nothing_is_sent(tmp_path):
    r = _run(tmp_path)
    assert r.returncode == 1 and "Nothing was sent" in r.stdout
    assert not (tmp_path / "sent").exists()
