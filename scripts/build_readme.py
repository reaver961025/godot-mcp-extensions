#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble README.md (Spanish) and README.en.md (English) from ground truth.

The prose lives in readme_templates.py; the tool tables are generated from
the GDScript suites with gen_tool_docs.py and spliced in at the
{{better_terrain}}, {{dialogic}} and {{quest_weaver}} markers, so the
published READMEs can never show a tool, parameter, type, mark or count
that the code does not register.

Usage:
    python3 scripts/build_readme.py           # rewrite both READMEs
    python3 scripts/build_readme.py --check   # CI: verify without writing
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gen_tool_docs as gtd  # noqa: E402
from readme_templates import EN, ES  # noqa: E402


def fragments(lang):
    summaries = gtd.load_doc_summaries()
    out = {}
    for ext_id, suite in gtd.EXTENSIONS:
        suite_path = os.path.join(gtd.ADDONS, "mcp_ext_%s" % ext_id, "mcp_extensions", suite)
        tools = gtd.parse_suite(suite_path)
        manifest = gtd.read_manifest(ext_id)
        expected = int(manifest.get("tools", len(tools)))
        if len(tools) != expected:
            raise SystemExit("[FAIL] %s: manifest says %d tools, suite registers %d"
                              % (ext_id, expected, len(tools)))
        if lang == "es":
            out[ext_id] = gtd.gen_fragment(ext_id, tools, summaries, manifest).strip()
        else:
            out[ext_id] = gtd.gen_fragment_en(ext_id, tools).strip()
    return out


def build(template, frags):
    for ext_id, frag in frags.items():
        template = template.replace("{{%s}}" % ext_id, frag)
    return template


def main():
    check = "--check" in sys.argv
    ok = True
    for lang, template, path in (("es", ES, "README.md"), ("en", EN, "README.en.md")):
        text = build(template, fragments(lang)).rstrip() + "\n"
        full = os.path.join(gtd.ROOT, path)
        if check:
            current = open(full, encoding="utf-8").read() if os.path.exists(full) else ""
            if current != text:
                print("[FAIL] %s is out of date — run scripts/build_readme.py" % path)
                ok = False
            else:
                print("[ok] %s up to date" % path)
        else:
            with open(full, "w", encoding="utf-8") as f:
                f.write(text)
            print("[ok] wrote %s (%d lines)" % (path, text.count("\n")))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
