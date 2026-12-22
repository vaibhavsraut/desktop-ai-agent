import json
import tempfile
import unittest
from pathlib import Path

from desktop_ai_agent.audit import AuditLog
from desktop_ai_agent.controller import Action, AgentController, AgentStopped, ApprovalRequired
from desktop_ai_agent.permissions import PermissionLevel, PermissionManager, PermissionDenied


class PermissionManagerTests(unittest.TestCase):
    def test_read_only_is_the_only_default_permission(self):
        manager = PermissionManager()

        manager.require(PermissionLevel.READ_ONLY)
        with self.assertRaises(PermissionDenied):
            manager.require(PermissionLevel.TERMINAL)

    def test_permissions_can_be_granted_and_revoked(self):
        manager = PermissionManager()
        manager.grant(PermissionLevel.FILE_WRITE)
        manager.require(PermissionLevel.FILE_WRITE)

        manager.revoke(PermissionLevel.FILE_WRITE)
        with self.assertRaises(PermissionDenied):
            manager.require(PermissionLevel.FILE_WRITE)


class AgentControllerTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.audit_path = Path(self.tempdir.name) / "audit.jsonl"
        self.permissions = PermissionManager()
        self.controller = AgentController(
            self.permissions,
            AuditLog(self.audit_path),
        )

    def tearDown(self):
        self.tempdir.cleanup()

    def events(self):
        if not self.audit_path.exists():
            return []
        return [
            json.loads(line)
            for line in self.audit_path.read_text(encoding="utf-8").splitlines()
        ]

    def test_sensitive_action_requires_approval(self):
        self.permissions.grant(PermissionLevel.FILE_WRITE)
        calls = []
        action = Action(
            "write-file",
            PermissionLevel.FILE_WRITE,
            lambda event: calls.append("ran"),
            approval_required=True,
        )

        with self.assertRaises(ApprovalRequired):
            self.controller.execute(action)

        self.assertEqual(calls, [])
        self.assertEqual(self.events()[-1]["event"], "denied")
        self.assertEqual(self.events()[-1]["error_type"], "ApprovalRequired")

    def test_approved_action_runs_and_is_audited(self):
        self.permissions.grant(PermissionLevel.FILE_WRITE)
        action = Action(
            "write-file",
            PermissionLevel.FILE_WRITE,
            lambda event: "created",
            approval_required=True,
        )

        result = self.controller.execute(action, approved=True)

        self.assertEqual(result, "created")
        self.assertEqual(
            [event["event"] for event in self.events()],
            ["started", "completed"],
        )

    def test_ungranted_terminal_action_is_denied(self):
        action = Action(
            "run-terminal",
            PermissionLevel.TERMINAL,
            lambda event: "ran",
        )

        with self.assertRaises(PermissionDenied):
            self.controller.execute(action, approved=True)

        self.assertEqual(self.events()[-1]["event"], "denied")

    def test_stop_prevents_future_actions(self):
        action = Action(
            "read-screen",
            PermissionLevel.READ_ONLY,
            lambda event: "screen",
        )
        self.controller.stop()

        with self.assertRaises(AgentStopped):
            self.controller.execute(action)

        self.assertEqual(self.events(), [])

    def test_handler_failure_is_audited_without_error_details(self):
        def fail(event):
            raise ValueError("sensitive details")

        action = Action("read-screen", PermissionLevel.READ_ONLY, fail)

        with self.assertRaises(ValueError):
            self.controller.execute(action)

        self.assertEqual(self.events()[-1]["event"], "failed")
        self.assertEqual(self.events()[-1]["error_type"], "ValueError")
        self.assertNotIn("sensitive details", self.audit_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
