# godot-mcp-extensions

**Official extension pack for [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)**: MCP tool suites for third-party Godot 4.7+ addons, maintained as an installable addon independent of the core.

| Suite | Addon | Tools | MCP group |
| --- | --- | --- | --- |
| `better_terrain` | [Better Terrain](https://github.com/Portponky/better-terrain) | 25 | `better_terrain` |
| `dialogic` | [Dialogic 2](https://github.com/dialogic-godot/dialogic) | 11 | `dialogic` |
| `quest_weaver` | [Nexus Quest Weaver](https://github.com/Rab AIDS/nexus-quest-weaver) | 11 | `quest_weaver` |

> Versión en español: [README.md](README.md)

---

## How it works

The MCP server ([godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)) and its editor addon automatically discover any script extending `MCPExtension` inside:

- `res://addons/*/mcp_extensions/**` — installable packs like this one,
- `res://mcp_extensions/**` — loose project suites,
- `res://addons/godot_mcp_extended/extensions/**` — builtin core suites.

This repository is a **pack**: copy `addons/godot_mcp_extensions/` into your project and the 47 tools appear in the MCP catalog (in their on-demand groups) with no further work. Suites hot-reload via `refresh_tools` and activate via `discover_tools` (`{"request": ["better_terrain"]}`, `{"request": ["dialogic"]}`, `{"request": ["quest_weaver"]}`).

## Installation

### Option A — Git

```bash
cd your-godot-project
git clone https://github.com/reaver961025/godot-mcp-extensions addons/godot-mcp-extensions-tmp
mv addons/godot-mcp-extensions-tmp/addons/godot_mcp_extensions addons/godot_mcp_extensions
rm -rf addons/godot-mcp-extensions-tmp
```

### Option B — ZIP from the editor

Open the **Godot MCP panel** (main screen tab next to 2D/3D, part of the core addon) → **Extensiones** tab → paste the pack ZIP URL (`https://github.com/reaver961025/godot-mcp-extensions/archive/refs/heads/main.zip`) → **Descargar**. The panel extracts the pack into `addons/`, lists it, and lets you enable/disable each suite individually.

### Option C — Manual AssetLib

Download the ZIP, unpack it, and copy `addons/godot_mcp_extensions/` into your project.

Then: enable the *Godot MCP Extensions* plugin under **Project → Project Settings → Plugins** (optional but recommended) and call **refresh_tools** in your MCP client.

## Per-suite requirements

| Suite | Requires | Check |
| --- | --- | --- |
| `better_terrain` | `res://addons/better-terrain` installed and enabled | `detect_addons` |
| `dialogic` | Dialogic 2 installed | `detect_addons` |
| `quest_weaver` | Nexus Quest Weaver installed | `detect_addons` |

Every suite answers a clean `{"success": false, "code": "UNSUPPORTED", ...}` envelope when its addon is missing instead of failing.

## Tool documentation

- [docs/better_terrain_tools.md](docs/better_terrain_tools.md) — all 25 tools with full parameters.
- [docs/dialogic_tools.md](docs/dialogic_tools.md) — the 11 Dialogic tools.
- [docs/quest_weaver_tools.md](docs/quest_weaver_tools.md) — the 11 Quest Weaver tools.

## Managing the pack from the editor panel

The **Godot MCP** main-screen panel lists the pack suites with their state (`enabled` / `disabled`):

- **Disable one suite** — double-click its row: state is written to `res://.godot-mcp/extensions.cfg` and the catalog hot-reloads (MCP clients receive `tools/list_changed`).
- **Remove the pack** — delete `addons/godot_mcp_extensions/` from the project (or use the editor file browser).
- **Install/update** — Extensiones tab → ZIP URL.

## Writing your own pack

1. Create `addons/my_pack/mcp_extensions/my_suite.gd`.
2. Write an `@tool` class with its own `class_name` extending `MCPExtension` and register the tools in `register()` (templates in the core [EXTENDING doc](https://github.com/reaver961025/godot-mcp-extended/blob/main/docs/EXTENDING.md)).
3. `refresh_tools` — done.

A pack does not need plugin code: `plugin.cfg`/`plugin.gd` here exist only so Godot's UI can manage the pack.

## Compatibility

| godot-mcp-extended | godot-mcp-extensions |
| --- | --- |
| 2.0.0+ (pack loader) | 1.0.0+ |

Core 1.x shipped these suites builtin; upgrade the core to 2.x to use this pack.

## License

MIT — see [LICENSE](LICENSE). The suites integrate third-party addons (Better Terrain — MIT, Dialogic — MIT, Nexus Quest Weaver — MIT); each addon keeps its own license in its repository. See also [NOTICE.md](NOTICE.md).
