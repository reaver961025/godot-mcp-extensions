---
tool_group: dialogic
pack: godot-mcp-extensions
tools: 11
---

## Extensión `dialogic` — Dialogic 2 (11)

Grupo a demanda (requiere el addon **Dialogic 2** instalado). Timelines, personajes, variables, estilos y glosarios.

#### `dialogic_add_glossary_entry`

Añade una entrada a un glosario (.tres).

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `key` | string | **sí** | — |
| `name` | string | **sí** | — |
| `text` | string | **sí** | — |

#### `dialogic_create_character`

Crea un personaje (.dch) con nombre visible, color y opcionalmente una imagen de retrato.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `display_name` | string | **sí** | — |
| `color` | string | no | — |
| `portrait_image` | string | no | — |

#### `dialogic_get_variables`

Lee el diccionario de variables de Dialogic definido en los ajustes del proyecto. · 🔎 solo lectura

_Sin parámetros._

#### `dialogic_list_characters`

Lista los personajes de Dialogic (archivos .dch). · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `dir` | string | no (por defecto `res://`) | — |

#### `dialogic_list_glossary`

Lista los archivos de glosario y sus entradas (nombre, título, texto). · 🔎 solo lectura

_Sin parámetros._

#### `dialogic_list_styles`

Lista los estilos de Dialogic (archivos .tres con un script dialogic_style). · 🔎 solo lectura

_Sin parámetros._

#### `dialogic_list_timelines`

Lista los timelines de Dialogic (archivos .dtl). · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `dir` | string | no (por defecto `res://`) | — |

#### `dialogic_read_character`

Lee un personaje (.dch): nombre visible, color, retratos, descripción. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |

#### `dialogic_read_timeline`

Lee el texto de un timeline (.dtl) con números de línea. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |

#### `dialogic_set_variable`

Fija una variable por defecto de Dialogic (una ruta con puntos crea diccionarios anidados).

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `name` | string | **sí** | — |
| `value` | cualquier valor | **sí** | — |

#### `dialogic_write_timeline`

Escribe un timeline (.dtl): un evento por línea; eventos join/leave/text, opciones indentadas con tabs.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `content` | string | **sí** | — |
