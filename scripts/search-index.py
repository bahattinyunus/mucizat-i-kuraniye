#!/usr/bin/env python3
"""Interactive CLI index search tool for mucizat-i-kuraniye (stdlib only)."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def normalize(text: str) -> str:
    """Fold Turkish diacritics and case for forgiving search."""
    replacements = str.maketrans({
        "İ": "i", "I": "i", "ı": "i",
        "Ş": "s", "ş": "s",
        "Ğ": "g", "ğ": "g",
        "Ü": "u", "ü": "u",
        "Ö": "o", "ö": "o",
        "Ç": "c", "ç": "c",
        "Â": "a", "â": "a",
        "Î": "i", "î": "i",
        "Û": "u", "û": "u",
        "’": "'", "‘": "'",
    })
    folded = text.translate(replacements).lower()
    decomposed = unicodedata.normalize("NFKD", folded)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def parse_markdown_table(path: Path) -> list[dict[str, str]]:
    """Extract all markdown table rows from a file as list of column dicts."""
    if not path.is_file():
        return []
    rows: list[dict[str, str]] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    headers: list[str] = []
    in_table = False

    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("|"):
            in_table = False
            headers = []
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if not in_table:
            headers = cells
            in_table = True
            continue
        if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells):
            continue
        if len(cells) == len(headers):
            rows.append(dict(zip(headers, cells)))
    return rows


def load_indexes() -> dict[str, list[dict[str, str]]]:
    return {
        "ayetler": parse_markdown_table(ROOT / "kaynakca" / "ayet-ve-sure-haritasi.md"),
        "risale": parse_markdown_table(ROOT / "kaynakca" / "risale-i-nur-indeksi.md"),
        "belagat": parse_markdown_table(ROOT / "kaynakca" / "klasik-belagat-notlari.md"),
        "kirk_vecih": parse_markdown_table(ROOT / "kaynakca" / "kirk-vecih-haritasi.md"),
    }


def search_rows(rows: list[dict[str, str]], query: str, fields: list[str] | None = None) -> list[dict[str, str]]:
    q = normalize(query)
    matches = []
    for row in rows:
        target_values = (
            [row[f] for f in fields if f in row]
            if fields
            else list(row.values())
        )
        if any(q in normalize(v) for v in target_values):
            matches.append(row)
    return matches


def format_rows(title: str, rows: list[dict[str, str]]) -> str:
    if not rows:
        return f"{title}: Eslesme bulunamadi."
    lines = [f"=== {title} ({len(rows)} sonuc) ==="]
    for row in rows:
        summary = " | ".join(f"{k}: {v}" for k, v in row.items())
        lines.append(f"  - {summary}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="mucizat-i-kuraniye ayet, Risale-i Nur, belagat kavrami ve Kirk Vecih arama araci."
    )
    parser.add_argument("--ayet", help="Sure:Ayet referansi ara (orn. 30:2-4 veya 2:23)")
    parser.add_argument("--sure", help="Sure adina gore ara (orn. Bakara, Rum, Asr)")
    parser.add_argument("--risale", help="Risale-i Nur bolumu veya konusu ara (orn. '25. Soz', '12. Soz')")
    parser.add_argument("--terim", help="Belagat, semantik veya i'caz terimi ara (orn. nazm, takva, tahaddi)")
    parser.add_argument("--vecih", help="25. Soz Kirk Vecih haritasinda numara veya anahtar kelime ara")
    parser.add_argument("--stats", action="store_true", help="Indeks genel istatistiklerini goster")
    parser.add_argument("--json", action="store_true", help="Ciktiyi JSON formatinda yazdir")
    args = parser.parse_args(argv)

    indexes = load_indexes()

    if args.stats or not any([args.ayet, args.sure, args.risale, args.terim, args.vecih]):
        stats = {
            "indekslenmis_ayet_satiri": len(indexes["ayetler"]),
            "risale_bolum_satiri": len(indexes["risale"]),
            "belagat_ve_kavram_satiri": len(indexes["belagat"]),
            "kirk_vecih_satiri": len(indexes["kirk_vecih"]),
            "docs_modul_sayisi": len(list((ROOT / "docs").glob("*.md"))),
        }
        if args.json:
            print(json.dumps(stats, ensure_ascii=False, indent=2))
        else:
            print("mucizat-i-kuraniye Indeks Ozeti:")
            for k, v in stats.items():
                print(f"  - {k}: {v}")
            if not args.stats:
                print("\nKullanim ornekleri:")
                print("  python scripts/search-index.py --ayet 30:2-4")
                print("  python scripts/search-index.py --sure Bakara")
                print("  python scripts/search-index.py --risale \"25. Soz\"")
                print("  python scripts/search-index.py --terim vahdet")
                print("  python scripts/search-index.py --vecih sebabet")
        return 0

    output: dict[str, list[dict[str, str]]] = {}
    if args.ayet:
        output["Ayet Haritasi"] = search_rows(indexes["ayetler"], args.ayet, ["Sure:Ayet"])
        output["Kirk Vecih Eslesmeleri"] = search_rows(indexes["kirk_vecih"], args.ayet, ["Örnek Ayet(ler)"])
    if args.sure:
        output["Sure Eslesmeleri"] = search_rows(indexes["ayetler"], args.sure, ["Sure Adı"])
    if args.risale:
        output["Risale-i Nur Indeksi"] = search_rows(indexes["risale"], args.risale)
    if args.terim:
        output["Klasik Belagat ve Kavramlar"] = search_rows(indexes["belagat"], args.terim)
        output["Ayet Haritasi (Tema)"] = search_rows(indexes["ayetler"], args.terim)
    if args.vecih:
        output["Kirk Vecih Haritasi"] = search_rows(indexes["kirk_vecih"], args.vecih)

    if args.json:
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        for title, rows in output.items():
            print(format_rows(title, rows))
            print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
