"""Exact row-to-PDF-page and member provenance tracking (Việc 0).

Matches each aligned row `(Hán, Dịch âm, Dịch nghĩa, Dịch thơ)` back to its
source OCR pages (`page_han`, `page_viet`) via monotonic windowed n-gram/substring
scoring and maps it to the responsible team member from `config/member_splits.json`.
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

_CJK_CHARS_RE = re.compile(r"[\u3007\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0002ebef]")
_VIET_WORDS_RE = re.compile(r"[a-zà-ỹ0-9]+", re.IGNORECASE)

_BOOK_KEY_ALIASES: Dict[str, str] = {
    "VPO_01": "VPO_01",
    "HVTT": "VPO_01",
    "VPO_02": "VPO_02",
    "TLTVN": "VPO_02",
    "VPO_03": "VPO_03",
    "TVLT2": "VPO_03",
}


def _extract_cjk_str(text: str) -> str:
    """Return contiguous normalized CJK characters extracted from `text`."""
    if not text:
        return ""
    return "".join(_CJK_CHARS_RE.findall(unicodedata.normalize("NFC", str(text))))


def _cjk_bigrams(cjk_str: str) -> Set[str]:
    if len(cjk_str) < 2:
        return set(cjk_str)
    return {cjk_str[i : i + 2] for i in range(len(cjk_str) - 1)}


def _extract_viet_words(text: str) -> List[str]:
    if not text:
        return []
    return _VIET_WORDS_RE.findall(unicodedata.normalize("NFC", str(text)).lower())


def _word_bigrams(words: Sequence[str]) -> Set[str]:
    if len(words) < 2:
        return set(words)
    return {f"{words[i]} {words[i + 1]}" for i in range(len(words) - 1)}


def _collect_page_han_text(page: Dict[str, Any]) -> str:
    parts: List[str] = []
    for item in page.get("han_items", []):
        txt = item.get("text", "")
        if txt:
            parts.append(str(txt))
    layout = page.get("layout", {})
    for key in ("chu_han_lines",):
        for txt in layout.get(key, []):
            if txt:
                parts.append(str(txt))
    tb = layout.get("title_block") or {}
    if tb.get("chu_han"):
        parts.append(str(tb["chu_han"]))
    rev = page.get("reviewed_alignment") or {}
    if rev:
        for row in rev.get("body", []):
            if row and row[0]:
                parts.append(str(row[0]))
        if rev.get("title") and rev["title"][0]:
            parts.append(str(rev["title"][0]))
    return _extract_cjk_str("".join(parts))


def _collect_page_viet_words(page: Dict[str, Any]) -> Tuple[str, List[str]]:
    parts: List[str] = []
    for item in page.get("viet_items", []):
        txt = item.get("text", "")
        if txt:
            parts.append(str(txt))
    layout = page.get("layout", {})
    for key in ("phien_am_lines", "dich_nghia_lines", "dich_tho_lines"):
        for txt in layout.get(key, []):
            if txt:
                parts.append(str(txt))
    tb = layout.get("title_block") or {}
    for key in ("phien_am", "dich_nghia"):
        if tb.get(key):
            parts.append(str(tb[key]))
    rev = page.get("reviewed_alignment") or {}
    if rev:
        for row in rev.get("body", []):
            parts.extend(str(c) for c in row[1:] if c)
        if rev.get("title"):
            parts.extend(str(c) for c in rev["title"][1:] if c)
    words = _extract_viet_words(" ".join(parts))
    return " ".join(words), words


def _build_page_owner_lookup(
    book_key: str,
    member_splits: Optional[Dict[str, Any]],
) -> Tuple[Dict[int, str], List[Tuple[int, int, str]]]:
    """Return exact page->member map and sorted [(min_page, max_page, member_id)]."""
    if not member_splits:
        return {}, []
    canonical_book = _BOOK_KEY_ALIASES.get(book_key, book_key)
    exact_map: Dict[int, str] = {}
    ranges: List[Tuple[int, int, str]] = []
    for member_id, m_info in member_splits.get("members", {}).items():
        books = m_info.get("books", {})
        book_info = books.get(book_key) or books.get(canonical_book)
        if not book_info:
            continue
        pdf_pages = [int(p) for p in book_info.get("pdf_pages", [])]
        if not pdf_pages:
            continue
        for p in pdf_pages:
            exact_map[p] = member_id
        ranges.append((min(pdf_pages), max(pdf_pages), member_id))
    ranges.sort()
    return exact_map, ranges


def resolve_member_for_page(
    page_num: int,
    exact_map: Dict[int, str],
    ranges: Sequence[Tuple[int, int, str]],
) -> str:
    """Resolve `page_num` to a team member ID using exact lookup, then enclosing/nearest range."""
    if not page_num or (not exact_map and not ranges):
        return "unassigned"
    if page_num in exact_map:
        return exact_map[page_num]
    for start_p, end_p, member_id in ranges:
        if start_p <= page_num <= end_p:
            return member_id
    if ranges:
        nearest = min(
            ranges,
            key=lambda item: min(abs(page_num - item[0]), abs(page_num - item[1])),
        )
        return nearest[2]
    return "unassigned"


def _score_han_match(
    query_cjk: str,
    query_bigrams: Set[str],
    query_chars: Set[str],
    page_rec: Dict[str, Any],
) -> float:
    p_cjk = page_rec["han_str"]
    if not query_cjk or not p_cjk:
        return 0.0
    if len(query_cjk) >= 2 and query_cjk in p_cjk:
        return 2.0 + min(len(query_cjk), 20) * 0.05
    if query_bigrams:
        bg_overlap = len(query_bigrams & page_rec["han_bigrams"]) / len(query_bigrams)
    else:
        bg_overlap = 0.0
    ch_overlap = len(query_chars & page_rec["han_chars"]) / len(query_chars) if query_chars else 0.0
    return 0.75 * bg_overlap + 0.25 * ch_overlap


def _score_viet_match(
    query_str: str,
    query_bigrams: Set[str],
    query_words: Set[str],
    page_rec: Dict[str, Any],
) -> float:
    p_str = page_rec["viet_str"]
    if not query_words or not p_str:
        return 0.0
    if len(query_str) >= 10 and query_str in p_str:
        return 2.0 + min(len(query_str), 40) * 0.02
    if query_bigrams:
        bg_overlap = len(query_bigrams & page_rec["viet_bigrams"]) / len(query_bigrams)
    else:
        bg_overlap = 0.0
    w_overlap = len(query_words & page_rec["viet_words"]) / len(query_words)
    return 0.7 * bg_overlap + 0.3 * w_overlap


def _find_best_page_pos(
    scorer: Any,
    records: Sequence[Dict[str, Any]],
    last_pos: int,
    forward_window: int = 25,
    back_window: int = 2,
) -> Tuple[int, float]:
    n = len(records)
    if n == 0:
        return -1, 0.0
    lo = max(0, last_pos - back_window)
    hi = min(n, last_pos + forward_window + 1)

    best_pos = -1
    best_key = (-1.0, -10_000)
    for pos in range(lo, hi):
        score = scorer(records[pos])
        # Bias slightly toward current/forward position over backward jump
        dist_penalty = (pos - last_pos) if pos >= last_pos else (last_pos - pos) * 2
        rank_key = (round(score, 6), -dist_penalty)
        if rank_key > best_key:
            best_key = rank_key
            best_pos = pos

    if best_key[0] >= 0.45:
        return best_pos, best_key[0]

    # Global fallback across all pages if local window failed (e.g., large multi-page section jump)
    global_pos = best_pos
    global_key = best_key
    for pos in range(n):
        if lo <= pos < hi:
            continue
        score = scorer(records[pos])
        dist_penalty = abs(pos - last_pos)
        rank_key = (round(score, 6), -dist_penalty)
        if rank_key > global_key:
            global_key = rank_key
            global_pos = pos

    return global_pos, global_key[0]


def build_book_provenance(
    book_key: str,
    pages: Sequence[Dict[str, Any]],
    pairs: Sequence[Tuple[str, ...]],
    title_indices: Sequence[int],
    member_splits: Optional[Dict[str, Any]] = None,
    reviewed_pages: Optional[Dict[int, Tuple[int, int, str]]] = None,
) -> List[Dict[str, Any]]:
    """Build per-row provenance records `[stt, page_han, page_viet, member, work_id, is_title]`."""
    sorted_pages = sorted(pages, key=lambda p: int(p["page_num"]))
    records: List[Dict[str, Any]] = []
    for p in sorted_pages:
        han_str = _collect_page_han_text(p)
        viet_str, viet_words = _collect_page_viet_words(p)
        records.append(
            {
                "page_num": int(p["page_num"]),
                "han_str": han_str,
                "han_chars": set(han_str),
                "han_bigrams": _cjk_bigrams(han_str),
                "viet_str": viet_str,
                "viet_words": set(viet_words),
                "viet_bigrams": _word_bigrams(viet_words),
            }
        )

    exact_map, ranges = _build_page_owner_lookup(book_key, member_splits)
    title_set = set(title_indices)
    provenance: List[Dict[str, Any]] = []

    last_han_pos = 0
    last_viet_pos = 0
    work_id = 0

    for idx, row in enumerate(pairs):
        is_title = 1 if idx in title_set else 0
        if is_title:
            work_id += 1
        effective_work_id = work_id if work_id > 0 else 1

        han_cell = row[0] if len(row) > 0 else ""
        query_han = _extract_cjk_str(han_cell)

        if len(row) >= 4:
            # Prefer Dịch nghĩa / Dịch âm for sequential books & HVTT; fallback to Dịch thơ
            viet_primary = " ".join(c for c in (row[2], row[1]) if c and c.strip()).strip()
            if not viet_primary and row[3]:
                viet_primary = row[3].strip()
        else:
            viet_primary = row[1] if len(row) > 1 else ""
        viet_words = _extract_viet_words(viet_primary)
        viet_str = " ".join(viet_words)

        page_han = 0
        if records:
            if query_han:
                q_bg = _cjk_bigrams(query_han)
                q_ch = set(query_han)
                pos, score = _find_best_page_pos(
                    lambda rec: _score_han_match(query_han, q_bg, q_ch, rec),
                    records,
                    last_han_pos,
                )
                if pos >= 0 and score >= 0.35:
                    page_han = records[pos]["page_num"]
                    if score >= 0.55 or abs(pos - last_han_pos) <= 5:
                        last_han_pos = pos
                else:
                    page_han = records[last_han_pos]["page_num"]
            else:
                page_han = records[last_han_pos]["page_num"]

        page_viet = 0
        if records:
            if viet_words:
                v_bg = _word_bigrams(viet_words)
                v_w = set(viet_words)
                pos_v, score_v = _find_best_page_pos(
                    lambda rec: _score_viet_match(viet_str, v_bg, v_w, rec),
                    records,
                    last_viet_pos,
                    forward_window=30,
                )
                if pos_v >= 0 and score_v >= 0.35:
                    page_viet = records[pos_v]["page_num"]
                    if score_v >= 0.55 or abs(pos_v - last_viet_pos) <= 5:
                        last_viet_pos = pos_v
                else:
                    page_viet = records[last_viet_pos]["page_num"]
            else:
                page_viet = page_han or records[last_viet_pos]["page_num"]

        if reviewed_pages and idx + 1 in reviewed_pages:
            page_han, page_viet, expected = reviewed_pages[idx + 1]
            if expected != pairs[idx][0]:
                raise ValueError(f"Stale page reference: {book_key} L{idx+1}")
        anchor_page = page_han if page_han else page_viet
        member = resolve_member_for_page(anchor_page, exact_map, ranges)

        provenance.append(
            {
                "stt": idx + 1,
                "page_han": page_han,
                "page_viet": page_viet,
                "member": member,
                "work_id": effective_work_id,
                "is_title": is_title,
            }
        )

    return provenance


def write_provenance_tsv(provenance_rows: Sequence[Dict[str, Any]], tsv_path: Path) -> Path:
    """Write UTF-8 NFC `VPO_0x_provenance.tsv` with header `stt, page_han, page_viet, member, work_id, is_title`."""
    tsv_path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["stt\tpage_han\tpage_viet\tmember\twork_id\tis_title"]
    for rec in provenance_rows:
        line = "\t".join(
            [
                str(rec["stt"]),
                str(rec["page_han"]),
                str(rec["page_viet"]),
                unicodedata.normalize("NFC", str(rec["member"])),
                str(rec["work_id"]),
                str(int(bool(rec["is_title"]))),
            ]
        )
        lines.append(line)
    tsv_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return tsv_path


def summarize_member_counts(
    provenance_rows: Sequence[Dict[str, Any]],
    pairs: Sequence[Tuple[str, ...]],
) -> Dict[str, Dict[str, int]]:
    """Aggregate title rows, body rows, and valid unique body pairs per member."""
    summary: Dict[str, Dict[str, int]] = {}
    seen_body_rows: Set[Tuple[str, ...]] = set()
    for rec, row in zip(provenance_rows, pairs):
        member = str(rec["member"])
        bucket = summary.setdefault(
            member,
            {
                "total_rows": 0,
                "title_rows": 0,
                "body_rows": 0,
                "valid_unique_pairs": 0,
                "duplicate_body_rows": 0,
            },
        )
        bucket["total_rows"] += 1
        if rec["is_title"]:
            bucket["title_rows"] += 1
        else:
            bucket["body_rows"] += 1
            norm_row = tuple(unicodedata.normalize("NFC", str(c or "").strip()) for c in row)
            if norm_row in seen_body_rows:
                bucket["duplicate_body_rows"] += 1
            else:
                seen_body_rows.add(norm_row)
                bucket["valid_unique_pairs"] += 1
    return summary
