---
tool_group: quest_weaver
addon: mcp_ext_quest_weaver
pack: godot-mcp-extensions
tools: 11
---

## Grupo `quest_weaver` — extensión Nexus Quest Weaver (11)

Herramientas para **Nexus Quest Weaver** (`res://addons/quest_weaver`): blueprints de misión (.quest), objetivos, recompensas y estado en runtime. Los blueprints son recursos binarios, así que todo pasa por las clases de recurso del propio addon dentro del editor. Responde `UNSUPPORTED` si el addon no está instalado.

Grupo a demanda: actívalo con `discover_tools` (`{"request": ["quest_weaver"]}`). Los tipos son los del esquema JSON que tu cliente MCP recibe en `tools/list`; las descripciones de parámetro van tal cual viajan en el esquema (en inglés).

**Leyenda:** 🔎 solo lectura · ♻️ idempotente · ⚠️ destructivo · 🖥️ requiere editor.

Instalación del addon: [README de mcp_ext_quest_weaver](../addons/mcp_ext_quest_weaver/README.md).

#### `quest_list`

Lista los blueprints de misiones (archivos .quest) con sus ids y títulos. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `dir` | string | no (por defecto `"res://quests"`) | folder to scan for .quest files (res:// path, scanned recursively) |

#### `quest_read`

Lee un blueprint: nodo de contexto (id, título, descripción, recompensas, tipo), nodos del grafo y conexiones. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | quest blueprint to read (a .quest resource path) |

#### `quest_create`

Crea un blueprint de misión nuevo con un nodo de contexto (tipo de misión MAIN o SIDE) y un nodo Start; escribe el archivo .quest a disco. Llamarla otra vez con los mismos argumentos reescribe el mismo blueprint. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | where to save the blueprint (a .quest resource path; parent folders are created) |
| `quest_id` | string | **sí** | unique id of the quest in the game |
| `title` | string | **sí** | player-facing quest title |
| `description` | string | no | quest description shown to the player |
| `main` | boolean | no (por defecto `false`) | true for a MAIN quest, false for a SIDE quest |

#### `quest_set_info`

Actualiza el id, título o descripción de una misión; lo que no se pasa queda como está. Guárdalo después con `quest_save`. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | quest blueprint to edit (a .quest resource path) |
| `title` | string | no | new player-facing title |
| `description` | string | no | new quest description |
| `quest_id` | string | no | new unique quest id |

#### `quest_add_task`

Añade un nodo Task (una lista de objetivos) al grafo de la misión; un task_id existente reemplaza el nodo. Cada objetivo: `{id, description, trigger_type, requirements, trigger_params}`; disparador: MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4; requirements = {id de objeto o enemigo: cantidad} para ITEM_COLLECT y KILL, trigger_params = {location_id} para LOCATION_ENTER y {target_path} para INTERACT. Guárdalo después con `quest_save`. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | quest blueprint to edit (a .quest resource path) |
| `task_id` | string | **sí** | id of the new node (unique in the graph; quest.connect uses it) |
| `objectives` | array | no | objectives as [{id, description, trigger_type, requirements, trigger_params}]; trigger_type: MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4; requirements = {item or enemy id: count} for ITEM_COLLECT and KILL, trigger_params = {location_id} for LOCATION_ENTER and {target_path} for INTERACT |

#### `quest_add_node`

Añade un nodo de flujo: branch, random, parallel, synchronize, event_listener, set_variable, jump, anchor, comment. Un node_id existente reemplaza el nodo; solo se aplican las propiedades que ese tipo de nodo realmente tiene. Guárdalo después con `quest_save`. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | quest blueprint to edit (a .quest resource path) |
| `node_type` | string | **sí** | branch, random, parallel, synchronize, event_listener, set_variable, jump, anchor or comment |
| `node_id` | string | **sí** | id of the new node (unique in the graph; quest.connect uses it) |
| `properties` | object | no | extra node properties to set; only properties the node type really has are applied, the rest are ignored |

#### `quest_connect`

Conecta dos nodos (del puerto de salida al puerto de entrada); conectar los mismos puertos dos veces no cambia nada. Guárdalo después con `quest_save`. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | quest blueprint to edit (a .quest resource path) |
| `from` | string | **sí** | id of the source node |
| `from_port` | integer | no (por defecto `0`) | output port on the source node (0 unless the node has several outputs) |
| `to` | string | **sí** | id of the destination node |
| `to_port` | integer | no (por defecto `0`) | input port on the destination node |

#### `quest_remove_node`

Elimina un nodo (y sus conexiones) del grafo. Guárdalo después con `quest_save`. · ⚠️ destructivo

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | quest blueprint to edit (a .quest resource path) |
| `node_id` | string | **sí** | id of the node to remove |

#### `quest_set_rewards`

Fija el array de recompensas de la misión (lista de {label, amount} o diccionarios libres); cada elemento debe ser un diccionario. Guárdalo después con `quest_save`. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | quest blueprint to edit (a .quest resource path) |
| `rewards` | array | **sí** | rewards as dictionaries, e.g. [{"label": "Gold", "amount": 100}] |

#### `quest_save`

Guarda un blueprint tras editarlo (también reescanea para que el grafo del editor se actualice). Las herramientas que editan el grafo cambian el recurso en memoria: sin esta llamada los cambios se pierden al cerrar el editor. · ♻️ idempotente

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | quest blueprint to save (a .quest resource path) |

#### `quest_get_state`

Lee el estado en vivo de las misiones (requiere el juego en ejecución con un QuestController): disponibles/activas/completadas/fallidas. · 🔎 solo lectura

_Sin parámetros._
