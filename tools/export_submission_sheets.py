"""Export the four submission workbooks from the corpus and revision register."""

from __future__ import annotations

import csv
import difflib
import json
import math
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from bisect import bisect_left
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from tools.review_scope import BOOKS, Register, numbers, ranges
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


def revisions(root: Path):
    yield from Register(root).final_log()


def span_size(span: str) -> int:
    if not span:
        return 0
    ends = span.split("–")
    return int(ends[-1]) - int(ends[0]) + 1


def export_changelog_xlsx(workspace_root: Path = ROOT_DIR) -> Path:
    out_path = workspace_root / "docs" / "LICH_SU_SUA_STT.xlsx"
    # Historical rows use global IDs. Keep their original coordinates on repeated exports.
    with out_path.open("rb") as stream:
        wb = load_workbook(stream, read_only=True)
        values = iter(wb["DONG_HANG"].values)
        headers = next(values)[:9] + ("Đợt", "Xử lý")
        rows = [tuple(row[:9]) + ("Lịch sử · STT toàn nhóm", "")
                for row in values if not str(row[1]).startswith(("R5-", "R6-", "R7-", "R8-", "R9-"))]
        wb.close()
    assert len(rows) == 452
    titles = {}
    for code in ("VPO_01", "VPO_02", "VPO_03"):
        folder = workspace_root / f"CV04_{code}/04_dong_hang"
        data = read_tsv(str(folder / f"{code}_parallel.tsv"))
        prov = _load_provenance(folder / f"{code}_provenance.tsv")
        title = ""
        for cells, meta in zip(data, prov, strict=True):
            if meta["is_title"] == "1":
                title = cells[2] or cells[1] or cells[0]
            titles[code, meta["stt"]] = (title, meta["member"])
    rounds = Counter()
    for item in revisions(workspace_root):
        phase = item["group"] if item["group"] in {"R6", "R7", "R8", "R9"} else "R5"
        rounds[phase] += 1
        label = {"R5": f'{item["group"]} · 6414997 → 7ad7d88',
                 "R6": "Bổ sung sau 7ad7d88",
                 "R8": "Bản chốt · từ c6c71e9", "R9": "Bổ sung nguồn · từ ae91c2c", "R7": "Rà bản in sau 62e112b"}[phase]
        code, old, new = item["book"], item["baseline"], item["current"]
        first = int(new.split("–")[0])
        sources = [titles[code, str(i)] for i in range(first, first + span_size(new))]
        title = " / ".join(dict.fromkeys(t for t, m in sources))
        owner = ", ".join(dict.fromkeys(m for t, m in sources))
        rows.append((code, f"{phase}-{rounds[phase]:03}", title, item["pages"], owner, old, new,
                     str(span_size(old)), str(span_size(new)), label + " · dòng từng cuốn",
                     item["action"] + ". " + item["note"]))
    by_book = Counter(r[0] for r in rows)
    export_xlsx_zero_dep(
        rows,
        str(out_path),
        headers=headers,
        stats={
            "Tổng số cụm đã ghi nhận": len(rows),
            "Dải đối chiếu R5": rounds["R5"],
            "Dải bổ sung R6": rounds["R6"],
            "Dòng hiệu đính R7": rounds["R7"],
            "Dải hiệu đính R8": rounds["R8"],
            "Dải bổ sung R9": rounds["R9"],
            "Số cụm VPO_01": by_book.get("VPO_01", 0),
            "Số cụm VPO_02": by_book.get("VPO_02", 0),
            "Số cụm VPO_03": by_book.get("VPO_03", 0),
            "Dòng đã sửa tại R6": sum(int(r[7]) for r in rows if r[1].startswith("R6-")),
            "Dòng thêm tại R6": sum(int(r[8])-int(r[7]) for r in rows if r[1].startswith("R6-")),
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
        for r, p in zip(rows, provs, strict=True):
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
        ("VPO_03", "PDF 716 (Sách tr. 718)", "Loại trừ chữ Nôm", "Bài 286 Tức cảnh có văn bản chữ Nôm và phần đọc Quốc ngữ. Không đưa vào các cặp Hán–Việt."),
        ("VPO_01", "PDF 178–179 · TSV 498", "Dịch thơ gộp ý", "Hai vế Hán cùng ứng với một dòng thơ Trăng mờ còn lúc tỏ ra, không lặp lại bản dịch."),
        ("VPO_02", "PDF 527–529 · TSV 2115", "Bản dịch lược ý", "Phần âm có cả dụng chi chúc tụng và dụng chi yến thưởng. Phần nghĩa chuyển từ dùng khi chúc tụng sang dùng khi sự vụ quốc gia. Giữ nguyên bản in."),
        ("VPO_03", "PDF 688–703 (Sách tr. 690–705)", "Đã khôi phục (Batch A)", "Đã bổ sung OCR/phiên tả và dóng lại toàn bộ 16 trang thơ Hán–Việt thuần túy (Bài 268 Mai hoa đến hết Bài 284, gồm 89 dòng sạch tính cả tiêu đề) thuộc phân công của Kin."),
        ("VPO_03", "PDF 393–396 (S117, Trần Quốc Tuấn)", "Đã chép tay & dóng lại", "Đã chép lại nguyên văn Hán–Phiên âm–Dịch nghĩa hai bài Đáp quốc vương tặc thế chi vấn (Bài 140) và Lâm chung di chúc (Bài 141) trực tiếp từ ảnh 0393–0395.png."),
        ("VPO_03", "STT cũ 5398–5675, 5702–5800, 5939–6049 (S096–S105, S113–S116)", "Đã chép tay & dóng lại (Batch B1)", "Đã hoàn tất đối chiếu ảnh PNG gốc và dóng lại cả 3 khối Hán hỏng (Thơ Tuệ Trung, Tuệ Trung ngữ lục, Lê Văn Hưu sử luận — 14 cụm / 295 hàng trong bảng rà soát đối chiếu); còn 0 cụm chờ Batch B."),
        ("VPO_03", f"PDF 640–642 / Sách tr. 642–644 (S182, STT cũ 7211–7258, nay {s182_range})", "Hiệu đính trọng điểm (Văn bia Trường Tân)", "Đã loại toàn bộ phần tiểu sử Pháp Loa bị lọt vào cột Việt và dóng lại đúng 25 hàng Hán–Âm–Nghĩa (1 tiêu đề + 24 câu) khớp bản in gốc. Sửa lỗi OCR theo ảnh PDF 640–641: 乃迹 → 乃逓 (= 遞, đọc 'đệ'), 以青 → 以壽, 峽塏 → 爽塏, an chỉ → an chi."),
        ("VPO_03", "PDF 640–642 (Văn bia Trường Tân, câu 嗣德元年…, 粵庚申春…, 乃逓原碑…)", "Khác biệt bản in (giữ nguyên)", "Câu 粵庚申春…: bản chép bia viết dị thể thêm bộ 山 bên trái cho cả hai chữ của cụm 爽塏 (đọc 'sảng khải'); bản dịch nghĩa ở câu 嗣德元年… bỏ 'hương mục Lê Trọng Tiến' và ghi 'Hoàng Trọng Tiến' (Hán 黃重信, âm 'Tín'), còn câu 乃逓原碑… lược vế 立于址之右。永爲祀事. Giữ nguyên bản in, chỉ ghi chú."),
        ("VPO_02", "L1350, L1815, L2033", "Dịch âm đầu trang", "Ba câu đều có âm đọc ở đầu các trang PDF 384, 474 và 512. Đã xác nhận cả ba ô khớp ảnh và giữ nguyên."),
        ("VPO_02", "PDF 256–257 · TSV 658", "Đối chiếu dòng đã khóa", "Ảnh ghi 雙雙成踽踽 và “Song song thành củ củ,”. Dòng đã khóa ghi 雙雙成瑪瑪 và “Song song thành mã mã,”. Giữ nguyên bốn ô theo danh sách bảo toàn và ghi nhận khác biệt tại đây."),
        ("VPO_02", "PDF 484 · TSV 1870", "Dấu câu ở dòng đã khóa", "Sau cụm “gió đông]” và sau “Bắt gặp”, bản in dùng dấu phẩy. Giữ hai dấu chấm trong dữ liệu đã khóa."),
        ("VPO_02", "PDF 409–410 · TSV 1479", "Âm đọc của bản in", "Nguyên văn kết thúc bằng chữ 人. Phần âm in “trạch lưu lân.”. Giữ cả hai theo sách."),
        ("VPO_02", "PDF 483, 507–509 · TSV 1863, 2004", "Nhan đề khác thứ tự hoặc khác chữ", "Giữ 語落花 với âm “NGỮ HOA LẠC” và 春盡 với âm “XUÂN VỌNG”, nghĩa “XUÂN HẾT”."),
        ("VPO_03", "PDF 25 · TSV 89–149", "Trang trắng trong tệp PDF", "Không có ảnh chữ ở trang 25. Để trống 61 ô dịch âm. Phần nghĩa các dòng 12–23 dùng tệp bổ sung kèm thư mục nguồn."),
        ("VPO_03", "PDF 38, 40–41 · TSV 246, 262", "Khác chữ hoặc thứ tự", "Sách ghi 色 nhưng đọc “diễm”, ghi 血氣 nhưng đọc “khí huyết”. Giữ cả hai lớp theo bản in."),
        ("VPO_02", "PDF 330–331 / Sách tr. 323–324 (L1068–L1070)", "Khuyết vế dịch nghĩa trong bản in gốc", "Trang 324 sách in bỏ qua vế dịch nghĩa của câu 楓陛彤弓湛露。; giữ nguyên bản dịch in ở L1069, xóa ký tự thừa 'X' (số bài X.) dính vào cuối L1070."),
    ]
    for filename, description in (("polish_review", "cụm"), ("ocr_corrections", "bản sửa ô")):
        records = json.loads((workspace_root / "config" / (filename + ".json")).read_bytes())
        counts = ", ".join(f"{key} có {len(items):,}".replace(",", ".") for key, items in records.items())
        total = f"{sum(map(len, records.values())):,}".replace(",", ".")
        notes_rows.append(("VPO_01..03", f"config/{filename}.json", f"{total} {description}",
                           counts + ". Các dải dưới đây dùng số dòng sau khi tái tạo."))
    register = Register(workspace_root)
    for gap in register.gaps:
        book = gap["book"]
        line = ranges(register.destination(book, numbers(gap["reviewed"])))
        notes_rows.append((book, f'PDF {gap["pages"]} · TSV {line}', "Bản in khuyết hoặc lược", gap["note"]))
    notes_rows.extend([
        ("VPO_01", "PDF 214–215 · TSV 614–615", "Dịch thơ lược ý",
         "“Chẳng giúp bác được gì.” thuộc ý mười năm cố tri ở 614. Không có thơ riêng cho 開其啄 ở 615."),
        ("VPO_01", "PDF 121 · TSV 313", "Chữ của bản thơ", "Ảnh in “Đoái Tràng-an, bóng gác ngàn dâu.”. Giữ chữ dâu."),
        ("VPO_03", "PDF 407–408 · TSV 3505–3512", "Nguồn đối chiếu",
         "Đọc Phật sự đại minh lục hữu cảm. Hán, âm và nghĩa ở 407, thơ ở 408. Dùng hai trang này khi tra các dòng có chỉ số tự động 646."),
        ("VPO_03", "PDF 409 · TSV 3513–3521", "Nguồn đối chiếu",
         "Viếng Trần Trọng Trưng. Đủ bốn lớp ở 409. Thơ đảo hai cặp 3–4 và 5–6, bảng ghép từng câu theo nghĩa."),
        ("VPO_03", "PDF 808–809 · TSV 5744", "Chữ của nhan đề và thân bài",
         "Dòng đầu Tặng Huyền Quang tôn giả in 崑山大導師. Giữ chữ 導 ở PDF 808 và âm đạo."),
    ])
    for item in register.final_log():
        if (item["book"], item["baseline"]) in {
            ("VPO_01", "601–602"), ("VPO_01", "810"), ("VPO_03", "1541"),
            ("VPO_03", "5518"), ("VPO_03", "1514–1515"), ("VPO_03", "885"),
            ("VPO_03", "2158")} and item["group"] not in ("R8", "R9"):
            continue
        notes_rows.append((item["book"], f'PDF {item["pages"]} · TSV {item["current"]}',
                           item["action"], item["note"]))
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


def _letters(text: str) -> str:
    """Lower-case letters without tone marks, so old OCR variants still compare."""
    text = unicodedata.normalize("NFD", str(text or "").lower().replace("đ", "d"))
    return "".join(c for c in text if c.isalpha())


def _similar(left: str, right: str) -> float:
    if min(len(left), len(right)) < 3:
        return 0.0
    match = difflib.SequenceMatcher(None, left, right, autojunk=False)
    score = match.ratio() if match.quick_ratio() >= 0.6 else 0.0
    short = min(len(left), len(right))
    if score < 0.75 and short >= 5:
        # A clause that is now part of a longer row, or the other way round.
        blocks = [b.size for b in match.get_matching_blocks() if b.size >= 2]
        if blocks and max(blocks) >= max(3, short * 0.3) and sum(blocks) >= short * 0.85:
            score = max(score, sum(blocks) / short - 0.1)
    return score


def complete_references(rows, current, provs):
    """Give every feedback row a page, and a TSV line only when its text identifies one.

    Old rows run in book order. Rows already located fix the search window for the others.
    """
    out = [list(r) for r in rows]
    for book in BOOKS:
        order = sorted((i for i, r in enumerate(out) if r[1].startswith(book)), key=lambda i: int(out[i][2]))
        cells = [[_letters(c) for c in r[:3]] for r in current[book]]
        line_of = {}
        for i in order:
            found = re.search(r"TSV (\d+)", out[i][11] or "")
            if found:
                line_of[i] = int(found[1])
        # Longest increasing run of located rows. Repeated phrases matched elsewhere drop out.
        tails, back = [], {}
        for i in order:
            if i not in line_of:
                continue
            pos = bisect_left([line_of[t] for t in tails], line_of[i])
            back[i] = tails[pos-1] if pos else None
            tails[pos:pos+1] = [i]
        chain, i = set(), tails[-1]
        while i is not None:
            chain.add(i)
            i = back[i]
        after = [0] * len(order)
        nxt = len(cells) + 1
        for k in range(len(order)-1, -1, -1):
            after[k] = nxt
            if order[k] in chain:
                nxt = line_of[order[k]]
        prev = 1
        for k, i in enumerate(order):
            row, following = out[i], after[k]
            if i in chain:
                prev = line_of[i]
                continue
            lo, hi = max(1, prev-3), min(len(cells), following+3)
            pages = set()
            for key in ("page_han", "page_viet"):
                ends = [int(provs[book][n-1][key]) for n in (prev, min(following, len(cells)))]
                if abs(ends[1] - ends[0]) > 12:  # Text out of page order. Keep the row just before.
                    ends[1] = ends[0]
                pages.update(range(min(ends), max(ends)+1))
            located = "TSV " in (row[11] or "")
            if located and (row[12] or not row[10].startswith("Giữ")):
                continue
            mine = [_letters(c) for c in row[3:6]]
            best, line = 0.0, 0
            if hi - lo <= 120 and row[12] != "Chưa chốt vị trí":
                for n in range(lo, hi+1):
                    scores = sorted((_similar(x, y) for x, y in zip(mine, cells[n-1])), reverse=True)
                    # One clear layer, or two layers that agree.
                    score = max(scores[0] if scores[0] >= 0.75 else 0, scores[1] + 0.2 if scores[1] >= 0.5 else 0)
                    if score > best:
                        best, line = score, n
            if line:
                meta = provs[book][line-1]
                row[11] = f"PDF {ranges({int(meta['page_han']), int(meta['page_viet'])})} (TSV {line})"
                prev = max(prev, line) if line <= following else prev
            elif not located:
                given = numbers(row[11]) if row[11] else set()
                area = ranges(pages if not given or len(pages) < len(given) else given)
                note = ("vùng trang giữa hai dòng đã xác định, chưa chốt dòng TSV" if row[12] == "Chưa chốt vị trí"
                        else "vùng trang, không còn dòng riêng trong bảng hiện tại")
                row[11] = f"PDF {area} ({note})"
    return [tuple(r) for r in out]


def export_doi_chieu_xlsx(
    workspace_root: Path = ROOT_DIR,
) -> Path | None:
    existing_dc = workspace_root / "docs" / "DOI_CHIEU_TUNG_DONG.xlsx"
    feedback_xlsx = workspace_root / "docs" / "Hồ sơ sửa bài.xlsx"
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

    register = Register(workspace_root)
    latest = {}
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
            if feedback_xlsx.is_file():
                latest[stt] = tuple(vals.get(idx, "").strip() for idx in (14, 15, 16))
            else:
                latest[stt] = tuple(vals.get(idx, "").strip() for idx in (12, 13, 14))
            base_rows.append((stt, bf, tsv_l, han, pa, dn, dt, verdict, comment, source_ref))

    # Locate each re-aligned cluster in the current TSV, so a split or merged
    # source row can still be pointed at the row(s) that now hold its clauses.
    current = {b: read_tsv(str(workspace_root / f"CV04_{b}/04_dong_hang/{b}_parallel.tsv"))
               for b in BOOKS}
    cur_rows = {b: [unicodedata.normalize("NFC", str(r[0] or "").strip()) for r in rows]
                for b, rows in current.items()}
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
            # A neighbouring OCR correction can break an otherwise intact merge.
            # Use only an exact, unique merged row containing the full old text.
            if len(cjk_only(han_old)) < 4:
                return ""
            candidates = [row for row in cur_rows[b] if han_old in row]
            if len(candidates) != 1 or candidates[0] not in cl["rows"]:
                return ""
            n, page, member = han_to_prov[b][candidates[0]]
            if cl["pages"] and str(page) not in cl["pages"].split(","):
                return ""
            return f"PDF {page} ({member}, TSV {n})"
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
    decisions = {}
    for item in revisions(workspace_root):
        for number in item["original"].split(","):
            if number:
                decisions.setdefault(number, []).append(item)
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
                reply = "Đối chiếu theo cụm trong lịch sử sửa (không có neo Hán duy nhất)"
                counts["pending_batch_b"] += 1
        else:
            reply = ""

        if stt in decisions:
            entries = decisions[stt]
            entries = [i for i in entries if i["group"] == "R8"] or entries
            assert all(i["book"] == b for i in entries)
            reply = " / ".join(i["action"] + ". " + i["note"] for i in entries)
            references = []
            for item in entries:
                line = item["current"]
                original = item["original"].split(",")
                if item["group"] == "R6" and len(original) == span_size(line):
                    line = str(int(line.split("–")[0]) + original.index(stt))
                references.append(f'PDF {item["pages"]} (TSV {line})')
            page_str = " / ".join(references)
        status, reference, comment_new = latest[stt]
        if reference:
            span = numbers(reference)
            if status == "Còn lỗi":
                span &= register.scopes[b][0]
                assert span, stt
            dest = register.destination(b, span)
            details, pages = register.evidence(b, span)
            if status == "Còn lỗi":
                assert details and pages
                reply = details
            elif status == "Chưa chốt" and "Loại khỏi" in comment_new:
                title = any(cur_provs[b][n-1]["is_title"] == "1" for n in dest)
                reply = ("Đã ghép phần tựa vào tiêu đề, loại tiêu đề khỏi sản lượng." if title else
                         "Mảnh cũ đã nhập vào câu trọn ý, không tính thêm cặp cho mảnh rời.")
            elif status == "Chưa chốt" and b == "VPO_01" and 580 in span:
                pages = {203, 204, 205}
                reply = "Giữ khuyết ở dòng 580. Bản in không có câu thơ riêng cho ý gặp nạn nước lửa."
            elif status == "Chưa chốt" and b == "VPO_03" and comment_new.startswith("2958:"):
                dest, pages = {2958}, {319}
                reply = ("Dòng 2958 giữ trọn câu hỏi từ 四十九年 đến 甚處得來, gồm cả ý "
                         "về mười hai phận giáo. Các mảnh cũ không tính riêng.")
            elif status == "Chưa chốt":
                excerpts = []
                for n in sorted({min(dest), max(dest)}):
                    h, a, meaning, poem = current[b][n-1]
                    excerpts.append(f"L{n} {h} → {poem or meaning or a}")
                reply = "Đối chiếu theo câu trong bản nộp. " + " / ".join(excerpts)
            elif status in ("Khuyết nguồn", "Khớp / có phần không tính"):
                gaps = [g for g in register.gaps if g["book"] == b and numbers(g["reviewed"]) & span]
                if gaps:
                    reply = " ".join(g["note"] for g in gaps)
                    pages = set().union(*(numbers(g["pages"]) for g in gaps))
            elif status == "Không tính cặp":
                reply = "Nhan đề, đã loại khỏi sản lượng."
            elif status == "Khớp":
                reply = "Giữ ranh đã khớp." + (" " + details if span & {216,584,885,1514,2158,5962}
                                                 and b == "VPO_03" else "")
            if not pages:
                pages = {int(cur_provs[b][n-1][key]) for n in dest for key in ("page_han", "page_viet")}
            if b == "VPO_03" and dest <= set(range(3505, 3513)):
                pages = {407, 408}
            if b == "VPO_03" and dest <= set(range(3513, 3522)):
                pages = {409}
            page_str = f"PDF {ranges(pages)} (TSV {ranges(dest)})"
        elif status == "Chưa chốt vị trí" and not page_str:
            reply = "Chưa đủ căn cứ gán một dòng duy nhất. Tra theo nguyên văn và tác phẩm ở cột nguồn."
        out_rows.append((stt, bf, tsv_l, han, pa, dn, dt, verdict, comment, source_ref,
                         reply, page_str, status, reference))

    out_rows = complete_references(out_rows, current, cur_provs)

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
        "Kết quả trước đợt cuối",
        "Dòng bản rà 22/12",
    )
    out_path = workspace_root / "docs" / "DOI_CHIEU_TUNG_DONG.xlsx"
    export_xlsx_zero_dep(
        out_rows,
        str(out_path),
        headers=headers,
        stats={
            "Tổng số hàng đối chiếu": len(out_rows),
            "Khớp ranh ở bản đầu": counts["khop"],
            "Ngoài mẫu số": counts["ngoai_mau_so"],
            "Sai ghép/ranh đã dóng lại (Vòng 2)": counts["fixed_in_round2"],
            "Không tìm thấy neo Hán trực tiếp ở vòng 2": counts["pending_batch_b"],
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


def format_register(path: Path) -> None:
    widths = {
        "LICH_SU_SUA_STT": [12, 13, 37, 18, 15, 14, 14, 12, 12, 28, 58],
        "GHI_CHU_BAN_IN": [16, 35, 33, 88],
        "DOI_CHIEU_TUNG_DONG": [10, 23, 11, 32, 40, 44, 40, 19, 55, 27, 56, 34, 23, 20],
        "SAN_LUONG_THANH_VIEN": [13, 25, 14, 14, 14, 15, 17, 14, 13, 45],
    }
    workbook = load_workbook(path)
    if path.stem == "DOI_CHIEU_TUNG_DONG":
        register = Register(path.parent.parent)
        review = workbook.create_sheet("RA_SOAT")
        review.append(["Sách", "Dòng bản rà 22/12", "Dòng bản nộp", "Trang PDF", "Kết quả đối chiếu", "Ghi chú"])
        for book in BOOKS:
            for span in ranges(register.scopes[book][0]).split(", "):
                source = numbers(span)
                dest = register.destination(book, source)
                detail, pages = register.evidence(book, source)
                assert detail and pages
                extra = {("VPO_01", "588–591"): " Bỏ câu Công-lý lặp ở dòng 593.",
                         ("VPO_01", "810–811"): " Xem thêm 812 ở cùng trang.",
                         ("VPO_03", "183"): " Dòng 184 cũ nối tiếp tại 188.",
                         ("VPO_03", "5517–5518"): " Xem cả hai câu trong cùng một ô thơ."}
                revised = any(register.by_line[book, n]["group"] == "R8" for n in source)
                review.append([book, span, ranges(dest), ranges(pages),
                               "Hiệu đính đợt cuối" if revised else "Đã xử lý trước đợt cuối",
                               detail + extra.get((book, span), "")])
        assert review.max_row == 95
    head = PatternFill("solid", fgColor="183C50")
    shade = PatternFill("solid", fgColor="EFF6F7")
    label = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    wrap = Alignment(vertical="center", wrap_text=True)
    for sheet in workbook:
        main = sheet.title in ("DONG_HANG", "RA_SOAT")
        sizes = widths[path.stem] if main else [58, 58]
        if sheet.title == "RA_SOAT":
            sizes = [13, 20, 21, 20, 29, 84]
        sheet.freeze_panes = "C2" if main else "A2"
        sheet.sheet_view.showGridLines = False
        if main:
            sheet.auto_filter.ref = sheet.dimensions
        for j, width in enumerate(sizes, 1):
            sheet.column_dimensions[get_column_letter(j)].width = width
        for index, row in enumerate(sheet.rows, 1):
            lines = 1
            for cell, width in zip(row, sizes, strict=True):
                cell.alignment = wrap
                if index == 1:
                    cell.fill, cell.font = head, label
                elif index % 2 == 0:
                    cell.fill = shade
                value = str(cell.value or "")
                length = len(value) + len(re.findall(r"[一-鿿]", value))
                lines = max(lines, math.ceil(length / (width * 0.78)))
            sheet.row_dimensions[index].height = min(405, 10 + 16 * lines)
    workbook.save(path)


def main() -> int:
    c_path = export_changelog_xlsx(ROOT_DIR)
    s_path, member_stats = export_member_production_xlsx(ROOT_DIR)
    n_path = export_notes_xlsx(ROOT_DIR)
    d_path = export_doi_chieu_xlsx(ROOT_DIR)

    # Roundtrip readability verification via read_xlsx_zero_dep
    for xp in (c_path, s_path, n_path, d_path):
        if xp is not None:
            format_register(xp)
            loaded = read_xlsx_zero_dep(str(xp), sheet_name="DONG_HANG", include_header=True)
            print(f"[OK] {xp.relative_to(ROOT_DIR)}: {len(loaded)} rows (incl. header)")
    print("Member valid_unique:", {m: member_stats[m]["valid_unique"] for m in ("khoa", "hieu", "khanh", "kin")})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
