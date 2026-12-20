# Optional tools

Load this page only for relevant tasks. Skip overlapping indexes and integrations unless they solve a measured problem.

## Code navigation and documentation

- [Graphify](https://github.com/Graphify-Labs/graphify) was used with `uv tool install graphifyy==0.9.72`. Check `graphify --help`. Prefer focused query, path or explain operations against an existing relevant graph. Build a local code graph only when repeated cross-file questions justify it. Verify results in source.
- [SDL-MCP](https://github.com/GlitterKill/sdl-mcp) is an alternative for indexed code queries. Avoid indexing the same checkout twice by default.
- [Context7](https://github.com/upstash/context7) can supply focused library documentation. Keep queries free of secrets and private code.
- [Agent Skills](https://github.com/agentskills/agentskills/tree/69ef37e9424c0a7ea9dd2293b559e43ec8176379/skills-ref) provides the skills-ref validator for skill authors. Load individual guides on demand.

## Games and UI

Use the linked skill directories with the skill installer. Install the complete Game Studio plugin as a unit so sibling references, scripts and the playtest checklist resolve. Preserve existing designs unless asked. Reuse the same rendered run for gameplay and visual checks. Include real inputs, touch, keyboard and accessibility checks where applicable.

| GitHub source | Capability | When useful |
| --- | --- | --- |
| [openai/plugins](https://github.com/openai/plugins/tree/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/game-studio) | `game-studio` and `game-playtest` | Plan major changes and verify the playable build with real inputs. |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/47ad654288b1dfa9056d8109af64e0e337e9e4d9/skills/disciplines/game-feel) | `game-feel` | Tune control response, timing and feedback. |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/46fe6de8d5e75961bf8c950f2b6126ca9044c7a6/.agents/skills/impeccable) | `impeccable` | Review hierarchy, interaction, accessibility and responsive layout. |
| [nutlope/hallmark](https://github.com/nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark) | `hallmark` | Design new pages and requested redesigns. Audit existing screens in place. |

## Leave off by default

- Context Mode missed a second error and both warnings on the first search of one synthetic log. Its search of three sample handoff documents returned more text than targeted local search. Reassess on a representative workload before enabling hooks.
- OmniRoute is a separate gateway. Leave it unconfigured unless the user selects a provider and authorizes routing. Never silently change model, authentication or data destination.
- Avoid automatic filtering of every command, lossy source summaries and smaller model substitutions. Compare against compact native commands such as `git status -sb` and `git log -5 --oneline` first.
