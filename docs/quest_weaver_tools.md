---
tool_group: quest_weaver
addon: mcp_ext_quest_weaver
pack: godot-mcp-extensions
tools: 11
---

## Grupo `quest_weaver` — extensión Nexus Quest Weaver (11)

Herramientas para **Nexus Quest Weaver**: blueprints de misión (.quest), objetivos, recompensas y estado en runtime. Los blueprints son recursos binarios, así que todo pasa por las clases de recurso del propio addon dentro del editor. Responde `UNSUPPORTED` si el addon no está instalado.

Grupo a demanda: actívalo con `discover_tools` (`{"request": ["quest_weaver"]}`). Los tipos son los del esquema JSON que tu cliente MCP recibe en `tools/list`; las descripciones de parámetro van tal cual viajan en el esquema (en inglés).

**Leyenda:** 🔎 solo lectura · ♻️ idempotente · ⚠️ destructivo · 🖥️ requiere editor.

Instalación del addon: [README de mcp_ext_quest_weaver](../addons/mcp_ext_quest_weaver/README.md).

#### `quest_list`

Lista los blueprints de misiones (archivos .quest) con sus ids y títulos. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `dir` | string | no (por defecto `"res://quests"`) | — |

#### `quest_read`

Lee un blueprint: nodo de contexto (id, título, descripción, recompensas, tipo), nodos del grafo y conexiones. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |

#### `quest_create`

Crea un blueprint de misión nuevo con un nodo de contexto (tipo de misión MAIN o SIDE) y un nodo Start.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `quest_id` | string | **sí** | — |
| `title` | string | **sí** | — |
| `description` | string | no | — |
| `main` | boolean | no (por defecto `false`) | — |

#### `quest_set_info`

Actualiza el id, título o descripción de una misión.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `title` | string | no | — |
| `description` | string | no | — |
| `quest_id` | string | no | — |

#### `quest_add_task`

Añade un nodo Task con objetivos. Disparador del objetivo: MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `task_id` | string | **sí** | — |
| `description` | string | no | — |
| `objectives` | array | no | [{id, trigger_type, requirements, trigger_params}] |

#### `quest_add_node`

Añade un nodo de flujo: branch, random, parallel, synchronize, event_listener, set_variable, jump, anchor, comment.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `node_type` | string | **sí** | — |
| `node_id` | string | **sí** | — |
| `properties` | object | no | — |

#### `quest_connect`

Conecta dos nodos (del puerto de salida al puerto de entrada).

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `from` | string | **sí** | — |
| `from_port` | integer | no (por defecto `0`) | — |
| `to` | string | **sí** | — |
| `to_port` | integer | no (por defecto `0`) | — |

#### `quest_remove_node`

Elimina un nodo (y sus conexiones) del grafo. · ⚠️ destructivo

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `node_id` | string | **sí** | — |

#### `quest_set_rewards`

Fija el array de recompensas de la misión (lista de {label, amount} o diccionarios libres).

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |
| `rewards` | array | **sí** | — |

#### `quest_save`

Guarda un blueprint tras editarlo (también reescanea para que el grafo del editor se actualice).

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | — |

#### `quest_get_state`

Lee el estado en vivo de las misiones (requiere el juego en ejecución con un QuestController): disponibles/activas/completadas/fallidas. · 🔎 solo lectura

_Sin parámetros._
