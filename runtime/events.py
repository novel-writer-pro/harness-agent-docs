from __future__ import annotations

from runtime.models import RunEvent


class EventEmitter:
    def __init__(self) -> None:
        self._events: list[RunEvent] = []

    def emit(self, event: RunEvent) -> None:
        self._events.append(event)

    def list_for_run(self, run_id: str) -> list[RunEvent]:
        return [event for event in self._events if event.run_id == run_id]
