"""Residual drift, verse dump, leakage, and page-boundary detector (Việc 1.2).

Scans aligned 4-column deliverables (`CV04_VPO_01..03/04_dong_hang/VPO_0x_parallel.tsv`)
and their provenance tables (`VPO_0x_provenance.tsv`) to surface concrete residual
errors missed by heuristic length-ratio QA checks:
1. Contiguous phonetic drift runs (`>= 3` consecutive body rows with Hán–âm mismatch).
2. Type C verse dumps (empty translation row followed by `>= 3x` median verse/gloss dump).
3. Type B biography / commentary / catalog leakage in Vietnamese cells.
4. Broken Hán OCR (`<= 2` Hán chars paired with long `>= 25` char translation).
5. `VPO_02` page-boundary transitions (first/last body rows per PDF page).
"""

from __future__ import annotations

import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.exporter_and_qa import read_tsv
from src.phonetic_verifier import CORE_HAN_VIET_DICT, count_han_chars, verify_han_phien_am_pair

_LEAKAGE_RE = re.compile(
    r"(?:Tác\s*phẩm:|Nay\s+là\s+huyện|Có\s+sách\s+chép|\bông\s+mất\b|"
    r"KHẢO\s+BÌNH|CHÚ\s+THÍCH|TÁC\s+GIẢ|Bản\s+dịch\s+của|VHv\.|Chữ\s+Nôm)"
)
_GLUED_TITLE_RE = re.compile(
    r"(?:^[A-ZÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚĂĐĨŨƠƯẠ-Ỹ\s\-]{12,}[a-zàáâãèéêìíòóôõùúăđĩũơưạ-ỹ]|"
    r"\bĐiệu\s+[A-ZÀ-Ỹ][a-zà-ỹ]+\s+[a-zà-ỹ]+\b.*\b(?:Dịch|Phiên|Hán)\b)"
)


def load_provenance_tsv(tsv_path: Path) -> List[Dict[str, Any]]:
    """Read `VPO_0x_provenance.tsv` into a list of dicts keyed by 1-based `stt`."""
    if not tsv_path.is_file():
        return []
    lines = tsv_path.read_text(encoding="utf-8").splitlines()
    if not lines:
        return []
    rows: List[Dict[str, Any]] = []
    for line in lines[1:]:
        parts = line.split("\t")
        if len(parts) < 6:
            continue
        rows.append(
            {
                "stt": int(parts[0]),
                "page_han": int(parts[1]),
                "page_viet": int(parts[2]),
                "member": parts[3],
                "work_id": int(parts[4]),
                "is_title": int(parts[5]),
            }
        )
    return rows


def _row_meta(idx: int, prov_by_idx: Dict[int, Dict[str, Any]]) -> Dict[str, Any]:
    p = prov_by_idx.get(idx, {})
    return {
        "stt": idx + 1,
        "page_han": p.get("page_han", 0),
        "page_viet": p.get("page_viet", 0),
        "member": p.get("member", "unknown"),
        "work_id": p.get("work_id", 0),
        "is_title": p.get("is_title", 0),
    }


def scan_book_drift(
    book_code: str,
    rows: Sequence[Tuple[str, ...]],
    provenance_rows: Optional[Sequence[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Audit a single book's 4-column rows and provenance for 5 residual failure modes."""
    prov_by_idx: Dict[int, Dict[str, Any]] = {}
    if provenance_rows:
        for rec in provenance_rows:
            prov_by_idx[int(rec["stt"]) - 1] = rec

    body_indices: List[int] = []
    dn_lengths: List[int] = []
    dt_lengths: List[int] = []
    for idx, row in enumerate(rows):
        is_title = prov_by_idx.get(idx, {}).get("is_title", 0)
        if not is_title:
            body_indices.append(idx)
            if len(row) >= 3 and row[2].strip():
                dn_lengths.append(len(row[2].strip()))
            if len(row) >= 4 and row[3].strip():
                dt_lengths.append(len(row[3].strip()))

    median_dn = statistics.median(dn_lengths) if dn_lengths else 35.0
    median_dt = statistics.median(dt_lengths) if dt_lengths else 30.0
    dump_dn_thresh = max(40.0, 3.0 * median_dn)
    dump_dt_thresh = max(40.0, 3.0 * median_dt)

    phonetic_flags: List[Dict[str, Any]] = []
    phonetic_flag_indices: set[int] = set()
    type_b_leakages: List[Dict[str, Any]] = []
    tiny_han_long_viet: List[Dict[str, Any]] = []

    for idx in body_indices:
        row = rows[idx]
        han = str(row[0] or "")
        reading = str(row[1] or "") if len(row) > 1 else ""
        dn = str(row[2] or "") if len(row) > 2 else ""
        dt = str(row[3] or "") if len(row) > 3 else ""
        meta = _row_meta(idx, prov_by_idx)

        # 1. Phonetic drift check
        if reading.strip() and "[MASK]" not in han:
            check = verify_han_phien_am_pair(han, reading, custom_dict=CORE_HAN_VIET_DICT)
            chars = int(check["char_count"])
            syllables = int(check["syllable_count"])
            known = sum(ch in CORE_HAN_VIET_DICT for ch in count_han_chars(han))
            if chars >= 4 and syllables > 0 and (
                abs(chars - syllables) >= max(3, 0.25 * chars)
                or (
                    check["length_match"]
                    and known >= 4
                    and len(check["phonetic_mismatches"]) >= max(3, 0.6 * known)
                )
            ):
                phonetic_flag_indices.add(idx)
                phonetic_flags.append(
                    {
                        **meta,
                        "char_count": chars,
                        "syllable_count": syllables,
                        "mismatches": len(check["phonetic_mismatches"]),
                        "han": han[:80],
                        "dich_am": reading[:80],
                    }
                )

        # 3. Type B commentary / biography leakage
        for col_name, val in (("dich_am", reading), ("dich_nghia", dn), ("dich_tho", dt)):
            m = _LEAKAGE_RE.search(val)
            if m:
                type_b_leakages.append(
                    {
                        **meta,
                        "column": col_name,
                        "matched": m.group(0),
                        "text": val[:120],
                    }
                )
                break

        # 4. Broken / tiny Hán paired with long Việt translation
        han_chars = count_han_chars(han)
        if len(han_chars) <= 2 and "[MASK]" not in han and (
            len(dn.strip()) >= 25 or len(dt.strip()) >= 20
        ):
            tiny_han_long_viet.append(
                {
                    **meta,
                    "han_char_count": len(han_chars),
                    "han": han,
                    "dich_nghia": dn[:100],
                    "dich_tho": dt[:100],
                }
            )

    # Group contiguous phonetic flags into runs of >= 3 consecutive body rows
    phonetic_runs: List[Dict[str, Any]] = []
    cur_run: List[int] = []
    for idx in body_indices:
        if idx in phonetic_flag_indices:
            cur_run.append(idx)
        else:
            if len(cur_run) >= 3:
                phonetic_runs.append(
                    {
                        "start_stt": cur_run[0] + 1,
                        "end_stt": cur_run[-1] + 1,
                        "length": len(cur_run),
                        "member": _row_meta(cur_run[0], prov_by_idx)["member"],
                        "page_han_start": _row_meta(cur_run[0], prov_by_idx)["page_han"],
                    }
                )
            cur_run = []
    if len(cur_run) >= 3:
        phonetic_runs.append(
            {
                "start_stt": cur_run[0] + 1,
                "end_stt": cur_run[-1] + 1,
                "length": len(cur_run),
                "member": _row_meta(cur_run[0], prov_by_idx)["member"],
                "page_han_start": _row_meta(cur_run[0], prov_by_idx)["page_han"],
            }
        )

    # 2. Type C verse dumps (empty translation row followed by >= 3x median translation row)
    type_c_dumps: List[Dict[str, Any]] = []
    for b_pos in range(len(body_indices) - 1):
        i1 = body_indices[b_pos]
        i2 = body_indices[b_pos + 1]
        r1 = rows[i1]
        r2 = rows[i2]
        dn1 = (r1[2].strip() if len(r1) > 2 else "")
        dt1 = (r1[3].strip() if len(r1) > 3 else "")
        dn2 = (r2[2].strip() if len(r2) > 2 else "")
        dt2 = (r2[3].strip() if len(r2) > 3 else "")
        empty_prev_trans = (not dn1 and not dt1) or (not dt1 and len(dn2) >= dump_dn_thresh and "/" in dn2)
        if (not dn1 and not dt1) and (len(dn2) >= dump_dn_thresh or len(dt2) >= dump_dt_thresh):
            type_c_dumps.append(
                {
                    **_row_meta(i2, prov_by_idx),
                    "prev_empty_stt": i1 + 1,
                    "dn_len": len(dn2),
                    "dt_len": len(dt2),
                    "han": str(r2[0])[:60],
                    "dich_tho": dt2[:100],
                    "dich_nghia": dn2[:100],
                }
            )
        elif not dt1 and dt2 and len(dt2) >= dump_dt_thresh and dt2.count("/") >= 2:
            type_c_dumps.append(
                {
                    **_row_meta(i2, prov_by_idx),
                    "prev_empty_stt": i1 + 1,
                    "dn_len": len(dn2),
                    "dt_len": len(dt2),
                    "han": str(r2[0])[:60],
                    "dich_tho": dt2[:100],
                    "dich_nghia": dn2[:100],
                }
            )
        elif empty_prev_trans:
            type_c_dumps.append(
                {
                    **_row_meta(i2, prov_by_idx),
                    "prev_empty_stt": i1 + 1,
                    "dn_len": len(dn2),
                    "dt_len": len(dt2),
                    "han": str(r2[0])[:60],
                    "dich_tho": dt2[:100],
                    "dich_nghia": dn2[:100],
                }
            )

    # 5. VPO_02 page-boundary checks (first/last body rows per PDF page)
    page_boundary_issues: List[Dict[str, Any]] = []
    if book_code == "VPO_02" and prov_by_idx:
        rows_by_page: Dict[int, List[int]] = {}
        for idx in body_indices:
            p_num = prov_by_idx.get(idx, {}).get("page_han") or prov_by_idx.get(idx, {}).get("page_viet") or 0
            if p_num:
                rows_by_page.setdefault(p_num, []).append(idx)
        for p_num, p_indices in sorted(rows_by_page.items()):
            edge_indices = [p_indices[0]] if len(p_indices) == 1 else [p_indices[0], p_indices[-1]]
            for pos_tag, idx in zip(("first", "last")[: len(edge_indices)], edge_indices):
                row = rows[idx]
                da = str(row[1] or "").strip() if len(row) > 1 else ""
                dn = str(row[2] or "").strip() if len(row) > 2 else ""
                dt = str(row[3] or "").strip() if len(row) > 3 else ""
                reasons: List[str] = []
                if not dn and not dt:
                    reasons.append("empty_dn_and_dt")
                if not da and (dn or dt) and len(count_han_chars(str(row[0] or ""))) >= 4:
                    reasons.append("missing_dich_am")
                if _GLUED_TITLE_RE.search(dn) or _GLUED_TITLE_RE.search(dt):
                    reasons.append("possible_glued_title")
                if reasons:
                    page_boundary_issues.append(
                        {
                            **_row_meta(idx, prov_by_idx),
                            "page": p_num,
                            "edge": pos_tag,
                            "reasons": reasons,
                            "han": str(row[0])[:60],
                            "dich_nghia": dn[:80],
                            "dich_tho": dt[:80],
                        }
                    )

    member_issue_counts: Dict[str, Counter] = {}
    for cat, items in (
        ("phonetic_drift_flags", phonetic_flags),
        ("type_c_dumps", type_c_dumps),
        ("type_b_leakages", type_b_leakages),
        ("tiny_han_long_viet", tiny_han_long_viet),
        ("page_boundary_issues", page_boundary_issues),
    ):
        for it in items:
            m = it.get("member", "unknown")
            member_issue_counts.setdefault(m, Counter())[cat] += 1

    return {
        "book_code": book_code,
        "total_rows": len(rows),
        "body_rows": len(body_indices),
        "median_dn_chars": median_dn,
        "median_dt_chars": median_dt,
        "counts": {
            "phonetic_drift_flags": len(phonetic_flags),
            "phonetic_drift_runs_ge3": len(phonetic_runs),
            "type_c_dumps": len(type_c_dumps),
            "type_b_leakages": len(type_b_leakages),
            "tiny_han_long_viet": len(tiny_han_long_viet),
            "page_boundary_issues": len(page_boundary_issues),
        },
        "by_member": {m: dict(cnt) for m, cnt in sorted(member_issue_counts.items())},
        "phonetic_drift_runs": phonetic_runs,
        "phonetic_drift_flags": phonetic_flags,
        "type_c_dumps": type_c_dumps,
        "type_b_leakages": type_b_leakages,
        "tiny_han_long_viet": tiny_han_long_viet,
        "page_boundary_issues": page_boundary_issues,
    }


def audit_all_books(workspace_root: Path = ROOT_DIR) -> Dict[str, Any]:
    """Run drift detection across `CV04_VPO_01..03` and save JSON + Markdown audit reports."""
    books = ("VPO_01", "VPO_02", "VPO_03")
    report: Dict[str, Any] = {"books": {}, "totals": Counter()}

    for code in books:
        align_dir = workspace_root / f"CV04_{code}" / "04_dong_hang"
        tsv_path = align_dir / f"{code}_parallel.tsv"
        prov_path = align_dir / f"{code}_provenance.tsv"
        rows = read_tsv(str(tsv_path)) if tsv_path.is_file() else []
        prov = load_provenance_tsv(prov_path)
        res = scan_book_drift(code, rows, prov)
        report["books"][code] = res
        for k, v in res["counts"].items():
            report["totals"][k] += v

    report["totals"] = dict(report["totals"])
    docs_dir = workspace_root / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    json_out = docs_dir / "4_KIEM_TOAN_LECH_HANG.json"
    json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    md_lines: List[str] = [
        "# Kiểm toán lỗi tồn đọng toàn cục sau Vòng 4 (`tools/detect_drift.py`)",
        "",
        "Báo cáo tự động quét 5 nhóm lỗi tiềm ẩn trên toàn bộ ngữ liệu sau vòng 4:",
        "",
        "| Cuốn | Dòng nội dung | Cờ lệch Hán–Âm | Cụm lệch Hán–Âm (≥3) | Dồn vần/dịch (Type C) | Lọt tiểu sử/chú thích (Type B) | Hán vỡ/ngắn ≤2 chữ | Lỗi ranh trang VPO_02 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for code in books:
        b = report["books"][code]
        c = b["counts"]
        md_lines.append(
            f"| `{code}` | {b['body_rows']} | {c['phonetic_drift_flags']} | "
            f"{c['phonetic_drift_runs_ge3']} | {c['type_c_dumps']} | {c['type_b_leakages']} | "
            f"{c['tiny_han_long_viet']} | {c['page_boundary_issues']} |"
        )
    t = report["totals"]
    md_lines.append(
        f"| **Tổng** | {sum(report['books'][c]['body_rows'] for c in books)} | "
        f"{t['phonetic_drift_flags']} | {t['phonetic_drift_runs_ge3']} | "
        f"{t['type_c_dumps']} | {t['type_b_leakages']} | "
        f"{t['tiny_han_long_viet']} | {t['page_boundary_issues']} |"
    )
    md_lines.extend(["", "## Chi tiết mẫu cần kiểm tra", ""])
    for code in books:
        b = report["books"][code]
        md_lines.append(f"### `{code}`")
        if b["phonetic_drift_runs"]:
            md_lines.append(f"- **Cụm lệch Hán–Âm ≥ 3 hàng ({len(b['phonetic_drift_runs'])} cụm)**:")
            for r in b["phonetic_drift_runs"][:15]:
                md_lines.append(
                    f"  - STT `{r['start_stt']}–{r['end_stt']}` ({r['length']} hàng, PDF ~{r['page_han_start']}, `{r['member']}`)"
                )
        if b["type_c_dumps"]:
            md_lines.append(f"- **Dồn đoạn / Type C ({len(b['type_c_dumps'])} ca)**:")
            for r in b["type_c_dumps"][:10]:
                md_lines.append(
                    f"  - STT `{r['stt']}` (sau STT trống `{r['prev_empty_stt']}`, PDF {r['page_han']}, `{r['member']}`): `{r['han']}`"
                )
        if b["type_b_leakages"]:
            md_lines.append(f"- **Lọt tiểu sử / chú thích Type B ({len(b['type_b_leakages'])} ca)**:")
            for r in b["type_b_leakages"][:10]:
                md_lines.append(
                    f"  - STT `{r['stt']}` [{r['column']}] ({r['matched']}, PDF {r['page_viet']}, `{r['member']}`): `{r['text'][:80]}`"
                )
        if b["tiny_han_long_viet"]:
            md_lines.append(f"- **Hán vỡ/ngắn ≤ 2 chữ nhưng Việt dài ({len(b['tiny_han_long_viet'])} ca)**:")
            for r in b["tiny_han_long_viet"][:10]:
                md_lines.append(
                    f"  - STT `{r['stt']}` (PDF {r['page_han']}, `{r['member']}`): Hán=`{r['han']}` | ĐN=`{r['dich_nghia'][:50]}`"
                )
        if b["page_boundary_issues"]:
            md_lines.append(f"- **Ranh trang `VPO_02` ({len(b['page_boundary_issues'])} ca)**:")
            for r in b["page_boundary_issues"][:15]:
                md_lines.append(
                    f"  - PDF `{r['page']}` ({r['edge']}, STT `{r['stt']}`, `{r['member']}`): {','.join(r['reasons'])} — `{r['han']}`"
                )
        md_lines.append("")

    md_out = docs_dir / "4_KIEM_TOAN_LECH_HANG.md"
    md_out.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    summary = audit_all_books(ROOT_DIR)
    print(json.dumps({"totals": summary["totals"], "books": {k: v["counts"] for k, v in summary["books"].items()}}, ensure_ascii=False, indent=2))
