"""Generate Việc 4 submission spreadsheets and the mandatory 48h sample report.

Reads live outputs from:
- `CV04_VPO_01..03/04_dong_hang/VPO_0x_parallel.tsv`
- `CV04_VPO_01..03/04_dong_hang/VPO_0x_provenance.tsv`
- `docs/5_changelog_stt.tsv`
- `config/realign_review.json`
- `/tmp/instructor_feedback.xlsx` (if downloaded from Google Sheets)

Produces:
- `docs/LICH_SU_SUA_STT.xlsx`
- `docs/SAN_LUONG_THANH_VIEN.xlsx`
- `docs/GHI_CHU_BAN_IN.xlsx`
- `docs/DOI_CHIEU_TUNG_DONG.xlsx` (when `/tmp/instructor_feedback.xlsx` is available)
- `docs/MAU_48H_VPO_03_7242_7253.md`
"""

from __future__ import annotations

import difflib
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.exporter_and_qa import export_xlsx_zero_dep, read_tsv, read_xlsx_zero_dep

MEMBER_DISPLAY = {
    "khoa": "Phạm Chấn Khoa",
    "hieu": "Trần Trung Hiếu",
    "khanh": "Lê Gia Khánh",
    "kin": "Cái Hoàng Bảo Kin",
}


def _load_provenance(path: Path) -> List[Dict[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    out: List[Dict[str, str]] = []
    for line in lines[1:]:
        parts = line.split("\t")
        if len(parts) >= 6:
            out.append(
                {
                    "stt": parts[0],
                    "page_han": parts[1],
                    "page_viet": parts[2],
                    "member": parts[3],
                    "work_id": parts[4],
                    "is_title": parts[5],
                }
            )
    return out


def export_changelog_xlsx(workspace_root: Path = ROOT_DIR) -> Path:
    tsv_path = workspace_root / "docs" / "5_changelog_stt.tsv"
    out_path = workspace_root / "docs" / "LICH_SU_SUA_STT.xlsx"
    if not tsv_path.exists() and out_path.exists():
        return out_path
    lines = tsv_path.read_text(encoding="utf-8").splitlines()
    headers = tuple(lines[0].split("\t"))
    rows = [tuple(line.split("\t")) for line in lines[1:] if line.strip()]
    by_book = Counter(r[0] for r in rows)
    export_xlsx_zero_dep(
        rows,
        str(out_path),
        headers=headers,
        stats={
            "Tổng số cụm đã dóng lại": len(rows),
            "Số cụm VPO_01": by_book.get("VPO_01", 0),
            "Số cụm VPO_02": by_book.get("VPO_02", 0),
            "Số cụm VPO_03": by_book.get("VPO_03", 0),
            "Tổng số dòng cũ trong các cụm": sum(int(r[7]) for r in rows),
            "Tổng số dòng mới trong các cụm": sum(int(r[8]) for r in rows),
        },
    )
    return out_path


def export_member_production_xlsx(workspace_root: Path = ROOT_DIR) -> Tuple[Path, Dict[str, Any]]:
    books = ("VPO_01", "VPO_02", "VPO_03")
    stats_by_member: Dict[str, Dict[str, int]] = {}
    book_totals: Dict[str, int] = {b: 0 for b in books}
    title_totals: Dict[str, int] = {m: 0 for m in MEMBER_DISPLAY}

    for b in books:
        rows = read_tsv(str(workspace_root / f"CV04_{b}" / "04_dong_hang" / f"{b}_parallel.tsv"))
        provs = _load_provenance(workspace_root / f"CV04_{b}" / "04_dong_hang" / f"{b}_provenance.tsv")
        seen_body: set[Tuple[str, ...]] = set()
        for r, p in zip(rows, provs):
            m = p["member"]
            bucket = stats_by_member.setdefault(
                m,
                {
                    "VPO_01_unique": 0,
                    "VPO_02_unique": 0,
                    "VPO_03_unique": 0,
                    "body_rows": 0,
                    "valid_unique": 0,
                    "title_rows": 0,
                    "dup_rows": 0,
                },
            )
            if p["is_title"] == "1":
                bucket["title_rows"] += 1
                title_totals[m] = title_totals.get(m, 0) + 1
                continue
            bucket["body_rows"] += 1
            sig = tuple(unicodedata.normalize("NFC", str(c or "").strip()) for c in r)
            if sig in seen_body:
                bucket["dup_rows"] += 1
            else:
                seen_body.add(sig)
                bucket["valid_unique"] += 1
                bucket[f"{b}_unique"] += 1
                book_totals[b] += 1

    headers = (
        "Mã thành viên",
        "Họ tên",
        "VPO_01 (cặp hợp lệ)",
        "VPO_02 (cặp hợp lệ)",
        "VPO_03 (cặp hợp lệ)",
        "Tổng dòng nội dung",
        "Tổng cặp hợp lệ (bỏ trùng)",
        "Dòng tiêu đề (không tính)",
        "Đạt >= 2.000?",
        "Ghi chú cân bằng phân công",
    )
    splits = json.loads((workspace_root / "config" / "member_splits.json").read_text(encoding="utf-8"))
    members_cfg = splits.get("members", {})
    table_rows: List[Tuple[str, ...]] = []
    notes_map: Dict[str, str] = {}
    for m in ("khoa", "hieu", "khanh", "kin"):
        s = stats_by_member[m]
        surplus = s["valid_unique"] - 2000
        m_cfg = members_cfg.get(m, {})
        v3_pages = m_cfg.get("books", {}).get("VPO_03", {}).get("pdf_pages", [])
        tot_pages = m_cfg.get("total_pages", 0) + (1 if m == "khoa" else 0)
        v3_range = f"VPO_03 PDF {min(v3_pages)}–{max(v3_pages)}" if v3_pages else "VPO_03"
        if surplus >= 0:
            notes_map[m] = f"Đạt (+{surplus} cặp); tổng {tot_pages} tr OCR ({v3_range})."
        else:
            notes_map[m] = f"Thiếu {-surplus} cặp; tổng {tot_pages} tr OCR ({v3_range})."
        ok_flag = "Đạt" if s["valid_unique"] >= 2000 else f"Thiếu {2000 - s['valid_unique']}"
        table_rows.append(
            (
                m,
                MEMBER_DISPLAY[m],
                str(s["VPO_01_unique"]),
                str(s["VPO_02_unique"]),
                str(s["VPO_03_unique"]),
                str(s["body_rows"]),
                str(s["valid_unique"]),
                str(s["title_rows"]),
                ok_flag,
                notes_map[m],
            )
        )

    tot_body = sum(stats_by_member[m]["body_rows"] for m in ("khoa", "hieu", "khanh", "kin"))
    tot_unique = sum(stats_by_member[m]["valid_unique"] for m in ("khoa", "hieu", "khanh", "kin"))
    tot_titles = sum(stats_by_member[m]["title_rows"] for m in ("khoa", "hieu", "khanh", "kin"))
    pass_count = sum(1 for m in ("khoa", "hieu", "khanh", "kin") if stats_by_member[m]["valid_unique"] >= 2000)
    table_rows.append(
        (
            "TONG",
            "Toàn nhóm CV04",
            str(book_totals["VPO_01"]),
            str(book_totals["VPO_02"]),
            str(book_totals["VPO_03"]),
            str(tot_body),
            str(tot_unique),
            str(tot_titles),
            f"Đạt {pass_count}/4" if pass_count == 4 else f"{pass_count}/4 đạt (>= 2.000)",
            "Truy vết trực tiếp qua VPO_0x_provenance.tsv và config/member_splits.json.",
        )
    )

    out_path = workspace_root / "docs" / "SAN_LUONG_THANH_VIEN.xlsx"
    export_xlsx_zero_dep(
        table_rows,
        str(out_path),
        headers=headers,
        stats={
            "Tổng dòng nội dung toàn nhóm": tot_body,
            "Tổng cặp hợp lệ toàn nhóm (bỏ trùng & tiêu đề)": tot_unique,
            "Số dòng tiêu đề": tot_titles,
            "Số thành viên đạt >= 2.000": f"{pass_count}/4",
            "VPO_01 (Thơ/văn cổ) hợp lệ": book_totals["VPO_01"],
            "VPO_02 (Từ khúc) hợp lệ": book_totals["VPO_02"],
            "VPO_03 (Thơ/văn xuôi/bia ký Lý–Trần) hợp lệ": book_totals["VPO_03"],
        },
    )
    return out_path, stats_by_member


def export_notes_xlsx(workspace_root: Path = ROOT_DIR) -> Path:
    v3_rows = read_tsv(str(workspace_root / "CV04_VPO_03" / "04_dong_hang" / "VPO_03_parallel.tsv"))
    s182_start = next((i + 1 for i, r in enumerate(v3_rows) if "長津村武會重鐫相公碑記" in r[0]), None)
    s182_end = next((i + 1 for i, r in enumerate(v3_rows) if s182_start and i + 1 >= s182_start and "石工黎文春刻" in r[0]), None)
    s182_range = f"L{s182_start}–L{s182_end}" if s182_start and s182_end else "Văn bia Trường Tân"

    headers = ("Cuốn", "Phạm vi PDF / STT", "Loại ghi chú", "Nội dung xác minh từ bản in gốc")
    notes_rows: List[Tuple[str, ...]] = [
        ("VPO_01", "PDF 100 (Thạch Hào lại) & PDF 367–381 (Thu dạ lữ hoài ngâm)", "Khuyết bản dịch trong ấn bản gốc", "Sách gốc Hán Văn Tinh Túy chỉ in Hán + Dịch âm + Dịch thơ, không in Dịch nghĩa; cột Dịch nghĩa để trống."),
        ("VPO_01", "PDF 334–335 / Sách tr. 328–329 (STT cũ 1075 ↔ 1079, nay L993 ↔ L997)", "Khác biệt thứ tự bản in", "Trong bản in tr. 329, Lãng Nhân đảo thứ tự hai câu thơ ('Có đêm nương bóng hồi tây' / 'Có đêm ngồi nhắn thư trai') để bắt vần. Nhóm đã dóng lại đúng nghĩa 書房 ↔ thư trai, 西軒 ↔ hồi tây và sửa lỗi OCR 'dêm' -> 'đêm'."),
        ("VPO_01", "PDF 342–343 / Sách tr. 336–337 (L1022–L1025)", "Khôi phục dịch thơ bị OCR sót", "Đã đối chiếu trực tiếp ảnh PDF 343 và bổ sung đủ 4 câu dịch thơ bị bỏ sót của bài Thu dạ lữ hoài ngâm."),
        ("VPO_02", "PDF 378–379 (Sách tr. 371–372)", "Loại trừ hợp lệ (Chữ Nôm)", "Tác phẩm Sơ kính tân trang của Phạm Thái viết hoàn toàn bằng Chữ Nôm, không có nguyên văn chữ Hán."),
        ("VPO_02", "PDF 380–381 (Sách tr. 373–374, S316)", "Khôi phục phần mở đầu bị cắt ở trang loại", "Nửa trên PDF 380 là Chữ Nôm Phạm Thái; nửa dưới có tiểu sử Hồ Xuân Hương + tiêu đề & 2 câu Hán đầu bài Thuật ý kiêm giản hữu nhân Mai Sơn Phủ (花飄飄，木蕭蕭，). Đã tách thành dòng tiêu đề và 2 dòng riêng trong S316."),
        ("VPO_02", "PDF 545–547 (Sách tr. 538–540)", "Loại trừ hợp lệ (Phụ lục)", "Bảng danh mục thư tịch và các điệu từ (Phụ lục 2), không phải văn bản song ngữ Hán–Việt."),
        ("VPO_03", "PDF 25 (Sách tr. 27)", "Bổ sung trang trắng bản in", "Trang 25 PDF gốc bị trắng; đã bổ sung bản dịch nghĩa bài 3 (Thiền tông chỉ nam tự) từ nguồn đối chiếu của nhóm."),
        ("VPO_03", "PDF 323–324, 526–535, 704–714", "Loại trừ hợp lệ (Chú thích / Chữ Nôm)", "PDF 323–324 & 526–535 là thuần CHÚ THÍCH; PDF 496–525 là Cư trần lạc đạo phú (Chữ Nôm); PDF 704–714 là Vịnh Vân Yên tự phú (Chữ Nôm + chú thích)."),
        ("VPO_03", "PDF 716 (Sách tr. 718)", "Loại trừ hợp lệ (Chữ Nôm)", "Trang PDF 716 thuộc phần nối tiếp Vịnh Vân Yên tự phú / chú thích Chữ Nôm nên nằm trong phạm vi loại trừ hợp lệ, không đưa vào dóng hàng."),
        ("VPO_03", "PDF 688–703 (Sách tr. 690–705)", "Đã khôi phục (Batch A)", "Đã bổ sung OCR/phiên tả và dóng lại toàn bộ 16 trang thơ Hán–Việt thuần túy (Bài 268 Mai hoa đến hết Bài 284, gồm 89 dòng sạch tính cả tiêu đề) thuộc phân công của Kin."),
        ("VPO_03", "PDF 393–396 (S117, Trần Quốc Tuấn)", "Đã chép tay & dóng lại", "Đã chép lại nguyên văn Hán–Phiên âm–Dịch nghĩa hai bài Đáp quốc vương tặc thế chi vấn (Bài 140) và Lâm chung di chúc (Bài 141) trực tiếp từ ảnh 0393–0395.png."),
        ("VPO_03", "STT cũ 5398–5675, 5702–5800, 5939–6049 (S096–S105, S113–S116)", "Đã chép tay & dóng lại (Batch B1)", "Đã hoàn tất đối chiếu ảnh PNG gốc và dóng lại cả 3 khối Hán hỏng (Thơ Tuệ Trung, Tuệ Trung ngữ lục, Lê Văn Hưu sử luận — 14 cụm / 295 hàng trong bảng rà soát đối chiếu); còn 0 cụm chờ Batch B."),
        ("VPO_03", f"PDF 640–642 / Sách tr. 642–644 (S182, STT cũ 7211–7258, nay {s182_range})", "Hiệu đính trọng điểm (Văn bia Trường Tân)", "Đã loại toàn bộ phần tiểu sử Pháp Loa bị lọt vào cột Việt và dóng lại đúng 25 hàng Hán–Âm–Nghĩa (1 tiêu đề + 24 câu) khớp bản in gốc. Sửa lỗi OCR theo ảnh PDF 640–641: 乃迹 → 乃逓 (= 遞, đọc 'đệ'), 以青 → 以壽, 峽塏 → 爽塏, an chỉ → an chi."),
        ("VPO_03", "PDF 640–642 (Văn bia Trường Tân, câu 嗣德元年…, 粵庚申春…, 乃逓原碑…)", "Khác biệt bản in (giữ nguyên)", "Câu 粵庚申春…: bản chép bia viết dị thể thêm bộ 山 bên trái cho cả hai chữ của cụm 爽塏 (đọc 'sảng khải'); bản dịch nghĩa ở câu 嗣德元年… bỏ 'hương mục Lê Trọng Tiến' và ghi 'Hoàng Trọng Tiến' (Hán 黃重信, âm 'Tín'), còn câu 乃逓原碑… lược vế 立于址之右。永爲祀事. Giữ nguyên bản in, chỉ ghi chú."),
        ("VPO_02", "L1350 (PDF 381–386), L1815 (PDF 472–475), L2033 (PDF 511–513)", "Khuyết Dịch âm giữa trang bản in", "3 câu thơ từ khúc của VPO_02 bị ấn bản gốc bỏ qua phần Dịch âm tại ranh chuyển trang (PDF 383→384, 473→474, 511→512); cột Dịch âm giữ trống đúng nguyên bản, Hán–Dịch nghĩa–Dịch thơ giữ đủ."),
        ("VPO_02", "PDF 330–331 / Sách tr. 323–324 (L1068–L1070)", "Khuyết vế dịch nghĩa trong bản in gốc", "Trang 324 sách in bỏ qua vế dịch nghĩa của câu 楓陛彤弓湛露。; giữ nguyên bản dịch in ở L1069, xóa ký tự thừa 'X' (số bài X.) dính vào cuối L1070."),
        ("VPO_01..03", "Vòng 3 (config/polish_review.json — 196 cụm)", "Quét sạch lỗi ranh giới, Hán vỡ & tách 4 tệp sạch", "Xử lý toàn bộ 196 cụm chênh lệch Hán–Dịch âm >40%, tỷ lệ Việt/Hán cực đoan, khuyết Dịch âm và 17 cụm Hán vỡ/rớt chữ đối chiếu ảnh gốc (14 cụm VPO_01, 87 VPO_02, 95 VPO_03); đổi phien_am.txt thành dich_am.txt và đồng bộ 4 tệp UTF-8 NFC (han.txt, dich_am.txt, dich_nghia.txt, dich_tho.txt)."),
        ("VPO_01..03", "Vòng 4 (config/ocr_corrections.json — 4.687 ô)", "Hiệu đính OCR đối chiếu ảnh scan trên toàn cục", "Bổ sung 4.687 bản sửa ô (VPO_01: 772, VPO_02: 378, VPO_03: 3.537) xử lý nhầm chữ Hán, giản thể → phồn thể, sai dấu thanh/âm tiết dịch âm, xóa số chú thích thừa và khắc phục các lỗi tiêu đề/rớt chữ; giữ nguyên lỗi in gốc/dị thể theo ảnh scan. Kiểm toán mẫu ngẫu nhiên đối chiếu ảnh giảm từ 8,3% (50/600, CI 95%: 6,4–10,8%) xuống 6,0% (18/300, CI 95%: 3,8–9,3%) và đã sửa luôn 18 ca mẫu."),
    ]
    out_path = workspace_root / "docs" / "GHI_CHU_BAN_IN.xlsx"
    export_xlsx_zero_dep(
        notes_rows,
        str(out_path),
        headers=headers,
        stats={
            "Tổng số ghi chú xác minh": len(notes_rows),
            "Dải nguồn Batch A (VPO_03 688–703)": "Đã khôi phục (16 trang, 89 dòng)",
            "Cụm Hán hỏng còn chờ Batch B": "0 (đã hoàn tất 100%)",
        },
    )
    return out_path


def _col_to_idx(ref: str) -> int:
    letters = "".join(c for c in ref if c.isalpha())
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch.upper()) - ord("A") + 1)
    return n - 1


def export_doi_chieu_xlsx(
    workspace_root: Path = ROOT_DIR,
    feedback_xlsx: Path = Path("/tmp/instructor_feedback.xlsx"),
) -> Path | None:
    existing_dc = workspace_root / "docs" / "DOI_CHIEU_TUNG_DONG.xlsx"
    if feedback_xlsx.is_file():
        src_xlsx = feedback_xlsx
        sheet_target_name = "Đối chiếu từng dòng"
        min_row = 6
        col_offset = 1
    elif existing_dc.is_file():
        src_xlsx = existing_dc
        sheet_target_name = "DONG_HANG"
        min_row = 2
        col_offset = 0
    else:
        return None

    rr = json.loads((workspace_root / "config" / "realign_review.json").read_text(encoding="utf-8"))
    han_to_cluster: Dict[str, Dict[str, str]] = {"VPO_01": {}, "VPO_02": {}, "VPO_03": {}}
    for b, items in rr.items():
        for it in items:
            cid = it["work"].split()[0]
            pages_s = ",".join(str(p) for p in it.get("pdf_pages", []))
            for h in it.get("expected_han", []):
                h_norm = unicodedata.normalize("NFC", str(h or "").strip())
                if h_norm:
                    han_to_cluster.setdefault(b, {})[h_norm] = {
                        "cid": cid,
                        "work": it["work"],
                        "pages": pages_s,
                        "rows": [unicodedata.normalize("NFC", str(r[0] or "").strip()) for r in it.get("rows", [])],
                    }

    # Build lookup from exact current rows -> (local_line, page_han, member)
    row_to_prov: Dict[str, Dict[str, Tuple[int, str, str]]] = {}
    han_to_prov: Dict[str, Dict[str, Tuple[int, str, str]]] = {}
    for b in ("VPO_01", "VPO_02", "VPO_03"):
        rows = read_tsv(str(workspace_root / f"CV04_{b}" / "04_dong_hang" / f"{b}_parallel.tsv"))
        provs = _load_provenance(workspace_root / f"CV04_{b}" / "04_dong_hang" / f"{b}_provenance.tsv")
        rmap: Dict[str, Tuple[int, str, str]] = {}
        hmap: Dict[str, Tuple[int, str, str]] = {}
        for idx, (r, p) in enumerate(zip(rows, provs), start=1):
            norm_cols = [unicodedata.normalize("NFC", str(c or "").strip()) for c in r]
            sig = "\t".join(norm_cols)
            info = (idx, p["page_han"], p["member"])
            rmap.setdefault(sig, info)
            if norm_cols[0]:
                hmap.setdefault(norm_cols[0], info)
        row_to_prov[b] = rmap
        han_to_prov[b] = hmap

    base_rows: List[Tuple[str, ...]] = []
    with zipfile.ZipFile(src_xlsx) as z:
        ns = {
            "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
        ss: List[str] = []
        if "xl/sharedStrings.xml" in z.namelist():
            ss = [
                "".join(t.text or "" for t in si.iter(f"{{{ns['m']}}}t"))
                for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns)
            ]
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rmap = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
        target = None
        for sh in wb.findall(".//m:sheet", ns):
            if sh.attrib["name"] == sheet_target_name:
                target = "xl/" + rmap[sh.attrib[f"{{{ns['r']}}}id"]].lstrip("/")
                if target.startswith("xl/xl/"):
                    target = target[3:]
                break
        assert target is not None, f"Sheet {sheet_target_name} not found in {src_xlsx}"
        sroot = ET.fromstring(z.read(target))

        for r in sroot.findall(".//m:sheetData/m:row", ns):
            rnum = int(r.attrib["r"])
            if rnum < min_row:
                continue
            vals: Dict[int, str] = {}
            for c in r.findall("m:c", ns):
                idx = _col_to_idx(c.attrib["r"])
                t, v = c.attrib.get("t"), c.find("m:v", ns)
                if t == "s" and v is not None:
                    vals[idx] = ss[int(v.text)]
                elif t == "inlineStr":
                    vals[idx] = "".join(x.text or "" for x in c.iter(f"{{{ns['m']}}}t"))
                elif v is not None:
                    vals[idx] = v.text
                else:
                    vals[idx] = ""
            stt_s = vals.get(col_offset, "").strip()
            if not stt_s:
                continue
            stt = str(int(float(stt_s)))
            bf = vals.get(col_offset + 1, "").strip()
            tsv_l = vals.get(col_offset + 2, "").strip()
            han = vals.get(col_offset + 3, "")
            pa = vals.get(col_offset + 4, "")
            dn = vals.get(col_offset + 5, "")
            dt = vals.get(col_offset + 6, "")
            verdict = vals.get(col_offset + 7, "").strip()
            comment = vals.get(col_offset + 8, "").strip()
            source_ref = vals.get(col_offset + 9, "").strip()
            base_rows.append((stt, bf, tsv_l, han, pa, dn, dt, verdict, comment, source_ref))

    # Locate each re-aligned cluster in the current TSV, so a split or merged
    # source row can still be pointed at the row(s) that now hold its clauses.
    cur_rows = {
        b: [unicodedata.normalize("NFC", str(r[0] or "").strip())
            for r in read_tsv(str(workspace_root / f"CV04_{b}" / "04_dong_hang" / f"{b}_parallel.tsv"))]
        for b in ("VPO_01", "VPO_02", "VPO_03")
    }
    cur_provs = {
        b: _load_provenance(workspace_root / f"CV04_{b}" / "04_dong_hang" / f"{b}_provenance.tsv")
        for b in ("VPO_01", "VPO_02", "VPO_03")
    }
    cluster_start: Dict[Tuple[str, str], int] = {}
    cjk_only = lambda s: "".join(ch for ch in s if "\u3400" <= ch <= "\u9fff" or "\uf900" <= ch <= "\ufaff")

    def _locate_in_cluster(b: str, cl: Dict[str, Any], han_old: str) -> str:
        key = (b, cl["cid"])
        if key not in cluster_start:
            rows_new, cur = cl["rows"], cur_rows[b]
            cluster_start[key] = next(
                (i for i in range(len(cur) - len(rows_new) + 1) if cur[i:i + len(rows_new)] == rows_new), -1)
        start = cluster_start[key]
        if start < 0:
            return ""
        hits: List[int] = []
        for piece in re.split(r"[。，、；：！？,.;:!?]", han_old):
            piece = cjk_only(piece)
            if len(piece) < 2:
                continue
            # Exact clause first; else the row sharing most of its characters
            # (old OCR variants such as 乡/亥, 粤/粵, 傅/傳 differ by one glyph).
            best, best_score = None, 0.0
            for j, row in enumerate(cl["rows"]):
                rc = cjk_only(row)
                if piece in rc:
                    score = 1.0
                else:
                    blocks = difflib.SequenceMatcher(None, piece, rc, autojunk=False).get_matching_blocks()
                    longest = max((blk.size for blk in blocks), default=0)
                    score = sum(blk.size for blk in blocks) / len(piece) if longest >= 3 else 0.0
                if score > best_score:
                    best, best_score = j, score
            if best is not None and best_score >= 0.75 and best not in hits:
                hits.append(best)
        if not hits:
            return ""
        hits.sort()
        lines = [start + j + 1 for j in hits]
        p = cur_provs[b][lines[0] - 1]
        span = str(lines[0]) if len(lines) == 1 else f"{lines[0]}–{lines[-1]}"
        return f"PDF {p['page_han']} ({p['member']}, TSV {span})"

    out_rows: List[Tuple[str, ...]] = []
    counts = Counter()
    for stt, bf, tsv_l, han, pa, dn, dt, verdict, comment, source_ref in base_rows:
        b = bf.replace("_parallel.tsv", "")
        han_norm = unicodedata.normalize("NFC", han.strip())
        sig = "\t".join(unicodedata.normalize("NFC", c.strip()) for c in (han, pa, dn, dt))
        prov = row_to_prov.get(b, {}).get(sig) or han_to_prov.get(b, {}).get(han_norm)
        page_str = f"PDF {prov[1]} ({prov[2]}, TSV {prov[0]})" if prov else ""

        if verdict == "Ngoài mẫu số":
            reply = "Giữ mốc tiêu đề / ngoài mẫu số theo quy chuẩn"
            counts["ngoai_mau_so"] += 1
        elif verdict == "Khớp":
            reply = "Giữ nguyên (đã khớp)"
            counts["khop"] += 1
        elif verdict == "Sai ghép/ranh":
            cl = han_to_cluster.get(b, {}).get(han_norm)
            if cl:
                reply = f"Đã dóng lại theo {cl['cid']} (realign_review.json)"
                if not page_str:
                    page_str = _locate_in_cluster(b, cl, han_norm)
                if cl["pages"] and not page_str:
                    page_str = f"PDF {cl['pages']}"
                counts["fixed_in_round2"] += 1
            else:
                reply = "Chờ Batch B: chép lại chữ Hán từ ảnh gốc (S096–S105 / S113–S116)"
                counts["pending_batch_b"] += 1
        else:
            reply = ""

        out_rows.append(
            (stt, bf, tsv_l, han, pa, dn, dt, verdict, comment, source_ref, reply, page_str)
        )

    headers = (
        "STT",
        "Tệp nộp",
        "Dòng TSV",
        "Hán",
        "Phiên âm",
        "Việt / nghĩa",
        "Dịch thơ",
        "Kết luận",
        "Nhận xét",
        "Nguồn / mục từ",
        "Phản hồi nhóm",
        "Trang sau sửa",
    )
    out_path = workspace_root / "docs" / "DOI_CHIEU_TUNG_DONG.xlsx"
    export_xlsx_zero_dep(
        out_rows,
        str(out_path),
        headers=headers,
        stats={
            "Tổng số hàng đối chiếu": len(out_rows),
            "Khớp giữ nguyên": counts["khop"],
            "Ngoài mẫu số": counts["ngoai_mau_so"],
            "Sai ghép/ranh đã dóng lại (Vòng 2)": counts["fixed_in_round2"],
            "Sai ghép/ranh chờ Batch B (Hán vỡ)": counts["pending_batch_b"],
        },
    )
    return out_path


def export_48h_sample_md(workspace_root: Path = ROOT_DIR) -> Path:
    v1_len = len(read_tsv(str(workspace_root / "CV04_VPO_01/04_dong_hang/VPO_01_parallel.tsv")))
    v2_len = len(read_tsv(str(workspace_root / "CV04_VPO_02/04_dong_hang/VPO_02_parallel.tsv")))
    v3_rows = read_tsv(str(workspace_root / "CV04_VPO_03/04_dong_hang/VPO_03_parallel.tsv"))
    provs = _load_provenance(workspace_root / "CV04_VPO_03/04_dong_hang/VPO_03_provenance.tsv")

    start_idx = next(i for i, r in enumerate(v3_rows) if "長津村武會重鐫相公碑記" in r[0])
    end_idx = next(i for i in range(start_idx, len(v3_rows)) if "石工黎文春刻" in v3_rows[i][0])
    member_code = provs[start_idx]["member"]
    member_name = MEMBER_DISPLAY.get(member_code, member_code)

    lines = [
        "# Mẫu kiểm tra 48 giờ — Cụm `VPO_03` STT cũ `7211–7258` (bao gồm `7242–7253`)",
        "",
        "- **Tác phẩm**: *Trường Tân thôn Vũ hội trùng thuyên tướng công bi ký* (*Bài ký về việc khắc lại bia tướng công của Vũ hội thôn Trường-Tân*)",
        f"- **Trang PDF gốc**: Hán `PDF 640` (sách tr. 642) · Phiên âm `PDF 641` (tr. 643) · Dịch nghĩa `PDF 641–642` (tr. 643–644); bài bia không có dịch thơ (thuộc phần phân công {member_name} — `{member_code}`)",
        f"- **Vị trí sau khi sửa (`VPO_03_parallel.tsv`)**: dòng `{start_idx + 1}–{end_idx + 1}` (STT toàn cục `{v1_len + v2_len + start_idx + 1}–{v1_len + v2_len + end_idx + 1}`, tổng `{end_idx - start_idx + 1}` hàng = `1` tiêu đề + `{end_idx - start_idx}` câu nội dung)",
        "- **Nội dung đã sửa theo phản hồi 15/12**:",
        "  1. Dò ngược lên đầu bài bia (`STT cũ 7211`) thay vì chỉ sửa cục bộ tại `7242–7253`.",
        "  2. Loại bỏ hoàn toàn phần tiểu sử và thư mục tác phẩm của **Pháp Loa** bị OCR trộn nhầm vào cột Dịch nghĩa (phần này thuộc bài sau, không thuộc bài bia).",
        "  3. Dóng lại đúng từng câu/mệnh đề Hán–Phiên âm–Dịch nghĩa theo nguyên bản chữ in (không sửa văn phong bản dịch).",
        "  4. Sửa các lỗi OCR theo ảnh PDF 640–641: Hán `乃迹` → `乃逓` (dị thể của 遞, phiên âm “đệ”), `以青` → `以壽` (đọc “thọ”), `峽塏` → `爽塏` (bia viết dị thể thêm bộ `山` bên trái cả hai chữ), và phiên âm `an chỉ` → `an chi`.",
        "",
        "## Ghi chú bản in (giữ nguyên, không sửa)",
        "",
        "- Câu `粵庚申春…`: bản chép bia viết dị thể thêm bộ `山` bên trái cho cả hai chữ của cụm `爽塏` (phiên âm đọc “sảng khải”).",
        "- Câu `嗣德元年…`: bản dịch nghĩa in bỏ “hương mục Lê Trọng Tiến” và ghi “Lý trưởng Hoàng Trọng Tiến” (Hán `黃重信`, phiên âm “Tín”).",
        "- Câu `乃逓原碑…`: bản dịch nghĩa in lược vế `立于址之右。永爲祀事` (dựng ở bên phải nền, mãi làm việc thờ).",
        "- Câu `間副總杜名冠披開碑記。□□…`: bản in để trống 2 chữ Hán (3 ô ở phiên âm), giữ bằng `[MASK]`.",
        "",
        "## Bảng đối chiếu chi tiết sau sửa",
        "",
        "| Dòng `VPO_03` | STT toàn cục | PDF (Hán · Âm · Nghĩa) | Loại | Hán | Dịch âm | Dịch nghĩa |",
        "| ---: | ---: | :---: | :---: | :--- | :--- | :--- |",
    ]
    # Pages verified against the scans: Hán on PDF 640, phiên âm on 641; the dịch nghĩa
    # runs on 641 up to 欣然如有得之 and continues on 642 from 嗣德元年.
    nghia_642 = next(i for i in range(start_idx, end_idx + 1) if v3_rows[i][0].startswith("嗣德元年"))
    for i in range(start_idx, end_idx + 1):
        r = v3_rows[i]
        p = provs[i]
        pages = f"640 · 641 · {'642' if i >= nghia_642 else '641'}"
        g_stt = v1_len + v2_len + i + 1
        kind = "Tiêu đề" if p["is_title"] == "1" else "Nội dung"
        lines.append(
            f"| {i + 1} | {g_stt} | {pages} | {kind} | {r[0]} | {r[1]} | {r[2]} |"
        )

    out_path = workspace_root / "docs" / "MAU_48H_VPO_03_7242_7253.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path


def main() -> int:
    c_path = export_changelog_xlsx(ROOT_DIR)
    s_path, member_stats = export_member_production_xlsx(ROOT_DIR)
    n_path = export_notes_xlsx(ROOT_DIR)
    d_path = export_doi_chieu_xlsx(ROOT_DIR)
    m_path = export_48h_sample_md(ROOT_DIR)

    # Roundtrip readability verification via read_xlsx_zero_dep
    for xp in (c_path, s_path, n_path, d_path):
        if xp is not None:
            loaded = read_xlsx_zero_dep(str(xp), sheet_name="DONG_HANG", include_header=True)
            print(f"[OK] {xp.relative_to(ROOT_DIR)}: {len(loaded)} rows (incl. header)")
    print(f"[OK] {m_path.relative_to(ROOT_DIR)}")
    print("Member valid_unique:", {m: member_stats[m]["valid_unique"] for m in ("khoa", "hieu", "khanh", "kin")})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
