# Codex efficiency kit

Use fewer tokens on repetitive output. Keep the same model, reasoning effort, engineering standards and runtime performance.

## New machine

Give your AI this prompt.

> Read https://github.com/NoelPerland/codex-efficiency/blob/main/AGENTS.md and follow the workstation setup. Install the core tools for my OS, merge the defaults into my global Codex instructions, and verify them. Keep my existing model, authentication, reasoning, permissions and project settings. Report what passed and what still needs attention.

If the AI cannot browse GitHub, clone the repo and point it at the local AGENTS.md.

```sh
git clone https://github.com/NoelPerland/codex-efficiency.git
cd codex-efficiency
```

## What changes

| Task | First choice | When to switch |
| --- | --- | --- |
| Find text | ripgrep | AST-Grep for syntax, Serena for references |
| Understand architecture | Focused source reads | Graphify when a useful graph exists |
| Review noisy tests | Save raw output and exit status | RTK for a first look, then inspect the raw failures |
| Track usage | ccusage offline | Skip monitoring if unavailable |
| Communicate and implement | Caveman and Ponytail | Expand explanations whenever clarity requires it |

[Setup and checks](SETUP.md) · [Global defaults](DEFAULTS.md) · [Optional game, design and analysis tools](OPTIONAL.md)

The helper uses Python 3.10+ and its standard library. It manages only a marked section in your user instructions. The AI handles installation separately. No background service, proxy, Git hook or project dependency is added by the helper. Savings vary by workload.
