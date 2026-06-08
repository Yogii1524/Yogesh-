"""Typed ClickUp client. All ClickUp API access MUST go through this module (ADR-0001)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TaskRef:
    id: str
    url: str


class ClickUpClient:
    """Stub. Real HTTP wiring lands in Track A (Plan 2)."""

    def create_task(self, list_id: str, name: str, description: str) -> TaskRef:
        raise NotImplementedError("Implemented in Track A")

    def add_comment(self, task_id: str, text: str) -> None:
        raise NotImplementedError("Implemented in Track A")
