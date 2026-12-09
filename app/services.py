"""Service layer helpers."""

import subprocess


def run_backup(target: str) -> int:
    command = f"tar -czf /tmp/backup.tgz {target}"
    return subprocess.run(command, shell=True, check=False).returncode
