# Windows packaging and QA plan

## Packaging approach

- Build on Windows 11 x64 with PyInstaller and Inno Setup.
- Bundle the application and required Python runtime; do not require manual Python setup.
- Keep Blender as a separately installed, user-configured dependency.
- Download large models through an in-app flow with checksum verification.
- Do not claim a trusted installer until it is code-signed; an unsigned build may trigger SmartScreen.

## Representative hardware target

- Windows 10 and Windows 11, 64-bit.
- 8 GB RAM.
- Integrated Intel graphics; no dedicated GPU required.
- Lightweight mode must be the default.

## Required test matrix

| Area | Required checks |
| --- | --- |
| Functional | Text commands, application launch, UI interaction, file operations, multi-step tasks, verification, and recovery |
| Blender | Scene creation, materials, rigging, animation, rendering, export, and output-file validation |
| Voice | Offline transcription, command recognition, spoken responses, microphone indicator, and stop control |
| Security | Permission bypass attempts, untrusted screen/document instructions, destructive-action approval, and audit logging |
| Performance | RAM and CPU use, startup latency, voice latency, long-running tasks, and operation alongside Blender |
| Regression | Every fixed bug receives a regression test before release |

## Current limitations

No installer has been built and no Windows hardware testing has been performed in this environment. The current security-core tests run on the development sandbox only and do not validate Windows desktop control, Blender output, voice quality, or installer behavior.
