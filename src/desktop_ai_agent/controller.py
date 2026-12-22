from __future__ import annotations

import threading
from dataclasses import dataclass
from typing import Callable, Generic, TypeVar

from .audit import AuditLog
from .permissions import PermissionLevel, PermissionManager, PermissionDenied

T = TypeVar("T")


class ApprovalRequired(PermissionError):
    def __init__(self, action_id: str) -> None:
        self.action_id = action_id
        super().__init__(f"Explicit approval required: {action_id}")


class AgentStopped(RuntimeError):
    pass


@dataclass(frozen=True)
class Action(Generic[T]):
    action_id: str
    permission: PermissionLevel
    handler: Callable[[threading.Event], T]
    approval_required: bool = False
    description: str = ""


class AgentController:
    def __init__(self, permissions: PermissionManager, audit: AuditLog) -> None:
        self.permissions = permissions
        self.audit = audit
        self._stop_event = threading.Event()

    @property
    def is_stopped(self) -> bool:
        return self._stop_event.is_set()

    def stop(self) -> None:
        self._stop_event.set()

    def resume(self) -> None:
        self._stop_event.clear()

    def execute(self, action: Action[T], *, approved: bool = False) -> T:
        if self.is_stopped:
            raise AgentStopped("The agent is stopped")

        try:
            self.permissions.require(action.permission)
            if action.approval_required and not approved:
                raise ApprovalRequired(action.action_id)
        except (PermissionDenied, ApprovalRequired) as error:
            self.audit.record(
                "denied",
                action_id=action.action_id,
                permission=action.permission,
                approved=approved,
                error_type=type(error).__name__,
            )
            raise

        self.audit.record(
            "started",
            action_id=action.action_id,
            permission=action.permission,
            approved=approved,
        )
        try:
            result = action.handler(self._stop_event)
        except Exception as error:
            self.audit.record(
                "failed",
                action_id=action.action_id,
                permission=action.permission,
                approved=approved,
                error_type=type(error).__name__,
            )
            raise

        self.audit.record(
            "completed",
            action_id=action.action_id,
            permission=action.permission,
            approved=approved,
        )
        return result
