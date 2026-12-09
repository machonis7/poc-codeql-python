#!/usr/bin/env bash
set -euo pipefail

# Intentional ShellCheck defects (SC2155, SC2034, SC2154, SC2046)
export RELEASE_TAG=$(date +%Y%m%d)
UNUSED_ENV="prod"

echo "Deploying build to ${MISSING_CLUSTER_URL}"
for pkg in $(ls /tmp); do
  echo "${pkg}"
done
