# Workstation setup

Use this once per machine. Keep per-session instructions in [DEFAULTS.md](DEFAULTS.md). No credentials or application repository are required.

## 1. Inventory

Find the OS, CPU architecture, user PATH, Codex home (CODEX_HOME or ~/.codex), current skills and MCP entries. Check versions before installing anything. Reuse working equivalents and report version differences. Avoid duplicate servers and skills. Use user-scoped installs. If setup is restricted, skip the blocked step and continue with native tools.

Use Git, [ripgrep](https://github.com/BurntSushi/ripgrep/releases), Python 3.10+, [uv](https://github.com/astral-sh/uv) and Node 24 with npm. Use `py -3` on Windows or `python3` on Unix for the Python examples. Ensure the actual Node executable used by npm and Codex is compatible.

## 2. Install missing core tools

Use Codex Skill Installer on the two pinned directories below. Inspect their instructions first. Install only the named skills. Do not run plugin-wide installers or enable hooks.

| Skill | Purpose |
| --- | --- |
| [Caveman](https://github.com/JuliusBrussee/caveman/tree/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/skills/caveman) | Concise updates, exact errors, clear technical details |
| [Ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail) | Small complete changes with regression checks |

Install [Serena](https://github.com/oraios/serena) and [ccusage](https://github.com/ryoppippi/ccusage) where missing. Use a user-owned npm prefix.

```sh
uv tool install serena-agent==2.1.0
npm install --global ccusage@20.1.3
```

Download the matching OS and CPU archives from [RTK OSS 1.4.0](https://github.com/rtk-ai/rtk/releases/tag/v1.4.0) (`rtk-oss-*`) and [AST-Grep 0.51.4](https://github.com/ast-grep/ast-grep/releases/tag/0.51.4) (`app-*`). Verify SHA-256 against GitHub release asset digests using Get-FileHash, sha256sum or shasum -a 256. Skip unverifiable or unsupported binaries.

Copy only `rtk` and `ast-grep` into a user directory on PATH such as ~/.local/bin. Use .exe on Windows and executable permissions on Unix. Avoid the sg alias. Before first use, set RTK_TELEMETRY_DISABLED=1 in the user launch environment. On Windows use PowerShell and set it for the current shell too.

```powershell
[Environment]::SetEnvironmentVariable('RTK_TELEMETRY_DISABLED','1','User')
$env:RTK_TELEMETRY_DISABLED='1'
```

On macOS or Linux persist `export RTK_TELEMETRY_DISABLED=1` in the environment used to launch Codex. Check inheritance in a fresh session. Skip `rtk init`.

## 3. Connect Codex

Back up config.toml locally. Merge only missing entries, reusing existing tables. Resolve executable paths for this machine. For Windows use forward slashes in TOML and the full path to serena.exe. Never copy a config from another machine.

```toml
[mcp_servers.serena]
command = "serena"
args = ["start-mcp-server", "--context=codex", "--agent-interface=tools", "--project-from-cwd", "--enable-web-dashboard", "false"]
startup_timeout_sec = 45
```

Default to the offline ccusage CLI. For a compatible Codex TUI, optionally merge these settings if no status provider is already configured.

```toml
[mcp_servers.ccusage]
command = "ccusage"
args = ["codex", "statusline", "--mcp", "--offline"]

[tui]
status_line_provider = { server = "ccusage", tool = "ccusage_codex_statusline" }
```

If Windows cannot run the launcher, set command to the absolute Node 24 executable and prepend the installed ccusage/src/cli.js path to args. Find that file under `npm root -g`. Select the provider in /statusline if prompted. If unsupported, omit those optional entries and use the offline command once at session start. Estimates are account-wide and pricing may be incomplete.

## 4. Merge the defaults

Review [defaults.py](defaults.py) first. Run from this repository. Preview prints a local diff. Never upload existing instructions.

```sh
python3 defaults.py
python3 defaults.py --apply
python3 defaults.py
```

Apply only when requested and the preview is appropriate. If equivalent unmarked rules exist, merge manually to avoid duplicates. The helper manages one marked block, preserves surrounding text and backs up an existing AGENTS.md before writing. Linked files, overrides or malformed markers require manual review. A second preview should say "Already configured."

Restart Codex after changes. Other AI hosts can use DEFAULTS.md in their own user instruction system. Adapt tool registration to the host.

## 5. Verify

Run in a fresh shell. Check both skill names are available and `codex mcp list` shows Serena. When a real project is open, verify its active root and one symbol plus caller. Do not register this instructions repo as the user's application.

```sh
rg --version
serena --version
ccusage codex statusline --offline
rtk --version
ast-grep --version
ast-grep run -l python -p 'merge($$$ARGS)' defaults.py
python3 -m unittest -v
```

On Windows use ccusage.cmd if needed. Expect a call to merge inside main. For RTK, save a temporary log with repeated INFO lines, distinct warnings, two errors and a stack location. Compare `rtk log <file>` with the raw file. Log summaries are for navigation only. Capture the original command's exit code immediately with `$LASTEXITCODE` in PowerShell or `$?` in Bash or Zsh. Return that code in scripts.

Report tool versions, verified behavior, skips and any restart still pending. Never claim machine-wide savings from one example.

## Undo

Remove only the marked block from user instructions, or restore the printed backup if there are no later edits. Restore only config entries changed during setup. Remove only tools, skills and environment changes added in this run. Keep unrelated user files intact.
