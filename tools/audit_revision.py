"""Compare published layers to the frozen pre-revision TSVs and index source evidence."""
import argparse
from collections import Counter
import sys
import csv
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from io import BytesIO

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.review_scope import Register, numbers, ranges

PREVIOUS = "c6c71e9"
FINAL = "ae91c2c"
BASE = "6414997"
SCAN_BASE = "62e112b"
BOOKS = ("VPO_01", "VPO_02", "VPO_03")


def baseline(path, revision=BASE):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT)


def verify_scan_edits(book, prefix, current):
    """Replay only the two OCR commits after the 11-work supplement."""
    source = "4c95cf1"
    prior = [s.split("\t") for s in baseline(prefix + "parallel.tsv", source).decode().splitlines()]
    expected = {
        "VPO_01": {(30, 2), (75, 1), (487, 3), (516, 1), (720, 1), (722, 1),
                   (838, 3), (979, 2), (984, 2), (996, 2), (1068, 2)},
        "VPO_02": {(2053, 2)},
        "VPO_03": {(3762, 0), (3793, 1), (4715, 1), (4807, 1), (5434, 0)},
    }[book]
    config = "config/ocr_corrections.json"
    old = json.loads(baseline(config, source))[book]
    fixes = json.loads(baseline(config, SCAN_BASE))[book]
    assert fixes[:len(old)] == old
    replay = [row.copy() for row in prior]
    for fix in fixes[len(old):]:
        n, col = fix["stt"], fix["col"]
        expected.remove((n, col))
        assert replay[n-1][col] == fix["old"] != fix["new"], (book, n, col)
        replay[n-1][col] = fix["new"]
    assert not expected and replay == current, book
    prov = prefix + "provenance.tsv"
    assert baseline(prov, SCAN_BASE) == baseline(prov, source)
    print(book, len(fixes) - len(old), "scan edits verified since", source)
    return prior


def verify_final(book, prefix, current, records, protected):
    """Require a logged scan edit for each changed row and a precise page anchor for metadata."""
    prior = [s.split("\t") for s in baseline(prefix + "parallel.tsv", SCAN_BASE).decode().splitlines()]
    assert len(prior) == len(current)
    config = "config/ocr_corrections.json"
    old = json.loads(baseline(config, SCAN_BASE))[book]
    fixes = json.loads(baseline(config, PREVIOUS))[book]
    assert fixes[:len(old)] == old
    replay = [r.copy() for r in prior]
    changed = set()
    for fix in fixes[len(old):]:
        n, col = fix["stt"], fix["col"]
        assert n not in protected and (n, col) not in changed
        assert replay[n-1][col] == fix["old"] != fix["new"], (book, n, col)
        changed.add((n, col))
        replay[n-1][col] = fix["new"]
    assert replay == current, book
    logged = {int(item["current"]) for item in records}
    assert len(records) == len(logged) and logged == {n for n, col in changed}
    assert len(changed) == dict(VPO_01=36, VPO_02=5, VPO_03=32)[book]
    ref = "config/reviewed_pages.tsv"
    anchors = {}
    for row in csv.DictReader(baseline(ref, PREVIOUS).decode().splitlines(), delimiter="\t"):
        if row["book"] == book:
            n = int(row["line"])
            assert n not in anchors and current[n-1][0] == row["han"]
            anchors[n] = [row["page_han"], row["page_viet"]]
    splits = json.loads((ROOT / "config/member_splits.json").read_bytes())
    owners = {p: m for m, meta in splits["members"].items()
              for p in meta["books"][book]["pdf_pages"]}
    prov = prefix + "provenance.tsv"
    before = baseline(prov, SCAN_BASE).decode().splitlines()
    after = baseline(prov, PREVIOUS).decode().splitlines()
    assert len(after) == len(current) + 1 and after[0] == before[0]
    updated = set()
    for n, (a, b) in enumerate(zip(before[1:], after[1:], strict=True), 1):
        meta = b.split("\t")
        if n in anchors:
            assert meta[1:3] == anchors[n], (book, n)
        if a != b:
            updated.add(n)
            assert n in anchors and n not in protected, (book, n)
            assert meta[0] == str(n) and meta[4:] == a.split("\t")[4:]
            assert owners[int(meta[1])] == meta[3], (book, n)
        if n in updated or n in logged:
            for p in anchors[n]:
                assert (ROOT / f"CV04_{book}/01_nguon/{int(p):04d}.png").is_file()
    print(book, len(changed), "final cell edits,", len(updated), "source links updated")
    return prior


def verify_followup(book, prefix, current, records):
    """Compare with the previous release independently of the original review."""
    def previous(suffix):
        raw = baseline(prefix + suffix, "7ad7d88").decode("utf8")
        return [line.split("\t") for line in raw.splitlines()]

    before = previous("parallel.tsv")
    expected = {
        "VPO_01": set(),
        "VPO_02": {(13, 2), (306, 2), (1270, 0), (1270, 1)},
        "VPO_03": {(3793, 1), (3793, 2), (3794, 2), (3795, 2)},
    }[book]
    assert len(current) >= len(before)
    changes = {(n, col) for n, row in enumerate(before, 1)
               for col in range(4) if current[n-1][col] != row[col]}
    assert changes == expected, changes ^ expected
    if book == "VPO_02":
        assert current[12][2] == before[12][2] + " Chim ba chân đậu trên mũ."
        assert current[305][2] == "Mặt trời lặn về phía tây, " + before[305][2]
        assert current[1269][0:2] == ["疊疊山，", "Điệp điệp san (sơn),"]
    old_prov = previous("provenance.tsv")
    prov = [line.split("\t") for line in baseline(prefix + "provenance.tsv", "4c95cf1").decode().splitlines()]
    assert len(prov) == len(current)+1
    updated, added, titles = set(), set(), set()
    for item in records:
        lines = expand(item["current"])
        if item["baseline"]:
            assert item["baseline"] == item["current"] and item["original"]
            updated.update(lines)
        else:
            assert not (added & lines)
            added.update(lines)
            titles.add(min(lines))
        pages = expand(item["pages"])
        for page in pages:
            assert (ROOT / f"CV04_{book}/01_nguon/{page:04d}.png").is_file()
        for n in lines:
            assert set(map(int, prov[n][1:3])) <= pages
    assert updated == {n for n, col in changes}
    assert added == set(range(len(before)+1, len(current)+1))
    for n, meta in enumerate(old_prov):
        if n in updated:
            assert meta[:2] + meta[3:] == prov[n][:2] + prov[n][3:]
        else:
            assert meta == prov[n], (book, n)
    if book == "VPO_03":
        assert len(titles) == 11 and len(added) == 69
        assert current[3793][2].startswith("Ngày 12 tháng Tư") and current[3793][2].endswith("lập bia")
        assert current[3794][2].startswith("Ngày 1 tháng Sáu")
        seen = {tuple(r) for r in before}
        for n in sorted(added):
            row = current[n-1]
            assert int(prov[n][0]) == n and int(prov[n][5]) == int(n in titles)
            assert all(row[:3]) and bool(row[3]) == (n not in titles and n < 6116)
            assert tuple(row) not in seen
            seen.add(tuple(row))
    else:
        assert not added
    print(book, len(changes), "changed cells,", len(added), "added rows since 7ad7d88")
    return before


def expand(text):
    return {n for a, z in re.findall(r"(\d+)(?:–(\d+))?", text)
            for n in range(int(a), int(z or a) + 1)}


def scopes():
    feedback = baseline("docs/Nhận xét bài sửa.txt", PREVIOUS).decode()
    matches = re.findall(r"parallel.tsv: (.*)", feedback)
    frozen = re.findall(r"dòng khớp\n([0-9, –]+)", feedback)
    assert len(matches) == 9 and len(frozen) == 3
    for i, book in enumerate(BOOKS):
        a, b, keep = map(expand, (matches[i], matches[i+3], frozen[i]))
        assert len(keep) == (289, 972, 2779)[i] and not (a | b) & keep
        yield book, a, b, keep


def index_old():
    feedback = load_workbook(BytesIO(baseline("docs/Hồ sơ sửa bài.xlsx", PREVIOUS)), read_only=True)
    old = load_workbook(BytesIO(baseline("docs/DOI_CHIEU_TUNG_DONG.xlsx")), read_only=True)
    refs = {book: [] for book in BOOKS}
    for x, y in zip(feedback["Đối chiếu từng dòng"].iter_rows(min_row=6, values_only=True),
                    old["DONG_HANG"].iter_rows(min_row=2, values_only=True), strict=False):
        assert int(x[1]) == int(y[0]) and x[2] == y[1] and x[9] == y[8]
        refs[x[2][:6]].append((int(x[1]), x[4] or "", x[9], y[11]))
    assert sum(map(len, refs.values())) == 8530
    return refs


def links(old, rows):
    """Candidate links by shared ordered Han spans, not grading decisions."""
    from difflib import SequenceMatcher
    def stream(lines):
        chars, ids = [], []
        for i, line in enumerate(lines):
            for c in re.findall(r"[\u3400-\u9fff]", line):
                chars.append(c)
                ids.append(i)
        return chars, ids

    left, li = stream(x[1] for x in old)
    right, ri = stream(x[0] for x in rows)
    found = [set() for row in rows]
    for i, j, length in SequenceMatcher(None, left, right, autojunk=False).get_matching_blocks():
        for k in range(length):
            found[ri[j+k]].add(li[i+k])
    return [[old[i] for i in sorted(group)] for group in found]


def verify_release(book, prefix, register, before, delivered, previous_lock):
    """Replay late changes and compare all untouched cells after translating row numbers."""
    affected, matched = register.scopes[book]
    k = BOOKS.index(book)
    assert len(affected) == (50, 28, 118)[k] and len(matched) == (300, 978, 2816)[k]
    assert not affected & matched
    for n in affected:
        note, pages = register.evidence(book, {n})
        assert note and pages and register.destination(book, {n})
        for page in pages:
            assert (ROOT / f"CV04_{book}/01_nguon/{page:04d}.png").exists()
    title_lines = {int(r.split("\t")[0]) for r in baseline(prefix+"provenance.tsv", PREVIOUS)
                   .decode().splitlines()[1:] if r.endswith("\t1")}
    protected = {i for n in matched for i in register.pre[book](n)}
    superseded = {1542, 5517} if k == 2 else set()
    assert previous_lock & {i for n in affected for i in register.pre[book](n)} == superseded
    exceptions = {220: (0, "不恪", "不恡"), 587: (0, "紙", "祇"),
                  885: (1, "Bô bãn", "Bô hãn"), 1514: (2, "thân tâm", "tâm thân"),
                  2158: (1, "thần hộ;", "thần nộ.")} if k == 2 else {}
    # Single-cell scan fixes on approved rows. Row boundaries are unchanged.
    exceptions.update({
        "VPO_01": {653: (1, "bà tửu", "bả tửu"),
                   **{n: (1, "thinh", "thính") for n in (697, 751, 752, 758, 785, 788)}},
        "VPO_02": {7: (1, "tình", "tinh"), 2122: (0, "悵", "棖")},
        "VPO_03": {5413: (1, "tầng", "tằng")},
    }[book])
    approved = protected | (previous_lock - superseded)
    assert exceptions.keys() <= approved
    cfg = "config/ocr_corrections.json"
    fixes = json.loads(baseline(cfg, FINAL))[book]
    old = json.loads(baseline(cfg, PREVIOUS))[book]
    assert fixes[:len(old)] == old
    cells = [r.copy() for r in before]
    changed = set()
    for fix in fixes[len(old):]:
        n, col = fix["stt"], fix["col"]
        assert cells[n-1][col] == fix["old"] != fix["new"]
        cells[n-1][col] = fix["new"]
        changed.add(n)
    cfg = "config/polish_review.json"
    reviews = json.loads(baseline(cfg, FINAL))[book]
    prior = json.loads(baseline(cfg, PREVIOUS))[book]
    assert reviews[:len(prior)] == prior
    replay = cells.copy()
    for item in reversed(reviews[len(prior):]):
        n, old = item["line"], item["expected_rows"]
        touched = set(range(n, n + len(old)))
        assert item["after_ocr"] and not touched & (protected | title_lines)
        assert cells[n-1:n-1+len(old)] == old
        replay[n-1:n-1+len(old)] = item["rows"]
        changed.update(touched)
    assert replay == delivered and len(delivered) == len(before)
    edits = [i for i in register.log if i["book"] == book and i["group"] == "R8"]
    assert changed <= set().union(*(numbers(i["baseline"]) for i in edits))
    assert changed & approved == exceptions.keys(), (book, changed & approved ^ exceptions.keys())
    # The three invocations repeat the same words on different pages.
    # Only the page columns may change on the seven approved rows below.
    page_only = {
        1981: ("196", "197"), 1984: ("196", "197"), 1985: ("196", "197"),
        **{n: ("215", "216") for n in range(2249, 2253)},
    } if book == "VPO_03" else {}
    assert page_only.keys() <= approved and not page_only.keys() & changed
    meta = prefix + "provenance.tsv"
    orig = baseline(meta, PREVIOUS).decode().splitlines()
    final = baseline(meta, FINAL).decode().splitlines()
    assert len(orig) == len(final) == len(delivered) + 1
    refs = {int(row["line"]): row for row in csv.DictReader(
        baseline("config/reviewed_pages.tsv", FINAL).decode().splitlines(), delimiter="\t")
            if row["book"] == book}
    for n, row in enumerate(before, 1):
        for m in register.post[book](n):
            a, b = orig[n].split("\t"), final[m].split("\t")
            assert b[0] == str(m) and a[4:] == b[4:], (book, n, m)
            if n not in changed:
                assert delivered[m-1] == row, (book, n, m)
            if n in exceptions:
                col, x, y = exceptions[n]
                expected = row.copy()
                expected[col] = expected[col].replace(x, y)
                assert delivered[m-1] == expected
            if n in page_only:
                assert n == m and tuple(b[1:3]) == page_only[n] and a[3:] == b[3:], (book, n)
            elif n in approved:
                assert a[1:] == b[1:], (book, n, a, b)
            if a[1:4] != b[1:4]:
                assert m in refs, (book, n, a, b)
            if m in refs:
                ref = refs[m]
                assert b[1:3] == [ref["page_han"], ref["page_viet"]] and delivered[m-1][0] == ref["han"]
    print(book, len(affected), "scope rows,", len(matched), "approved references,",
          len(protected), "mapped rows,", len(exceptions), "documented single-cell exceptions")
    return cells


def verify_source_additions(book, prefix, register, before, cells, delivered):
    """Replay the additions made after FINAL and require a log entry for every changed row."""
    k = BOOKS.index(book)
    cfg = "config/ocr_corrections.json"
    fixes = json.loads((ROOT / cfg).read_bytes())[book]
    old = json.loads(baseline(cfg, FINAL))[book]
    assert fixes[:len(old)] == old
    cells = [r.copy() for r in cells]
    for fix in fixes[len(old):]:
        n, col = fix["stt"], fix["col"]
        assert cells[n-1][col] == fix["old"] != fix["new"], (book, n, col)
        cells[n-1][col] = fix["new"]
    cfg = "config/polish_review.json"
    reviews = json.loads((ROOT / cfg).read_bytes())[book]
    prior = json.loads(baseline(cfg, FINAL))[book]
    replay = [r.copy() for r in cells]
    late = [r for r in reviews if r.get("after_ocr")]
    assert [r for r in reviews if not r.get("after_ocr")] == [r for r in prior if not r.get("after_ocr")]
    for item in sorted(late, key=lambda r: r["line"], reverse=True):
        n, source = item["line"], item["expected_rows"]
        assert replay[n-1:n-1+len(source)] == source, (book, n)
        replay[n-1:n-1+len(source)] = item["rows"]
    assert replay == delivered, book

    records = [i for i in register.log if i["book"] == book and i["group"] == "R9"]
    edited = set().union(*(numbers(i["current"]) for i in records if i["baseline"]), set())
    added = set().union(*(numbers(i["current"]) for i in records if not i["baseline"]), set())
    assert added == set(range(len(before)+1, len(delivered)+1))
    assert len(added) == (0, 4, 167)[k]
    changed = {n for n, row in enumerate(before, 1) if row != delivered[n-1]}
    assert changed == edited and len(changed) == (108, 69, 326)[k], (book, changed ^ edited)
    # Rows logged as a text correction follow the scan and may differ from approved
    # wording. Their note quotes the words. Any other row only gains source lines.
    corrected = set().union(*(numbers(i["current"]) for i in records
                              if i["action"] == "Sửa chữ theo bản in"), set())
    approved = {t for n in register.scopes[book][1] for t in register.destination(book, {n})}
    for n in changed - corrected:
        a, b = before[n-1], delivered[n-1]
        assert a[:2] == b[:2] or (book, n) == ("VPO_03", 5761), (book, n)
        if n in approved:
            assert all(x in y for x, y in zip(a, b, strict=True)), (book, n)

    meta = prefix + "provenance.tsv"
    orig = baseline(meta, FINAL).decode().splitlines()
    prov = (ROOT / meta).read_text(encoding="utf8").splitlines()
    assert len(prov) == len(delivered) + 1 and prov[:len(orig)] == orig
    refs = {int(r["line"]): r for r in csv.DictReader(
        (ROOT / "config/reviewed_pages.tsv").read_text(encoding="utf8").splitlines(), delimiter="\t")
            if r["book"] == book}
    for item in records:
        pages = numbers(item["pages"])
        assert item["note"] and pages
        for page in pages:
            assert (ROOT / f"CV04_{book}/01_nguon/{page:04d}.png").is_file(), (book, page)
        if not item["baseline"]:
            for n in numbers(item["current"]):
                row, ref = prov[n].split("\t"), refs[n]
                assert row[1:3] == [ref["page_han"], ref["page_viet"]] and ref["han"] == delivered[n-1][0]
                assert set(map(int, row[1:3])) <= pages and all(delivered[n-1][:2])
    titles = {n for n in added if prov[n].endswith("\t1")}
    assert len(titles) == (0, 0, 7)[k]
    earlier = {tuple(r) for r in before}
    assert not any(tuple(delivered[n-1]) in earlier for n in added - titles)
    print(book, len(changed), "rows completed from the scans,", len(added), "rows added since", FINAL)
    return cells


def verify_register():
    """Keep original feedback intact and catch lost page links after OCR edits."""
    path = "docs/DOI_CHIEU_TUNG_DONG.xlsx"
    before = load_workbook(BytesIO(baseline(path, PREVIOUS)), read_only=True)
    after = load_workbook(ROOT / path, read_only=True)
    try:
        old = before["DONG_HANG"].iter_rows(min_row=2, values_only=True)
        new = after["DONG_HANG"].iter_rows(min_row=2, values_only=True)
        count = 0
        statuses = Counter()
        for left, right in zip(old, new, strict=True):
            assert left[:10] == right[:10], ("feedback changed", left[0])
            assert not left[11] or right[11], ("missing page link", left[0])
            statuses[right[12]] += 1
            if right[12] in ("Còn lỗi", "Chưa chốt"):
                assert right[10] and "PDF " in (right[11] or "") and "TSV " in right[11] and right[13], left[0]
            count += 1
        assert count == 8530
        assert (statuses["Còn lỗi"], statuses["Chưa chốt"], statuses["Chưa chốt vị trí"]) == (161, 67, 629)
        register = Register()
        spans = list(after["RA_SOAT"].iter_rows(min_row=2, values_only=True))
        assert len(spans) == 94
        assert Counter(row[4] for row in spans) == {
            "Đã xử lý trước đợt cuối": 83, "Hiệu đính đợt cuối": 11}
        assert {(b, s) for b, s, *_ in spans} == {
            (b, s) for b in BOOKS for s in ranges(register.scopes[b][0]).split(", ")}
        for book, source, dest, pdf, decision, note in spans:
            lines = numbers(source)
            assert numbers(dest) == register.destination(book, lines)
            detail, pages = register.evidence(book, lines)
            assert pages == numbers(pdf) and decision and detail and detail in note
        print(count, "original entries preserved, no page links lost")
    finally:
        before.close()
        after.close()


def run(snapshot):
    folder = ROOT / "temp/revision"
    folder.mkdir(parents=True, exist_ok=True)
    refs = index_old() if snapshot else None
    if not snapshot:
        verify_register()
    register = Register()
    for book, a, b, keep in scopes():
        prefix = f"CV04_{book}/04_dong_hang/{book}_"
        tsv = prefix + "parallel.tsv"
        data = baseline(tsv).decode("utf8")
        rows = [s.split("\t") for s in data.splitlines()]
        target = a | b | ({5962} if book == "VPO_03" else set())
        saved = folder / (book + ".json")
        if snapshot:
            prov = list(csv.DictReader(baseline(prefix+"provenance.tsv").decode().splitlines(), delimiter="\t"))
            lookup = links(refs[book], rows)
            details = {}
            for n in sorted(target):
                pages = {int(prov[n-1][k]) for k in ("page_han", "page_viet")}
                details[n] = dict(context=rows[n-3:n+2], candidates=lookup[n-1],
                                  scans=[f"CV04_{book}/01_nguon/{p:04}.png" for p in sorted(pages)])
            saved.write_text(json.dumps(dict(frozen={n: rows[n-1] for n in sorted(keep)},
                                             detail=details), ensure_ascii=False, indent=2), encoding="utf8")
        else:
            check = json.loads(saved.read_text(encoding="utf8"))
            raw = (ROOT / tsv).read_bytes()
            assert unicodedata.is_normalized("NFC", raw.decode())
            delivered = [s.split("\t") for s in raw.decode().splitlines()]
            released = [s.split("\t") for s in baseline(tsv, FINAL).decode().splitlines()]
            current = [s.split("\t") for s in baseline(tsv, PREVIOUS).decode().splitlines()]
            assert check["frozen"] == {str(n): rows[n-1] for n in keep}
            assert set(map(int, check["detail"])) == target
            with (ROOT / "config/revision_log.tsv").open(encoding="utf8") as stream:
                log = [item for item in csv.DictReader(stream, delimiter="\t") if item["book"] == book]
            followup = [item for item in log if item["group"] == "R6"]
            final = [item for item in log if item["group"] == "R7"]
            log = [item for item in log if item["group"] not in ("R6", "R7", "R8", "R9")]
            scan = [s.split("\t") for s in baseline(tsv, SCAN_BASE).decode().splitlines()]
            supplement = verify_scan_edits(book, prefix, scan)
            previous = verify_followup(book, prefix, supplement, followup)
            assert len(rows) == len(previous)
            covered, mapped = set(), {}
            old = new = 1
            for item in log:
                src, dst = expand(item["baseline"]), expand(item["current"])
                assert item["original"] and item["note"] and not (covered & src)
                assert old <= min(src) and new <= min(dst)
                assert rows[old-1:min(src)-1] == previous[new-1:min(dst)-1], (book, old, new)
                mapped.update((n, n + new - old) for n in range(old, min(src)))
                same = rows[min(src)-1:max(src)] == previous[min(dst)-1:max(dst)]
                assert previous[min(dst)-1:max(dst)] == supplement[min(dst)-1:max(dst)]
                assert same == (item["action"] == "Giữ theo bản in"), item
                for page in expand(item["pages"]):
                    assert (ROOT / f"CV04_{book}/01_nguon/{page:04d}.png").is_file()
                old, new = max(src)+1, max(dst)+1
                covered.update(src)
            assert rows[old-1:] == previous[new-1:]
            mapped.update((n, n + new - old) for n in range(old, len(rows)+1))
            for n in keep - {5962}:
                assert current[mapped[n]-1] == check["frozen"][str(n)], (book, n)
            assert covered == target
            protected = {mapped[n] for n in keep if n != 5962}
            if book == "VPO_03":
                protected.add(5962)
            assert len(protected) == len(keep)
            assert verify_final(book, prefix, current, final, protected) == scan
            for tag, group in (("A", a), ("B", b)):
                assert set().union(*(expand(i["baseline"]) for i in log if tag in i["group"])) == group
            if book == "VPO_03":
                h, am, *rest = rows[5961]
                assert current[5961] == [h.replace("空水","空翠"), am.replace("Không thủy","Không thúy"), *rest]
            intermediate = verify_release(book, prefix, register, current, released, protected)
            intermediate = verify_source_additions(book, prefix, register, released, intermediate, delivered)
            current = delivered
            workbook = load_workbook(ROOT / (prefix+"parallel.xlsx"), read_only=True)
            assert "THONG_KE" in workbook.sheetnames
            sheet = workbook["DONG_HANG"]
            excel = [[c or "" for c in line] for line in sheet.values]
            workbook.close()
            assert excel[0] == ["Hán", "Dịch âm", "Dịch nghĩa", "Dịch thơ"]
            assert excel[1:] == current
            assert all(len(row) == 4 for row in current)
            fixes = json.loads((ROOT / "config/ocr_corrections.json").read_bytes())[book]
            latest = {}
            for fix in fixes:
                key = fix["stt"], fix["col"]
                if key in latest:
                    assert latest[key] == fix["old"], (book, key)
                latest[key] = fix["new"]
            for (line, col), value in latest.items():
                assert intermediate[line-1][col] == value, (book, line, col)
            for item in register.final_log():
                if item["book"] != book:
                    continue
                for line in expand(item["current"]):
                    assert not current[line-1][3].startswith("/"), (book, line)
            print(book, len(fixes), "cell corrections,", len(latest), "final cells verified")
            for col, name in enumerate(("han", "dich_am", "dich_nghia", "dich_tho")):
                layer = ROOT / f"CV04_{book}/03_text_sach/{name}.txt"
                expected = "".join(x[col] + "\n" for x in current).encode()
                assert layer.read_bytes().replace(b"\r\n", b"\n") == expected, layer
            print(book, len(log), "reviewed spans preserved, frozen layers verified")
        print(book, "protected", len(keep), "A", len(a), "B", len(b), "scope", len(target), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", action="store_true")
    snapshot = parser.parse_args().snapshot
    if not snapshot and any(not (ROOT / "temp/revision" / (book + ".json")).exists()
                            for book in BOOKS):
        run(True)  # Recreate the frozen data from Git on a clean checkout.
    run(snapshot)
