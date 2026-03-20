---
name: blast-radius
description: >
  Find all files affected by current changes before editing or reviewing code.
  Use when: starting a code review, before making changes to understand impact,
  after editing files to check what else might break, user says "blast radius",
  "what's affected", "impact analysis", "what depends on this", or when
  preparing a PR review.
---

# Blast Radius

## When to Use

Before editing, reviewing, or shipping code, run blast-radius to understand the impact of changes.

## Usage

Run from the project root:

```bash
blast-radius [base-branch]    # default: main
blast-radius --json           # machine-readable output
```

## Workflow

1. Run `blast-radius` to see changed files, their dependents, and related tests
2. Read the affected files before making changes (Read First, Code Later)
3. After making changes, run again to verify no new files are affected
4. Ensure test files cover the blast radius before shipping

## Output

- **Changed files**: files modified vs the base branch
- **Affected files**: files that import from changed files (direct dependents)
- **Test files**: test files matching changed file names

## Integration

The JSON output (`--json`) returns `{changed: [], affected: [], tests: [], summary: ""}` for programmatic use.
