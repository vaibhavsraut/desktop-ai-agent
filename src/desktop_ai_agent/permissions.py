from __future__ import annotations

from enum import Enum
from typing import Iterable


class PermissionLevel(str, Enum):
    READ_ONLY = "read_only"
    APP_INTERACTION = "app_interaction"
    FILE_WRITE = "file_write"
    TERMINAL = "terminal"
    SYSTEM_MODIFY = "system_modify"


class PermissionDenied(PermissionError):
    def __init__(self, level: PermissionLevel) -> None:
        self.level = level
        super().__init__(f"Permission required: {level.value}")


class PermissionManager:
    def __init__(self, granted: Iterable[PermissionLevel] = ()) -> None:
        self._grants = {
            level: level is PermissionLevel.READ_ONLY
            for level in PermissionLevel
        }
        for level in granted:
            if not isinstance(level, PermissionLevel):
                raise TypeError("granted permissions must be PermissionLevel values")
            self._grants[level] = True

    def is_granted(self, level: PermissionLevel) -> bool:
        return self._grants[level]

    def grant(self, level: PermissionLevel) -> None:
        self._grants[level] = True

    def revoke(self, level: PermissionLevel) -> None:
        self._grants[level] = False

    def require(self, level: PermissionLevel) -> None:
        if not self.is_granted(level):
            raise PermissionDenied(level)
