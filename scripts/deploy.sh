#!/usr/bin/env bash
set -euo pipefail

ENVIRONMENT="${1:-staging}"
echo "Preparing deployment check for environment: ${ENVIRONMENT}"
python3 -m unittest discover -s tests -v
