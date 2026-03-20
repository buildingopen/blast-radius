# blast-radius

Find all files affected by your changes. ~75 lines of bash instead of a 200MB graph database.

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

## What it does

1. `git diff --name-only` to find changed source files
2. `grep` to find files that import from changed files
3. `find` to locate matching test files

That's it. No graph database, no Tree-sitter, no MCP server, no 200MB dependency. Just grep.

## Why

Tools like [code-review-graph](https://github.com/tirth8205/code-review-graph) build elaborate knowledge graphs with Tree-sitter parsing, SQLite storage, and NetworkX traversal. They claim 6.8-49x token reduction. But:

- The benchmarks compare against reading entire monorepos (nobody does that)
- Cross-file call resolution doesn't work (bare function names, no type inference)
- The plugin is currently broken on install (invalid hook events)
- The dependency is 200MB+ (tree-sitter-language-pack)

This script gives you 90% of the value in ~75 lines of bash: **"what files are affected by my changes?"**

For Claude Code, this is the only question that matters. Claude already knows how to read code. It just needs to know *which* files to read.

## Install

```bash
curl -o ~/.local/bin/blast-radius https://raw.githubusercontent.com/federicodeponte/blast-radius/main/blast-radius
chmod +x ~/.local/bin/blast-radius
```

Or clone and symlink:

```bash
git clone https://github.com/federicodeponte/blast-radius.git
ln -s "$(pwd)/blast-radius/blast-radius" ~/.local/bin/blast-radius
```

## Claude Code Skill

Copy `.claude/skills/blast-radius/` into your project's `.claude/skills/` directory. Claude will use it automatically when reviewing or editing code.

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

## Languages

Works with any language that uses import/require/from statements: TypeScript, JavaScript, Python, Go, Rust, Ruby, Java, Kotlin, Swift, PHP, C#, C/C++.

## License

MIT
