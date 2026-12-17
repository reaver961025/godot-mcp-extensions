# MCP Extension: Dialogic 2

Herramientas para **Dialogic 2**: timelines (.dtl), personajes (.dch), variables, estilos y glosario. Los recursos de texto se editan directamente sobre los archivos; las variables viven en los ajustes del proyecto. Responde `UNSUPPORTED` si Dialogic no está instalado.

| | |
| --- | --- |
| Addon | `addons/mcp_ext_dialogic/` |
| Versión | `1.0.0` |
| Herramientas MCP | 11 (grupo a demanda `dialogic`) |
| Requiere | [dialogic](https://github.com/dialogic-godot/dialogic) instalado en el proyecto (`res://addons/dialogic`) |
| Core | [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended) 2.0.0+ |

## Instalación

### Opción A — marketplace del panel (recomendado)

Abre el panel **Godot MCP** (pestaña principal junto a 2D/3D) → pestaña **Catálogo** → busca `dialogic` → botón **Instalar** (o doble clic en la fila). El panel descarga el ZIP del release, lo extrae en `addons/`, recarga el catálogo y notifica a los clientes MCP (`tools/list_changed`).

### Opción B — ZIP del release

Descarga `dialogic-1.0.0.zip` desde [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo en la raíz del proyecto: el ZIP contiene `addons/mcp_ext_dialogic/`.

### Opción C — clonar el repo

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_dialogic <tu-proyecto>/addons/
```

Después: habilita el plugin **MCP Extension** en *Proyecto → Ajustes del proyecto → Plugins* (opcional; el core descubre la suite aunque el plugin esté desactivado) y pulsa `refresh_tools`.

## Herramientas (11)

Los nombres viajan con `_` en el cable (`quest.read` → `quest_read`). Tipos según el esquema JSON que recibe el cliente; **negrita** = obligatorio, `=valor` = por defecto. Referencia completa con descripción por parámetro: [docs/dialogic_tools.md](../../docs/dialogic_tools.md).

| Herramienta | Parámetros (tipo) | Qué hace |
| --- | --- | --- |
| `dialogic_list_timelines` | `dir: string`="res://" | Lista los timelines de Dialogic (archivos .dtl). |
| `dialogic_read_timeline` | `path: string`** | Lee el texto de un timeline (.dtl) con números de línea. |
| `dialogic_write_timeline` | `path: string`**, `content: string`** | Escribe un timeline (.dtl): un evento por línea; eventos join/leave/text, opciones indentadas con tabs. |
| `dialogic_list_characters` | `dir: string`="res://" | Lista los personajes de Dialogic (archivos .dch). |
| `dialogic_read_character` | `path: string`** | Lee un personaje (.dch): nombre visible, color, retratos, descripción. |
| `dialogic_create_character` | `path: string`**, `display_name: string`**, `color: string`, `portrait_image: string` | Crea un personaje (.dch) con nombre visible, color y opcionalmente una imagen de retrato. |
| `dialogic_get_variables` | — | Lee el diccionario de variables de Dialogic definido en los ajustes del proyecto. |
| `dialogic_set_variable` | `name: string`**, `value: any`** | Fija una variable por defecto de Dialogic (una ruta con puntos crea diccionarios anidados). |
| `dialogic_list_styles` | — | Lista los estilos de Dialogic (archivos .tres con un script dialogic_style). |
| `dialogic_list_glossary` | — | Lista los archivos de glosario y sus entradas (nombre, título, texto). |
| `dialogic_add_glossary_entry` | `path: string`**, `key: string`**, `name: string`**, `text: string`** | Añade una entrada a un glosario (.tres). |
