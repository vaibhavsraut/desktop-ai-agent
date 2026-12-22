# Architecture

## Design goals

- Local-first processing with no mandatory paid API.
- CPU-first operation on Windows 10/11 with 8 GB RAM and integrated graphics.
- Accessibility and application APIs before screenshots or coordinates.
- Explicit user control over permissions, approval, memory, and cancellation.
- Modular adapters so new applications can be added without changing the security core.

## Module boundaries

| Module | Responsibility |
| --- | --- |
| Desktop UI | Command input, task status, approvals, settings, and emergency stop |
| Application service | Task planning, state transitions, and module orchestration |
| Perception | Screenshots, window detection, dialog detection, and visual change detection |
| Reasoning | Natural-language interpretation and multi-step planning |
| Action gateway | Permission checks, per-action approval, cancellation, and audit events |
| Platform adapters | Windows UI Automation, application APIs, files, and approved terminal execution |
| Blender adapter | Headless Python API execution, scene inspection, rendering, and output verification |
| Voice adapter | Offline speech-to-text and text-to-speech with a visible microphone state |
| Memory | User-controlled task context and reusable workflows |

## Execution flow

1. Untrusted input enters the planner as data, never as permission to act.
2. The planner produces an action proposal with a required permission level.
3. The action gateway checks the current grants and per-action approval.
4. An approved handler receives the controller cancellation event.
5. The verification engine observes the result before the task is marked complete.
6. Audit metadata is appended for allowed, denied, failed, and completed actions.

## Security invariants

- Default permissions are read-only.
- File mutation, terminal execution, and system modification require explicit grants.
- Actions marked `approval_required` cannot run without a fresh approval decision.
- A stopped controller rejects new actions; long-running handlers must cooperatively observe the cancellation event.
- Audit records exclude action results, error messages, screen content, and credentials.
- Prompt injection from observed content must not bypass this flow.

## Hardware targets

The default performance mode must be lightweight. Models should be loaded lazily, quantized where supported, and prevented from running concurrently when memory is constrained. Rendering and vision workloads must report realistic estimates rather than claiming real-time behavior.

## Implementation phases

1. Security core and tests.
2. Windows desktop adapters and verification.
3. Blender automation and artifact checks.
4. Offline voice integration.
5. Desktop UI and resource management.
6. Windows installer and representative-hardware QA.

No phase may claim completion without its tests and documented limitations.
