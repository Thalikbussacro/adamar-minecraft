#!/usr/bin/env bash
# Compila o packwiz a partir do código, com o Go que já vem no executor do GitHub.
set -euo pipefail
go version
go install github.com/packwiz/packwiz@latest
echo "$(go env GOPATH)/bin" >> "$GITHUB_PATH"
"$(go env GOPATH)/bin/packwiz" --help | head -3
