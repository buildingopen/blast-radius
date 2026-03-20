#!/usr/bin/env bash
# Install blast-radius
# Usage: curl -fsSL https://raw.githubusercontent.com/buildingopen/blast-radius/main/install.sh | bash
set -euo pipefail

REPO="https://raw.githubusercontent.com/buildingopen/blast-radius/main/blast-radius"

# Find a writable bin directory in PATH
for dir in /usr/local/bin "$HOME/.local/bin" "$HOME/bin"; do
  if [[ -d "$dir" ]] && [[ -w "$dir" ]]; then
    BIN_DIR="$dir"
    break
  fi
done

# Create ~/.local/bin if nothing else works
if [[ -z "${BIN_DIR:-}" ]]; then
  BIN_DIR="$HOME/.local/bin"
  mkdir -p "$BIN_DIR"
  echo "Created $BIN_DIR (add to PATH if not already: export PATH=\"\$HOME/.local/bin:\$PATH\")"
fi

curl -fsSL "$REPO" -o "$BIN_DIR/blast-radius"
chmod +x "$BIN_DIR/blast-radius"
echo "Installed blast-radius to $BIN_DIR/blast-radius"
"$BIN_DIR/blast-radius" --version
