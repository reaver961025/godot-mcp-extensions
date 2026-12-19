---
tool_group: dialogic
addon: mcp_ext_dialogic
pack: godot-mcp-extensions
tools: 11
---

## Grupo `dialogic` — extensión Dialogic 2 (11)

Herramientas para **Dialogic 2**: timelines (.dtl), personajes (.dch), variables, estilos y glosario. Los recursos de texto se editan directamente sobre los archivos; las variables viven en los ajustes del proyecto. Responde `UNSUPPORTED` si Dialogic no está instalado.

Grupo a demanda: actívalo con `discover_tools` (`{"request": ["dialogic"]}`). Los tipos son los del esquema JSON que tu cliente MCP recibe en `tools/list`; las descripciones de parámetro van tal cual viajan en el esquema (en inglés).

**Leyenda:** 🔎 solo lectura · ♻️ idempotente · ⚠️ destructivo · 🖥️ requiere editor.

Instalación del addon: [README de mcp_ext_dialogic](../addons/mcp_ext_dialogic/README.md).

#### `dialogic_list_timelines`

Lista los timelines de Dialogic (archivos .dtl). · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `dir` | string | no (por defecto `"res://"`) | folder to scan for .dtl files (res:// path, scanned recursively) |

#### `dialogic_read_timeline`

Lee el texto de un timeline (.dtl) con números de línea. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | timeline file to read (a .dtl resource path) |

#### `dialogic_write_timeline`

Escribe un timeline (.dtl): un evento por línea; eventos join/leave/text, opciones indentadas con tabs. Reemplaza el archivo entero y crea las carpetas padre que falten. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | timeline file to write (a .dtl resource path; parent folders are created) |
| `content` | string | **sí** | full timeline text, one event per line (overwrites whatever the file held) |

#### `dialogic_list_characters`

Lista los personajes de Dialogic (archivos .dch). · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `dir` | string | no (por defecto `"res://"`) | folder to scan for .dch files (res:// path, scanned recursively) |

#### `dialogic_read_character`

Lee un personaje (.dch): nombre visible, color, retratos, descripción. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | character resource to read (a .dch path) |

#### `dialogic_create_character`

Crea un personaje (.dch) con nombre visible, color y opcionalmente una imagen de retrato (se añade como retrato Default); sobrescribe un archivo existente en la misma ruta. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | where to save the character (a .dch path; parent folders are created) |
| `display_name` | string | **sí** | name shown in dialogue text and the editor |
| `color` | string | no | #rrggbb or a color name for the character's name label |
| `portrait_image` | string | no | image to add as the Default portrait (a res:// image path) |

#### `dialogic_get_variables`

Lee el diccionario de variables de Dialogic definido en los ajustes del proyecto. · 🔎 solo lectura

_Sin parámetros._

#### `dialogic_set_variable`

Fija una variable por defecto de Dialogic (una ruta con puntos crea diccionarios anidados). · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `name` | string | **sí** | variable name, or a dotted path like player.hp for nested dictionaries |
| `value` | any | **sí** | the default value to store (any JSON value) |

#### `dialogic_list_styles`

Lista los estilos de Dialogic (archivos .tres con un script dialogic_style). · 🔎 solo lectura

_Sin parámetros._

#### `dialogic_list_glossary`

Lista los archivos de glosario y sus entradas (clave, nombre, título, texto); las claves alternativas que solo redirigen a una entrada se omiten. · 🔎 solo lectura

_Sin parámetros._

#### `dialogic_add_glossary_entry`

Añade una entrada a un glosario (.tres): key es la palabra que dispara la entrada, name su título visible y text el cuerpo que se muestra; falla con ALREADY_EXISTS si la clave ya existe.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | glossary resource to edit (a .tres path, listed by dialogic_list_glossary) |
| `key` | string | **sí** | word that triggers the entry (the glossary key) |
| `name` | string | **sí** | human-readable title of the entry |
| `text` | string | **sí** | body text shown when the word triggers |
