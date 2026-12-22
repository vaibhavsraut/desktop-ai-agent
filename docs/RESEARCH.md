# Open-source research

Research date: 2026-12-22. Projects were reviewed for architecture, maintenance signals, platform support, and licensing. No third-party code has been incorporated yet.

| Project | License | Relevant strengths | Decision |
| --- | --- | --- | --- |
| [saadkamal/opensky](https://github.com/saadkamal/opensky) | MIT | Active cross-platform desktop agent, Windows installers, local voice, approval flows | Useful UX and security reference; build independently |
| [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | Apache-2.0 | Accessibility-tree snapshots, snapshot-scoped refs, post-action verification | Strong reference for accessibility-first adapters |
| [trycua/cua](https://github.com/trycua/cua) | MIT for Cua Driver; separate terms for other components | Cross-platform GUI automation and verification workflows | Evaluate only the driver design; avoid unrelated components |
| [andykr1k/OpenComputer](https://github.com/andykr1k/OpenComputer) | MIT | Local-first computer-use loop and coordinate validation | Useful security reference; smaller adoption base |
| [sandraschi/blender-mcp](https://github.com/sandraschi/blender-mcp) | MIT | Headless Blender subprocesses, optional live bridge, separate Blender installation | Reference for the Blender adapter; do not bundle Blender |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | GPL-3.0 | Established Blender MCP plugin | Not selected for direct incorporation into an MIT-licensed project |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | CPU-oriented offline speech recognition | Candidate for the voice adapter |
| [rhasspy/piper](https://github.com/rhasspy/piper) | MIT | Local neural text to speech | Archived; evaluate a maintained successor before adoption |

## Selected direction

Use an independent Python application core with optional PySide6 UI. Keep platform automation behind adapters, prefer Windows UI Automation and application APIs, and run Blender through its Python API in background mode. Use offline CPU speech components behind a replaceable voice interface.

Licensing and maintenance must be rechecked before adding any dependency. Paid model services are optional at most; they are not required by the core application.
