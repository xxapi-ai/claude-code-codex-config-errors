#!/usr/bin/env python3
"""每天查一次各软件的最新正式版，写进 data/versions.json、docs/versions.md 和 README 的版本表。

数据只来自官方公开接口：GitHub Releases（/releases/latest，不含预发布版）和 npm registry 的 dist-tags。
只有版本号变了才改文件（不为了“看起来新”改日期）。只用 Python 标准库，GitHub Actions 和本地都能直接跑：

    python3 scripts/update_versions.py            # 有变化就写文件，打印变化
    python3 scripts/update_versions.py --check    # 只打印查到的版本，不写文件
"""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "versions.json"
PAGE = ROOT / "docs" / "versions.md"
README = ROOT / "README.md"
BEIJING = timezone(timedelta(hours=8))
START, END = "<!-- versions:start -->", "<!-- versions:end -->"

# 每个软件：GitHub 仓库（取 releases/latest 的版本、日期和更新说明），可选 npm 包（核对 latest 标签）。
# summary: "bullets" 取更新说明里前几条列表项；"paragraph" 取第一段正文（CC Switch 的说明开头就是中文概述）。
SOFTWARE = [
    {"key": "claude-code", "name": "Claude Code", "repo": "anthropics/claude-code", "npm": "@anthropic-ai/claude-code",
     "guide": ("安装与配置", "docs/02-claude-code.md"), "summary": "bullets"},
    {"key": "codex-cli", "name": "Codex CLI", "repo": "openai/codex", "npm": "@openai/codex",
     "guide": ("安装与配置", "docs/03-codex-cli.md"), "summary": "bullets"},
    {"key": "cc-switch", "name": "CC Switch", "repo": "farion1231/cc-switch", "npm": None,
     "guide": ("下载与配置", "docs/05-cc-switch.md"), "summary": "paragraph"},
    {"key": "cherry-studio", "name": "Cherry Studio", "repo": "CherryHQ/cherry-studio", "npm": None,
     "guide": ("下载与配置", "docs/07-cherry-studio.md"), "summary": "bullets"},
]
MAX_BULLETS = 5
MAX_CHARS = 160


def get_json(url):
    headers = {"User-Agent": "claude-code-codex-guide-version-bot", "Accept": "application/json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def plain(text):
    """去掉 Markdown 链接和加粗（行内代码保留），截断过长的一行。"""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").strip()
    if len(text) > MAX_CHARS:
        text = text[: MAX_CHARS - 1] + "…"
    if text.count("`") % 2:  # 截断切开了行内代码：去掉反引号，免得后面整段变成代码
        text = text.replace("`", "")
    return text


def summarize(body, mode):
    lines = [line.rstrip() for line in (body or "").splitlines()]
    if mode == "paragraph":
        for line in lines:
            if line and not line.startswith(("#", "**[", "[", "<", "---", ">", "|")):
                return [plain(line)]
        mode = "bullets"
    bullets = [plain(line[2:]) for line in lines if re.match(r"^[-*] \S", line)]
    return bullets[:MAX_BULLETS]


def fetch(item):
    release = get_json(f"https://api.github.com/repos/{item['repo']}/releases/latest")
    version = re.sub(r"^(rust-)?v", "", release["tag_name"])
    entry = {
        "name": item["name"],
        "version": version,
        "published": release["published_at"][:10],
        "release_url": release["html_url"],
        "summary": summarize(release.get("body"), item["summary"]),
        "guide": list(item["guide"]),
        "source": f"https://github.com/{item['repo']}/releases",
    }
    if item["npm"]:
        tags = get_json(f"https://registry.npmjs.org/-/package/{item['npm']}/dist-tags")
        entry["npm"] = {"package": item["npm"], "latest": tags.get("latest"), "stable": tags.get("stable")}
    return entry


def render_table(data):
    rows = ["| 软件 | 最新正式版 | 发布日期（UTC） | 教程 |", "| --- | --- | --- | --- |"]
    for item in data["software"].values():
        version = f"[{item['version']}]({item['release_url']})"
        text, path = item["guide"]
        rows.append(f"| {item['name']} | {version} | {item['published']} | [{text}]({path}) |")
    return "\n".join(rows) + f"\n\n数据来自各软件官方 GitHub Releases 和 npm，每天自动检查，版本变化时更新（最近一次变化：{data['changed']}）。更新说明摘要见 [docs/versions.md](docs/versions.md)。"


def render_page(data):
    out = [
        "# Claude Code、Codex、CC Switch、Cherry Studio 最新版本号与更新说明",
        "",
        "这一页由 GitHub Actions 每天自动检查一次，数据来自各软件官方 GitHub Releases 和 npm registry，版本变化时才更新。"
        "更新说明摘要是官方原文的前几条，完整内容请点版本号看官方发布页。",
        "",
        f"最近一次版本变化：{data['changed']}（北京时间）",
        "",
    ]
    for item in data["software"].values():
        out += [f"## {item['name']} {item['version']}", "",
                f"- 发布日期（UTC）：{item['published']}",
                f"- 官方发布页：{item['release_url']}"]
        if item.get("npm"):
            npm = item["npm"]
            stable = f"，stable 标签 {npm['stable']}" if npm.get("stable") else ""
            out.append(f"- npm：`{npm['package']}` latest 标签 {npm['latest']}{stable}")
        text, path = item["guide"]
        out.append(f"- 教程：[{item['name']} {text}]({path.removeprefix('docs/')})")
        out += ["", "更新说明摘要（官方原文节选）：", ""]
        out += [f"> - {line}" for line in item["summary"]] or ["> 官方这一版没有写更新说明。"]
        out.append("")
    out += ["升级后怎么配置、遇到报错怎么办，见 [配置与报错手册首页](../README.md) 和 [常见报错排查](09-errors.md)。", ""]
    return "\n".join(out)


def main():
    check_only = "--check" in sys.argv
    software = {item["key"]: fetch(item) for item in SOFTWARE}
    for item in software.values():
        npm = item.get("npm") or {}
        print(f"{item['name']}: {item['version']} ({item['published']}) npm latest={npm.get('latest', '-')}")
    if check_only:
        return
    old = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else {}
    versions = lambda d: {k: (v["version"], (v.get("npm") or {}).get("latest")) for k, v in (d.get("software") or {}).items()}
    if old and versions(old) == versions({"software": software}):
        print("版本没有变化，不改文件")
        return
    data = {"changed": datetime.now(BEIJING).strftime("%Y-%m-%d"), "software": software}
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    PAGE.write_text(render_page(data), encoding="utf-8")
    readme = README.read_text(encoding="utf-8")
    if START in readme and END in readme:
        head, rest = readme.split(START, 1)
        README.write_text(head + START + "\n" + render_table(data) + "\n" + END + rest.split(END, 1)[1], encoding="utf-8")
    print("已更新 data/versions.json、docs/versions.md、README.md")


if __name__ == "__main__":
    main()
