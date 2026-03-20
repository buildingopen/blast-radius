# blast-radius

Find all files affected by your changes. One bash script, zero dependencies.

```
$ blast-radius main

Changed files (3):
  src/auth/login.ts
  src/auth/session.ts
  src/api/middleware.ts

Affected files (7 dependents):
  src/pages/dashboard.tsx
  src/pages/settings.tsx
  src/api/routes/user.ts
  src/api/routes/admin.ts
  src/hooks/useAuth.ts
  src/components/ProtectedRoute.tsx
  src/utils/fetchWithAuth.ts

Test files (2):
  src/auth/login.test.ts
  src/auth/session.test.ts
```

## Install

```bash
# Download
mkdir -p ~/.local/bin
curl -o ~/.local/bin/blast-radius https://raw.githubusercontent.com/buildingopen/blast-radius/main/blast-radius
chmod +x ~/.local/bin/blast-radius

# Make sure ~/.local/bin is in your PATH
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc  # or ~/.zshrc
```

Or clone:

```bash
git clone https://github.com/buildingopen/blast-radius.git
cd blast-radius && ln -s "$(pwd)/blast-radius" ~/.local/bin/blast-radius
```

## Usage

```bash
blast-radius              # diff against main
blast-radius develop      # diff against develop
blast-radius HEAD~5       # last 5 commits
blast-radius --json       # JSON output (requires jq)
blast-radius --help       # show help
```

## How it works

1. `git diff --name-only` finds changed source files vs the base branch
2. `git grep` finds files that import/require/use any changed file
3. `git ls-files | grep` locates matching test files

No graph database, no AST parser, no MCP server. Just git + grep.

## JSON output

```bash
blast-radius --json
```

```json
{
  "changed": ["src/auth/login.ts", "src/auth/session.ts"],
  "affected": ["src/pages/dashboard.tsx", "src/hooks/useAuth.ts"],
  "tests": ["src/auth/login.test.ts"],
  "summary": "2 changed, 2 affected, 1 test files"
}
```

## Claude Code skill

Copy `.claude/skills/blast-radius/` into your project. Claude will run `blast-radius` automatically before code reviews and edits.

## Import patterns detected

| Language | Pattern |
|----------|---------|
| TypeScript/JavaScript | `import ... from '...'`, `require('...')` |
| Python | `from module import ...` |
| Go | `import "path/to/pkg"` |
| Rust | `use crate::module` |
| C/C++ | `#include <file>`, `#include "file"` |
| Ruby, Java, Kotlin, Swift, PHP, C# | `import`/`require` variants |

## Test file patterns detected

- `*.test.*`, `*.spec.*` (Jest, Vitest, Mocha)
- `test_*.*`, `*_test.*` (pytest, Go)
- `__tests__/*`, `tests/*` directories

## Limitations

- **Filename-based matching**: changing `auth.ts` finds files importing "auth", which may include false positives if "auth" appears in unrelated import paths. This is a tradeoff for simplicity.
- **Direct dependents only**: finds first-degree importers, not transitive dependencies.
- **Large diffs (>30 files)**: skips dependent analysis (blast radius is effectively the whole project).

## Requirements

- `git` (the only hard dependency)
- `jq` (only for `--json` output)

## License

MIT
