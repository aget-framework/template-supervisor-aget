#!/usr/bin/env python3
"""
Commit Verification Pattern for AGET Sessions

CRITICAL REQUIREMENT: Never claim success without verification
"""

import re
import subprocess
import sys
from enum import Enum
from typing import Optional, Tuple

# The same block stands in every session script, because each one also has to work when it is copied alone
KEY_FILE = re.compile(r'(^|/)([^/]*\.env(\.[^/]*)?|\.env[^/]*|[^/]*\.pem|credentials\.json|\.netrc|id_(rsa|dsa|ecdsa|ed25519))(/|$)', re.I)
# What the session scripts write themselves: no reason to warn anybody
OWN_FILES = ['**/.session_state.json', '**/.session_state.backup', '**/.session_config.json', '**/.aget/.wind_down*']
# Notes, written by the scripts or by the person: always named, but no warning
NOTE_FILE = re.compile(r'(^|/)(SESSION_NOTES/(.*/)?|sessions/)session_[^/]*\.md$', re.I)


def git(*args, cwd=None):
    """Exit code and output of one git call; a file name may hold any character"""
    try:
        r = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True, errors='replace', timeout=60)
    except (OSError, subprocess.SubprocessError):
        return 1, ''
    return r.returncode, r.stdout


def staged_files(cwd=None):
    """Names of the staged files, or None when git cannot tell"""
    code, out = git('diff', '--cached', '--name-only', '--no-renames', '-z', cwd=cwd)
    return None if code else out.split('\0')[:-1]


def is_key_file(name):
    """A file that by its name holds a password or a private key"""
    return bool(KEY_FILE.search(name)) and not name.lower().endswith(('.example', '.sample', '.template'))


def short_list(names):
    """At most twenty names, and how many more there are"""
    return ', '.join(names[:20]) + (f" and {len(names) - 20} more" if len(names) > 20 else '')


def say_left_behind(cwd=None):
    """Name the person's changes that are in no commit. True when there are any, None when they are only session notes."""
    where = ['--', ':(top)', *[f':(top,exclude,glob){p}' for p in OWN_FILES]]
    code, out = git('status', '--porcelain', '-z', '--no-renames', *where, cwd=cwd)
    if code:
        print("⚠ Cannot read which files are not committed; run git status")
        return True
    # git names a new folder as one entry; look inside, so that a key file in it is named too
    new = git('ls-files', '-z', '--others', '--exclude-standard', '--full-name', *where, cwd=cwd)[1].split('\0')
    top = git('rev-parse', '--show-prefix', cwd=cwd)[1].strip() and ':/'
    keys, notes, others = [], [], []
    for name in [row[3:] for row in out.split('\0') if row]:
        inside = [f for f in new if f and f.startswith(name)] if name.endswith('/') else []
        inside = inside or [name]
        keys += [f for f in inside if is_key_file(f)]
        rest = [f for f in inside if not is_key_file(f)]
        if rest and all(NOTE_FILE.search(f) for f in rest):
            notes += rest
        elif rest:
            others.append(top + name)
    if others:
        print(f"⚠ Not committed, only on this disk: {short_list(others)}")
        print("  To commit: git add <file>, then run this again")
    if keys:
        print(f"⚠ Not committed, and best kept out of Git: {short_list(keys)}")
    if notes:
        print(f"  Session notes, not committed: {short_list(notes)}")
    return True if others or keys else None if notes else False


class OutputLevel(Enum):
    CRITICAL = 0  # Cannot be silenced, exits non-zero
    ERROR = 1     # Operation failed
    WARNING = 2   # Needs attention
    SUCCESS = 3   # Verified success
    INFO = 4      # Status update
    DEBUG = 5     # Verbose details

def run_command(cmd: str) -> Tuple[bool, str, str]:
    """Run command and return (success, stdout, stderr)"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        return (result.returncode == 0, result.stdout, result.stderr)
    except subprocess.TimeoutExpired:
        return (False, "", "Command timed out after 30 seconds")
    except Exception as e:
        return (False, "", str(e))

def verify_commit() -> Tuple[bool, Optional[str], Optional[str]]:
    """
    Verify that commit succeeded and return commit SHA
    Returns: (success, commit_sha, error_message)
    """
    # Check that everything staged was committed; files the person did not stage are theirs
    success, stdout, stderr = run_command("git diff --cached --name-only")
    if not success:
        return (False, None, f"Cannot check git status: {stderr}")

    if stdout.strip():
        # There are staged changes left
        uncommitted = len(stdout.strip().split('\n'))
        return (False, None, f"{uncommitted} staged changes remain")

    # Get the last commit SHA
    success, stdout, stderr = run_command("git rev-parse --short HEAD")
    if not success:
        return (False, None, f"Cannot get commit SHA: {stderr}")

    commit_sha = stdout.strip()

    # Verify commit exists
    success, stdout, stderr = run_command(f"git cat-file -t {commit_sha}")
    if not success or stdout.strip() != "commit":
        return (False, None, f"Commit {commit_sha} verification failed")

    return (True, commit_sha, None)

def safe_commit(message: str) -> bool:
    """
    Perform a safe commit with verification
    Returns True only if commit succeeded and was verified
    """
    print(f"{OutputLevel.INFO.name}: Committing changes...")

    # Only what the person staged; never add a file for them
    # Check what we're about to commit
    success, stdout, stderr = run_command("git diff --staged --stat")
    if not success:
        print(f"⚠️ {OutputLevel.WARNING.name}: Cannot preview changes")
    elif not stdout.strip():
        left = say_left_behind()
        if left:
            print(f"{OutputLevel.WARNING.name}: Nothing committed: no files are staged")
            return False
        if left is None:
            return True
        print(f"{OutputLevel.INFO.name}: No changes to commit")
        return True
    else:
        # Show brief summary
        lines = stdout.strip().split('\n')
        if len(lines) > 10:
            print(f"{OutputLevel.INFO.name}: Staging {len(lines)-1} files...")
        else:
            print(f"{OutputLevel.INFO.name}: Changes to commit:")
            for line in lines[:-1]:  # Skip summary line
                print(f"   {line}")

    # Perform the commit
    # Use heredoc style to handle complex commit messages
    commit_cmd = f'''git commit -m "{message}"'''
    success, stdout, stderr = run_command(commit_cmd)

    if not success:
        print(f"🚨 {OutputLevel.CRITICAL.name}: Commit FAILED")
        print(f"   Error: {stderr or 'Unknown error'}")
        print(f"   Your work is NOT saved to git history")

        # Check for common issues
        if "nothing to commit" in stderr or "nothing to commit" in stdout:
            print(f"   Issue: No staged changes")
            print(f"   Note: Working directory may be clean")
            return True  # Not really a failure
        elif "Please tell me who you are" in stderr:
            print(f"   Issue: Git identity not configured")
            print(f"   Fix: Run 'git config user.email' and 'git config user.name'")
        elif "hook" in stderr.lower():
            print(f"   Issue: Git hook prevented commit")
            print(f"   Fix: Check .git/hooks/ or run with --no-verify")
        else:
            print(f"   Fix: Review error and run 'git commit' manually")

        # Show uncommitted changes count
        success2, stdout2, _ = run_command("git status --porcelain")
        if success2 and stdout2:
            count = len(stdout2.strip().split('\n'))
            print(f"   Uncommitted changes: {count} files")

        return False

    # Verify the commit succeeded
    verified, commit_sha, error = verify_commit()

    if not verified:
        print(f"🚨 {OutputLevel.CRITICAL.name}: Commit verification FAILED")
        print(f"   Error: {error}")
        print(f"   Your commit may not have been saved properly")
        return False

    # Success - commit verified
    print(f"✅ {OutputLevel.SUCCESS.name}: Commit successful")
    print(f"   Commit: {commit_sha}")
    print(f"   Message: {message[:50]}...")
    say_left_behind()

    return True

def main():
    """Example usage"""
    import sys

    message = sys.argv[1] if len(sys.argv) > 1 else "chore: Save work"

    if safe_commit(message):
        print("✅ Done: nothing that was staged is left uncommitted")
        sys.exit(0)
    else:
        print("🚨 FAILED to save work - manual intervention required")
        sys.exit(1)

if __name__ == "__main__":
    main()