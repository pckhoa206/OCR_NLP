"""Compare published layers to the frozen pre-revision TSVs and index source evidence."""
import argparse
import csv
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from io import BytesIO

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
BASE = "6414997"
BOOKS = ("VPO_01", "VPO_02", "VPO_03")


def baseline(path, revision=BASE):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT)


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
    prov = [line.split("\t") for line in (ROOT / (prefix + "provenance.tsv"))
            .read_text(encoding="utf8").splitlines()]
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
    feedback = (ROOT / "docs/Nhận xét bài sửa.txt").read_text(encoding="utf8")
    matches = re.findall(r"parallel.tsv: (.*)", feedback)
    frozen = re.findall(r"dòng khớp\n([0-9, –]+)", feedback)
    assert len(matches) == 9 and len(frozen) == 3
    for i, book in enumerate(BOOKS):
        a, b, keep = map(expand, (matches[i], matches[i+3], frozen[i]))
        assert len(keep) == (289, 972, 2779)[i] and not (a | b) & keep
        yield book, a, b, keep


def index_old():
    feedback = load_workbook(ROOT / "docs/Hồ sơ sửa bài.xlsx", read_only=True)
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


def run(snapshot):
    folder = ROOT / "temp/revision"
    folder.mkdir(parents=True, exist_ok=True)
    refs = index_old() if snapshot else None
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
            current = [s.split("\t") for s in raw.decode().splitlines()]
            assert check["frozen"] == {str(n): rows[n-1] for n in keep}
            assert set(map(int, check["detail"])) == target
            with (ROOT / "config/revision_log.tsv").open(encoding="utf8") as stream:
                log = [item for item in csv.DictReader(stream, delimiter="\t") if item["book"] == book]
            followup = [item for item in log if item["group"] == "R6"]
            log = [item for item in log if item["group"] != "R6"]
            previous = verify_followup(book, prefix, current, followup)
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
                assert previous[min(dst)-1:max(dst)] == current[min(dst)-1:max(dst)]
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
            for tag, group in (("A", a), ("B", b)):
                assert set().union(*(expand(i["baseline"]) for i in log if tag in i["group"])) == group
            if book == "VPO_03":
                h, am, *rest = rows[5961]
                assert current[5961] == [h.replace("空水","空翠"), am.replace("Không thủy","Không thúy"), *rest]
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
                assert current[line-1][col] == value, (book, line, col)
            for item in log:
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
