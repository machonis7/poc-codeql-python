"""Command-line entry point for archive and session maintenance."""

from __future__ import annotations

import sys

from app import handler
from app.settings import SERVICE_API_TOKEN


def main() -> int:
    # Intentional defect 5: cross-file taint (Opengrep) - argv flows into
    # handler.export_archive(), which runs it through a shell.
    target = sys.argv[1]
    if not SERVICE_API_TOKEN:
        return 2
    return handler.export_archive(target)


if __name__ == "__main__":
    raise SystemExit(main())
