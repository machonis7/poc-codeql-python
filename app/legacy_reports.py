"""Legacy reporting helpers that predate the static analysis gate.

They intentionally contain existing defects ("technical debt") to demonstrate
that the PR gate only reports findings on lines changed by a pull request.
"""

import pickle
import subprocess


def load_report_cache(raw: bytes):
    return pickle.loads(raw)  # existing defect: unsafe deserialization


def archive_reports(folder: str) -> int:
    return subprocess.call("tar czf /tmp/reports.tgz " + folder, shell=True)  # existing defect
