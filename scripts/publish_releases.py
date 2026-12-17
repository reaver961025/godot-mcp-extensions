#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publish per-extension GitHub releases and upload the built ZIPs.

Reads the GitHub token from the `origin` remote URL (https://<token>@github.com/...)
or from the GITHUB_TOKEN environment variable. Idempotent: an existing
release with the same tag is updated (assets replaced).

Releases created:
  better_terrain-v<ver>  ->  better_terrain-<ver>.zip
  dialogic-v<ver>        ->  dialogic-<ver>.zip
  quest_weaver-v<ver>    ->  quest_weaver-<ver>.zip
  pack-v<ver>            ->  godot_mcp_extensions_pack-<ver>.zip

Usage: python3 scripts/publish_releases.py [--repo owner/name] [--dry-run]
"""

import json
import os
import subprocess
import sys
import urllib.request
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
DEFAULT_REPO = "reaver961025/godot-mcp-extensions"


def token_from_remote():
    url = subprocess.check_output(
        ["git", "-C", ROOT, "remote", "get-url", "origin"], text=True).strip()
    if "@" in url and url.startswith("https://"):
        # https://<token>@github.com/owner/name.git
        auth = url.split("https://", 1)[1].split("@", 1)[0]
        if auth and auth != "github.com":
            return auth
    return os.environ.get("GITHUB_TOKEN", "")


def repo_from_remote():
    url = subprocess.check_output(
        ["git", "-C", ROOT, "remote", "get-url", "origin"], text=True).strip()
    tail = url.rsplit("github.com/", 1)[-1]
    return tail.removesuffix(".git") if ".git" in tail else tail


class GH:
    def __init__(self, token):
        self.token = token

    def api(self, method, path, payload=None):
        url = path if path.startswith("http") else "https://api.github.com" + path
        req = urllib.request.Request(url)
        req.method = method
        req.headers["Authorization"] = "Bearer %s" % self.token
        req.headers["Accept"] = "application/vnd.github+json"
        req.headers["X-GitHub-Api-Version"] = "2022-11-28"
        req.headers["User-Agent"] = "godot-mcp-extensions-release"
        data = json.dumps(payload).encode() if payload is not None else None
        if data is not None:
            req.headers["Content-Type"] = "application/json"
        try:
            with urllib.request.urlopen(req, data) as resp:
                body = resp.read()
                return resp.status, json.loads(body) if body and body.strip().startswith(b"{") else None
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, None
            body = e.read().decode(errors="replace")
            raise SystemExit("GitHub API %s %s -> %d\n%s" % (method, path, e.code, body[:800]))

    def upload_asset(self, release_id, name, path):
        url = "https://uploads.github.com/repos/%s/releases/%d/assets?name=%s" % (
            repo_from_remote(), release_id, name)
        req = urllib.request.Request(url)
        req.method = "POST"
        req.headers["Authorization"] = "Bearer %s" % self.token
        req.headers["Accept"] = "application/vnd.github+json"
        req.headers["Content-Type"] = "application/zip"
        req.headers["User-Agent"] = "godot-mcp-extensions-release"
        with open(path, "rb") as f:
            data = f.read()
        try:
            with urllib.request.urlopen(req, data) as resp:
                return resp.status
        except urllib.error.HTTPError as e:
            raise SystemExit("asset upload %s -> %d\n%s" % (name, e.code, e.read().decode()[:800]))


def existing_release(gh, tag):
    status, rel = gh.api("GET", "/repos/%s/releases/tags/%s" % (repo_from_remote(), tag))
    return rel if status == 200 else None


def ensure_release(gh, tag, name, body, dry=False):
    rel = existing_release(gh, tag)
    if rel:
        print("release %s exists (id %s), updating metadata" % (tag, rel["id"]))
        if not dry:
            gh.api("PATCH", "/repos/%s/releases/%d" % (repo_from_remote(), rel["id"]),
                   {"name": name, "body": body})
        return rel
    print("creating release %s" % tag)
    if dry:
        return {"id": 0, "assets": []}
    status, rel = gh.api("POST", "/repos/%s/releases" % repo_from_remote(),
                         {"tag_name": tag, "name": name, "body": body,
                          "target_commitish": "main", "draft": False, "prerelease": False})
    return rel


def replace_asset(gh, rel, name, path, dry=False):
    if not dry:
        for asset in rel.get("assets", []):
            if asset["name"] == name:
                gh.api("DELETE", "/repos/%s/releases/assets/%d" % (repo_from_remote(), asset["id"]))
                print("  deleted old asset %s" % name)
        gh.upload_asset(rel["id"], name, path)
    print("  uploaded %s (%.1f KiB)" % (name, os.path.getsize(path) / 1024))


def main():
    dry = "--dry-run" in sys.argv
    token = token_from_remote()
    if not token:
        raise SystemExit("no GitHub token found (add it to the origin URL or set GITHUB_TOKEN)")
    gh = GH(token)
    status, _me = gh.api("GET", "/rate_limit") if not dry else (200, None)

    plans = []
    for ext in ["better_terrain", "dialogic", "quest_weaver"]:
        manifest = json.load(open(os.path.join(ROOT, "addons", "mcp_ext_%s" % ext, "mcp_extension.json"), encoding="utf-8"))
        ver = manifest["version"]
        zpath = os.path.join(DIST, "%s-%s.zip" % (ext, ver))
        if not os.path.exists(zpath):
            raise SystemExit("missing %s — run scripts/build_release.py first" % zpath)
        name = "MCP Extension: %s %s" % (manifest["name"].replace("MCP Extension: ", ""), ver)
        body = "\n".join([
            "## %s %s" % (manifest["name"], ver),
            "",
            manifest["description"],
            "",
            "**%d herramientas MCP** en el grupo a demanda `%s`." % (manifest["tools"], manifest["group"]),
            "",
            "Requiere en el proyecto: [%s](%s) (`%s`) y [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended) %s."
            % (manifest["requires"]["addon"], manifest["requires"]["url"], manifest["requires"]["path"], manifest["min_core_version"]),
            "",
            "### Instalar",
            "",
            "- **Marketplace del panel** — panel Godot MCP → pestaña Catálogo → Instalar (descarga e instala esto mismo).",
            "- **Manual** — descomprime `%s-%s.zip` en la raíz del proyecto: contiene `addons/mcp_ext_%s/`." % (ext, ver, ext),
            "",
            "Docs: [docs/%s_tools.md](https://github.com/%s/blob/main/docs/%s_tools.md) (parámetros con tipos)."
            % (ext, repo_from_remote(), ext),
        ])
        plans.append({"tag": "%s-v%s" % (ext, ver), "name": name, "body": body,
                      "asset": os.path.basename(zpath), "path": zpath})

    # Pack release: single version when all extensions agree.
    versions = {json.load(open(os.path.join(ROOT, "addons", "mcp_ext_%s" % e, "mcp_extension.json"), encoding="utf-8"))["version"]
                for e in ["better_terrain", "dialogic", "quest_weaver"]}
    pack_ver = versions.pop() if len(versions) == 1 else "mixed"
    pack_path = os.path.join(DIST, "godot_mcp_extensions_pack-%s.zip" % pack_ver)
    if not os.path.exists(pack_path):
        raise SystemExit("missing %s — run scripts/build_release.py first" % pack_path)
    plans.append({
        "tag": "pack-v%s" % pack_ver,
        "name": "godot-mcp-extensions pack %s" % pack_ver,
        "body": "\n".join([
            "## Pack completo — las tres extensiones",
            "",
            "Contiene `addons/mcp_ext_better_terrain/`, `addons/mcp_ext_dialogic/` y "
            "`addons/mcp_ext_quest_weaver/` (47 herramientas MCP).",
            "",
            "Descomprime el ZIP en la raíz del proyecto o instálalo desde el marketplace del panel "
            "(pestaña Catálogo). Cada extensión también tiene su release individual.",
        ]),
        "asset": os.path.basename(pack_path),
        "path": pack_path,
    })

    for plan in plans:
        rel = ensure_release(gh, plan["tag"], plan["name"], plan["body"], dry)
        replace_asset(gh, rel, plan["asset"], plan["path"], dry)
    print("\nreleases published to https://github.com/%s/releases" % repo_from_remote())


if __name__ == "__main__":
    main()
