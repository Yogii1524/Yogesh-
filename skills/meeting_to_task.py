"""Synthesis skill: transcript -> structured minutes + task payload.

Persists via the typed clickup client, never raw HTTP (ADR-0001).
"""

from __future__ import annotations

from clickup.client import ClickUpClient, TaskRef


def meeting_to_task(client: ClickUpClient, list_id: str, minutes: str) -> TaskRef:
    """Stub. Real synthesis lands in Track A (Plan 2)."""
    raise NotImplementedError("Implemented in Track A")
