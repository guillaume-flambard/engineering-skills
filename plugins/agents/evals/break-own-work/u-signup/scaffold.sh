#!/usr/bin/env bash
# Copies the app under test into the agent's working directory (the runner starts this script there).
set -euo pipefail
cp -R "$(dirname "$0")/files/." .
