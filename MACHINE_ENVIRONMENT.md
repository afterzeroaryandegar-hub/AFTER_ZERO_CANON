# Development Machine Baseline

> **Current workflow clarification (2027-01-01):** The OpenCode installation/configuration details below are a dated historical tooling snapshot, not the active project orchestration plan. The current operating direction is to use Agency Agents as the organizing method with ChatGPT directing the work and prioritize free tooling accessible through GitHub and Termux. Do not resume the OpenCode setup detour or treat the listed model catalog as an active dependency without explicit user approval. Hardware/tool paths and installed versions below remain point-in-time observations from 2026-12-27 and must be re-verified before operational use.

Last verified: 2026-12-27
Purpose: record the user's current Windows development-machine constraints for AFTER ZERO tooling and performance planning. This is an environment note, not a game-runtime specification.

## Confirmed hardware and operating system

| Item | Verified value |
|---|---|
| OS | Microsoft Windows 10 Pro, version 10.0.19044, 64-bit |
| CPU | Intel Core i3-1005G1 @ 1.20GHz |
| CPU cores / logical processors | 2 / 4 |
| Installed RAM | 4,066,164,736 bytes (approximately 3.79 GiB) |
| GPU | Intel(R) UHD Graphics |
| C: capacity | 255,364,472,832 bytes |
| C: free space at verification | 166,388,219,904 bytes (approximately 154.9 GiB) |

## Development tools and verified paths

| Tool | Status / path |
|---|---|
| Python | 3.11; executable: `C:\Users\amoon\AppData\Local\Programs\Python\Python311\python.exe` |
| Python launcher | `C:\Windows\py.exe` |
| Node.js | v24; executable: `C:\Users\amoon\AppData\Local\Programs\node-v24.24.0\node.exe` |
| npm | command resolved at `C:\Users\amoon\AppData\Local\Programs\node-v24.24.0\npm.ps1` |
| OpenCode | v2.6.7; executable: `C:\Users\amoon\.opencode\bin\opencode.exe` |
| VS Code | command resolved at `C:\Users\amoon\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd`; installation status not independently confirmed |
| Git | Windows uninstall registry reports install root `D:\AFTER_ZERO_TOOLS\Git\`; executable path not yet located; `git` is not currently resolved in PowerShell PATH |
| GitHub Desktop | shortcut found at `C:\Users\amoon\Desktop\GitHub Desktop.lnk`; application record reports `C:\Users\amoon\AppData\Local\GitHubDesktop` |
| Godot | User reports the application/shortcut is on the desktop, but automated shortcut search did not find a Godot-named `.lnk`; executable path not verified and Godot is not resolved in PATH |

## OpenCode configuration status (2026-12-27)

- OpenCode v2.6.7 is installed; its executable is preserved at the path above.
- The user reset OpenCode application data/configuration while preserving the executable.
- `opencode auth list` reported no authenticated integrations; `opencode mcp list` reported no configured MCP servers.
- `opencode models` displayed the following free catalog entries. These are catalog entries, not evidence of locally installed models or active authentication:
  - `opencode/big-pickle`
  - `opencode/deepseek-v4.1-flash-free`
  - `opencode/flint-v1.1-free`
  - `opencode/hy4-flash-free`
  - `opencode/iceman-free`
  - `opencode/mimo-v2.6-flash-free`
  - `opencode/muse-ember-1.1-free`
  - `opencode/nemotron-3.5-lightning-free`
  - `opencode/nemotron-3.5-super-vl-free`
  - `opencode/subq-savant-1.4-free`
- User requested that these ten catalog entries be hidden from model selection. This is a local tooling configuration request, not a game/product decision. A per-model `disabled: true` configuration was created at `C:\Users\amoon\.config\opencode\opencode.json`, JSON validation passed, and the OpenCode background service restarted successfully. Immediately afterward, `opencode models` returned an empty catalog. This confirms the previously listed ten entries are no longer visible; it does not prove that other providers/models are configured or available. No model provider or paid subscription has been selected.
- No model provider or paid subscription has been selected. Do not assume OpenCode calls are free or that a free model will remain available.

## Planning constraints

- Prefer lightweight tools and workflows; do not assume local LLM inference is practical on this hardware.
- Keep game performance targets subject to actual profiling on this machine.
- Do not reinstall Git, Godot, or other tools merely because their commands are absent from PATH. First locate and verify the existing executable.
- This file records a point-in-time machine baseline. Update it only after a verified system change.

## Privacy and scope

This is a private repository. The paths above are recorded because the project owner explicitly requested the machine details and known paths to be documented. Do not copy this file into public repositories.
