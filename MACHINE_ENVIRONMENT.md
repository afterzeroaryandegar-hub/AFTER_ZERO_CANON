# Development Machine Baseline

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
| OpenCode | command resolved at `C:\Users\amoon\.opencode\bin\opencode.exe` |
| VS Code | command resolved at `C:\Users\amoon\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd`; installation status not independently confirmed |
| Git | Windows uninstall registry reports install root `D:\AFTER_ZERO_TOOLS\Git\`; executable path not yet located; `git` is not currently resolved in PowerShell PATH |
| GitHub Desktop | shortcut found at `C:\Users\amoon\Desktop\GitHub Desktop.lnk`; application record reports `C:\Users\amoon\AppData\Local\GitHubDesktop` |
| Godot | User reports the application/shortcut is on the desktop, but automated shortcut search did not find a Godot-named `.lnk`; executable path not verified and Godot is not resolved in PATH |

## Planning constraints

- Prefer lightweight tools and workflows; do not assume local LLM inference is practical on this hardware.
- Keep game performance targets subject to actual profiling on this machine.
- Do not reinstall Git, Godot, or other tools merely because their commands are absent from PATH. First locate and verify the existing executable.
- This file records a point-in-time machine baseline. Update it only after a verified system change.

## Privacy and scope

This is a private repository. The paths above are recorded because the project owner explicitly requested the machine details and known paths to be documented. Do not copy this file into public repositories.
