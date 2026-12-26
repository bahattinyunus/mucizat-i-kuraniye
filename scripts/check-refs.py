#!/usr/bin/env python3
"""Repository consistency and reference validator for mucizat-i-kuraniye."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "docs/00-mahiyet-ve-tarif.md",
    "docs/01-belagat-ve-fesahat.md",
    "docs/02-camiiyet-ve-hikmet.md",
    "docs/03-ihbar-i-gaybi.md",
    "docs/04-sebabet-ve-tazelik.md",
    "docs/05-terbiye-ve-medeniyet.md",
    "docs/06-kainat-ve-ilmi-isaretler.md",
    "kaynakca/risale-i-nur-indeksi.md",
    "kaynakca/ayet-ve-sure-haritasi.md",
    "kaynakca/klasik-belagat-notlari.md",
    "katkida-bulunma/KATKI_REHBERI.md",
    "katkida-bulunma/DELIL_SABLONU.md",
]

REQUIRED_DOC_HEADINGS = [
    "Kur'an Referans",
    "Risale-i Nur",
    "Derleyici Notu",
]

RISALE_PATTERN = re.compile(
    r"(Söz|Mektup|Şuâ|Lem'a|İşârâtü'l-İ'câz|Sikke-i Tasdik-i Gaybî|Münazarat|Hutbe-i Şamiye)"
)
AYET_PATTERN = re.compile(r"\b(\d{1,3}:\d{1,3}(?:-\d{1,3})?)\b")
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
CODE_BLOCK_PATTERN = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_PATTERN = re.compile(r"`[^`\n]+`")


def strip_code_blocks(text: str) -> str:
    return CODE_BLOCK_PATTERN.sub("", text)


def strip_all_code(text: str) -> str:
    return INLINE_CODE_PATTERN.sub("", strip_code_blocks(text))


def validate_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"[EKSIK DOSYA] {rel}")


def validate_markdown_files(md_files: list[Path], errors: list[str]) -> None:
    for md in md_files:
        rel = md.relative_to(ROOT).as_posix()
        text = md.read_text(encoding="utf-8")
        stripped = text.strip()
        if stripped.startswith("```markdown") and stripped.endswith("```"):
            errors.append(f"[DIS CODE FENCE] {rel} disarida ```markdown sarmali iceriyor")

        content_no_code = strip_all_code(text)
        for match in LINK_PATTERN.finditer(content_no_code):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(f"[KIRIK BAGLANTI] {rel} -> {target}")


def validate_doc_modules(errors: list[str]) -> set[str]:
    docs_dir = ROOT / "docs"
    all_cited_ayets: set[str] = set()
    for doc in sorted(docs_dir.glob("*.md")):
        rel = doc.relative_to(ROOT).as_posix()
        text = doc.read_text(encoding="utf-8")
        content_no_fences = strip_code_blocks(text)

        for heading in REQUIRED_DOC_HEADINGS:
            if heading not in text:
                errors.append(f"[EKSIK BASLIK] {rel} icinde '{heading}' basligi bulunamadi")

        if not RISALE_PATTERN.search(content_no_fences):
            errors.append(f"[EKSIK RISALE ATFI] {rel} icinde Risale-i Nur referansi yok")

        ayets = set(AYET_PATTERN.findall(content_no_fences))
        if not ayets:
            errors.append(f"[EKSIK AYET ATFI] {rel} icinde Sure:Ayet referansi yok")
        all_cited_ayets.update(ayets)

    return all_cited_ayets


def validate_ayet_index(cited_ayets: set[str], errors: list[str]) -> None:
    index_path = ROOT / "kaynakca" / "ayet-ve-sure-haritasi.md"
    if not index_path.is_file():
        return
    index_text = index_path.read_text(encoding="utf-8")
    indexed_ayets = set(AYET_PATTERN.findall(strip_code_blocks(index_text)))
    missing = sorted(cited_ayets - indexed_ayets, key=lambda s: [int(x) for x in re.split(r"[:-]", s)])
    for ayet in missing:
        errors.append(f"[INDEKSLENMEMIS AYET] {ayet} kaynakca/ayet-ve-sure-haritasi.md icinde yok")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    errors: list[str] = []
    validate_required_files(errors)

    md_files = sorted(
        p for p in ROOT.rglob("*.md") if ".git" not in p.parts
    )
    validate_markdown_files(md_files, errors)
    cited_ayets = validate_doc_modules(errors)
    validate_ayet_index(cited_ayets, errors)

    print(f"Taranan Markdown dosyasi: {len(md_files)}")
    print(f"Dogrulanan benzersiz Sure:Ayet atfi: {len(cited_ayets)}")

    if errors:
        print(f"\nBASARISIZ ({len(errors)} sorun):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("\nBASARILI: Tum dosyalar, baglantilar, basliklar ve ayet indeksleri dogrulandi.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
