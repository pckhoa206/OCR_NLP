"""Translate book-local coordinates between the reviewed submission and release."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ("VPO_01", "VPO_02", "VPO_03")


def read_config(name, root=ROOT):
    with (root / "config" / name).open(encoding="utf8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def numbers(text):
    return {i for x, z in re.findall(r"(\d+)(?:–(\d+))?", str(text))
            for i in range(int(x), int(z or x) + 1)}


def ranges(values):
    spans = []
    for n in sorted(set(values)):
        if spans and spans[-1][-1] == n - 1:
            spans[-1][-1] = n
        else:
            spans.append([n, n])
    return ", ".join(str(a) if a == z else f"{a}–{z}" for a, z in spans)


def latest_scope(root=ROOT):
    txt = (root / "docs/Nhận xét bài sửa.txt").read_text(encoding="utf-8-sig")
    work, locked = txt.split("DANH SÁCH DÒNG KHỚP")
    affected = dict(re.findall(r"(VPO_0\d)_parallel.tsv: ([0-9, –]+)", work))
    matched = dict(re.findall(r"(VPO_0\d)_parallel.tsv: [^\n]+\n([0-9, –]+)", locked))
    return {b: (numbers(affected[b]), numbers(matched[b])) for b in BOOKS}


def transform(entries):
    """Each source row may produce several rows or join a neighbouring row."""
    changed = {}
    offsets = []
    for item in entries:
        src, dst = (sorted(numbers(item[s])) for s in ("baseline", "current"))
        if len(src) == len(dst):
            continue
        assert src and dst and not set(src).intersection(changed)
        assert dst[0] - src[0] == (offsets[-1][1] if offsets else 0)
        for n in src:
            changed[n] = set(dst)
        offsets.append((src[-1], dst[-1] - src[-1]))

    def translate(n):
        if n in changed:
            return changed[n]
        return {n + next((offset for end, offset in reversed(offsets) if end < n), 0)}
    return translate


class Register:
    def __init__(self, root=ROOT):
        self.scopes = latest_scope(root)
        self.log = read_config("revision_log.tsv", root)
        self.gaps = read_config("source_gaps.tsv", root)
        self.pre, self.post = {}, {}
        self.by_line = {}
        for book in BOOKS:
            logs = [r for r in self.log if r["book"] == book]
            self.pre[book] = transform([r for r in logs if r["group"] in ("A", "B", "AB", "OCR")])
            self.post[book] = transform([r for r in logs if r["group"] == "R8"])
            for r in logs:
                if r["group"] in ("R6", "R7", "R8", "R9"):
                    continue
                for n in numbers(r["baseline"]):
                    self.by_line[book, n] = r
            for r in logs:
                # Later citation and punctuation checks belong in the change log.
                # Keep the original alignment decision for the 94 reviewed spans.
                if r["group"] == "R8" and r["action"] != "Sửa trang nguồn và dấu câu dịch âm":
                    for n in self.scopes[book][0] | {216, 584, 885, 1514, 2158}:
                        if self.pre[book](n) & numbers(r["baseline"]):
                            self.by_line[book, n] = r

    def destination(self, book, source):
        return {v for n in source for t in self.pre[book](n) for v in self.post[book](t)}

    def final_log(self):
        for r in self.log:
            if r["group"] in ("R8", "R9"):  # R9 starts from the R8 release numbering.
                yield r
            else:
                final = ranges(v for n in numbers(r["current"]) for v in self.post[r["book"]](n))
                yield dict(r, current=final)

    def evidence(self, book, source):
        """Return the most specific decision for each reviewed span."""
        notes, pdf = [], set()
        for n in sorted(source):
            item = self.by_line.get((book, n))
            if item and item["note"] not in notes:
                notes.append(item["note"])
                pdf.update(numbers(item["pages"]))
        return " ".join(notes), pdf
