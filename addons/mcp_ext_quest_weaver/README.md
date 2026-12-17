# MCP Extension: Nexus Quest Weaver

Herramientas para **Nexus Quest Weaver**: blueprints de misión (.quest), objetivos, recompensas y estado en runtime. Los blueprints son recursos binarios, así que todo pasa por las clases de recurso del propio addon dentro del editor. Responde `UNSUPPORTED` si el addon no está instalado.

| | |
| --- | --- |
| Addon | `addons/mcp_ext_quest_weaver/` |
| Versión | `1.0.0` |
| Herramientas MCP | 11 (grupo a demanda `quest_weaver`) |
| Requiere | [godot_nexus_quest_weaver](https://github.com/undomick/godot_nexus_quest_weaver) instalado en el proyecto (`res://addons/godot_nexus_quest_weaver`) |
| Core | [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended) 2.0.0+ |

## Instalación

### Opción A — marketplace del panel (recomendado)

Abre el panel **Godot MCP** (pestaña principal junto a 2D/3D) → pestaña **Catálogo** → busca `quest_weaver` → botón **Instalar** (o doble clic en la fila). El panel descarga el ZIP del release, lo extrae en `addons/`, recarga el catálogo y notifica a los clientes MCP (`tools/list_changed`).

### Opción B — ZIP del release

Descarga `quest_weaver-1.0.0.zip` desde [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo en la raíz del proyecto: el ZIP contiene `addons/mcp_ext_quest_weaver/`.

### Opción C — clonar el repo

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_quest_weaver <tu-proyecto>/addons/
```

Después: habilita el plugin **MCP Extension** en *Proyecto → Ajustes del proyecto → Plugins* (opcional; el core descubre la suite aunque el plugin esté desactivado) y pulsa `refresh_tools`.

## Herramientas (11)

Los nombres viajan con `_` en el cable (`quest.read` → `quest_read`). Tipos según el esquema JSON que recibe el cliente; **negrita** = obligatorio, `=valor` = por defecto. Referencia completa con descripción por parámetro: [docs/quest_weaver_tools.md](../../docs/quest_weaver_tools.md).

| Herramienta | Parámetros (tipo) | Qué hace |
| --- | --- | --- |
| `quest_list` | `dir: string`="res://quests" | Lista los blueprints de misiones (archivos .quest) con sus ids y títulos. |
| `quest_read` | `path: string`** | Lee un blueprint: nodo de contexto (id, título, descripción, recompensas, tipo), nodos del grafo y conexiones. |
| `quest_create` | `path: string`**, `quest_id: string`**, `title: string`**, `description: string`, `main: boolean`=false | Crea un blueprint de misión nuevo con un nodo de contexto (tipo de misión MAIN o SIDE) y un nodo Start. |
| `quest_set_info` | `path: string`**, `title: string`, `description: string`, `quest_id: string` | Actualiza el id, título o descripción de una misión. |
| `quest_add_task` | `path: string`**, `task_id: string`**, `description: string`, `objectives: array` | Añade un nodo Task con objetivos. Disparador del objetivo: MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4. |
| `quest_add_node` | `path: string`**, `node_type: string`**, `node_id: string`**, `properties: object` | Añade un nodo de flujo: branch, random, parallel, synchronize, event_listener, set_variable, jump, anchor, comment. |
| `quest_connect` | `path: string`**, `from: string`**, `from_port: integer`=0, `to: string`**, `to_port: integer`=0 | Conecta dos nodos (del puerto de salida al puerto de entrada). |
| `quest_remove_node` | `path: string`**, `node_id: string`** | Elimina un nodo (y sus conexiones) del grafo. |
| `quest_set_rewards` | `path: string`**, `rewards: array`** | Fija el array de recompensas de la misión (lista de {label, amount} o diccionarios libres). |
| `quest_save` | `path: string`** | Guarda un blueprint tras editarlo (también reescanea para que el grafo del editor se actualice). |
| `quest_get_state` | — | Lee el estado en vivo de las misiones (requiere el juego en ejecución con un QuestController): disponibles/activas/completadas/fallidas. |
