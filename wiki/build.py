"""Build the learning wiki: pages/**/*.md (+ inbox bundles) -> data.js

Chỉ dùng thư viện chuẩn của Python. Chạy:  python wiki/build.py
(hoặc double-click cap-nhat-wiki.bat)

Mỗi trang là một file Markdown có front matter:

    ---
    slug: tran-so-uint8
    title: Tràn số uint8
    type: khai-niem          # khai-niem | ngay | tuan | huong-dan
    week: 1
    date: 2026-12-04
    tags: [numpy, dtype]
    summary: Một câu tóm tắt.
    related: [anh-so-la-gi]
    ---
    Nội dung...

File trong inbox/ có thể chứa NHIỀU trang, ngăn cách bằng một dòng:
    ===== PAGE =====
build.py sẽ tách chúng vào pages/<type>/<slug>.md rồi chuyển file gốc vào inbox/da-xu-ly/.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = ROOT / "pages"
INBOX = ROOT / "inbox"
DONE = INBOX / "da-xu-ly"
OUT = ROOT / "data.js"
SEPARATOR = re.compile(r"^=====\s*PAGE\s*=====\s*$", re.M)
TYPES = {"khai-niem", "ngay", "tuan", "huong-dan"}


def parse_value(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        return [x.strip().strip("'\"") for x in inner.split(",") if x.strip()] if inner else []
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    return raw.strip("'\"")


def split_front_matter(text: str) -> tuple[dict, str]:
    text = text.lstrip("\ufeff").lstrip()
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    head = text[3:end].strip("\n")
    body = text[end + 4:].lstrip("\n")
    meta = {}
    for line in head.splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            meta[k.strip()] = parse_value(v)
    return meta, body


def slugify(s: str) -> str:
    import unicodedata
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "trang"


def process_inbox() -> list[str]:
    """Split bundles in inbox/ into pages/<type>/<slug>.md."""
    written = []
    if not INBOX.exists():
        return written
    for f in sorted(INBOX.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        for chunk in SEPARATOR.split(text):
            if not chunk.strip():
                continue
            meta, _ = split_front_matter(chunk)
            if not meta.get("title"):
                print(f"  ! Bỏ qua một đoạn trong {f.name}: thiếu title trong front matter")
                continue
            slug = meta.get("slug") or slugify(str(meta["title"]))
            ptype = meta.get("type", "khai-niem")
            ptype = ptype if ptype in TYPES else "khai-niem"
            dest = PAGES / ptype / f"{slug}.md"
            dest.parent.mkdir(parents=True, exist_ok=True)
            action = "Cập nhật" if dest.exists() else "Thêm"
            dest.write_text(chunk.strip() + "\n", encoding="utf-8")
            written.append(f"{action}: {dest.relative_to(ROOT)}")
        DONE.mkdir(parents=True, exist_ok=True)
        target = DONE / f.name
        if target.exists():
            target = DONE / f"{f.stem}-{datetime.now():%H%M%S}{f.suffix}"
        shutil.move(str(f), str(target))
    return written


QA_HEAD = re.compile(r"^##\s+Tự kiểm tra\s*$", re.M)


def extract_cards(body: str) -> tuple[str, list[dict]]:
    """Turn '- H: ...' / '  Đ: ...' items under '## Tự kiểm tra' into cards + <details> blocks."""
    m = QA_HEAD.search(body)
    if not m:
        return body, []
    start = m.end()
    nxt = re.search(r"^#{1,2}\s", body[start:], re.M)
    end = start + nxt.start() if nxt else len(body)
    section = body[start:end]
    cards, cur = [], None
    for line in section.splitlines():
        h = re.match(r"^\s*[-*]\s*H:\s*(.+)$", line)
        a = re.match(r"^\s+Đ:\s*(.*)$", line)
        if h:
            cur = {"q": h.group(1).strip(), "a": ""}
            cards.append(cur)
        elif a and cur is not None:
            cur["a"] = a.group(1).strip()
        elif cur is not None and line.strip() and line.startswith((" ", "\t")):
            cur["a"] = (cur["a"] + "\n" + line.strip()).strip()
    if not cards:
        return body, []
    blocks = "\n\n".join(
        f'<details class="qa"><summary>{c["q"]}</summary>\n\n{c["a"] or "_(chưa có đáp án)_"}\n\n</details>'
        for c in cards
    )
    new_body = body[:start] + "\n\n" + blocks + "\n\n" + body[end:]
    return new_body, cards


def load_pages() -> list[dict]:
    pages, seen = [], set()
    for f in sorted(PAGES.rglob("*.md")):
        meta, body = split_front_matter(f.read_text(encoding="utf-8"))
        if not meta.get("title"):
            print(f"  ! Bỏ qua {f.relative_to(ROOT)}: thiếu title")
            continue
        slug = str(meta.get("slug") or f.stem)
        if slug in seen:
            print(f"  ! Trùng slug '{slug}' ở {f.relative_to(ROOT)}, bỏ qua bản sau")
            continue
        seen.add(slug)
        body, cards = extract_cards(body)
        tags = meta.get("tags") or []
        related = meta.get("related") or []
        pages.append({
            "slug": slug,
            "title": str(meta["title"]),
            "type": meta.get("type", "khai-niem"),
            "week": meta.get("week") if isinstance(meta.get("week"), int) else None,
            "date": str(meta.get("date", "")),
            "tags": tags if isinstance(tags, list) else [str(tags)],
            "summary": str(meta.get("summary", "")),
            "related": related if isinstance(related, list) else [str(related)],
            "body": body,
            "cards": cards,
            "file": str(f.relative_to(ROOT)).replace("\\", "/"),
            "updated": datetime.fromtimestamp(f.stat().st_mtime).strftime("%Y-%m-%d %H:%M"),
        })
    return pages


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    PAGES.mkdir(exist_ok=True)
    INBOX.mkdir(exist_ok=True)
    for line in process_inbox():
        print("  " + line)
    pages = load_pages()
    data = {"generated": datetime.now().strftime("%Y-%m-%d %H:%M"), "pages": pages}
    OUT.write_text(
        "window.WIKI_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8"
    )
    n_cards = sum(len(p["cards"]) for p in pages)
    print(f"Đã build wiki: {len(pages)} trang, {n_cards} thẻ ôn → {OUT.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
