#!/usr/bin/env python3
"""
Token-efficient incremental source indexer, cache, and quote verifier
for vietnamese-academic-writing (v9.0.0).

Pure Python 3 stdlib for .docx (paragraphs, tables, footnotes, endnotes),
.txt, .md, .csv, .tsv; optional PDF support via pypdf/pymupdf/pdfplumber,
pdftotext, or native macOS PDFKit (osascript JXA).

Subcommands:
  sync          Hash & parse only new/modified files into .source-cache
  status        Show cached files, SHA-256 freshness, read/unread ranges, notes
  toc           Show compact outline (headings, years, tables, footnote counts)
  search        Search cached paragraphs, tables, and footnotes by keywords/years
  read          Read specific unread chunk/table/footnote ranges and log progress
  save-note     Save a reusable 5-axis research note bound to current SHA-256
  show-notes    Display saved reusable notes (avoiding raw re-reads)
  verify-quotes Audit every quoted string in a draft against cached source texts
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import xml.etree.ElementTree as ET


SUPPORTED_EXTS = {".docx", ".txt", ".md", ".pdf", ".csv", ".tsv"}
W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def normalize_for_match(text: str) -> str:
    t = unicodedata.normalize("NFC", text).lower()
    t = t.replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    t = t.replace("–", "-").replace("—", "-")
    return normalize_ws(t)


def infer_tier(name: str, preview: str) -> str:
    fn = re.sub(r"[_\-]+", " ", name.lower())
    if any(k in fn for k in ["nháp", "draft", "bản thảo", "ban thao"]) or re.match(r"^\d+\.\d+", name.lower()):
        return "DRAFT"
    if any(k in fn for k in [
        "tạp chí", "tap chi", "bài báo", "bai bao", "nghiên cứu", "nghien cuu",
        "luận văn", "luận án", "gia phả", "bình luận", "chuyên khảo",
    ]):
        return "SECONDARY"
    if any(k in fn for k in [
        "nghị quyết", "quyết định", "quyet dinh", "nghị định", "hiệp định", "thông tư",
        "biên bản", "văn kiện", "văn bia", "báo cáo", "bao cao", "dự thảo", "du thao",
        "tuyên bố", "sổ địa chính", "chỉ thị", "kế hoạch", "ke hoach",
    ]):
        return "PRIMARY"
    s = preview[:300].lower()
    if any(k in s for k in ["tạp chí", "tác giả", "pgs.", "ts.", "nghiên cứu đi trước"]):
        return "SECONDARY"
    if any(k in s for k in ["quyết định số", "nghị quyết số", "nghị định số", "biên bản", "báo cáo tổng kết"]):
        return "PRIMARY"
    return "UNCLASSIFIED"


def extract_years(texts: list[str]) -> list[int]:
    yrs: set[int] = set()
    for t in texts:
        for m in re.findall(r"\b(1[0-9]{3}|20[0-3][0-9])\b", t):
            yrs.add(int(m))
    return sorted(yrs)


# ---------------------------------------------------------------------------
# Parsers
# ---------------------------------------------------------------------------

def _docx_paragraph_text(p_elem: ET.Element) -> str:
    parts: list[str] = []
    for node in p_elem.iter():
        tag = node.tag
        if tag == f"{W_NS}t" and node.text:
            parts.append(node.text)
        elif tag == f"{W_NS}tab":
            parts.append("\t")
        elif tag == f"{W_NS}br":
            parts.append(" ")
        elif tag == f"{W_NS}footnoteReference":
            fid = node.attrib.get(f"{W_NS}id")
            if fid and fid not in ("-1", "0"):
                parts.append(f"[FN{fid}]")
        elif tag == f"{W_NS}endnoteReference":
            eid = node.attrib.get(f"{W_NS}id")
            if eid and eid not in ("-1", "0"):
                parts.append(f"[EN{eid}]")
    return normalize_ws("".join(parts))


def _docx_is_heading(p_elem: ET.Element, text: str) -> bool:
    ppr = p_elem.find(f"{W_NS}pPr")
    if ppr is not None:
        pstyle = ppr.find(f"{W_NS}pStyle")
        if pstyle is not None:
            val = pstyle.attrib.get(f"{W_NS}val", "").lower()
            if "heading" in val or "title" in val or val.startswith("toc"):
                return True
    if len(text) <= 120 and re.match(
        r"^(chương|mục|phần|điều|i+\.|[0-9]+(\.[0-9]+)*\.?)\s+\S", text, re.I
    ):
        return True
    return False


def _docx_notes(zf: zipfile.ZipFile, member: str, kind: str) -> list[dict[str, Any]]:
    if member not in zf.namelist():
        return []
    root = ET.fromstring(zf.read(member))
    tag_name = "footnote" if kind == "FN" else "endnote"
    notes: list[dict[str, Any]] = []
    for n in root.findall(f"{W_NS}{tag_name}"):
        nid = n.attrib.get(f"{W_NS}id", "")
        if nid in ("-1", "0", ""):
            continue
        ps = [_docx_paragraph_text(p) for p in n.findall(f".//{W_NS}p")]
        txt = normalize_ws(" ".join(x for x in ps if x))
        if txt:
            notes.append({"id": f"{kind}{nid}", "num": nid, "text": txt})
    return notes


def parse_docx(path: Path) -> dict[str, Any]:
    chunks: list[dict[str, Any]] = []
    tables: list[dict[str, Any]] = []
    headings: list[dict[str, Any]] = []
    with zipfile.ZipFile(path) as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
        body = root.find(f"{W_NS}body")
        p_idx = 0
        t_idx = 0
        if body is not None:
            for child in body:
                if child.tag == f"{W_NS}p":
                    txt = _docx_paragraph_text(child)
                    if not txt:
                        continue
                    p_idx += 1
                    is_h = _docx_is_heading(child, txt)
                    loc = f"P{p_idx}"
                    chunks.append({"loc": loc, "index": p_idx, "heading": is_h, "text": txt})
                    if is_h:
                        headings.append({"loc": loc, "text": txt[:120]})
                elif child.tag == f"{W_NS}tbl":
                    t_idx += 1
                    rows: list[list[str]] = []
                    for tr in child.findall(f".//{W_NS}tr"):
                        cells = []
                        for tc in tr.findall(f"{W_NS}tc"):
                            ctext = normalize_ws(
                                " ".join(_docx_paragraph_text(p) for p in tc.findall(f".//{W_NS}p"))
                            )
                            cells.append(ctext)
                        if any(cells):
                            rows.append(cells)
                    if rows:
                        tables.append({"id": f"T{t_idx}", "rows": rows})
        footnotes = _docx_notes(zf, "word/footnotes.xml", "FN") + _docx_notes(zf, "word/endnotes.xml", "EN")
    return {
        "format": "docx",
        "scanned": False,
        "chunks": chunks,
        "tables": tables,
        "footnotes": footnotes,
        "headings": headings,
    }


def parse_text(path: Path) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    blocks = re.split(r"\n\s*\n", raw.strip()) if raw.strip() else []
    chunks: list[dict[str, Any]] = []
    headings: list[dict[str, Any]] = []
    footnotes: list[dict[str, Any]] = []
    p_idx = 0
    for b in blocks:
        txt = normalize_ws(b)
        if not txt:
            continue
        # Detect markdown/plain footnotes like [^1]: ... or [1] ... at bottom
        m_fn = re.match(r"^\[\^?(\d+)\]:?\s+(.+)$", txt)
        if m_fn and (len(blocks) > 4 and p_idx >= max(2, len(blocks) // 2)):
            footnotes.append({"id": f"FN{m_fn.group(1)}", "num": m_fn.group(1), "text": m_fn.group(2).strip()})
            continue
        p_idx += 1
        is_h = txt.startswith("#") or (
            len(txt) <= 120
            and bool(re.match(r"^(chương|mục|phần|điều|i+\.|[0-9]+(\.[0-9]+)*\.?)\s+\S", txt, re.I))
        )
        loc = f"P{p_idx}"
        chunks.append({"loc": loc, "index": p_idx, "heading": is_h, "text": txt})
        if is_h:
            headings.append({"loc": loc, "text": txt.lstrip("# ")[:120]})
    return {
        "format": path.suffix.lstrip("."),
        "scanned": False,
        "chunks": chunks,
        "tables": [],
        "footnotes": footnotes,
        "headings": headings,
    }


def _extract_pdf_pages(path: Path) -> tuple[list[str], str]:
    # 1. Try pypdf
    try:
        import pypdf  # type: ignore
        reader = pypdf.PdfReader(str(path))
        return [(p.extract_text() or "") for p in reader.pages], "pypdf"
    except Exception:
        pass
    # 2. Try PyMuPDF (fitz)
    try:
        import fitz  # type: ignore
        doc = fitz.open(str(path))
        return [p.get_text("text") for p in doc], "fitz"
    except Exception:
        pass
    # 3. Try pdfplumber
    try:
        import pdfplumber  # type: ignore
        with pdfplumber.open(str(path)) as pdf:
            return [(p.extract_text() or "") for p in pdf.pages], "pdfplumber"
    except Exception:
        pass
    # 4. Try pdftotext CLI
    if shutil.which("pdftotext"):
        res = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True)
        if res.returncode == 0:
            return res.stdout.split("\f"), "pdftotext"
    # 5. Native macOS PDFKit via JXA osascript (zero external dependencies)
    if sys.platform == "darwin" and shutil.which("osascript"):
        jxa = r"""
        ObjC.import('PDFKit');
        ObjC.import('Foundation');
        function run(argv) {
          var url = $.NSURL.fileURLWithPath(argv[0]);
          var doc = $.PDFDocument.alloc.initWithURL(url);
          if (!doc || doc.isNil()) return JSON.stringify({error: "cannot_open"});
          var n = doc.pageCount;
          var pages = [];
          for (var i = 0; i < n; i++) {
            var s = doc.pageAtIndex(i).string;
            pages.push(s && !s.isNil() ? ObjC.unwrap(s) : "");
          }
          return JSON.stringify({pages: pages});
        }
        """
        res = subprocess.run(["osascript", "-l", "JavaScript", "-e", jxa, str(path)], capture_output=True, text=True)
        if res.returncode == 0 and res.stdout.strip():
            data = json.loads(res.stdout.strip())
            if "pages" in data:
                return data["pages"], "macos-pdfkit"
    raise RuntimeError("No PDF text extractor available (install pypdf or poppler pdftotext).")


def parse_pdf(path: Path) -> dict[str, Any]:
    pages, backend = _extract_pdf_pages(path)
    chunks: list[dict[str, Any]] = []
    headings: list[dict[str, Any]] = []
    total_chars = 0
    for idx, ptxt in enumerate(pages, start=1):
        cleaned = normalize_ws(ptxt)
        total_chars += len(cleaned)
        if cleaned:
            loc = f"Trang{idx}"
            chunks.append({"loc": loc, "index": idx, "heading": False, "text": cleaned})
            first_line = normalize_ws(ptxt.splitlines()[0]) if ptxt.splitlines() else ""
            if first_line and len(first_line) <= 100:
                headings.append({"loc": loc, "text": first_line})
    avg_chars = total_chars / max(1, len(pages))
    scanned = len(pages) > 0 and avg_chars < 40
    return {
        "format": f"pdf({backend})",
        "scanned": scanned,
        "page_count": len(pages),
        "chunks": chunks,
        "tables": [],
        "footnotes": [],
        "headings": headings[:30],
    }


def parse_source(path: Path) -> dict[str, Any]:
    ext = path.suffix.lower()
    if ext == ".docx":
        return parse_docx(path)
    if ext == ".pdf":
        return parse_pdf(path)
    return parse_text(path)


# ---------------------------------------------------------------------------
# Cache State Helpers
# ---------------------------------------------------------------------------

def load_json(path: Path, default: Any) -> Any:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def merge_ranges(ranges: list[list[int]]) -> list[list[int]]:
    if not ranges:
        return []
    ordered = sorted(ranges)
    merged = [ordered[0][:]]
    for start, end in ordered[1:]:
        if start <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def unread_ranges(total: int, read: list[list[int]]) -> list[list[int]]:
    if total <= 0:
        return []
    merged = merge_ranges(read)
    out: list[list[int]] = []
    cur = 1
    for s, e in merged:
        if cur < s:
            out.append([cur, s - 1])
        cur = max(cur, e + 1)
    if cur <= total:
        out.append([cur, total])
    return out


def fmt_ranges(ranges: list[list[int]]) -> str:
    if not ranges:
        return "none"
    return ", ".join(f"{a}" if a == b else f"{a}-{b}" for a, b in ranges)


def collect_input_files(paths: list[str]) -> list[Path]:
    found: list[Path] = []
    for raw in paths:
        p = Path(raw).expanduser().resolve()
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS:
            found.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if (
                    child.is_file()
                    and child.suffix.lower() in SUPPORTED_EXTS
                    and ".source-cache" not in child.parts
                    and not child.name.startswith("~$")
                ):
                    found.append(child.resolve())
    return sorted(set(found))


# ---------------------------------------------------------------------------
# Subcommands
# ---------------------------------------------------------------------------

def cmd_sync(args: argparse.Namespace) -> None:
    cache = Path(args.cache).expanduser().resolve()
    manifest_path = cache / "manifest.json"
    state_path = cache / "state.json"
    manifest = load_json(manifest_path, {"version": "9.0.0", "next_id": 1, "sources": {}})
    state = load_json(state_path, {"read": {}, "notes": {}})

    by_path = {v["path"]: sid for sid, v in manifest["sources"].items()}
    files = collect_input_files(args.paths)
    if not files:
        print("No supported source files found (.docx, .pdf, .txt, .md, .csv, .tsv).")
        return

    added = updated = unchanged = 0
    for fpath in files:
        spath = str(fpath)
        digest = sha256_file(fpath)
        if spath in by_path:
            sid = by_path[spath]
            if manifest["sources"][sid]["sha256"] == digest:
                unchanged += 1
                print(f"[SKIP unchanged] {sid}  {fpath.name}  (sha256={digest[:10]})")
                continue
            status_tag = "UPDATED"
            updated += 1
            # Invalidate read ranges & mark note stale on content change
            state["read"].pop(sid, None)
            if sid in state["notes"]:
                state["notes"][sid]["stale"] = True
        else:
            sid = f"S{manifest['next_id']}"
            manifest["next_id"] += 1
            status_tag = "INDEXED"
            added += 1

        parsed = parse_source(fpath)
        all_texts = [c["text"] for c in parsed["chunks"]] + [fn["text"] for fn in parsed["footnotes"]]
        preview = " ".join(all_texts[:4])
        years = extract_years(all_texts)
        total_chars = sum(len(t) for t in all_texts) + sum(
            len(" ".join(r)) for tb in parsed["tables"] for r in tb["rows"]
        )
        tier = infer_tier(fpath.name, preview)

        save_json(cache / "chunks" / f"{sid}.json", {
            "id": sid,
            "name": fpath.name,
            "path": spath,
            "sha256": digest,
            **parsed,
        })
        manifest["sources"][sid] = {
            "id": sid,
            "name": fpath.name,
            "path": spath,
            "sha256": digest,
            "format": parsed["format"],
            "tier": tier,
            "scanned": parsed["scanned"],
            "chunks": len(parsed["chunks"]),
            "tables": len(parsed["tables"]),
            "footnotes": len(parsed["footnotes"]),
            "chars": total_chars,
            "year_span": [years[0], years[-1]] if years else [],
            "headings": parsed["headings"][:20],
            "indexed_at": now_iso(),
        }
        warn = "  [WARNING: SCANNED_PDF - needs OCR]" if parsed["scanned"] else ""
        print(
            f"[{status_tag}] {sid}  {fpath.name}  ({tier}, chunks={len(parsed['chunks'])}, "
            f"tables={len(parsed['tables'])}, footnotes={len(parsed['footnotes'])}, chars={total_chars}){warn}"
        )

    save_json(manifest_path, manifest)
    save_json(state_path, state)
    print(f"\nCache synced at {cache}: +{added} new, ~{updated} updated, ={unchanged} skipped (0 tokens re-read).")


def cmd_status(args: argparse.Namespace) -> None:
    cache = Path(args.cache).expanduser().resolve()
    manifest = load_json(cache / "manifest.json", {"sources": {}})
    state = load_json(cache / "state.json", {"read": {}, "notes": {}})
    sources = manifest.get("sources", {})
    if not sources:
        print("Cache is empty. Run `sync <paths>` first.")
        return

    print(f"Source Cache: {cache} ({len(sources)} files)\n")
    print(f"{'ID':<4} {'Tier':<10} {'File':<32} {'Chunks':>6} {'Tbl':>3} {'FN':>3} {'Read':<14} {'Unread':<14} {'Note'}")
    print("-" * 105)
    for sid, meta in sources.items():
        total = meta["chunks"]
        rinfo = state.get("read", {}).get(sid, {})
        rr = merge_ranges(rinfo.get("chunks", []))
        ur = unread_ranges(total, rr)
        ninfo = state.get("notes", {}).get(sid)
        if not ninfo:
            nstat = "MISSING"
        elif ninfo.get("stale") or ninfo.get("sha256") != meta["sha256"]:
            nstat = "STALE"
        else:
            nstat = "FRESH (reuse!)"
        fname = meta["name"][:31]
        print(
            f"{sid:<4} {meta['tier']:<10} {fname:<32} {total:>6} {meta['tables']:>3} {meta['footnotes']:>3} "
            f"{fmt_ranges(rr):<14} {fmt_ranges(ur):<14} {nstat}"
        )


def cmd_toc(args: argparse.Namespace) -> None:
    cache = Path(args.cache).expanduser().resolve()
    manifest = load_json(cache / "manifest.json", {"sources": {}})
    sids = [args.source] if args.source else list(manifest["sources"].keys())
    for sid in sids:
        meta = manifest["sources"].get(sid)
        if not meta:
            print(f"Unknown source: {sid}")
            continue
        ys = f"{meta['year_span'][0]}–{meta['year_span'][1]}" if meta["year_span"] else "n/a"
        print(
            f"=== {sid} | {meta['name']} | tier={meta['tier']} | years={ys} | "
            f"chunks={meta['chunks']} | tables={meta['tables']} | footnotes={meta['footnotes']} ==="
        )
        if meta.get("scanned"):
            print("  [SCANNED_PDF: ít ký tự trích được, cần OCR hoặc cung cấp trang text]")
        for h in meta.get("headings", []):
            print(f"  [{sid}|{h['loc']}] {h['text']}")
        if not meta.get("headings"):
            data = load_json(cache / "chunks" / f"{sid}.json", {})
            for c in data.get("chunks", [])[:3]:
                print(f"  [{sid}|{c['loc']}] {c['text'][:110]}...")


def cmd_search(args: argparse.Namespace) -> None:
    cache = Path(args.cache).expanduser().resolve()
    manifest = load_json(cache / "manifest.json", {"sources": {}})
    terms = [normalize_for_match(t) for t in re.split(r"[\s,;]+", args.query) if t.strip()]
    if not terms:
        print("Empty query.")
        return

    sids = [args.source] if args.source else list(manifest["sources"].keys())
    hits: list[tuple[float, str, str, str]] = []
    for sid in sids:
        data = load_json(cache / "chunks" / f"{sid}.json", {})
        if not data:
            continue
        fname = data["name"]
        # Search chunks
        for c in data.get("chunks", []):
            norm = normalize_for_match(c["text"])
            score = sum(norm.count(t) for t in terms)
            distinct = sum(1 for t in terms if t in norm)
            if distinct > 0:
                hits.append((distinct * 5.0 + min(score, 10), f"{sid}|{c['loc']}", fname, c["text"]))
        # Search tables
        for tb in data.get("tables", []):
            for ridx, row in enumerate(tb["rows"], start=1):
                rtxt = " | ".join(row)
                norm = normalize_for_match(rtxt)
                distinct = sum(1 for t in terms if t in norm)
                if distinct > 0:
                    hits.append((distinct * 5.5, f"{sid}|{tb['id']}-R{ridx}", fname, rtxt))
        # Search footnotes
        for fn in data.get("footnotes", []):
            norm = normalize_for_match(fn["text"])
            distinct = sum(1 for t in terms if t in norm)
            if distinct > 0:
                hits.append((distinct * 5.5, f"{sid}|{fn['id']}", fname, fn["text"]))

    hits.sort(key=lambda x: -x[0])
    shown = hits[: args.limit]
    print(f"Search '{args.query}': {len(hits)} total hits (showing top {len(shown)})\n")
    for score, loc, fname, txt in shown:
        snippet = txt if len(txt) <= 500 else txt[:497] + "..."
        print(f"[{loc}] ({fname})\n{snippet}\n")


def log_usage(cache: Path, cmd: str, bytes_out: int, detail: str = "") -> None:
    log_path = cache / "usage.jsonl"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    entry = {"ts": now_iso(), "cmd": cmd, "bytes": bytes_out, "detail": detail}
    with log_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def cmd_read(args: argparse.Namespace) -> None:
    cache = Path(args.cache).expanduser().resolve()
    state_path = cache / "state.json"
    state = load_json(state_path, {"read": {}, "notes": {}})
    data = load_json(cache / "chunks" / f"{args.source}.json", None)
    if not data:
        print(f"Unknown source: {args.source}")
        sys.exit(1)

    rinfo = state.setdefault("read", {}).setdefault(args.source, {"chunks": [], "tables": False, "footnotes": False})
    out_parts: list[str] = []

    if args.range:
        m = re.match(r"^(\d+)(?:-(\d+))?$", args.range.strip())
        if not m:
            print("Invalid --range format (use e.g. 1-15 or 5).")
            sys.exit(1)
        start = int(m.group(1))
        end = int(m.group(2) or start)
        chunks = data.get("chunks", [])
        sel = [c for c in chunks if start <= c["index"] <= end]
        out_parts.append(f"=== {args.source} ({data['name']}) chunks {start}-{end} / {len(chunks)} ===\n")
        for c in sel:
            out_parts.append(f"[{args.source}|{c['loc']}] {c['text']}\n")
        if sel:
            rinfo["chunks"] = merge_ranges(rinfo["chunks"] + [[sel[0]["index"], sel[-1]["index"]]])

    if args.tables:
        tables = data.get("tables", [])
        out_parts.append(f"=== {args.source} ({data['name']}) TABLES ({len(tables)}) ===\n")
        for tb in tables:
            out_parts.append(f"--- {args.source}|{tb['id']} ---")
            for ridx, row in enumerate(tb["rows"], start=1):
                out_parts.append(f"[{args.source}|{tb['id']}-R{ridx}] " + " | ".join(row))
            out_parts.append("")
        rinfo["tables"] = True

    if args.footnotes:
        fns = data.get("footnotes", [])
        out_parts.append(f"=== {args.source} ({data['name']}) FOOTNOTES ({len(fns)}) ===\n")
        for fn in fns:
            out_parts.append(f"[{args.source}|{fn['id']}] {fn['text']}")
        out_parts.append("")
        rinfo["footnotes"] = True

    rendered = "\n".join(out_parts)
    print(rendered)
    log_usage(cache, "read", len(rendered.encode("utf-8")), f"{args.source} range={args.range} tbl={args.tables} fn={args.footnotes}")
    save_json(state_path, state)


def cmd_save_note(args: argparse.Namespace) -> None:
    cache = Path(args.cache).expanduser().resolve()
    manifest = load_json(cache / "manifest.json", {"sources": {}})
    state_path = cache / "state.json"
    state = load_json(state_path, {"read": {}, "notes": {}})
    meta = manifest["sources"].get(args.source)
    if not meta:
        print(f"Unknown source: {args.source}")
        sys.exit(1)

    content = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    note_path = cache / "notes" / f"{args.source}.md"
    note_path.parent.mkdir(parents=True, exist_ok=True)
    header = (
        f"<!-- source={args.source} file={meta['name']} sha256={meta['sha256']} "
        f"tier={meta['tier']} saved_at={now_iso()} -->\n"
    )
    note_path.write_text(header + content.strip() + "\n", encoding="utf-8")
    note_bytes = len(content.strip().encode("utf-8"))
    raw_bytes = max(1, meta.get("chars", 1))
    ratio = note_bytes / raw_bytes * 100
    state.setdefault("notes", {})[args.source] = {
        "sha256": meta["sha256"],
        "stale": False,
        "saved_at": now_iso(),
        "chars": len(content.strip()),
        "bytes": note_bytes,
    }
    save_json(state_path, state)
    warn = " [WARNING: note > 40% of raw source — compress to concise bullets!]" if ratio > 40 and raw_bytes > 800 else ""
    print(f"Saved reusable note for {args.source} ({meta['name']}) -> {note_path} ({note_bytes}B vs ~{raw_bytes}B raw, {ratio:.1f}%).{warn}")


def cmd_show_notes(args: argparse.Namespace) -> None:
    cache = Path(args.cache).expanduser().resolve()
    manifest = load_json(cache / "manifest.json", {"sources": {}})
    state = load_json(cache / "state.json", {"read": {}, "notes": {}})
    sids = args.sources if args.sources else list(manifest["sources"].keys())
    out_parts: list[str] = []
    found = 0
    for sid in sids:
        npath = cache / "notes" / f"{sid}.md"
        if not npath.exists():
            continue
        meta = manifest["sources"].get(sid, {})
        ninfo = state.get("notes", {}).get(sid, {})
        stale = ninfo.get("stale") or (ninfo.get("sha256") != meta.get("sha256"))
        tag = " [STALE - source modified!]" if stale else " [FRESH]"
        txt = npath.read_text(encoding="utf-8").strip()
        if args.brief:
            lines = [l for l in txt.splitlines() if l.strip() and not l.startswith("<!--")]
            txt = "\n".join(lines[:4]) + ("\n..." if len(lines) > 4 else "")
        out_parts.append(f"=== NOTE {sid} ({meta.get('name', '?')}){tag} ===")
        out_parts.append(txt)
        out_parts.append("")
        found += 1
    if found == 0:
        print("No saved notes yet. Read unread chunks and store reusable 5-axis notes via `save-note`.")
    else:
        rendered = "\n".join(out_parts)
        print(rendered)
        log_usage(cache, "show-notes", len(rendered.encode("utf-8")), f"sources={sids} brief={args.brief}")


def cmd_verify_quotes(args: argparse.Namespace) -> None:
    cache = Path(args.cache).expanduser().resolve()
    manifest = load_json(cache / "manifest.json", {"sources": {}})
    draft = Path(args.draft).read_text(encoding="utf-8")

    # Extract quoted phrases in “...” or "..." of at least 12 chars
    raw_quotes = re.findall(r"“([^”]{12,})”|\"([^\"]{12,})\"", draft)
    quotes = [normalize_ws(a or b) for a, b in raw_quotes]
    if not quotes:
        print("No quoted passages (>=12 chars) found in draft.")
        return

    # Load corpus text index
    corpus: list[tuple[str, str, str]] = []
    for sid in manifest.get("sources", {}):
        data = load_json(cache / "chunks" / f"{sid}.json", {})
        for c in data.get("chunks", []):
            corpus.append((f"{sid}|{c['loc']}", data["name"], normalize_for_match(c["text"])))
        for tb in data.get("tables", []):
            for ridx, row in enumerate(tb["rows"], start=1):
                corpus.append((f"{sid}|{tb['id']}-R{ridx}", data["name"], normalize_for_match(" ".join(row))))
        for fn in data.get("footnotes", []):
            corpus.append((f"{sid}|{fn['id']}", data["name"], normalize_for_match(fn["text"])))

    matched = 0
    for idx, q in enumerate(quotes, start=1):
        nq = normalize_for_match(q)
        found_locs = [f"{loc} ({fname})" for loc, fname, ntxt in corpus if nq in ntxt]
        if found_locs:
            matched += 1
            print(f"[OK #{idx}] \"{q}\"  ==>  {', '.join(found_locs[:3])}")
        else:
            print(f"[UNMATCHED #{idx}] \"{q}\"  ==>  NOT FOUND verbatim in cached sources!")

    print(f"\nQuote audit summary: {matched}/{len(quotes)} verified verbatim.")
    if matched < len(quotes):
        sys.exit(2)


def main() -> None:
    ap = argparse.ArgumentParser(description="Incremental source indexer & cache for vietnamese-academic-writing v9")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_sync = sub.add_parser("sync", help="Index new/modified source files into cache")
    p_sync.add_argument("paths", nargs="+", help="Files or directories to sync")
    p_sync.add_argument("--cache", default=".source-cache", help="Cache directory path")
    p_sync.set_defaults(func=cmd_sync)

    p_st = sub.add_parser("status", help="Show cache status, read/unread ranges, and note freshness")
    p_st.add_argument("--cache", default=".source-cache")
    p_st.set_defaults(func=cmd_status)

    p_toc = sub.add_parser("toc", help="Show compact table of contents for cached sources")
    p_toc.add_argument("source", nargs="?", help="Optional source ID (e.g. S1)")
    p_toc.add_argument("--cache", default=".source-cache")
    p_toc.set_defaults(func=cmd_toc)

    p_se = sub.add_parser("search", help="Search across cached paragraphs, tables, and footnotes")
    p_se.add_argument("query", help="Keywords or years to search")
    p_se.add_argument("--source", help="Optional source ID filter")
    p_se.add_argument("--limit", type=int, default=8)
    p_se.add_argument("--cache", default=".source-cache")
    p_se.set_defaults(func=cmd_search)

    p_rd = sub.add_parser("read", help="Read specific chunk ranges, tables, or footnotes")
    p_rd.add_argument("source", help="Source ID (e.g. S1)")
    p_rd.add_argument("--range", help="Chunk range e.g. 1-15")
    p_rd.add_argument("--tables", action="store_true", help="Read all tables in source")
    p_rd.add_argument("--footnotes", action="store_true", help="Read all footnotes/endnotes in source")
    p_rd.add_argument("--cache", default=".source-cache")
    p_rd.set_defaults(func=cmd_read)

    p_sn = sub.add_parser("save-note", help="Save reusable 5-axis note for a source")
    p_sn.add_argument("source", help="Source ID (e.g. S1)")
    p_sn.add_argument("--file", help="Markdown note file (or read stdin)")
    p_sn.add_argument("--cache", default=".source-cache")
    p_sn.set_defaults(func=cmd_save_note)

    p_sh = sub.add_parser("show-notes", help="Display saved reusable notes (supports selecting multiple IDs)")
    p_sh.add_argument("sources", nargs="*", help="Optional source IDs e.g. S1 S3 S4")
    p_sh.add_argument("--brief", action="store_true", help="Show only first 4 lines per note to save tokens")
    p_sh.add_argument("--cache", default=".source-cache")
    p_sh.set_defaults(func=cmd_show_notes)

    p_vq = sub.add_parser("verify-quotes", help="Verify all quoted strings in draft against cached sources")
    p_vq.add_argument("draft", help="Path to draft text file")
    p_vq.add_argument("--cache", default=".source-cache")
    p_vq.set_defaults(func=cmd_verify_quotes)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
