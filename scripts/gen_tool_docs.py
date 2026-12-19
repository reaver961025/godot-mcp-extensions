#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate typed tool documentation for the godot-mcp-extensions suites.

Parses the GDScript suites (registry.add(...) calls with with_schema({...}))
and produces, for every extension addon:

  - docs/<id>_tools.md              full typed reference (Spanish)
  - addons/mcp_ext_<id>/README.md   per-addon readme (install + summary table)
  - /tmp/ext_frag_<id>.md           compact table fragment for the repo README
  - /tmp/ext_tools_index.json       machine-readable tool index

The tool data (names, descriptions, parameter types, required flags,
defaults, annotations) is extracted from the suites themselves, so the
generated docs always match what the MCP client receives in tools/list.

Usage:
    python3 scripts/gen_tool_docs.py            # regenerate everything
    python3 scripts/gen_tool_docs.py --check    # CI: validate counts, no write
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADDONS = os.path.join(ROOT, "addons")
DOCS = os.path.join(ROOT, "docs")

EXTENSIONS = [
    ("better_terrain", "better_terrain_suite.gd"),
    ("dialogic", "dialogic_suite.gd"),
    ("quest_weaver", "quest_weaver_suite.gd"),
]

# ---------------------------------------------------------------- tokenizer

def tokenize(text):
    toks = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in " \t\r\n":
            i += 1
            continue
        if c == "#":
            while i < n and text[i] != "\n":
                i += 1
            continue
        if c == '"':
            j = i + 1
            buf = []
            while j < n:
                if text[j] == "\\" and j + 1 < n:
                    esc = text[j + 1]
                    buf.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(esc, esc))
                    j += 2
                    continue
                if text[j] == '"':
                    break
                buf.append(text[j])
                j += 1
            toks.append(("str", "".join(buf)))
            i = j + 1
            continue
        m = re.match(r"-?\d+\.\d+", text[i:])
        if m:
            toks.append(("num", float(m.group(0))))
            i += m.end()
            continue
        m = re.match(r"-?\d+", text[i:])
        if m:
            toks.append(("num", int(m.group(0))))
            i += m.end()
            continue
        m = re.match(r"[A-Za-z_][A-Za-z0-9_]*", text[i:])
        if m:
            toks.append(("ident", m.group(0)))
            i += m.end()
            continue
        if c in "{}[],:+":
            toks.append((c, c))
            i += 1
            continue
        raise ValueError("unexpected char %r near %r" % (c, text[max(0, i - 40):i + 40]))
    return toks


class Parser:
    def __init__(self, toks, consts=None):
        self.toks = toks
        self.pos = 0
        self.consts = consts or {}

    def peek(self):
        return self.toks[self.pos] if self.pos < len(self.toks) else (None, None)

    def next(self):
        t = self.peek()
        self.pos += 1
        return t

    def parse_expr(self):
        kind, val = self.peek()
        if kind == "{":
            return self.parse_dict()
        if kind == "[":
            return self.parse_array()
        if kind == "str":
            self.next()
            return val
        if kind == "num":
            self.next()
            return val
        if kind == "ident":
            return self.parse_ident()
        raise ValueError("unexpected token %r" % (val,))

    def parse_dict(self):
        out = {}
        if self.peek()[0] == "{":
            self.next()  # optional outer brace (find_balanced already strips it)
        while True:
            kind, val = self.peek()
            if kind in ("}", None):
                if kind == "}":
                    self.next()
                return out
            if kind == ",":
                self.next()
                continue
            if kind != "str":
                raise ValueError("dict key expected, got %r" % (val,))
            key = self.next()[1]
            if self.peek()[0] != ":":
                raise ValueError("':' expected after key %r" % key)
            self.next()
            out[key] = self.parse_expr()

    def parse_array(self):
        out = []
        if self.peek()[0] == "[":
            self.next()  # optional outer bracket
        while True:
            kind, val = self.peek()
            if kind in ("]", None):
                if kind == "]":
                    self.next()
                return out
            if kind == ",":
                self.next()
                continue
            out.append(self.parse_expr())

    def parse_ident(self):
        name = self.next()[1]
        # Const lookup.
        if name not in self.consts:
            if name in ("true", "false"):
                return name == "true"
            if name == "null":
                return None
            raise ValueError("unknown identifier %r" % name)
        val = self.consts[name]
        # Subscripts and concatenation.
        while True:
            kind, _ = self.peek()
            if kind == "[":
                self.next()
                idx = self.parse_expr()
                if self.peek()[0] != "]":
                    raise ValueError("']' expected after subscript into %r" % name)
                self.next()
                if not isinstance(idx, str):
                    raise ValueError("const subscript must be a string")
                if not isinstance(val, dict):
                    raise ValueError("const %r is not a dict (got %s), cannot subscript" % (name, type(val).__name__))
                val = val[idx]
            elif kind == "+":
                self.next()
                rhs = self.parse_expr()
                if isinstance(val, list) and isinstance(rhs, list):
                    val = val + rhs
                elif isinstance(val, dict) and isinstance(rhs, dict):
                    merged = dict(val)
                    merged.update(rhs)
                    val = merged
                else:
                    raise ValueError("+ only supported for lists/dicts")
            else:
                break
        return val


def find_balanced(text, start, open_ch="{", close_ch="}"):
    """Return (inner, end_index) for the balanced block starting at the
    open_ch at position start."""
    depth = 0
    i = start
    n = len(text)
    in_str = False
    while i < n:
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i + 1
        i += 1
    raise ValueError("unbalanced %s...%s block" % (open_ch, close_ch))


# ------------------------------------------------------------ GDScript scan

BRACKETS = {"{": "}", "[": "]"}


def extract_consts(src):
    consts = {}
    for m in re.finditer(r"^const\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?::=\s*|\s*=\s*)", src, re.MULTILINE):
        name = m.group(1)
        rest = src[m.end():]
        first = rest.lstrip()[:1]
        if first in BRACKETS:
            inner, _ = find_balanced(rest, rest.index(first), first, BRACKETS[first])
            p = Parser(tokenize(inner), consts)
            consts[name] = p.parse_dict() if first == "{" else p.parse_array()
        else:
            sm = re.match(r'"(?:[^"\\]|\\.)*"', rest) or re.match(r"-?\d+(?:\.\d+)?", rest) \
                or re.match(r"true|false|null", rest)
            if sm and name[0].isupper():
                text = sm.group(0)
                if text.startswith('"'):
                    consts[name] = tokenize(text)[0][1]
                elif text in ("true", "false"):
                    consts[name] = text == "true"
                elif text == "null":
                    consts[name] = None
                else:
                    consts[name] = float(text) if "." in text else int(text)
    return consts


def extract_local_vars(fn_src, consts):
    out = dict(consts)
    for m in re.finditer(r"^\s*var\s+([a-z_][a-z0-9_]*)\s*(?::=\s*|\s*=\s*)", fn_src, re.MULTILINE):
        name = m.group(1)
        rest = fn_src[m.end():]
        first = rest.lstrip()[:1]
        if first in BRACKETS:
            try:
                inner, _ = find_balanced(rest, rest.index(first), first, BRACKETS[first])
                p = Parser(tokenize(inner), out)
                out[name] = p.parse_dict() if first == "{" else p.parse_array()
            except ValueError:
                pass
    return out


def find_matching_paren(text, open_idx):
    depth = 0
    i = open_idx
    n = len(text)
    in_str = False
    while i < n:
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("unbalanced paren")


def extract_desc(call_text):
    m = re.search(r'(?:g|live|grp|gg)\.call\(\s*"((?:[^"\\]|\\.)*)"', call_text)
    if m:
        return m.group(1)
    m = re.search(r'with_description\(\s*"((?:[^"\\]|\\.)*)"', call_text)
    if m:
        return m.group(1)
    return ""


def parse_suite(path):
    src = open(path, encoding="utf-8").read()
    consts = extract_consts(src)
    tools = []
    for m in re.finditer(r'registry\.add\(\s*"([^"]+)"', src):
        name = m.group(1)
        open_idx = src.index("(", m.start() + len("registry.add"))
        end = find_matching_paren(src, open_idx)
        call_text = src[open_idx:end]
        has_schema = ".with_schema(" in call_text
        schema = {}
        if has_schema:
            si = call_text.index(".with_schema(") + len(".with_schema(")
            while call_text[si] in " \t\r\n":
                si += 1
            inner, _ = find_balanced(call_text, si)
            # Local vars may be defined anywhere before this call inside
            # register() (tile_props, tile_req...), so scan from file start.
            local = extract_local_vars(src[:end + 10], consts)
            try:
                schema = Parser(tokenize(inner), local).parse_dict()
            except ValueError as exc:
                raise ValueError("tool %r schema: %s\n--inner--\n%s" % (name, exc, inner))
        tools.append({
            "name": name,
            "wire": name.replace(".", "_"),
            "read_only": ".mark_read_only()" in call_text,
            "destructive": ".mark_destructive()" in call_text,
            "idempotent": ".mark_idempotent()" in call_text,
            "description": extract_desc(call_text),
            "schema": schema,
        })
    return tools


# ------------------------------------------------------------ type format

def fmt_type(schema):
    if not isinstance(schema, dict):
        return "any"
    if "oneOf" in schema:
        return "|".join(fmt_type(o) for o in schema["oneOf"])
    if "anyOf" in schema:
        return "|".join(fmt_type(o) for o in schema["anyOf"])
    t = schema.get("type")
    if t is None:
        return "any"
    if t == "array":
        items = schema.get("items")
        if isinstance(items, dict):
            return "array<%s>" % fmt_type(items)
        return "array"
    if t == "object":
        props = schema.get("properties")
        if isinstance(props, dict) and props:
            inner = ", ".join("%s: %s" % (k, fmt_type(v)) for k, v in props.items())
            return "object{ %s }" % inner
        return "object"
    return str(t)


def tool_params(tool):
    schema = tool.get("schema") or {}
    props = schema.get("properties") or {}
    required = schema.get("required") or []
    out = []
    for pname, pschema in props.items():
        pschema = pschema if isinstance(pschema, dict) else {}
        out.append({
            "name": pname,
            "type": fmt_type(pschema),
            "required": pname in required,
            "default": pschema.get("default", None),
            "desc": pschema.get("description", ""),
        })
    return out


# --------------------------------------------- Spanish one-liners from docs

def load_doc_summaries():
    out = {}
    for ext_id, _ in EXTENSIONS:
        path = os.path.join(DOCS, "%s_tools.md" % ext_id)
        if not os.path.exists(path):
            continue
        src = open(path, encoding="utf-8").read()
        for m in re.finditer(r"^#### `([a-z0-9_]+)`\s*\n\n(.*?)(?=\n\n\||\n\n####|\n## |\n_Sin par)",
                             src, re.MULTILINE | re.DOTALL):
            wire = m.group(1)
            desc = m.group(2).strip().replace("\n", " ")
            desc = re.sub(r"\s*·\s*(🔎|♻️|⚠️|🖥️)\s*(solo lectura|idempotente|destructivo|requiere editor)\.?", "", desc)
            if wire and desc:
                out[wire] = desc.strip()
    return out


# ------------------------------------------------------------ generation

LEGEND = {
    "read_only": "🔎 solo lectura",
    "destructive": "⚠️ destructivo",
    "idempotent": "♻️ idempotente",
}

GROUP_TITLES = {
    "better_terrain": ("extensión Better Terrain",
                       "Adaptador del addon **Better Terrain** de Portponky: terrenos con categorías y decoración, "
                       "tipos de tile con conexión y simetría, y pintado con su solver. Responde `UNSUPPORTED` "
                       "si el addon no está instalado y activado en el proyecto."),
    "dialogic": ("extensión Dialogic 2",
                 "Herramientas para **Dialogic 2**: timelines (.dtl), personajes (.dch), variables, estilos y "
                 "glosario. Los recursos de texto se editan directamente sobre los archivos; las variables viven "
                 "en los ajustes del proyecto. Responde `UNSUPPORTED` si Dialogic no está instalado."),
    "quest_weaver": ("extensión Nexus Quest Weaver",
                     "Herramientas para **Nexus Quest Weaver** (`res://addons/quest_weaver`): blueprints de misión (.quest), "
                     "objetivos, recompensas y estado en runtime. Los blueprints son recursos binarios, así que todo pasa por "
                     "las clases de recurso del propio addon dentro del editor. Responde `UNSUPPORTED` si el addon no está "
                     "instalado."),
}


def params_table(tool):
    params = tool_params(tool)
    if not params:
        return "_Sin parámetros._"
    rows = ["| Parámetro | Tipo | Obligatorio | Descripción |", "| --- | --- | --- | --- |"]
    for p in params:
        if p["required"]:
            req = "**sí**"
        elif p["default"] is not None:
            req = "no (por defecto `%s`)" % json.dumps(p["default"])
        else:
            req = "no"
        desc = p["desc"] or "—"
        rows.append("| `%s` | %s | %s | %s |" % (p["name"], md_escape(p["type"]), req, desc))
    return "\n".join(rows)


# Markdown-safe type: pipes inside table cells must be escaped or they split the
# cell. Unions like array<string|integer> become array de string\|integer.
def md_escape(s):
    return str(s).replace("|", "\\|")


def md_type_raw(t, any_word):
    t = md_escape(t)
    if t == "any":
        return any_word
    m = re.match(r"^array<(.+)>$", t)
    if m:
        return "array de %s" % m.group(1)
    m = re.match(r"^object\{\s*(.+)\s*\}$", t)
    if m:
        keys = ", ".join(k.strip().split(":")[0] for k in m.group(1).split(","))
        return "object{%s}" % keys
    return t


# One params cell in the core-README convention: **bold** name = required,
# " = value" = default, one param per line via <br>.
def params_md(tool, lang="es"):
    params = tool_params(tool)
    if not params:
        return "— sin parámetros" if lang == "es" else "— no parameters"
    parts = []
    for p in params:
        name = "**%s**" % p["name"] if p["required"] else p["name"]
        t = md_type_raw(p["type"], "cualquier valor" if lang == "es" else "any value")
        s = "%s: %s" % (name, t)
        if p["default"] is not None and not p["required"]:
            s += " = %s" % json.dumps(p["default"], ensure_ascii=False)
        parts.append(s)
    return "<br>".join(parts)


MARKS_ES = {"read_only": "[lectura]", "idempotent": "[idempotente]", "destructive": "[destructiva]"}
MARKS_EN = {"read_only": "[read-only]", "idempotent": "[idempotent]", "destructive": "[destructive]"}


def marks(tool, table):
    out = []
    for k in ("read_only", "idempotent", "destructive"):
        if tool[k]:
            out.append(table[k])
    return " " + " ".join("`%s`" % m for m in out) if out else ""


def desc_es(tool, summaries):
    return summaries.get(tool["wire"], tool["description"])


def chips(tool):
    out = []
    if tool["read_only"]:
        out.append(LEGEND["read_only"])
    if tool["idempotent"]:
        out.append(LEGEND["idempotent"])
    if tool["destructive"]:
        out.append(LEGEND["destructive"])
    return (" · " + " · ".join(out)) if out else ""


def gen_docs_md(ext_id, tools, summaries):
    title, intro = GROUP_TITLES[ext_id]
    lines = [
        "---",
        "tool_group: %s" % ext_id,
        "addon: mcp_ext_%s" % ext_id,
        "pack: godot-mcp-extensions",
        "tools: %d" % len(tools),
        "---",
        "",
        "## Grupo `%s` — %s (%d)" % (ext_id, title, len(tools)),
        "",
        intro,
        "",
        "Grupo a demanda: actívalo con `discover_tools` (`{\"request\": [\"%s\"]}`). "
        "Los tipos son los del esquema JSON que tu cliente MCP recibe en `tools/list`; "
        "las descripciones de parámetro van tal cual viajan en el esquema (en inglés)."
        % ext_id,
        "",
        "**Leyenda:** 🔎 solo lectura · ♻️ idempotente · ⚠️ destructivo · 🖥️ requiere editor.",
        "",
        "Instalación del addon: [README de mcp_ext_%s](../addons/mcp_ext_%s/README.md)."
        % (ext_id, ext_id),
        "",
    ]
    for t in tools:
        lines.append("#### `%s`" % t["wire"])
        lines.append("")
        lines.append("%s%s" % (desc_es(t, summaries), chips(t)))
        lines.append("")
        lines.append(params_table(t))
        lines.append("")
    return "\n".join(lines)


def gen_addon_readme(ext_id, tools, summaries, manifest):
    _, intro = GROUP_TITLES[ext_id]
    req = manifest.get("requires", {})
    lines = [
        "# MCP Extension: %s" % manifest.get("name", "").replace("MCP Extension: ", ""),
        "",
        intro,
        "",
        "| | |",
        "| --- | --- |",
        "| Addon | `addons/mcp_ext_%s/` |" % ext_id,
        "| Versión | `%s` |" % manifest.get("version", "1.0.0"),
        "| Herramientas MCP | %d (grupo a demanda `%s`) |" % (len(tools), ext_id),
        "| Requiere | [%s](%s) instalado en el proyecto (`%s`) |" % (req.get("addon", "—"), req.get("url", "#"), req.get("path", "—")),
        "| Core | [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended) 2.0.0+ |",
        "",
        "## Instalación",
        "",
        "### Opción A — marketplace del panel (recomendado)",
        "",
        "Abre el panel **Godot MCP** (pestaña principal junto a 2D/3D) → pestaña **Catálogo** → busca "
        "`%s` → botón **Instalar** (o doble clic en la fila). El panel descarga el ZIP del release, lo "
        "extrae en `addons/`, recarga el catálogo y notifica a los clientes MCP (`tools/list_changed`)."
        % ext_id,
        "",
        "### Opción B — ZIP del release",
        "",
        "Descarga `%s-%s.zip` desde "
        "[releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo en la "
        "raíz del proyecto: el ZIP contiene `addons/mcp_ext_%s/`."
        % (ext_id, manifest.get("version", "1.0.0"), ext_id),
        "",
        "### Opción C — clonar el repo",
        "",
        "```bash",
        "git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions",
        "cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_%s <tu-proyecto>/addons/" % ext_id,
        "```",
        "",
        "Después: habilita el plugin **MCP Extension** en *Proyecto → Ajustes del proyecto → Plugins* "
        "(opcional; el core descubre la suite aunque el plugin esté desactivado) y pulsa `refresh_tools`.",
        "",
        "## Herramientas (%d)" % len(tools),
        "",
        "Los nombres viajan con `_` en el cable (`%s` → `%s`). Tipos según el esquema JSON "
        "que recibe el cliente; **negrita** = obligatorio, `= valor` = por defecto. "
        "`[lectura]` solo consulta, `[idempotente]` reintentable con los mismos argumentos, "
        "`[destructiva]` irreversible. Referencia completa con "
        "descripción por parámetro: [docs/%s_tools.md](../../docs/%s_tools.md)."
        % (tools[0]["name"], tools[0]["wire"], ext_id, ext_id),
        "",
        "| Herramienta | Qué hace | Parámetros |",
        "| --- | --- | --- |",
    ]
    for t in tools:
        lines.append("| `%s`%s | %s | %s |" % (t["wire"], marks(t, MARKS_ES), desc_es(t, summaries), params_md(t, "es")))
    lines.append("")
    return "\n".join(lines)


def gen_fragment(ext_id, tools, summaries, manifest):
    lines = [
        "**%d herramientas** — grupo a demanda `%s`. `[lectura]` solo consulta, "
        "`[idempotente]` reintentable con los mismos argumentos, `[destructiva]` irreversible. "
        "Tipos según el esquema JSON del catálogo; **negrita** = obligatorio, `= valor` = por defecto."
        % (len(tools), ext_id),
        "",
        "| Herramienta | Qué hace | Parámetros |",
        "| --- | --- | --- |",
    ]
    for t in tools:
        lines.append("| `%s`%s | %s | %s |" % (t["wire"], marks(t, MARKS_ES), desc_es(t, summaries), params_md(t, "es")))
    return "\n".join(lines) + "\n"


def gen_fragment_en(ext_id, tools):
    lines = [
        "**%d tools** — on-demand group `%s`. `[read-only]` queries only, "
        "`[idempotent]` safe to retry with the same arguments, `[destructive]` irreversible. "
        "Types are the JSON schema types your client receives in tools/list; **bold** = required, `= value` = default."
        % (len(tools), ext_id),
        "",
        "| Tool | Description | Parameters |",
        "| --- | --- | --- |",
    ]
    for t in tools:
        lines.append("| `%s`%s | %s | %s |" % (t["wire"], marks(t, MARKS_EN), t["description"], params_md(t, "en")))
    return "\n".join(lines) + "\n"


def read_manifest(ext_id):
    path = os.path.join(ADDONS, "mcp_ext_%s" % ext_id, "mcp_extension.json")
    return json.load(open(path, encoding="utf-8"))


def main():
    check = "--check" in sys.argv
    summaries = load_doc_summaries()
    index = {}
    failed = False
    for ext_id, suite in EXTENSIONS:
        suite_path = os.path.join(ADDONS, "mcp_ext_%s" % ext_id, "mcp_extensions", suite)
        tools = parse_suite(suite_path)
        manifest = read_manifest(ext_id)
        expected = int(manifest.get("tools", len(tools)))
        if len(tools) != expected:
            print("[FAIL] %s: manifest says %d tools, suite registers %d" % (ext_id, expected, len(tools)))
            failed = True
            continue
        print("[ok] %s: %d tools (manifest agrees)" % (ext_id, len(tools)))
        index[ext_id] = {
            "manifest": manifest,
            "tools": [{"wire": t["wire"], "name": t["name"], "desc_es": desc_es(t, summaries),
                       "desc_en": t["description"], "read_only": t["read_only"],
                       "destructive": t["destructive"], "idempotent": t["idempotent"],
                       "params": tool_params(t)} for t in tools],
        }
        if check:
            continue
        with open(os.path.join(DOCS, "%s_tools.md" % ext_id), "w", encoding="utf-8") as f:
            f.write(gen_docs_md(ext_id, tools, summaries))
        with open(os.path.join(ADDONS, "mcp_ext_%s" % ext_id, "README.md"), "w", encoding="utf-8") as f:
            f.write(gen_addon_readme(ext_id, tools, summaries, manifest))
        with open("/tmp/ext_frag_%s.md" % ext_id, "w", encoding="utf-8") as f:
            f.write(gen_fragment(ext_id, tools, summaries, manifest))
        with open("/tmp/ext_frag_en_%s.md" % ext_id, "w", encoding="utf-8") as f:
            f.write(gen_fragment_en(ext_id, tools))
    if not check:
        with open("/tmp/ext_tools_index.json", "w", encoding="utf-8") as f:
            json.dump(index, f, ensure_ascii=False, indent=2)
    if failed:
        sys.exit(1)
    print("done" + (" (check only)" if check else ""))


if __name__ == "__main__":
    main()
