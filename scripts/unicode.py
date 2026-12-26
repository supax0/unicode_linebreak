#!/usr/bin/env python3
"""Writes src/tables.sn from the Unicode Character Database.

    python3 scripts/unicode.py DIRECTORY

DIRECTORY holds the files of https://www.unicode.org/Public/18.0.0/ucd/ under their own names.
"""
import re
import sys
from pathlib import Path

VERSION = "18.0.0"
UCD = Path(sys.argv[1])
PACKAGE = Path(__file__).resolve().parents[1]


def read(name):
    text = (UCD / name).read_text(encoding="utf-8")
    header = re.match(r"# \S+-(\d+\.\d+\.\d+)\.txt", text)
    if header and header[1] != VERSION:
        sys.exit(f"{name} is of Unicode {header[1]}, not {VERSION}")
    return text


def rows(name, missing=False):
    """(first, last, fields) of every line; with `missing`, those of the @missing lines, which give the defaults."""
    for line in read(name).splitlines():
        if missing:
            if not line.startswith("# @missing:"):
                continue
            line = line[len("# @missing:"):]
        fields = [field.strip() for field in line.partition("#")[0].split(";")]
        if fields[0]:
            first, _, last = fields[0].partition("..")
            yield int(first, 16), int(last or first, 16), fields[1:]


def ranges(values):
    """The sorted (first, last, value) triples of a {code point: value} map, without the zeros."""
    found = []
    for code, value in sorted(values.items()):
        if not value:
            continue
        if found and found[-1][1] == code - 1 and found[-1][2] == value:
            found[-1][1] = code
        else:
            found.append([code, code, value])
    return [number for triple in found for number in triple]


def table(name, numbers, comment=""):
    lines = ["    " + "، ".join(map(str, numbers[i:i + 15])) for i in range(0, len(numbers), 15)]
    return f"{comment}عام ليكن {name}: متجه ط32 = [\n" + "،\n".join(lines) + "\n];\n"


def write(path, *parts):
    header = f"// Written by scripts/unicode.py from the Unicode {VERSION} character database; do not edit by hand.\n"
    (PACKAGE / path).write_text(header + "\n".join(parts), encoding="utf-8")


LOOKUP = """// The value of a code point in a sorted table of (first, last, value), or `otherwise` outside its ranges.
عام عرف قيمة_النطاق(النطاقات: &متجه ط32، المحرف: ط32، البديل: ط32): ط32 {
    ليكن البداية: متغير عدد = 0;
    ليكن النهاية: متغير عدد = الطول(*النطاقات) / 3;
    طالما (البداية < النهاية) {
        ليكن الوسط: عدد = (البداية + النهاية) / 2;
        إذا (المحرف < (*النطاقات)[الوسط * 3]) {
            النهاية := الوسط;
        } وإلا إذا (المحرف > (*النطاقات)[الوسط * 3 + 1]) {
            البداية := الوسط + 1;
        } وإلا {
            أرجع (*النطاقات)[الوسط * 3 + 2];
        };
    }
    أرجع البديل;
}
"""


CLASSES = ("AL", "BK", "CR", "LF", "NL", "SP", "ZW", "WJ", "GL", "CL", "CP", "EX", "SY", "IS", "QU", "OP", "NS", "BA", "HY",
           "HH", "IN", "PR", "PO", "NU", "ID", "EB", "EM", "CM", "ZWJ", "RI", "B2", "BB", "CB", "HL", "JL", "JV", "JT", "H2",
           "H3", "AP", "AK", "AS", "VF", "VI")
short = {}
for line in read("PropertyValueAliases.txt").splitlines():
    if line.startswith(("lb ", "ea ")):
        kind, name, long, *_ = (field.strip() for field in line.partition("#")[0].split(";"))
        short[kind, name] = short[kind, long] = name


def values(name, kind):
    found = {}
    for missing in (True, False):
        for first, last, (value, *_) in rows(name, missing):
            found.update(dict.fromkeys(range(first, last + 1), short[kind, value]))
    return found


breaks, widths = values("LineBreak.txt", "lb"), values("EastAsianWidth.txt", "ea")
categories = {code: name for first, last, (name, *_) in rows("extracted/DerivedGeneralCategory.txt")
              for code in range(first, last + 1)}
pictographic = {code for first, last, (name, *_) in rows("emoji/emoji-data.txt") if name == "Extended_Pictographic"
                for code in range(first, last + 1)}
found = {}
for code, name in breaks.items():
    category = categories.get(code, "Cn")
    # Rule LB1.
    if name in ("AI", "SG", "XX"):
        name = "AL"
    elif name == "SA":
        name = "CM" if category in ("Mn", "Mc") else "AL"
    elif name == "CJ":
        name = "NS"
    found[code] = (CLASSES.index(name)
                   | 256 * (widths.get(code) in ("F", "W", "H"))
                   | 512 * (name == "QU" and category == "Pi")
                   | 1024 * (name == "QU" and category == "Pf")
                   | 2048 * (code in pictographic and category == "Cn")
                   | 4096 * (code == 0x25CC))

write(
    "src/tables.sn", LOOKUP,
    table("نطاقات_فصل_الأسطر", ranges(found),
          "// Line_Break after rule LB1, numbered as in unicode_linebreak.sn; AL outside every range. Added to it: 256 for a\n"
          "// wide or halfwidth East_Asian_Width, 512 and 1024 for quotation marks of category Pi and Pf, 2048 for an\n"
          "// unassigned Extended_Pictographic, 4096 for the dotted circle.\n"),
)
