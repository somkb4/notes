#!/usr/bin/env python3
"""
CloudSec Notes Static Site Builder + Local Markdown Editor Server
Scans topic subfolders containing Markdown (.md) notes (from Obsidian, Zed, or VS Code)
and compiles them into a single, zero-dependency index.html for localhost & GitHub Pages.

Features:
  - Local mode (--serve): Enables "Edit" & "+ New Note" in the browser, writing directly
    to your real .md files on disk so Obsidian, Zed, and VS Code stay 100% in sync.
  - GitHub Pages mode: Automatically hides Edit / + New Note buttons on static hosts.

Usage:
  python3 build.py           # Build index.html once
  python3 build.py --serve   # Build, watch for .md changes, and serve on http://localhost:8000
  python3 build.py --port 3000 --serve
"""

import argparse
import datetime
import functools
import http.server
import json
import os
import re
import socketserver
import subprocess
import threading
import time
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = ROOT_DIR / "index.html"

IGNORE_DIRS = {
    ".git", ".github", ".obsidian", ".vscode", ".idea", ".docusaurus",
    "node_modules", "dist", "build", "__pycache__", "assets", "images", "static", "scripts"
}

ACRONYMS = {"cli", "dns", "ssh", "api", "http", "https", "tcp", "udp", "ip", "aws", "gcp", "iam", "ssl", "tls", "vpn", "sql", "os", "ci", "cd"}


def clean_title(filename_stem: str) -> str:
    name = re.sub(r"^\d+[_\-\s]+", "", filename_stem).strip()
    name = re.sub(r"[_\-]+", " ", name).strip()
    if not name:
        name = filename_stem
    words = []
    for w in name.split():
        if w.lower() in ACRONYMS:
            words.append(w.upper())
        elif any(c.isupper() for c in w[1:]):
            words.append(w)
        else:
            words.append(w.capitalize())
    return " ".join(words)


def parse_frontmatter(text: str):
    meta = {}
    body = text
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n?", text, re.DOTALL)
    if match:
        raw_meta = match.group(1)
        body = text[match.end():]
        for line in raw_meta.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip().strip('"').strip("'")
    return meta, body


def get_modified_timestamp(file_path: Path) -> float:
    try:
        res = subprocess.run(
            ["git", "log", "-1", "--format=%ct", "--", str(file_path)],
            cwd=str(ROOT_DIR),
            capture_output=True,
            text=True,
            timeout=2,
        )
        ts = res.stdout.strip()
        if ts.isdigit():
            return float(ts)
    except Exception:
        pass
    return file_path.stat().st_mtime


def slugify(value: str) -> str:
    s = re.sub(r"[^\w\s-]", "", value.lower()).strip()
    return re.sub(r"[\s_-]+", "-", s)


def scan_notes():
    topics = []
    all_notes = []

    subdirs = sorted(
        [p for p in ROOT_DIR.iterdir() if p.is_dir() and not p.name.startswith(".") and p.name not in IGNORE_DIRS],
        key=lambda p: p.name.lower(),
    )

    for folder in subdirs:
        md_files = sorted(
            [f for f in folder.rglob("*.md") if not any(part.startswith(".") for part in f.relative_to(ROOT_DIR).parts)],
            key=lambda f: f.name.lower(),
        )
        if not md_files:
            continue

        topic_id = slugify(folder.name)
        topic_name = folder.name if any(c.isupper() for c in folder.name) else clean_title(folder.name)
        topic_notes = []

        for md_path in md_files:
            raw = md_path.read_text(encoding="utf-8", errors="replace")
            meta, body = parse_frontmatter(raw)

            title = meta.get("title")
            if not title:
                h1 = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
                if h1:
                    title = h1.group(1).strip()
                else:
                    title = clean_title(md_path.stem)

            ts = get_modified_timestamp(md_path)
            date_str = datetime.datetime.fromtimestamp(ts).strftime("%d %b %Y")
            note_id = f"{topic_id}/{slugify(md_path.stem)}"

            note_obj = {
                "id": note_id,
                "topicId": topic_id,
                "topicName": topic_name,
                "folderName": folder.name,
                "title": title,
                "fileName": md_path.relative_to(ROOT_DIR).as_posix(),
                "date": date_str,
                "timestamp": ts,
                "content": body.strip(),
            }
            topic_notes.append(note_obj)
            all_notes.append(note_obj)

        topics.append({
            "id": topic_id,
            "name": topic_name,
            "folderName": folder.name,
            "count": len(topic_notes),
            "notes": topic_notes,
        })

    recent = sorted(all_notes, key=lambda n: n["timestamp"], reverse=True)[:6]
    return {"topics": topics, "recent": recent, "builtAt": datetime.datetime.now().strftime("%d %b %Y, %H:%M")}


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CloudSec Notes</title>
  <style>
    /* =========================================
       ASTIGMATISM-FRIENDLY THEMES
       ========================================= */
    :root {
      --bg-canvas: #f8f7f4;
      --bg-surface: #ffffff;
      --bg-hover: #efeee9;
      --bg-code: #f0efe9;
      --text-primary: #22252a;
      --text-secondary: #5c626d;
      --border: #e4e2dc;
      --accent: #4f5d75;
      --accent-soft: #e8ecf2;
      --syn-kw: #6b4c9a;       /* muted purple - keywords */
      --syn-cmd: #2b6cb0;      /* calm steel blue - commands/functions */
      --syn-str: #2f7d4c;      /* soft forest green - strings */
      --syn-num: #b45309;      /* warm amber - numbers/flags */
      --syn-var: #9b3d54;      /* muted rose - variables */
      --syn-cmt: #7a828e;      /* soft gray - comments */
      --syn-op: #5c626d;       /* operators */
      --sidebar-w: 265px;
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace;
      --tracking: 0;
    }

    [data-theme="dark"] {
      --bg-canvas: #24282e;
      --bg-surface: #2b3038;
      --bg-hover: #343a44;
      --bg-code: #1f2329;
      --text-primary: #d4d8df;
      --text-secondary: #98a0ac;
      --border: #3a404b;
      --accent: #8fa3bf;
      --accent-soft: #313946;
      --syn-kw: #b48ead;       /* Nord soft purple - keywords */
      --syn-cmd: #88c0d0;      /* Nord frost blue - commands/functions */
      --syn-str: #a3be8c;      /* Nord sage green - strings */
      --syn-num: #d08770;      /* Nord warm peach - numbers/flags */
      --syn-var: #ebcb8b;      /* Nord soft sand - variables */
      --syn-cmt: #7b8494;      /* muted slate - comments */
      --syn-op: #81a1c1;       /* soft steel - operators */
      --tracking: 0.012em;
    }

    * { box-sizing: border-box; }

    html, body {
      margin: 0;
      padding: 0;
      background: var(--bg-canvas);
      color: var(--text-primary);
      font-family: var(--font-sans);
      font-size: 15px;
      line-height: 1.7;
      letter-spacing: var(--tracking);
      -webkit-font-smoothing: antialiased;
    }

    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }

    /* =========================================
       TOP NAVBAR
       ========================================= */
    .topbar {
      position: sticky;
      top: 0;
      z-index: 30;
      height: 52px;
      background: var(--bg-surface);
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 1.25rem;
      gap: 1rem;
    }

    .brand {
      font-weight: 650;
      font-size: 0.98rem;
      color: var(--text-primary);
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.5rem;
      white-space: nowrap;
    }

    .topbar-right {
      display: flex;
      align-items: center;
      gap: 0.55rem;
    }

    .global-search {
      width: 220px;
      padding: 0.35rem 0.7rem;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: var(--bg-canvas);
      color: var(--text-primary);
      font-size: 0.84rem;
      outline: none;
    }
    .global-search:focus { border-color: var(--accent); }

    .icon-btn {
      background: transparent;
      border: 1px solid var(--border);
      color: var(--text-primary);
      border-radius: 7px;
      padding: 0.32rem 0.65rem;
      font-size: 0.82rem;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }
    .icon-btn:hover { background: var(--bg-hover); }
    .icon-btn.primary {
      background: var(--accent);
      color: #ffffff;
      border-color: var(--accent);
    }
    .icon-btn.primary:hover { opacity: 0.9; }

    /* =========================================
       HOMEPAGE VIEW
       ========================================= */
    .home-wrap {
      max-width: 880px;
      margin: 0 auto;
      padding: 2.75rem 1.5rem 5rem;
    }

    .home-section { margin-bottom: 3rem; }

    .section-heading {
      font-size: 0.82rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-secondary);
      margin: 0 0 1rem;
    }

    .topic-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(245px, 1fr));
      gap: 0.9rem;
    }

    .topic-card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 1.1rem 1.2rem;
      cursor: pointer;
      transition: border-color 0.15s ease, background-color 0.15s ease;
    }
    .topic-card:hover {
      border-color: var(--accent);
      background: var(--bg-hover);
    }

    .topic-card-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.35rem;
    }

    .topic-title { font-weight: 600; font-size: 1rem; }

    .count-pill {
      font-size: 0.74rem;
      color: var(--text-secondary);
      background: var(--bg-code);
      padding: 0.1rem 0.5rem;
      border-radius: 999px;
    }

    .topic-preview {
      margin: 0;
      font-size: 0.84rem;
      color: var(--text-secondary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .recent-list { display: flex; flex-direction: column; }

    .recent-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0.7rem 0.6rem;
      border-bottom: 1px solid var(--border);
      border-radius: 6px;
      cursor: pointer;
      gap: 1rem;
    }
    .recent-row:hover { background: var(--bg-hover); }

    .recent-title { font-weight: 500; font-size: 0.94rem; }

    .recent-meta {
      display: flex;
      align-items: center;
      gap: 0.7rem;
      font-size: 0.78rem;
      color: var(--text-secondary);
      white-space: nowrap;
    }

    .topic-tag {
      background: var(--bg-code);
      padding: 0.12rem 0.5rem;
      border-radius: 5px;
    }

    /* =========================================
       2-COLUMN LIBDOC READER VIEW
       ========================================= */
    .reader-layout {
      display: flex;
      min-height: calc(100vh - 52px);
      position: relative;
    }

    .sidebar {
      width: var(--sidebar-w);
      min-width: var(--sidebar-w);
      background: var(--bg-surface);
      border-right: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      height: calc(100vh - 52px);
      position: sticky;
      top: 52px;
      transition: margin-left 0.18s ease, opacity 0.18s ease;
    }

    .sidebar.collapsed {
      margin-left: calc(var(--sidebar-w) * -1);
      opacity: 0;
      pointer-events: none;
    }

    .sidebar-header {
      padding: 0.85rem 0.85rem 0.65rem;
      border-bottom: 1px solid var(--border);
    }

    .sidebar-title-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.6rem;
    }

    .sidebar-topic-name {
      font-weight: 650;
      font-size: 1.02rem;
    }

    .sidebar-actions { display: flex; gap: 0.3rem; }

    .mini-btn {
      background: transparent;
      border: 1px solid var(--border);
      color: var(--text-secondary);
      border-radius: 5px;
      padding: 0.15rem 0.45rem;
      font-size: 0.78rem;
      cursor: pointer;
    }
    .mini-btn:hover { background: var(--bg-hover); color: var(--text-primary); }

    .sidebar-search-wrap { position: relative; }

    .sidebar-search {
      width: 100%;
      padding: 0.35rem 1.6rem 0.35rem 0.6rem;
      border: 1px solid var(--border);
      border-radius: 6px;
      background: var(--bg-canvas);
      color: var(--text-primary);
      font-size: 0.82rem;
      outline: none;
    }
    .sidebar-search:focus { border-color: var(--accent); }

    .clear-search {
      position: absolute;
      right: 6px;
      top: 50%;
      transform: translateY(-50%);
      background: none;
      border: none;
      color: var(--text-secondary);
      cursor: pointer;
      font-size: 0.9rem;
      display: none;
    }

    .sidebar-count-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0.5rem 0.85rem 0.25rem;
    }

    .sidebar-count {
      font-size: 0.75rem;
      font-weight: 600;
      color: var(--text-secondary);
    }

    .new-note-link {
      background: none;
      border: none;
      color: var(--accent);
      font-size: 0.76rem;
      font-weight: 600;
      cursor: pointer;
      padding: 0.1rem 0.25rem;
    }
    .new-note-link:hover { text-decoration: underline; }

    .sidebar-list {
      overflow-y: auto;
      padding: 0.25rem 0.55rem 1.5rem;
      flex: 1;
    }

    .sidebar-item {
      display: block;
      width: 100%;
      text-align: left;
      background: transparent;
      border: none;
      color: var(--text-primary);
      padding: 0.34rem 0.55rem;
      border-radius: 5px;
      font-size: 0.85rem;
      line-height: 1.35;
      cursor: pointer;
      margin-bottom: 1px;
    }
    .sidebar-item:hover { background: var(--bg-hover); }
    .sidebar-item.active {
      background: var(--accent-soft);
      font-weight: 600;
      color: var(--text-primary);
    }

    .reopen-btn {
      position: fixed;
      left: 12px;
      top: 64px;
      z-index: 20;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      color: var(--text-primary);
      border-radius: 6px;
      padding: 0.3rem 0.6rem;
      font-size: 0.82rem;
      cursor: pointer;
      display: none;
    }
    .reopen-btn.visible { display: inline-flex; align-items: center; gap: 0.3rem; }
    .reopen-btn:hover { background: var(--bg-hover); }

    /* =========================================
       ARTICLE READING & EDITING AREA
       ========================================= */
    .reader-main {
      flex: 1;
      padding: 2rem 2.75rem 5rem;
      min-width: 0;
    }

    .article {
      max-width: 78ch;
      margin: 0;
    }

    .article-top-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 1rem;
      margin-bottom: 1.25rem;
      flex-wrap: wrap;
    }

    .article-meta {
      font-size: 0.8rem;
      color: var(--text-secondary);
      display: flex;
      gap: 1rem;
      flex-wrap: wrap;
    }

    .editor-pane {
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
    }

    .editor-filename {
      width: 100%;
      padding: 0.45rem 0.7rem;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: var(--bg-surface);
      color: var(--text-primary);
      font-family: var(--font-mono);
      font-size: 0.85rem;
      outline: none;
    }
    .editor-filename:focus { border-color: var(--accent); }

    .editor-textarea {
      width: 100%;
      min-height: 62vh;
      padding: 1rem;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: var(--bg-surface);
      color: var(--text-primary);
      font-family: var(--font-mono);
      font-size: 0.88rem;
      line-height: 1.6;
      resize: vertical;
      outline: none;
    }
    .editor-textarea:focus { border-color: var(--accent); }

    .editor-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 0.6rem;
    }

    .editor-status {
      font-size: 0.8rem;
      color: var(--text-secondary);
    }

    .markdown h1 {
      font-size: 1.9rem;
      font-weight: 650;
      letter-spacing: -0.02em;
      margin: 0 0 1.2rem;
      line-height: 1.25;
    }

    .markdown h2, .markdown h3, .markdown h4 {
      scroll-margin-top: 72px;
    }

    .markdown h2 {
      font-size: 1.3rem;
      font-weight: 600;
      margin: 2.1rem 0 0.75rem;
      padding-bottom: 0.35rem;
      border-bottom: 1px solid var(--border);
    }

    .markdown h3 { font-size: 1.08rem; font-weight: 600; margin: 1.6rem 0 0.5rem; }
    .markdown h4 { font-size: 0.96rem; font-weight: 600; margin: 1.2rem 0 0.4rem; }
    .markdown p { margin: 0 0 0.95rem; }
    .markdown ul, .markdown ol { margin: 0 0 1rem; padding-left: 1.45rem; }
    .markdown li { margin-bottom: 0.3rem; }
    .markdown hr { border: none; border-top: 1px solid var(--border); margin: 1.8rem 0; }

    .markdown blockquote {
      margin: 1rem 0;
      padding: 0.6rem 1rem;
      border-left: 3px solid var(--accent);
      background: var(--bg-surface);
      color: var(--text-secondary);
      border-radius: 0 6px 6px 0;
    }

    .markdown code {
      font-family: var(--font-mono);
      font-size: 0.86em;
      background: var(--bg-code);
      padding: 0.14rem 0.36rem;
      border-radius: 4px;
    }

    .code-wrap {
      position: relative;
      margin: 1rem 0 1.25rem;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: var(--bg-code);
      overflow: hidden;
    }

    .code-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0.3rem 0.75rem;
      border-bottom: 1px solid var(--border);
      font-size: 0.73rem;
      color: var(--text-secondary);
      font-family: var(--font-mono);
    }

    .copy-btn {
      background: transparent;
      border: 1px solid var(--border);
      color: var(--text-secondary);
      border-radius: 4px;
      padding: 0.12rem 0.45rem;
      font-size: 0.72rem;
      cursor: pointer;
    }
    .copy-btn:hover { background: var(--bg-hover); color: var(--text-primary); }

    .code-wrap pre {
      margin: 0;
      padding: 0.85rem 1rem;
      overflow-x: auto;
      font-family: var(--font-mono);
      font-size: 0.85rem;
      line-height: 1.55;
    }
    .code-wrap pre code { background: none; padding: 0; font-size: inherit; }
    .code-bar span { color: var(--syn-cmd); font-weight: 600; }
    .markdown :not(pre) > code { color: var(--syn-var); }
    .tok-kw { color: var(--syn-kw); font-weight: 500; }
    .tok-cmd { color: var(--syn-cmd); }
    .tok-str { color: var(--syn-str); }
    .tok-num { color: var(--syn-num); }
    .tok-var { color: var(--syn-var); }
    .tok-cmt { color: var(--syn-cmt); font-style: italic; }
    .tok-op { color: var(--syn-op); }

    .markdown table {
      width: 100%;
      border-collapse: collapse;
      margin: 1rem 0 1.3rem;
      font-size: 0.9rem;
    }
    .markdown th, .markdown td {
      border: 1px solid var(--border);
      padding: 0.5rem 0.75rem;
      text-align: left;
    }
    .markdown th { background: var(--bg-surface); font-weight: 600; }

    .pager {
      margin-top: 3rem;
      padding-top: 1.25rem;
      border-top: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      gap: 1rem;
    }

    .pager-btn {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      color: var(--text-primary);
      padding: 0.55rem 0.9rem;
      border-radius: 8px;
      font-size: 0.85rem;
      cursor: pointer;
      max-width: 48%;
      text-align: left;
    }
    .pager-btn:hover { border-color: var(--accent); background: var(--bg-hover); }
    .pager-label { display: block; font-size: 0.72rem; color: var(--text-secondary); }

    /* =========================================
       RIGHT-HAND TABLE OF CONTENTS
       ========================================= */
    .toc-sidebar {
      width: 230px;
      min-width: 230px;
      padding: 2rem 1.25rem 2rem 0.5rem;
      height: calc(100vh - 52px);
      position: sticky;
      top: 52px;
      overflow-y: auto;
      flex-shrink: 0;
    }

    .toc-title {
      font-size: 0.74rem;
      font-weight: 650;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-secondary);
      margin: 0 0 0.65rem 0.65rem;
    }

    .toc-list {
      display: flex;
      flex-direction: column;
      border-left: 1px solid var(--border);
    }

    .toc-item {
      display: block;
      width: 100%;
      text-align: left;
      background: transparent;
      border: none;
      border-left: 2px solid transparent;
      margin-left: -1px;
      padding: 0.28rem 0.4rem 0.28rem 0.7rem;
      font-size: 0.8rem;
      line-height: 1.4;
      color: var(--text-secondary);
      cursor: pointer;
      transition: color 0.12s ease, border-color 0.12s ease;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .toc-item:hover {
      color: var(--text-primary);
    }

    .toc-item.active {
      color: var(--accent);
      border-left-color: var(--accent);
      font-weight: 600;
    }

    .toc-item.toc-h3 { padding-left: 1.25rem; font-size: 0.78rem; }
    .toc-item.toc-h4 { padding-left: 1.8rem; font-size: 0.76rem; }

    .hidden { display: none !important; }

    @media (max-width: 1120px) {
      .toc-sidebar { display: none !important; }
    }

    @media (max-width: 780px) {
      .global-search { width: 140px; }
      .reader-main { padding: 1.5rem 1.25rem 4rem; }
      .sidebar { position: fixed; z-index: 25; box-shadow: 4px 0 18px rgba(0,0,0,0.12); }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="brand" id="homeBtn">CloudSec Notes</div>
    <div class="topbar-right">
      <input id="globalSearch" class="global-search" type="search" placeholder="Filter notes ( / )" />
      <button id="themeToggle" class="icon-btn" type="button">Soft Dark</button>
    </div>
  </header>

  <!-- HOMEPAGE -->
  <main id="homeView" class="home-wrap">
    <section class="home-section">
      <h2 class="section-heading">Topics</h2>
      <div id="topicGrid" class="topic-grid"></div>
    </section>

    <section class="home-section">
      <h2 class="section-heading" id="recentHeading">Recently Updated</h2>
      <div id="recentList" class="recent-list"></div>
    </section>
  </main>

  <!-- 2-COLUMN READER -->
  <div id="readerView" class="reader-layout hidden">
    <button id="reopenSidebar" class="reopen-btn" type="button">&#8250; Notes</button>

    <aside id="sidebar" class="sidebar">
      <div class="sidebar-header">
        <div class="sidebar-title-row">
          <span id="sidebarTopicTitle" class="sidebar-topic-name"></span>
          <div class="sidebar-actions">
            <button id="backHomeBtn" class="mini-btn" type="button" title="All topics">Topics</button>
            <button id="collapseSidebar" class="mini-btn" type="button" title="Hide side panel">&#8249;</button>
          </div>
        </div>
        <div class="sidebar-search-wrap">
          <input id="sidebarSearch" class="sidebar-search" type="text" placeholder="Search in topic..." />
          <button id="clearSidebarSearch" class="clear-search" type="button">&times;</button>
        </div>
      </div>
      <div class="sidebar-count-row">
        <span id="sidebarCount" class="sidebar-count"></span>
        <button id="newNoteBtn" class="new-note-link hidden" type="button">+ New Note</button>
      </div>
      <nav id="sidebarList" class="sidebar-list"></nav>
    </aside>

    <main class="reader-main">
      <article class="article">
        <div class="article-top-row">
          <div id="articleMeta" class="article-meta"></div>
          <button id="editBtn" class="icon-btn hidden" type="button">&#9998; Edit</button>
        </div>

        <!-- Read Mode -->
        <div id="articleBody" class="markdown"></div>

        <!-- Edit Mode (Localhost Only) -->
        <div id="editorPane" class="editor-pane hidden">
          <input id="editorFilename" class="editor-filename hidden" type="text" placeholder="new-note-name.md" />
          <textarea id="editorTextarea" class="editor-textarea" spellcheck="false"></textarea>
          <div class="editor-bar">
            <span id="editorStatus" class="editor-status">Saves directly to your local .md file</span>
            <div style="display:flex; gap:0.5rem;">
              <button id="cancelEditBtn" class="icon-btn" type="button">Cancel</button>
              <button id="saveEditBtn" class="icon-btn primary" type="button">Save to Disk</button>
            </div>
          </div>
        </div>

        <div id="pager" class="pager"></div>
      </article>
    </main>

    <aside id="tocSidebar" class="toc-sidebar hidden" aria-label="Table of contents">
      <div class="toc-title">On this page</div>
      <nav id="tocList" class="toc-list"></nav>
    </aside>
  </div>

  <script>
    const DATA = __NOTES_DATA__;
    const IS_LOCAL = ['localhost', '127.0.0.1'].includes(window.location.hostname);

    // =========================================
    // THEME HANDLING (Light / Soft Dark)
    // =========================================
    const themeBtn = document.getElementById('themeToggle');
    function applyTheme(theme) {
      document.documentElement.setAttribute('data-theme', theme);
      localStorage.setItem('cloudsec-theme', theme);
      themeBtn.textContent = theme === 'dark' ? 'Light' : 'Soft Dark';
    }
    applyTheme(localStorage.getItem('cloudsec-theme') || 'light');
    themeBtn.addEventListener('click', () => {
      const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      applyTheme(next);
    });

    // =========================================
    // ZERO-DEPENDENCY MARKDOWN RENDERER
    // =========================================
    function escapeHtml(s) {
      return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    function highlightCode(raw, lang) {
      const l = (lang || '').toLowerCase();
      const isShell = ['sh', 'bash', 'shell', 'zsh', 'fish', 'console'].includes(l);
      const isPy = ['py', 'python'].includes(l);
      const isYaml = ['yml', 'yaml'].includes(l);
      const isJson = ['json'].includes(l);

      const shellKeywords = new Set(['if', 'then', 'else', 'elif', 'fi', 'for', 'in', 'do', 'done', 'while', 'case', 'esac', 'function', 'return', 'exit', 'export', 'local', 'set', 'unset', 'true', 'false']);
      const shellCmds = new Set(['git', 'cd', 'ls', 'chmod', 'chown', 'cat', 'echo', 'printf', 'mkdir', 'rm', 'cp', 'mv', 'grep', 'sed', 'awk', 'find', 'sudo', 'apt', 'pacman', 'systemctl', 'journalctl', 'docker', 'kubectl', 'ssh', 'ssh-keygen', 'ssh-add', 'curl', 'wget', 'tar', 'python3', 'python', 'npm', 'npx', 'pip', 'eval', 'env', 'head', 'tail', 'du', 'df', 'ps', 'kill', 'fuser', 'ufw', 'iptables', 'ip', 'ss', 'netstat', 'ping', 'dig', 'nslookup', 'nmap']);
      const pyKeywords = new Set(['def', 'class', 'import', 'from', 'as', 'if', 'elif', 'else', 'for', 'while', 'in', 'return', 'try', 'except', 'finally', 'with', 'pass', 'break', 'continue', 'True', 'False', 'None', 'and', 'or', 'not', 'is', 'lambda', 'yield', 'async', 'await']);

      return raw.split('\n').map(line => {
        // Full-line comments
        if ((isShell || isPy || isYaml) && /^\s*#/.test(line)) {
          return `<span class="tok-cmt">${escapeHtml(line)}</span>`;
        }
        // Prompt lines like "❯ ls -la" or "$ echo $SHELL"
        let prefix = '';
        let rest = line;
        if (isShell) {
          const pm = line.match(/^(\s*(?:[❯$#]|~\/[^\s]*)\s+)(.*)$/);
          if (pm) {
            prefix = `<span class="tok-cmt">${escapeHtml(pm[1])}</span>`;
            rest = pm[2];
          }
        }

        // Tokenize strings, comments, variables, flags, words, operators
        const tokenRe = /("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|#.*$|\$\{?[A-Za-z0-9_@?*#]+\}?|\$\([^)]*\)|--?[A-Za-z0-9_-]+|\b\d+(?:\.\d+)?\b|\b[A-Za-z_][A-Za-z0-9_.-]*\b|\|\||&&|>>|<<|[|><=])/g;
        let out = '';
        let last = 0;
        let m;
        let firstWordSeen = false;

        while ((m = tokenRe.exec(rest)) !== null) {
          if (!m[0].length) { tokenRe.lastIndex++; continue; }
          if (m.index > last) out += escapeHtml(rest.slice(last, m.index));
          const tok = m[0];
          const esc = escapeHtml(tok);

          if (tok.startsWith('#') && (isShell || isPy || isYaml)) {
            out += `<span class="tok-cmt">${esc}</span>`;
          } else if (tok.startsWith('"') || tok.startsWith("'")) {
            out += `<span class="tok-str">${esc}</span>`;
          } else if (tok.startsWith('$')) {
            out += `<span class="tok-var">${esc}</span>`;
          } else if (isShell && /^--?[A-Za-z0-9_-]+$/.test(tok)) {
            out += `<span class="tok-num">${esc}</span>`;
          } else if (/^\d/.test(tok)) {
            out += `<span class="tok-num">${esc}</span>`;
          } else if (/^(\|\||&&|>>|<<|[|><=])$/.test(tok)) {
            out += `<span class="tok-op">${esc}</span>`;
            if (tok === '|' || tok === '&&' || tok === '||') firstWordSeen = false;
          } else if (isYaml && rest.slice(m.index + tok.length).startsWith(':')) {
            out += `<span class="tok-cmd">${esc}</span>`;
          } else if (isJson && rest.slice(m.index + tok.length).trim().startsWith(':')) {
            out += `<span class="tok-cmd">${esc}</span>`;
          } else if (isShell && shellKeywords.has(tok)) {
            out += `<span class="tok-kw">${esc}</span>`;
          } else if (isPy && pyKeywords.has(tok)) {
            out += `<span class="tok-kw">${esc}</span>`;
          } else if (isShell && (!firstWordSeen || shellCmds.has(tok))) {
            out += `<span class="tok-cmd">${esc}</span>`;
            firstWordSeen = true;
          } else {
            out += esc;
            firstWordSeen = true;
          }
          last = tokenRe.lastIndex;
        }
        if (last < rest.length) out += escapeHtml(rest.slice(last));
        return prefix + out;
      }).join('\n');
    }

    function inlineFormat(text) {
      let s = escapeHtml(text);
      s = s.replace(/`([^`]+)`/g, '<code>$1</code>');
      s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
      s = s.replace(/\*([^*]+)\*/g, '<em>$1</em>');
      s = s.replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, (_, target, alias) => `<strong>${alias || target}</strong>`);
      s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
      return s;
    }

    function renderMarkdown(md, fallbackTitle) {
      const lines = md.replace(/\r\n/g, '\n').split('\n');
      let html = '';
      let i = 0;
      const headingCounts = {};
      const hasH1 = /^#\s+/.test(md.trim());
      if (!hasH1 && fallbackTitle) {
        html += `<h1>${escapeHtml(fallbackTitle)}</h1>`;
      }

      while (i < lines.length) {
        const prevI = i;
        const line = lines[i];

        if (line.trim().startsWith('```')) {
          const lang = line.trim().slice(3).trim() || 'text';
          i++;
          const codeLines = [];
          while (i < lines.length && !lines[i].trim().startsWith('```')) {
            codeLines.push(lines[i]);
            i++;
          }
          i++;
          const rawCode = codeLines.join('\n');
          html += `<div class="code-wrap"><div class="code-bar"><span>${escapeHtml(lang)}</span><button class="copy-btn" type="button" onclick="copyCode(this)">Copy</button></div><pre><code>${highlightCode(rawCode, lang)}</code></pre></div>`;
          continue;
        }

        if (!line.trim()) { i++; continue; }

        if (/^(-{3,}|\*{3,}|_{3,})$/.test(line.trim())) {
          html += '<hr />';
          i++;
          continue;
        }

        const hMatch = line.match(/^(#{1,6})\s+(.*)$/);
        if (hMatch) {
          const level = Math.min(hMatch[1].length, 4);
          const rawHeading = hMatch[2].trim();
          if (!rawHeading) { i++; continue; }
          const plainHeading = rawHeading.replace(/[`*_~\[\]]/g, '');
          let baseId = 'sec-' + plainHeading.toLowerCase().replace(/[^\w\s-]/g, '').trim().replace(/[\s_-]+/g, '-');
          if (!baseId || baseId === 'sec-') baseId = 'sec-heading';
          const count = (headingCounts[baseId] || 0) + 1;
          headingCounts[baseId] = count;
          const id = count > 1 ? `${baseId}-${count}` : baseId;
          html += `<h${level} id="${id}">${inlineFormat(rawHeading)}</h${level}>`;
          i++;
          continue;
        }

        if (line.trim().startsWith('>')) {
          const qLines = [];
          while (i < lines.length && lines[i].trim().startsWith('>')) {
            qLines.push(lines[i].trim().replace(/^>\s?/, ''));
            i++;
          }
          html += `<blockquote>${qLines.map(inlineFormat).join('<br />')}</blockquote>`;
          continue;
        }

        if (line.includes('|') && i + 1 < lines.length && /^\s*\|?[\s:-]+\|[\s|:-]*$/.test(lines[i + 1])) {
          const parseRow = r => r.trim().replace(/^\||\|$/g, '').split('|').map(c => c.trim());
          const headers = parseRow(line);
          i += 2;
          let rowsHtml = '';
          while (i < lines.length && lines[i].includes('|') && lines[i].trim()) {
            const cols = parseRow(lines[i]);
            rowsHtml += '<tr>' + cols.map(c => `<td>${inlineFormat(c)}</td>`).join('') + '</tr>';
            i++;
          }
          html += `<table><thead><tr>${headers.map(h => `<th>${inlineFormat(h)}</th>`).join('')}</tr></thead><tbody>${rowsHtml}</tbody></table>`;
          continue;
        }

        if (/^\s*[-*+]\s+/.test(line)) {
          html += '<ul>';
          while (i < lines.length && /^\s*[-*+]\s+/.test(lines[i])) {
            html += `<li>${inlineFormat(lines[i].replace(/^\s*[-*+]\s+/, ''))}</li>`;
            i++;
          }
          html += '</ul>';
          continue;
        }

        if (/^\s*\d+\.\s+/.test(line)) {
          html += '<ol>';
          while (i < lines.length && /^\s*\d+\.\s+/.test(lines[i])) {
            html += `<li>${inlineFormat(lines[i].replace(/^\s*\d+\.\s+/, ''))}</li>`;
            i++;
          }
          html += '</ol>';
          continue;
        }

        const pLines = [];
        while (
          i < lines.length &&
          lines[i].trim() &&
          !lines[i].trim().startsWith('```') &&
          !/^(#{1,6})\s+/.test(lines[i]) &&
          !/^\s*[-*+]\s+/.test(lines[i]) &&
          !/^\s*\d+\.\s+/.test(lines[i]) &&
          !lines[i].trim().startsWith('>')
        ) {
          pLines.push(lines[i]);
          i++;
        }
        if (pLines.length) {
          html += `<p>${inlineFormat(pLines.join(' '))}</p>`;
        }
        // Safety guard: guarantee the parser always advances and can never freeze the browser
        if (i === prevI) {
          html += `<p>${inlineFormat(line)}</p>`;
          i++;
        }
      }
      return html;
    }

    window.copyCode = function(btn) {
      const code = btn.closest('.code-wrap').querySelector('pre code').innerText;
      navigator.clipboard.writeText(code).then(() => {
        btn.textContent = 'Copied';
        setTimeout(() => { btn.textContent = 'Copy'; }, 1400);
      });
    };

    // =========================================
    // NAVIGATION & EDITOR STATE
    // =========================================
    const homeView = document.getElementById('homeView');
    const readerView = document.getElementById('readerView');
    const topicGrid = document.getElementById('topicGrid');
    const recentList = document.getElementById('recentList');
    const recentHeading = document.getElementById('recentHeading');
    const sidebar = document.getElementById('sidebar');
    const reopenBtn = document.getElementById('reopenSidebar');
    const sidebarTopicTitle = document.getElementById('sidebarTopicTitle');
    const sidebarSearch = document.getElementById('sidebarSearch');
    const clearSidebarSearch = document.getElementById('clearSidebarSearch');
    const sidebarCount = document.getElementById('sidebarCount');
    const sidebarList = document.getElementById('sidebarList');
    const articleMeta = document.getElementById('articleMeta');
    const articleBody = document.getElementById('articleBody');
    const pager = document.getElementById('pager');
    const tocSidebar = document.getElementById('tocSidebar');
    const tocList = document.getElementById('tocList');
    let tocHeadings = [];
    const globalSearch = document.getElementById('globalSearch');

    const editBtn = document.getElementById('editBtn');
    const newNoteBtn = document.getElementById('newNoteBtn');
    const editorPane = document.getElementById('editorPane');
    const editorFilename = document.getElementById('editorFilename');
    const editorTextarea = document.getElementById('editorTextarea');
    const editorStatus = document.getElementById('editorStatus');
    const saveEditBtn = document.getElementById('saveEditBtn');
    const cancelEditBtn = document.getElementById('cancelEditBtn');

    if (IS_LOCAL) {
      editBtn.classList.remove('hidden');
      newNoteBtn.classList.remove('hidden');
    }

    let currentTopic = null;
    let currentNote = null;
    let isNewNoteMode = false;

    function allNotesFlat() {
      return DATA.topics.flatMap(t => t.notes);
    }

    function exitEditMode() {
      isNewNoteMode = false;
      editorPane.classList.add('hidden');
      editorFilename.classList.add('hidden');
      articleBody.classList.remove('hidden');
      pager.classList.remove('hidden');
      if (tocHeadings.length > 0 && !readerView.classList.contains('hidden')) {
        tocSidebar.classList.remove('hidden');
      }
      if (IS_LOCAL) editBtn.classList.remove('hidden');
    }

    function enterEditMode(isNew = false) {
      if (!IS_LOCAL || !currentTopic) return;
      isNewNoteMode = isNew;
      articleBody.classList.add('hidden');
      pager.classList.add('hidden');
      tocSidebar.classList.add('hidden');
      editBtn.classList.add('hidden');
      editorPane.classList.remove('hidden');
      editorStatus.textContent = 'Saves directly to your local .md file';

      if (isNew) {
        editorFilename.classList.remove('hidden');
        editorFilename.value = '';
        editorTextarea.value = '# New Note\n\n';
        editorFilename.focus();
      } else {
        editorFilename.classList.add('hidden');
        editorTextarea.value = currentNote.content;
        editorTextarea.focus();
      }
    }

    editBtn.addEventListener('click', () => enterEditMode(false));
    newNoteBtn.addEventListener('click', () => enterEditMode(true));
    cancelEditBtn.addEventListener('click', exitEditMode);

    saveEditBtn.addEventListener('click', async () => {
      let filePath = '';
      if (isNewNoteMode) {
        let name = editorFilename.value.trim();
        if (!name) {
          editorStatus.textContent = 'Please enter a filename (e.g., permissions.md)';
          editorFilename.focus();
          return;
        }
        if (!name.endsWith('.md')) name += '.md';
        filePath = `${currentTopic.folderName}/${name}`;
      } else {
        filePath = currentNote.fileName;
      }

      editorStatus.textContent = 'Saving...';
      try {
        const res = await fetch('/api/save', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ fileName: filePath, content: editorTextarea.value })
        });
        const data = await res.json();
        if (!res.ok) throw new Error(data.error || 'Save failed');
        if (data.noteId) {
          window.location.hash = '#' + data.noteId;
        }
        window.location.reload();
      } catch (err) {
        editorStatus.textContent = 'Error: ' + err.message;
      }
    });

    function renderHome(filterQuery = '') {
      exitEditMode();
      homeView.classList.remove('hidden');
      readerView.classList.add('hidden');
      document.title = 'CloudSec Notes';

      const q = filterQuery.trim().toLowerCase();

      const matchingTopics = DATA.topics.filter(t =>
        !q || t.name.toLowerCase().includes(q) || t.notes.some(n => n.title.toLowerCase().includes(q))
      );

      topicGrid.innerHTML = matchingTopics.length
        ? matchingTopics.map(t => `
            <div class="topic-card" onclick="openTopic('${t.id}')">
              <div class="topic-card-top">
                <span class="topic-title">${escapeHtml(t.name)}</span>
                <span class="count-pill">${t.count} ${t.count === 1 ? 'note' : 'notes'}</span>
              </div>
              <p class="topic-preview">${escapeHtml(t.notes.slice(0, 3).map(n => n.title).join(' · '))}</p>
            </div>
          `).join('')
        : '<p style="color: var(--text-secondary)">No matching topics found.</p>';

      const notesToShow = q
        ? allNotesFlat().filter(n => n.title.toLowerCase().includes(q) || n.content.toLowerCase().includes(q))
        : DATA.recent;

      recentHeading.textContent = q ? `Search Results (${notesToShow.length})` : 'Recently Updated';
      recentList.innerHTML = notesToShow.length
        ? notesToShow.map(n => `
            <div class="recent-row" onclick="openNote('${n.id}')">
              <span class="recent-title">${escapeHtml(n.title)}</span>
              <div class="recent-meta">
                <span class="topic-tag">${escapeHtml(n.topicName)}</span>
                <span>${escapeHtml(n.date)}</span>
              </div>
            </div>
          `).join('')
        : '<p style="color: var(--text-secondary)">No notes match your search.</p>';
    }

    function renderSidebar() {
      if (!currentTopic) return;
      const q = sidebarSearch.value.trim().toLowerCase();
      clearSidebarSearch.style.display = q ? 'block' : 'none';

      const filtered = currentTopic.notes.filter(n =>
        !q || n.title.toLowerCase().includes(q) || n.content.toLowerCase().includes(q)
      );

      sidebarTopicTitle.textContent = currentTopic.name;
      sidebarCount.textContent = `Notes (${filtered.length})`;
      sidebarList.innerHTML = filtered.map(n => `
        <button class="sidebar-item ${currentNote && currentNote.id === n.id ? 'active' : ''}"
                type="button" onclick="openNote('${n.id}')">
          ${escapeHtml(n.title)}
        </button>
      `).join('');
    }

    function renderArticle() {
      if (!currentNote || !currentTopic) return;
      exitEditMode();
      homeView.classList.add('hidden');
      readerView.classList.remove('hidden');
      document.title = `${currentNote.title} · CloudSec Notes`;

      articleMeta.innerHTML = `
        <span>Topic: <strong>${escapeHtml(currentTopic.name)}</strong></span>
        <span>Updated: ${escapeHtml(currentNote.date)}</span>
        <span>File: <code>${escapeHtml(currentNote.fileName)}</code></span>
      `;
      articleBody.innerHTML = renderMarkdown(currentNote.content, currentNote.title);
      buildTOC();

      const idx = currentTopic.notes.findIndex(n => n.id === currentNote.id);
      const prev = idx > 0 ? currentTopic.notes[idx - 1] : null;
      const next = idx < currentTopic.notes.length - 1 ? currentTopic.notes[idx + 1] : null;

      pager.innerHTML = `
        ${prev ? `<button class="pager-btn" onclick="openNote('${prev.id}')"><span class="pager-label">&larr; Previous</span>${escapeHtml(prev.title)}</button>` : '<div></div>'}
        ${next ? `<button class="pager-btn" style="text-align:right" onclick="openNote('${next.id}')"><span class="pager-label">Next &rarr;</span>${escapeHtml(next.title)}</button>` : '<div></div>'}
      `;
      window.scrollTo({ top: 0, behavior: 'instant' });
    }

    window.openTopic = function(topicId) {
      const topic = DATA.topics.find(t => t.id === topicId);
      if (!topic || !topic.notes.length) return;
      window.location.hash = '#' + topic.notes[0].id;
    };

    window.openNote = function(noteId) {
      window.location.hash = '#' + noteId;
    };

    function routeFromHash() {
      const hash = decodeURIComponent(window.location.hash.replace(/^#/, ''));
      if (!hash) {
        currentTopic = null;
        currentNote = null;
        renderHome(globalSearch.value);
        return;
      }
      const note = allNotesFlat().find(n => n.id === hash);
      if (note) {
        currentTopic = DATA.topics.find(t => t.id === note.topicId);
        currentNote = note;
        sidebarSearch.value = '';
        renderSidebar();
        renderArticle();
      } else {
        renderHome();
      }
    }

    function setSidebarCollapsed(collapsed) {
      sidebar.classList.toggle('collapsed', collapsed);
      reopenBtn.classList.toggle('visible', collapsed);
    }
    document.getElementById('collapseSidebar').addEventListener('click', () => setSidebarCollapsed(true));
    reopenBtn.addEventListener('click', () => setSidebarCollapsed(false));

    document.getElementById('homeBtn').addEventListener('click', () => { window.location.hash = ''; });
    document.getElementById('backHomeBtn').addEventListener('click', () => { window.location.hash = ''; });
    sidebarSearch.addEventListener('input', renderSidebar);
    clearSidebarSearch.addEventListener('click', () => { sidebarSearch.value = ''; renderSidebar(); sidebarSearch.focus(); });

    globalSearch.addEventListener('input', () => {
      if (window.location.hash) window.location.hash = '';
      renderHome(globalSearch.value);
    });

    document.addEventListener('keydown', (e) => {
      const tag = document.activeElement.tagName;
      if (e.key === '/' && tag !== 'INPUT' && tag !== 'TEXTAREA') {
        e.preventDefault();
        if (currentTopic) sidebarSearch.focus();
        else globalSearch.focus();
      }
    });

    function buildTOC() {
      tocHeadings = Array.from(articleBody.querySelectorAll('h2, h3, h4'));
      if (!tocHeadings.length) {
        tocSidebar.classList.add('hidden');
        tocList.innerHTML = '';
        return;
      }

      // Normalize indentation based on the highest heading level present in this note
      const minLevel = Math.min(...tocHeadings.map(h => parseInt(h.tagName.slice(1), 10)));

      tocList.innerHTML = tocHeadings.map((h, idx) => {
        const level = parseInt(h.tagName.slice(1), 10);
        const depth = Math.min(level - minLevel, 2);
        const cls = depth === 1 ? 'toc-h3' : depth === 2 ? 'toc-h4' : '';
        const text = h.textContent.trim();
        return `<button class="toc-item ${cls} ${idx === 0 ? 'active' : ''}" type="button" data-target="${h.id}" title="${escapeHtml(text)}">${escapeHtml(text)}</button>`;
      }).join('');

      tocList.querySelectorAll('.toc-item').forEach(btn => {
        btn.addEventListener('click', () => {
          const target = document.getElementById(btn.dataset.target);
          if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            setActiveTOC(btn.dataset.target);
          }
        });
      });

      tocSidebar.classList.remove('hidden');
    }

    function setActiveTOC(id) {
      tocList.querySelectorAll('.toc-item').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.target === id);
      });
    }

    let scrollTicking = false;
    window.addEventListener('scroll', () => {
      if (scrollTicking || !tocHeadings.length || tocSidebar.classList.contains('hidden')) return;
      scrollTicking = true;
      window.requestAnimationFrame(() => {
        let activeId = tocHeadings[0].id;
        for (const h of tocHeadings) {
          if (h.getBoundingClientRect().top <= 110) {
            activeId = h.id;
          } else {
            break;
          }
        }
        setActiveTOC(activeId);
        scrollTicking = false;
      });
    }, { passive: true });

    window.addEventListener('hashchange', routeFromHash);
    routeFromHash();
  </script>
</body>
</html>
"""


def build():
    data = scan_notes()
    json_payload = json.dumps(data, ensure_ascii=False).replace("</script>", "<\\/script>")
    html = HTML_TEMPLATE.replace("__NOTES_DATA__", json_payload)
    OUTPUT_FILE.write_text(html, encoding="utf-8")
    total_notes = sum(t["count"] for t in data["topics"])
    print(f"[build] Generated {OUTPUT_FILE.name}: {len(data['topics'])} topics, {total_notes} notes.")


class NotesHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/api/save":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            rel_path = payload.get("fileName", "").strip().lstrip("/")
            content = payload.get("content", "")

            target = (ROOT_DIR / rel_path).resolve()
            if not str(target).startswith(str(ROOT_DIR)) or target.suffix.lower() != ".md":
                raise ValueError("Invalid .md file path")

            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            build()

            topic_id = slugify(target.relative_to(ROOT_DIR).parts[0])
            note_id = f"{topic_id}/{slugify(target.stem)}"

            body = json.dumps({"ok": True, "noteId": note_id}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except Exception as e:
            body = json.dumps({"error": str(e)}).encode("utf-8")
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)


def watch_loop():
    snapshot = {}
    while True:
        current = {}
        for p in ROOT_DIR.rglob("*.md"):
            if any(part.startswith(".") or part in IGNORE_DIRS for part in p.relative_to(ROOT_DIR).parts):
                continue
            try:
                current[str(p)] = p.stat().st_mtime
            except OSError:
                pass
        if snapshot and current != snapshot:
            print("[watch] Detected note change, rebuilding...")
            build()
        snapshot = current
        time.sleep(1.0)


def main():
    parser = argparse.ArgumentParser(description="Build CloudSec Notes into index.html")
    parser.add_argument("--serve", "-s", action="store_true", help="Serve locally with live editing and auto-rebuild")
    parser.add_argument("--port", "-p", type=int, default=8000, help="Port for local preview (default: 8000)")
    args = parser.parse_args()

    build()

    if args.serve:
        watcher = threading.Thread(target=watch_loop, daemon=True)
        watcher.start()
        handler = functools.partial(NotesHandler, directory=str(ROOT_DIR))
        socketserver.TCPServer.allow_reuse_address = True
        with socketserver.TCPServer(("", args.port), handler) as httpd:
            print(f"[serve] Preview & Editor at http://localhost:{args.port} (Ctrl+C to stop)")
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("\nStopped.")


if __name__ == "__main__":
    main()
