#!/usr/bin/env python3
"""扫描本机家目录下所有 skill（SKILL.md），按名称去重，输出 Markdown 目录。

用法：python3 scan_skills.py [输出文件]   # 不给输出文件则打印到标准输出
"""
import os
import sys
from datetime import datetime

# 跳过依赖、缓存、临时和系统目录：其中的 SKILL.md 是副本或与 skill 无关，且扫描成本高
SKIP_DIRS = {
    "node_modules", ".git", "Library", ".Trash", ".cache", ".npm", ".venv",
    "venv", "site-packages", "__pycache__", ".tmp", "tmp",
}


def parse_frontmatter(path):
    """读取 SKILL.md 开头 --- 之间的 name、description、disable-model-invocation。"""
    meta = {}
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            lines = f.read(20000).splitlines()
    except OSError:
        return meta
    if not lines or lines[0].strip() != "---":
        return meta
    key = None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line[:1] in (" ", "\t") and key:  # 多行值（| 或 > 块）
            meta[key] = (meta[key] + " " + line.strip()).strip()
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip()
            meta[key] = "" if value in ("|", ">", "|-", ">-") else value.strip("'\"")
    return meta


def scan(root):
    found = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        if "SKILL.md" not in filenames:
            continue
        path = os.path.join(dirpath, "SKILL.md")
        meta = parse_frontmatter(path)
        name = meta.get("name") or os.path.basename(dirpath)
        mtime = os.path.getmtime(path)
        found.setdefault(name, []).append((mtime, path, meta))
    return found


def cell(text, limit=120):
    text = " ".join(str(text).split()).replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def render(found, root):
    rows = [
        f"# 本机 skill 目录（扫描于 {datetime.now():%Y-%m-%d %H:%M}，根目录 {root}）",
        "",
        "同名 skill 只列最新的一份，其余副本数见“副本”列。“仅手动”表示 disable-model-invocation: true。",
        "",
        "| 名称 | 说明 | 仅手动 | 路径（最新） | 副本 |",
        "|---|---|---|---|---|",
    ]
    for name in sorted(found, key=str.lower):
        copies = sorted(found[name], key=lambda x: x[0], reverse=True)
        _, path, meta = copies[0]
        manual = "是" if str(meta.get("disable-model-invocation", "")).lower() == "true" else ""
        rows.append(
            f"| {cell(name, 60)} | {cell(meta.get('description', ''))} | {manual} "
            f"| {path} | {len(copies)} |"
        )
    rows.append("")
    rows.append(f"共 {len(found)} 个不同的 skill。")
    return "\n".join(rows) + "\n"


def main():
    root = os.path.expanduser("~")
    output = render(scan(root), root)
    if len(sys.argv) > 1:
        target = sys.argv[1]
        os.makedirs(os.path.dirname(os.path.abspath(target)), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"已写入 {target}")
    else:
        sys.stdout.write(output)


if __name__ == "__main__":
    main()
