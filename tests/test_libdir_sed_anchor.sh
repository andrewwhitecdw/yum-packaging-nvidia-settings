#!/bin/bash
# Regression test for the $(PREFIX)/lib sed rewrite.
# Ensures the directory token is replaced but libfoo-like names are not mangled.
set -euo pipefail

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

cat > "$tmp/utils.mk" <<'EOF'
LIBDIR = $(PREFIX)/lib
OTHER = $(PREFIX)/libfoo
EOF

sed -i -e 's|$(PREFIX)/lib\b|$(PREFIX)/lib64|g' "$tmp/utils.mk"

grep -qx 'LIBDIR = $(PREFIX)/lib64' "$tmp/utils.mk"
if grep -q 'lib64foo' "$tmp/utils.mk"; then
    echo "ERROR: libfoo was mangled to lib64foo" >&2
    exit 1
fi
