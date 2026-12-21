"""Comprehensive Unit & Integration Test Suite for Group CV04 Pipeline.

Verifies:
1. [MASK] token preservation in text_cleaner, phonetic_verifier, aligner, and exporter_and_qa.
2. Context-aware Sino-Vietnamese polysemous character disambiguation.
3. 4-column parallel alignment (Hán - Dịch âm - Dịch nghĩa - Dịch thơ).
4. Cross-platform PDF page extraction at 300 DPI via PyMuPDF.
5. Full pipeline execution and 100% TSV/XLSX deliverable compliance for CV04_VPO_01/02/03.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unicodedata
import unittest
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.aligner import (
    align_hvtt_facing_dich_tho,
    align_phien_am_to_han_chunks,
    align_work_sentences,
)
from src.corpus_pipeline import (
    _align_sequential_book_from_ocr,
    _recover_interlinear_reading,
    _write_book_deliverables,
    run_corpus_from_ocr,
)
from src.exporter_and_qa import (
    export_tsv,
    export_xlsx_zero_dep,
    read_tsv,
    read_xlsx_zero_dep,
    validate_pairs,
)
from src.ocr_disambiguator import (
    correct_han_line_with_phien_am,
    levenshtein_align_han_phien_am,
)
from src.ocr_engine import KaggleDualOCREngine, build_mock_ocr_for_page, group_layout_blocks
from src.pdf_extractor import load_member_splits, parse_page_spec, render_pdf_pages_to_png
from src.phonetic_verifier import (
    count_han_chars,
    project_punctuation_from_phien_am,
    verify_han_phien_am_pair,
)
from src.pipeline_runner import run_pipeline, write_clean_text_files
from src.print_review import apply_print_reviews, find_phonetic_review_candidates
from src.provenance import build_book_provenance, summarize_member_counts, write_provenance_tsv
from src.text_cleaner import clean_han_text, clean_viet_text
from src.work_segmenter import WorkRecord, segment_book_works
from tools.detect_drift import audit_all_books, scan_book_drift


class TestCV04PipelineSuite(unittest.TestCase):
    def test_print_reviews_match_body_span_and_update_title_indices(self) -> None:
        first_title = ("甲", "Giáp", "", "")
        second_title = ("乙", "Ất", "", "")
        old = ("春花秋月", "Xuân hoa", "Hoa xuân, trăng thu", "")
        rows = [first_title, old, second_title, old]
        # The following Hán line disambiguates the first occurrence.
        rows.insert(2, ("青山綠水", "Thanh sơn lục thủy", "", ""))
        reviewed = {
            "work": "Bài Giáp",
            "expected_han": ["春花秋月", "青山綠水"],
            "rows": [
                ["春花", "Xuân hoa", "Hoa xuân", ""],
                ["秋月", "Thu nguyệt", "Trăng thu", ""],
                ["青山綠水", "Thanh sơn lục thủy", "", ""],
            ],
        }
        corrected, titles = apply_print_reviews(rows, [0, 3], [reviewed])
        self.assertEqual(titles, [0, 4])
        self.assertEqual(corrected[4:], [second_title, old])
        with self.assertRaisesRegex(ValueError, "found 2"):
            apply_print_reviews(rows, [0, 3], [{**reviewed, "expected_han": [old[0]]}])

        restored_work = {
            "work": "Tách bài Ất",
            "expected_han": ["乙", "春花秋月"],
            "expected_titles": [0],
            "replacement_titles": [0, 2],
            "rows": [second_title, old, ["丙", "Bính", "", ""], old],
        }
        reviewed_indices: list[int] = []
        corrected, titles = apply_print_reviews(
            rows, [0, 3], [reviewed, restored_work], reviewed_body_indices=reviewed_indices
        )
        self.assertEqual(titles, [0, 4, 6])
        self.assertEqual(reviewed_indices, [1, 2, 3, 5, 7])
        self.assertEqual(corrected[6], ("丙", "Bính", "", ""))
        with self.assertRaisesRegex(ValueError, "Invalid title positions"):
            apply_print_reviews(rows, [0, 3], [{**restored_work, "replacement_titles": [0, 4]}])
        with self.assertRaisesRegex(ValueError, "found 0"):
            apply_print_reviews(rows, [0, 3], [{**restored_work, "expected_titles": [1]}])

        shifted = ("春花秋月", "Thanh sơn lục thủy thất bát cửu", "Hoa xuân, trăng thu", "")
        self.assertEqual(find_phonetic_review_candidates([shifted, shifted], [0]), [2])
        self.assertEqual(
            _recover_interlinear_reading("春花秋月", "Xuân hoa", "Thu nguyệt. Hoa xuân và trăng thu."),
            ("Xuân hoa, Thu nguyệt.", "Hoa xuân và trăng thu."),
        )
        self.assertEqual(
            _recover_interlinear_reading("春花秋月", "Xuân hoa", "Tên người. Hoa xuân và trăng thu."),
            ("Xuân hoa", "Tên người. Hoa xuân và trăng thu."),
        )

    def test_reviewed_poems_replace_merged_ocr_and_keep_separate_titles(self) -> None:
        path = ROOT_DIR / "config" / "vpo03_reviewed_works.json"
        reviewed = json.loads(path.read_text(encoding="utf-8"))
        pages = [{"page_num": page} for page in (267, 268, 269)]
        work = WorkRecord(95, "TVLT2", dn_title="CHỢT TỈNH", source_pages=[267, 268, 269])
        stats = {}

        with patch("src.corpus_pipeline.segment_book_works", return_value=[work]):
            rows, _ = _align_sequential_book_from_ocr(
                "VPO_03", pages, ROOT_DIR, stats, reviewed_works=reviewed
            )
        self.assertEqual(stats["title_indices"], [0, 9])
        self.assertEqual([rows[i][1] for i in stats["title_indices"]], ["ĐỐN TỈNH", "THOÁI CƯ"])
        self.assertEqual(len(rows) - len(stats["title_indices"]), 16)
        self.assertTrue(all(len(row) == 4 and all(row) for i, row in enumerate(rows) if i not in (0, 9)))

        with patch("src.corpus_pipeline.segment_book_works", return_value=[]):
            with self.assertRaisesRegex(ValueError, "does not match the current OCR boundaries"):
                _align_sequential_book_from_ocr(
                    "VPO_03", pages, ROOT_DIR, reviewed_works=reviewed
                )

    def test_mask_token_preservation_and_counting(self) -> None:
        raw_han = "霸橋[MASK]詩，山明[MASK]秀。"
        cleaned = clean_han_text(raw_han)
        self.assertIn("[MASK]", cleaned)
        self.assertEqual(cleaned, "霸橋[MASK]詩，山明[MASK]秀。")
        # 4 chars in first clause (3 CJK + 1 [MASK]) + 4 chars in second clause (3 CJK + 1 [MASK]) = 8
        han_tokens = count_han_chars(cleaned)
        self.assertEqual(len(han_tokens), 8)
        self.assertEqual(han_tokens[2], "[MASK]")

        # Phonetic verification with [MASK] should treat [MASK] as matching the corresponding syllable
        ver = verify_han_phien_am_pair("霸橋[MASK]詩", "Bá Kiều vịnh thi")
        self.assertTrue(ver["length_match"])
        self.assertEqual(ver["char_count"], 4)
        self.assertEqual(len(ver["phonetic_mismatches"]), 0)
        self.assertGreaterEqual(ver["confidence_score"], 0.95)

        # Punctuation projection with [MASK]
        projected = project_punctuation_from_phien_am(
            "霸橋[MASK]詩山明[MASK]秀",
            "Bá Kiều vịnh thi, sơn minh thủy tú.",
        )
        self.assertEqual(projected, "霸橋[MASK]詩，山明[MASK]秀。")
        self.assertEqual(clean_han_text("霸橋□詩，山明[…]秀。"), cleaned)
        self.assertEqual(clean_viet_text("nhữ?%, hữu như"), "nhữ, hữu như")

    def test_paddle_words_use_recognition_boxes_after_filtering(self) -> None:
        discarded_box = [[0, 0], [5, 0], [5, 5], [0, 5]]
        recognized_box = [[10, 20], [15, 20], [15, 25], [10, 25]]

        class PaddleResult:
            def predict(self, _image):
                return [{
                    "dt_polys": [discarded_box, recognized_box],
                    "rec_polys": [recognized_box],
                    "rec_texts": ["風"],
                    "rec_scores": [0.9],
                }]

        self.assertEqual(
            KaggleDualOCREngine._run_paddle_ocr(PaddleResult(), None),
            [(recognized_box, "風", 0.9)],
        )

    def test_qa_validator_accepts_mask_and_4_columns(self) -> None:
        rows = [
            (
                "霸橋[MASK]詩。",
                "Bá Kiều [MASK] thi.",
                "Cầu Bá ngâm vịnh thơ.",
                "Cầu Bá ngâm thơ cảnh tuyệt vời.",
            ),
            (
                "五更籌。",
                "Ngũ canh trù.",
                "",  # Empty Dịch nghĩa allowed when Dịch thơ is present (e.g. VPO_01 final poem)
                "Trống cầm canh đã điểm năm canh.",
            ),
        ]
        report = validate_pairs(rows)
        self.assertTrue(report["is_valid"])
        self.assertEqual(report["error_rate"], 0.0)
        self.assertEqual(report["valid_pairs"], 2)

    def test_ocr_disambiguation_with_phien_am(self) -> None:
        corrected, changes = correct_han_line_with_phien_am("夫火烈民望而畏之", "Phù hỏa liệt, dân vọng nhi úy chi")
        self.assertEqual(corrected, "夫火烈民望而畏之")
        self.assertIsInstance(changes, list)

        # Test M.E.D. Levenshtein alignment with S1 ∩ S2 intersection (開 -> 關 for 'quan')
        med = levenshtein_align_han_phien_am("風打松開月照庭", "Phong đả tùng quan nguyệt chiếu đình")
        self.assertEqual(med["aligned_han"][3], "關")
        self.assertIn("corrected", med["operations"])

        # Test layout grouping preserves dich_tho_lines in TLTVN and TVLT2
        for btype in ("TLTVN", "TVLT2"):
            h_items, v_items = build_mock_ocr_for_page("0001", book_type=btype, page_num=2)
            grouped = group_layout_blocks(h_items, v_items, book_type=btype, page_num=2)
            self.assertGreater(len(grouped.get("dich_tho_lines", [])), 0)

    def test_gale_church_alignment_fast(self) -> None:
        han = ["學而時習之，不亦說乎。", "有朋自遠方來，不亦樂乎。"]
        viet = [
            "Học mà thường ôn tập lại, chẳng cũng vui sướng lắm sao.",
            "Có bạn từ phương xa tìm đến, chẳng cũng vui vẻ lắm sao.",
        ]
        pairs = align_work_sentences(han, viet)
        self.assertEqual(len(pairs), 2)
        self.assertGreater(pairs[0]["score"], 0.5)

    def test_tsv_and_xlsx_roundtrip_4col(self) -> None:
        rows = [
            ("老鶴摩空，", "Lão hạc ma không,", "Chim hạc già bay sát tầng mây,", "Hạc già cọ cánh tầng không,"),
            ("壯士暮年。", "Tráng sĩ mộ niên.", "Người tráng sĩ lúc tuổi về chiều.", "Tráng sĩ tuổi xế tấm lòng chưa phai."),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            tsv_p = Path(tmp) / "test.tsv"
            xlsx_p = Path(tmp) / "test.xlsx"
            export_tsv(rows, str(tsv_p))
            export_xlsx_zero_dep(rows, str(xlsx_p))
            r_tsv = read_tsv(str(tsv_p))
            r_xlsx = read_xlsx_zero_dep(str(xlsx_p))
            self.assertEqual(r_tsv, rows)
            self.assertEqual(r_xlsx, rows)

    def test_pymupdf_page_extraction(self) -> None:
        self.assertEqual(parse_page_spec("8,10,12-14", {}), [8, 10, 12, 13, 14])
        pdf_path = ROOT_DIR / "raw_data" / "Hán văn tinh tuý - Lãng Nhân.pdf"
        if pdf_path.is_file():
            with tempfile.TemporaryDirectory() as tmp:
                out = render_pdf_pages_to_png(pdf_path, tmp, [8], dpi=150)
                self.assertEqual(len(out), 1)
                self.assertTrue(out[0].is_file())
                self.assertEqual(out[0].name, "0008.png")

    def test_full_pipeline_deliverables(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            (tmp_root / "config").mkdir(parents=True, exist_ok=True)
            manifest_src = ROOT_DIR / "config" / "book_manifest.json"
            shutil.copy2(manifest_src, tmp_root / "config" / "book_manifest.json")
            manifest = json.loads(manifest_src.read_text(encoding="utf-8"))
            for cfg in manifest.get("books", {}).values():
                src_dir = ROOT_DIR / cfg["source_dir"]
                dst_dir = tmp_root / cfg["source_dir"]
                dst_dir.mkdir(parents=True, exist_ok=True)
                for p_num in cfg.get("pilot_pages", []):
                    png_src = src_dir / f"{int(p_num):04d}.png"
                    if png_src.is_file():
                        shutil.copy2(png_src, dst_dir / png_src.name)
            supp_src = ROOT_DIR / "CV04_VPO_03" / "01_nguon" / "bai_03_thien_tong_chi_nam_tu_dich_nghia.txt"
            if supp_src.is_file():
                (tmp_root / "CV04_VPO_03" / "01_nguon").mkdir(parents=True, exist_ok=True)
                shutil.copy2(supp_src, tmp_root / "CV04_VPO_03" / "01_nguon" / supp_src.name)

            summary = run_pipeline(tmp_root, four_col_all=True)
            books = summary.get("books", {})
            for code in ("VPO_01", "VPO_02", "VPO_03"):
                self.assertIn(code, books)
                info = books[code]
                self.assertGreater(info["pair_count"], 0)
                self.assertEqual(info["columns"], 4)
                self.assertEqual(info["error_rate"], 0.0)
                self.assertTrue(info["tsv_xlsx_identical"])

    def test_mac_merged_modules_and_khanh_member_split(self) -> None:
        # 1. Verify rebalanced splits in config/member_splits.json (4/4 >= 2,000, VPO_03 covers 811 OCR pages)
        splits = load_member_splits(ROOT_DIR)
        self.assertIn("khanh", splits["members"])
        khanh_info = splits["members"]["khanh"]
        self.assertEqual(khanh_info["total_pages"], 489)
        self.assertEqual(khanh_info["books"]["VPO_01"]["page_count"], 94)
        self.assertEqual(khanh_info["books"]["VPO_02"]["page_count"], 103)
        self.assertEqual(khanh_info["books"]["VPO_03"]["page_count"], 292)

        v3_sets = [
            set(splits["members"][m]["books"]["VPO_03"]["pdf_pages"])
            for m in ("khoa", "hieu", "khanh", "kin")
        ]
        for i in range(len(v3_sets)):
            for j in range(i + 1, len(v3_sets)):
                self.assertEqual(v3_sets[i] & v3_sets[j], set())
        self.assertEqual(sum(len(s) for s in v3_sets), 811)

        # 2. Verify align_hvtt_facing_dich_tho & align_phien_am_to_han_chunks from origin/mac
        dt_aligned = align_hvtt_facing_dich_tho(
            [{"han": "鄭子產有疾，", "dich_am": "Trịnh Tử Sản hữu tật,", "dich_nghia": "Tử Sản bệnh nặng,"}],
            ["Tử-Sản bệnh, khó bề bình-phục,", "Bèn dặn con, Thái-Thúc, mấy lời :"],
        )
        self.assertEqual(len(dt_aligned), 1)
        self.assertIn("Tử-Sản", dt_aligned[0])

        pa_aligned = align_phien_am_to_han_chunks(
            ["風打松關月照庭，", "心期風景共淒清。"],
            ["Phong đả tùng quan nguyệt chiếu đình, Tâm kỳ phong cảnh cộng thê thanh."],
        )
        self.assertEqual(len(pa_aligned), 2)

        # 3. Verify work_segmenter and corpus_pipeline run cleanly in an isolated workspace
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            supp_src = ROOT_DIR / "CV04_VPO_03" / "01_nguon" / "bai_03_thien_tong_chi_nam_tu_dich_nghia.txt"
            if supp_src.is_file():
                (tmp_root / "CV04_VPO_03" / "01_nguon").mkdir(parents=True, exist_ok=True)
                shutil.copy2(supp_src, tmp_root / "CV04_VPO_03" / "01_nguon" / supp_src.name)

            ocr_summary = run_corpus_from_ocr(
                workspace_root=tmp_root,
                ocr_root=ROOT_DIR,
                manifest_path=ROOT_DIR / "config" / "book_manifest.json",
                pilot_only=True,
            )
            self.assertIn("VPO_01", ocr_summary["books"])
            self.assertGreater(ocr_summary["total_pairs"], 0)

    def test_clean_text_split_4_files_no_viet_txt(self) -> None:
        rows = [
            ("子產授政太叔", "TỬ-SẢN THỤ CHÍNH THÁI-THÚC", "TỬ SẢN DẶN CON", ""),
            ("鄭子產有疾。", "Trịnh Tử-Sản hữu tật.", "Trịnh Tử-Sản bệnh nặng.", "Tử-Sản bệnh nặng,"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            clean_dir = tmp_root / "CV04_VPO_01" / "03_text_sach"
            clean_dir.mkdir(parents=True, exist_ok=True)
            stale_viet = clean_dir / "viet.txt"
            stale_viet.write_text("stale merged text\n", encoding="utf-8")
            stale_pa = clean_dir / "phien_am.txt"
            stale_pa.write_text("stale phien am\n", encoding="utf-8")

            _write_book_deliverables(
                book_key="VPO_01",
                book_cfg={
                    "code": "CV04_VPO_01",
                    "work_code": "VPO_01",
                    "clean_text_dir": "CV04_VPO_01/03_text_sach",
                    "alignment_dir": "CV04_VPO_01/04_dong_hang",
                },
                pairs=rows,
                phonetic_checks=[],
                workspace_root=tmp_root,
                title_indices=[0],
            )
            self.assertFalse(stale_viet.exists())
            self.assertFalse(stale_pa.exists())
            for fname in ("han.txt", "dich_am.txt", "dich_nghia.txt", "dich_tho.txt"):
                fpath = clean_dir / fname
                self.assertTrue(fpath.is_file(), fname)
                self.assertEqual(len(fpath.read_text(encoding="utf-8").splitlines()), len(rows))
            self.assertEqual((clean_dir / "dich_tho.txt").read_text(encoding="utf-8").splitlines(), ["", "Tử-Sản bệnh nặng,"])

            # Also verify write_clean_text_files removes stale viet.txt/phien_am.txt and splits 4 files
            clean_dir_2 = tmp_root / "runner_clean"
            clean_dir_2.mkdir(parents=True, exist_ok=True)
            (clean_dir_2 / "viet.txt").write_text("stale\n", encoding="utf-8")
            (clean_dir_2 / "phien_am.txt").write_text("stale\n", encoding="utf-8")
            write_clean_text_files(clean_dir_2, rows, ["Bài 1", "Bài 1"])
            self.assertFalse((clean_dir_2 / "viet.txt").exists())
            self.assertFalse((clean_dir_2 / "phien_am.txt").exists())
            for fname in ("han.txt", "dich_am.txt", "dich_nghia.txt", "dich_tho.txt"):
                self.assertTrue((clean_dir_2 / fname).is_file())

    def test_provenance_tsv_and_member_counts(self) -> None:
        pages = [
            {
                "page_num": 8,
                "han_items": [{"text": "鄭子產有疾"}, {"text": "我死子必為政"}],
                "viet_items": [{"text": "Trịnh Tử-Sản hữu tật"}],
                "layout": {},
            },
            {
                "page_num": 102,
                "han_items": [{"text": "風打松關月照庭"}],
                "viet_items": [{"text": "Phong đả tùng quan nguyệt chiếu đình"}],
                "layout": {},
            },
        ]
        pairs = [
            ("子產授政太叔", "TỬ SẢN THỤ CHÍNH THÁI THÚC", "TỬ SẢN DẶN CON", ""),
            ("鄭子產有疾，", "Trịnh Tử-Sản hữu tật,", "Trịnh Tử-Sản bệnh nặng.", ""),
            ("鄭子產有疾，", "Trịnh Tử-Sản hữu tật,", "Trịnh Tử-Sản bệnh nặng.", ""),
            ("風打松關月照庭。", "Phong đả tùng quan nguyệt chiếu đình.", "Gió đập cửa tùng trăng soi sân.", ""),
        ]
        splits = {
            "members": {
                "khoa": {"books": {"VPO_01": {"pdf_pages": [8]}}},
                "hieu": {"books": {"VPO_01": {"pdf_pages": [102]}}},
            }
        }
        prov = build_book_provenance("VPO_01", pages, pairs, [0], splits)
        self.assertEqual(len(prov), len(pairs))
        self.assertEqual([r["member"] for r in prov], ["khoa", "khoa", "khoa", "hieu"])
        self.assertEqual([r["is_title"] for r in prov], [1, 0, 0, 0])

        counts = summarize_member_counts(prov, pairs)
        self.assertEqual(counts["khoa"]["body_rows"], 2)
        self.assertEqual(counts["khoa"]["valid_unique_pairs"], 1)
        self.assertEqual(counts["hieu"]["valid_unique_pairs"], 1)

        with tempfile.TemporaryDirectory() as tmp:
            p_tsv = Path(tmp) / "VPO_01_provenance.tsv"
            write_provenance_tsv(prov, p_tsv)
            lines = p_tsv.read_text(encoding="utf-8").splitlines()
            self.assertEqual(lines[0], "stt\tpage_han\tpage_viet\tmember\twork_id\tis_title")
            self.assertEqual(len(lines), len(pairs) + 1)

    def test_qa_validator_honest_manual_audit_flags(self) -> None:
        report = validate_pairs([
            ("學而時習之。", "Học nhi thời tập chi.", "Học mà thường ôn tập lại.", ""),
        ])
        self.assertTrue(report["is_valid"])
        self.assertIsNone(report["passes_acceptance_threshold"])
        self.assertIsNone(report["passes_threshold_30pct"])
        self.assertIsNone(report["passes_internal_target"])
        self.assertIsNone(report["passes_target_20pct"])
        self.assertTrue(report["manual_audit_required"])
        self.assertIsNone(report["manual_audit_error_rate"])
        self.assertEqual(report["heuristic_flag_rate"], report["error_rate"])

    def test_detect_drift_flags_all_categories(self) -> None:
        rows = [
            # 1. Title row (excluded from body scan)
            ("標題", "TIÊU ĐỀ", "TIÊU ĐỀ", ""),
            # 2-4. 3 consecutive phonetic drift rows (wrong readings vs Hán)
            ("學而時習之乎。", "Sơn thủy phong nguyệt thanh dạ quang hà như.", "Học mà ôn tập.", ""),
            ("有朋自遠方來。", "Thiên địa huyền hoàng vũ trụ hồng hoang dã.", "Có bạn từ phương xa.", ""),
            ("人不知而不慍。", "Xuân hoa thu nguyệt giang sơn vạn cổ tình.", "Người không biết mà chẳng giận.", ""),
            # 5. Type B leakage + empty/predecessor to Type C dump
            ("吾道一以貫之。", "", "", ""),
            ("參乎吾道一以貫。", "Tác phẩm: Khảo bình tác giả năm 1300 ông mất tại quê.", "Tất cả bình chú dài hơn nhiều câu bình thường của sách để kiểm tra cờ dồn đoạn tự động trong bài thơ này và thêm nữa.", "Dài dòng một / Dài dòng hai / Dài dòng ba để đủ ngưỡng kiểm tra cờ dồn vần thơ."),
            # 7. Tiny Hán paired with long Việt
            ("之。", "Chi.", "Một câu dịch nghĩa rất dài không tương ứng với một chữ Hán duy nhất.", ""),
        ]
        prov = [
            {"stt": i + 1, "page_han": 10, "page_viet": 10, "member": "khoa", "work_id": 1, "is_title": 1 if i == 0 else 0}
            for i in range(len(rows))
        ]
        res = scan_book_drift("VPO_03", rows, prov)
        self.assertGreaterEqual(res["counts"]["phonetic_drift_runs_ge3"], 1)
        self.assertGreaterEqual(res["counts"]["type_b_leakages"], 1)
        self.assertGreaterEqual(res["counts"]["type_c_dumps"], 1)
        self.assertGreaterEqual(res["counts"]["tiny_han_long_viet"], 1)

    def test_round2_batch_a_and_nom_exclusions(self) -> None:
        prov_lines = (ROOT_DIR / "CV04_VPO_03" / "04_dong_hang" / "VPO_03_provenance.tsv").read_text(encoding="utf-8").splitlines()[1:]
        pages_han = [int(ln.split("\t")[1]) for ln in prov_lines]
        batch_a_rows = sum(1 for p in pages_han if 688 <= p <= 703)
        self.assertGreaterEqual(batch_a_rows, 80)
        excluded_nom = set(range(496, 526)) | set(range(704, 715)) | {716}
        self.assertEqual(set(pages_han) & excluded_nom, set())

    def test_round2_member_rebalance_all_ge_2000(self) -> None:
        unique_by_member = {m: 0 for m in ("khoa", "hieu", "khanh", "kin")}
        for b in ("VPO_01", "VPO_02", "VPO_03"):
            rows = read_tsv(str(ROOT_DIR / f"CV04_{b}" / "04_dong_hang" / f"{b}_parallel.tsv"))
            prov_lines = (ROOT_DIR / f"CV04_{b}" / "04_dong_hang" / f"{b}_provenance.tsv").read_text(encoding="utf-8").splitlines()[1:]
            seen_body: set[tuple[str, ...]] = set()
            for r, pl in zip(rows, prov_lines):
                pcols = pl.split("\t")
                member, is_title = pcols[3], pcols[5]
                if is_title == "1":
                    continue
                sig = tuple(unicodedata.normalize("NFC", str(c or "").strip()) for c in r)
                if sig not in seen_body:
                    seen_body.add(sig)
                    unique_by_member[member] += 1

        for m, cnt in unique_by_member.items():
            self.assertGreaterEqual(cnt, 2000, f"{m} has only {cnt} valid unique pairs")
        self.assertGreaterEqual(sum(unique_by_member.values()), 8000)

    def test_round2_submission_spreadsheets_and_zero_pending(self) -> None:
        docs_dir = ROOT_DIR / "docs"
        for fname in (
            "LICH_SU_SUA_STT.xlsx",
            "SAN_LUONG_THANH_VIEN.xlsx",
            "GHI_CHU_BAN_IN.xlsx",
            "DOI_CHIEU_TUNG_DONG.xlsx",
        ):
            p = docs_dir / fname
            self.assertTrue(p.is_file(), fname)
            rows = read_xlsx_zero_dep(str(p), sheet_name="DONG_HANG", include_header=True)
            self.assertGreater(len(rows), 1, fname)

        # Full 12-column check on DOI_CHIEU_TUNG_DONG.xlsx
        ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main", "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
        m_t = f"{{{ns['m']}}}t"
        r_id = f"{{{ns['r']}}}id"
        with zipfile.ZipFile(docs_dir / "DOI_CHIEU_TUNG_DONG.xlsx") as z:
            ss = []
            if "xl/sharedStrings.xml" in z.namelist():
                ss = [
                    "".join(t.text or "" for t in si.iter(m_t))
                    for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns)
                ]
            wb = ET.fromstring(z.read("xl/workbook.xml"))
            rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
            rmap = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
            target = next(
                "xl/" + rmap[sh.attrib[r_id]].lstrip("/")
                for sh in wb.findall(".//m:sheet", ns)
                if sh.attrib["name"] == "DONG_HANG"
            )
            if target.startswith("xl/xl/"):
                target = target[3:]
            xml_rows = ET.fromstring(z.read(target)).findall(".//m:sheetData/m:row", ns)
            self.assertEqual(len(xml_rows), 8531)
            pending_count = 0
            for r in xml_rows[1:]:
                for c in r.findall("m:c", ns):
                    t, v = c.attrib.get("t"), c.find("m:v", ns)
                    if t == "s" and v is not None:
                        val = ss[int(v.text)]
                    elif t == "inlineStr":
                        val = "".join(x.text or "" for x in c.iter(m_t))
                    elif v is not None:
                        val = v.text or ""
                    else:
                        val = ""
                    if "Chờ Batch B" in val:
                        pending_count += 1
            self.assertEqual(pending_count, 0)

    def test_round2_drift_audit_zero_regressions(self) -> None:
        report = audit_all_books(ROOT_DIR)
        for book in ("VPO_01", "VPO_02", "VPO_03"):
            counts = report["books"][book]["counts"]
            self.assertEqual(counts["phonetic_drift_runs_ge3"], 0, book)
            self.assertEqual(counts["type_b_leakages"], 0, book)
            self.assertEqual(counts["type_c_dumps"], 0, book)
        self.assertEqual(report["books"]["VPO_02"]["counts"]["page_boundary_issues"], 0)

    def test_polish_review_schema_valid(self) -> None:
        import json
        import unicodedata

        polish_path = ROOT_DIR / "config" / "polish_review.json"
        self.assertTrue(polish_path.is_file())
        data = json.loads(polish_path.read_text(encoding="utf-8"))
        self.assertEqual(set(data.keys()), {"VPO_01", "VPO_02", "VPO_03"})
        for book, entries in data.items():
            self.assertIsInstance(entries, list, book)
            for entry in entries:
                work = entry["work"]
                self.assertTrue(entry["expected_han"], work)
                self.assertIsInstance(entry["pdf_pages"], list, work)
                rep_titles = entry.get("replacement_titles", [])
                self.assertEqual(rep_titles, sorted(set(rep_titles)), work)
                rows = entry["rows"]
                self.assertTrue(rows, work)
                for idx in rep_titles:
                    self.assertTrue(0 <= idx < len(rows), work)
                for row in rows:
                    self.assertEqual(len(row), 4, work)
                    self.assertTrue(row[0].strip(), work)
                    self.assertTrue(any(cell.strip() for cell in row[1:]), work)
                    for cell in row:
                        self.assertEqual(cell, unicodedata.normalize("NFC", cell), work)
                        self.assertFalse(any(ch in cell for ch in "\t\r\n"), work)


if __name__ == "__main__":
    unittest.main()
