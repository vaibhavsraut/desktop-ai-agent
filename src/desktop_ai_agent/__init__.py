"""Security-focused desktop automation core."""

from .controller import Action, AgentController, AgentStopped, ApprovalRequired
from .permissions import PermissionLevel, PermissionManager, PermissionDenied

__all__ = [
    "Action",
    "AgentController",
    "AgentStopped",
    "ApprovalRequired",
    "PermissionDenied",
    "PermissionLevel",
    "PermissionManager",
]
