# godot-mcp-extensions

**Paquete oficial de extensiones para [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)**: suites de herramientas MCP para addons de terceros de Godot 4.7+, mantenidas como un addon instalable e independiente del core.

| Suite | Addon | Herramientas | Grupo MCP |
| --- | --- | --- | --- |
| `better_terrain` | [Better Terrain](https://github.com/Portponky/better-terrain) | 25 | `better_terrain` |
| `dialogic` | [Dialogic 2](https://github.com/dialogic-godot/dialogic) | 11 | `dialogic` |
| `quest_weaver` | [Nexus Quest Weaver](https://github.com/Rab AIDS/nexus-quest-weaver) | 11 | `quest_weaver` |

> English version: [README.en.md](README.en.md)

---

## Cómo funciona

El servidor MCP ([godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)) y su addon de editor descubren automáticamente cualquier script que extienda `MCPExtension` dentro de:

- `res://addons/*/mcp_extensions/**` — packs instalables como este,
- `res://mcp_extensions/**` — suites sueltas del proyecto,
- `res://addons/godot_mcp_extended/extensions/**` — suites builtin del core.

Este repo es un **pack**: copia `addons/godot_mcp_extensions/` a tu proyecto y las 47 herramientas aparecen en el catálogo MCP (en sus grupos a demanda) sin tocar nada más. Las suites se hot-reload-ean con `refresh_tools` y se activan con `discover_tools` (`{"request": ["better_terrain"]}`, `{"request": ["dialogic"]}`, `{"request": ["quest_weaver"]}`).

## Instalación

### Opción A — con Git

```bash
cd tu-proyecto-godot
git clone https://github.com/reaver961025/godot-mcp-extensions addons/godot-mcp-extensions-tmp
mv addons/godot-mcp-extensions-tmp/addons/godot_mcp_extensions addons/godot_mcp_extensions
rm -rf addons/godot-mcp-extensions-tmp
```

### Opción B — ZIP desde el editor

Abre el **panel Godot MCP** (pestaña principal junto a 2D/3D, addon del core) → pestaña **Extensiones** → pega la URL del ZIP del pack (`https://github.com/reaver961025/godot-mcp-extensions/archive/refs/heads/main.zip`) → **Descargar**. El panel extrae el pack en `addons/`, lo lista y permite habilitar/deshabilitar cada suite individualmente.

### Opción C — AssetLib manual

Descarga el ZIP, descomprime y copia `addons/godot_mcp_extensions/` a tu proyecto.

Después: habilita el plugin *Godot MCP Extensions* en **Proyecto → Ajustes del proyecto → Plugins** (opcional pero recomendado) y pulsa **refresh_tools** en tu cliente MCP.

## Requisitos por suite

| Suite | Necesita | Verificación |
| --- | --- | --- |
| `better_terrain` | `res://addons/better-terrain` presente y habilitado | `detect_addons` |
| `dialogic` | Dialogic 2 instalado | `detect_addons` |
| `quest_weaver` | Nexus Quest Weaver instalado | `detect_addons` |

Todas las suites responden con un sobre limpio `{"success": false, "code": "UNSUPPORTED", ...}` cuando su addon no está instalado, en lugar de fallar.

## Documentación de herramientas

- [docs/better_terrain_tools.md](docs/better_terrain_tools.md) — las 25 herramientas con parámetros completos.
- [docs/dialogic_tools.md](docs/dialogic_tools.md) — las 11 herramientas de Dialogic.
- [docs/quest_weaver_tools.md](docs/quest_weaver_tools.md) — las 11 herramientas de Quest Weaver.

## Gestión desde el panel del editor

El panel **Godot MCP** (junto a 2D/3D) lista las suites del pack con su estado (`enabled` / `disabled`):

- **Deshabilitar una suite** — doble clic sobre su fila: se escribe el estado en `res://.godot-mcp/extensions.cfg` y el catálogo se refresca en caliente (los clientes MCP reciben `tools/list_changed`).
- **Eliminar el pack** — borra `addons/godot_mcp_extensions/` del proyecto (o usa el explorador de archivos del editor).
- **Instalar/actualizar** — pestaña Extensiones → URL del ZIP.

## Escribir tu propio pack

1. Crea `addons/mi_pack/mcp_extensions/mi_suite.gd`.
2. Escribe una clase `@tool` con `class_name` propio que extienda `MCPExtension` y registre sus herramientas en `register()` (plantillas en [EXTENDING del core](https://github.com/reaver961025/godot-mcp-extended/blob/main/docs/EXTENDING.md)).
3. `refresh_tools` — hecho.

Un pack no necesita código de plugin: `plugin.cfg`/`plugin.gd` aquí solo existen para gestionarlo desde la UI de Godot.

## Compatibilidad

| godot-mcp-extended | godot-mcp-extensions |
| --- | --- |
| 2.0.0+ (loader de packs) | 1.0.0+ |

En el core 1.x estas suites venían builtin; actualiza el core a 2.x para usar este pack.

## Licencia

MIT — ver [LICENSE](LICENSE). Las suites integran addons de terceros (Better Terrain — MIT, Dialogic — MIT, Nexus Quest Weaver — MIT); cada addon mantiene su propia licencia en su repositorio. Ver también [NOTICE.md](NOTICE.md).
