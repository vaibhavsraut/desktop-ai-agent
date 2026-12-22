from __future__ import annotations

import json
import threading
from datetime import datetime, timezone
from pathlib import Path

from .permissions import PermissionLevel


class AuditLog:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self._lock = threading.Lock()

    def record(
        self,
        event: str,
        *,
        action_id: str,
        permission: PermissionLevel,
        approved: bool,
        error_type: str | None = None,
    ) -> None:
        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event": event,
            "action_id": action_id,
            "permission": permission.value,
            "approved": approved,
        }
        if error_type is not None:
            entry["error_type"] = error_type
        line = json.dumps(entry, sort_keys=True)
        with self._lock:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as stream:
                stream.write(line + "\n")
