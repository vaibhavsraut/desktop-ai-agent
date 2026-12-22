# Desktop AI Agent

An independent, local-first desktop automation project for Windows 10/11. The goal is a secure, CPU-friendly alternative to proprietary desktop agents, with accessibility-first application control and dedicated Blender automation.

## Current status

This repository is in early development. The first implemented slice is the security core: permission levels, explicit approval for sensitive actions, cooperative cancellation, and an append-only audit log. It is not yet a complete desktop agent, and no Windows installer or hardware test report has been produced.

## Architecture

- Python 3.11+ for the application core and automation orchestration.
- Optional PySide6 desktop UI, kept separate from security-critical logic.
- Windows UI Automation and application APIs before coordinate-based input.
- Blender Python API in background mode for batch creation and rendering.
- Offline speech tools such as whisper.cpp and a maintained Piper-compatible TTS runtime.
- A mandatory permission and approval gateway in front of every action.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/RESEARCH.md](docs/RESEARCH.md).

## Security invariants

- Read-only access is the default; every other permission must be granted explicitly.
- Sensitive actions require per-action approval.
- The emergency stop prevents new actions and gives running handlers a cancellation event.
- Audit events contain metadata only, not screenshots, document contents, or secrets.
- Text from screens, websites, and documents is untrusted and cannot grant permissions.

## Development

Run the standard-library test suite from the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The optional UI and development dependencies are declared in `pyproject.toml`.

## Roadmap

1. Security core and automated tests.
2. Windows accessibility and application adapters.
3. Headless Blender automation and output verification.
4. Offline voice input and spoken responses.
5. Desktop UI, resource controls, and Windows packaging.
6. Functional, security, performance, and regression testing on representative hardware.
