"""
Floom wrapper for blast-radius.

Accepts a public GitHub repository URL, clones it, and runs the blast-radius
bash script against the given base branch to find all files affected by
changes on the current branch.
"""

import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from floom import app, save_artifact

REPO_ROOT = Path(__file__).parent
SCRIPT = REPO_ROOT / "blast-radius"


def _run(cmd, cwd=None, timeout=120):
    return subprocess.run(
        cmd,
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=timeout,
    )


@app.action
def analyze(repo_url: str, base_branch: str = "main", head_ref: str = "HEAD") -> dict:
    """
    Clone a public GitHub repo and report the blast radius of head_ref vs base_branch.

    repo_url: HTTPS clone URL (e.g. https://github.com/owner/repo)
    base_branch: branch to diff against (default: main)
    head_ref: ref to check out before running (default: HEAD from default branch)
    """
    if not repo_url.startswith(("https://github.com/", "https://gitlab.com/", "git@")):
        return {
            "error": "repo_url must be a public https git URL",
            "changed": [],
            "affected": [],
            "tests": [],
        }

    tmp = tempfile.mkdtemp(prefix="blast-radius-")
    try:
        clone = _run(
            ["git", "clone", "--quiet", "--no-tags", repo_url, tmp],
            timeout=120,
        )
        if clone.returncode != 0:
            return {
                "error": f"git clone failed: {clone.stderr.strip()[:400]}",
                "changed": [],
                "affected": [],
                "tests": [],
            }

        # Make sure the base branch is fetched (it might be default already).
        _run(["git", "fetch", "--quiet", "origin", base_branch], cwd=tmp, timeout=60)

        # Optionally check out a specific head ref so the diff is meaningful.
        if head_ref and head_ref != "HEAD":
            co = _run(["git", "checkout", "--quiet", head_ref], cwd=tmp, timeout=30)
            if co.returncode != 0:
                return {
                    "error": f"checkout {head_ref} failed: {co.stderr.strip()[:400]}",
                    "changed": [],
                    "affected": [],
                    "tests": [],
                }

        # Run blast-radius with JSON output.
        result = _run(
            ["bash", str(SCRIPT), base_branch, "--json"],
            cwd=tmp,
            timeout=180,
        )

        if result.returncode != 0:
            # Fall back to non-JSON output so users see the error text.
            plain = _run(["bash", str(SCRIPT), base_branch], cwd=tmp, timeout=180)
            return {
                "error": (result.stderr or plain.stderr or "").strip()[:800],
                "report": (plain.stdout or result.stdout or "").strip()[:4000],
                "changed": [],
                "affected": [],
                "tests": [],
            }

        try:
            data = json.loads(result.stdout or "{}")
        except json.JSONDecodeError:
            return {
                "error": "blast-radius produced non-JSON output",
                "report": result.stdout[:4000],
                "changed": [],
                "affected": [],
                "tests": [],
            }

        save_artifact("blast-radius.json", json.dumps(data, indent=2))

        return {
            "summary": data.get("summary", ""),
            "changed": data.get("changed", []),
            "affected": data.get("affected", []),
            "tests": data.get("tests", []),
        }
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
