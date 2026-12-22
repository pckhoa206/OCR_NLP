"""Verify a temporary submission ZIP before publishing it at the project root."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

import fitz

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "CV04_24122033_24122005_24122038_24122040.zip"


def files():
    yield ROOT / "docs/CV04_Report.pdf", "CV04_Report.pdf"
    for name in (
        "1_KIEM_KE_NGUON_VA_PHAN_CONG.md",
        "2_KIEM_TOAN_CHAT_LUONG.md",
        "3_TONG_HOP_SUA_BAI_VA_PHUONG_PHAP.md",
        "DOI_CHIEU_TUNG_DONG.xlsx", "GHI_CHU_BAN_IN.xlsx",
        "LICH_SU_SUA_STT.xlsx", "SAN_LUONG_THANH_VIEN.xlsx",
    ):
        yield ROOT / "docs" / name, "docs/" + name
    for index, count in enumerate((375, 414, 814), 1):
        book = f"VPO_0{index}"
        folder = ROOT / ("CV04_" + book)
        scans = sorted(folder.glob("01_nguon/[0-9][0-9][0-9][0-9].png"))
        if len(scans) != count:
            raise ValueError(f"{book}: need {count} PNGs, found {len(scans)}")
        entries = scans + [folder / "README.md"]
        if index == 3:
            entries.append(folder / "01_nguon/bai_03_thien_tong_chi_nam_tu_dich_nghia.txt")
        ocr = folder / "02_ocr_tho"
        for tag in ("han", "viet"):
            pages = sorted(ocr.glob(f"{tag}/*.json"))
            if len(pages) != (375, 414, 811)[index-1]:
                raise ValueError(f"{book}: incomplete OCR layer {tag}")
            entries.extend(pages)
        entries.extend([ocr / "ocr_results.jsonl", ocr / "ocr_run_summary.json"])
        entries.extend(folder / "03_text_sach" / (stem + ".txt")
                       for stem in ("han", "dich_am", "dich_nghia", "dich_tho"))
        entries.extend(folder / "04_dong_hang" / name for name in (
            book + "_parallel.tsv", book + "_parallel.xlsx", book + "_provenance.tsv",
            "qa_report.json", "word_coverage_report.json",
        ))
        for path in entries:
            yield path, path.relative_to(ROOT).as_posix()


def main():
    with fitz.open(ROOT / "docs/CV04_Report.pdf") as report:
        if report.page_count != 4:
            raise ValueError("CV04_Report.pdf must have exactly four pages")
    manifest = list(files())
    draft = ARCHIVE.with_suffix(".zip.part")
    with ZipFile(draft, "w", compression=ZIP_DEFLATED, compresslevel=5) as archive:
        for path, name in manifest:
            archive.write(path, name, ZIP_STORED if path.suffix == ".png" else ZIP_DEFLATED)
    with ZipFile(draft) as archive:
        if archive.namelist() != [name for _, name in manifest]:
            raise ValueError("Archive manifest mismatch")
        for path, name in manifest:
            if archive.read(name) != path.read_bytes():
                raise ValueError(name)
    draft.replace(ARCHIVE)
    print(ARCHIVE, len(manifest), "files verified", ARCHIVE.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
