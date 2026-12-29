#!/usr/bin/env python3
"""Repository consistency and reference validator for mucizat-i-kuraniye."""

from __future__ import annotations

import argparse
import json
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
    "docs/07-sure-butunlugu-ve-semantik.md",
    "kaynakca/risale-i-nur-indeksi.md",
    "kaynakca/ayet-ve-sure-haritasi.md",
    "kaynakca/klasik-belagat-notlari.md",
    "kaynakca/kirk-vecih-haritasi.md",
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


def sort_ayet_key(ayet: str) -> list[int]:
    return [int(x) for x in re.split(r"[:-]", ayet)]


def is_valid_ayet_ref(ref: str) -> bool:
    """Check surah (1-114) and ayah range validity."""
    parts = ref.split(":", 1)
    if len(parts) != 2:
        return False
    sure = int(parts[0])
    if not (1 <= sure <= 114):
        return False
    ayah_part = parts[1]
    if "-" in ayah_part:
        start_s, end_s = ayah_part.split("-", 1)
        start, end = int(start_s), int(end_s)
        return 1 <= start <= end <= 286
    ayah = int(ayah_part)
    return 1 <= ayah <= 286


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


def validate_doc_modules(errors: list[str]) -> tuple[set[str], dict[str, list[str]]]:
    docs_dir = ROOT / "docs"
    all_cited_ayets: set[str] = set()
    module_ayets: dict[str, list[str]] = {}
    for doc in sorted(docs_dir.glob("*.md")):
        rel = doc.relative_to(ROOT).as_posix()
        text = doc.read_text(encoding="utf-8")
        content_no_fences = strip_code_blocks(text)

        for heading in REQUIRED_DOC_HEADINGS:
            if heading not in text:
                errors.append(f"[EKSIK BASLIK] {rel} icinde '{heading}' basligi bulunamadi")

        if not RISALE_PATTERN.search(content_no_fences):
            errors.append(f"[EKSIK RISALE ATFI] {rel} icinde Risale-i Nur referansi yok")

        ayets = sorted(set(AYET_PATTERN.findall(content_no_fences)), key=sort_ayet_key)
        if not ayets:
            errors.append(f"[EKSIK AYET ATFI] {rel} icinde Sure:Ayet referansi yok")
        for ayet in ayets:
            if not is_valid_ayet_ref(ayet):
                errors.append(f"[GECERSIZ AYET ARALIGI] {rel} -> {ayet}")
        module_ayets[rel] = ayets
        all_cited_ayets.update(ayets)

    return all_cited_ayets, module_ayets


def validate_ayet_index(cited_ayets: set[str], errors: list[str]) -> list[str]:
    index_path = ROOT / "kaynakca" / "ayet-ve-sure-haritasi.md"
    if not index_path.is_file():
        return []
    index_text = index_path.read_text(encoding="utf-8")
    clean_text = strip_code_blocks(index_text)

    table_ayets: list[str] = []
    seen: set[str] = set()
    for line in clean_text.splitlines():
        if line.strip().startswith("| `"):
            m = AYET_PATTERN.search(line)
            if m:
                ref = m.group(1)
                if not is_valid_ayet_ref(ref):
                    errors.append(f"[GECERSIZ INDEKS AYETI] kaynakca/ayet-ve-sure-haritasi.md -> {ref}")
                if ref in seen:
                    errors.append(f"[MUKERRER INDEKS SATIRI] {ref} kaynakca/ayet-ve-sure-haritasi.md icinde birden fazla kez geciyor")
                seen.add(ref)
                table_ayets.append(ref)

    indexed_ayets = set(AYET_PATTERN.findall(clean_text))
    missing = sorted(cited_ayets - indexed_ayets, key=sort_ayet_key)
    for ayet in missing:
        errors.append(f"[INDEKSLENMEMIS AYET] {ayet} kaynakca/ayet-ve-sure-haritasi.md icinde yok")

    orphan = sorted(seen - cited_ayets, key=sort_ayet_key)
    for ayet in orphan:
        errors.append(f"[ATIFSIZ INDEKS AYETI] {ayet} kaynakca/ayet-ve-sure-haritasi.md icinde var ama docs/ altinda gecmiyor")

    return table_ayets


def run_validation() -> dict:
    errors: list[str] = []
    validate_required_files(errors)

    md_files = sorted(
        p for p in ROOT.rglob("*.md") if ".git" not in p.parts
    )
    validate_markdown_files(md_files, errors)
    cited_ayets, module_ayets = validate_doc_modules(errors)
    indexed_rows = validate_ayet_index(cited_ayets, errors)

    total_module_citations = sum(len(v) for v in module_ayets.values())
    return {
        "ok": len(errors) == 0,
        "markdown_files": len(md_files),
        "doc_modules": len(module_ayets),
        "unique_ayets": len(cited_ayets),
        "total_module_citations": total_module_citations,
        "indexed_ayet_rows": len(indexed_rows),
        "module_counts": {k: len(v) for k, v in module_ayets.items()},
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="mucizat-i-kuraniye depo tutarlilik ve referans dogrulayicisi."
    )
    parser.add_argument("--json", action="store_true", help="Sonucu JSON formatinda yazdir.")
    parser.add_argument("--stats", action="store_true", help="Modul bazli atif istatistiklerini goster.")
    args = parser.parse_args(argv)

    result = run_validation()

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 1

    print(f"Taranan Markdown dosyasi: {result['markdown_files']}")
    print(f"Delil modulu sayisi: {result['doc_modules']}")
    print(f"Dogrulanan benzersiz Sure:Ayet atfi: {result['unique_ayets']}")
    print(f"Moduller genelinde toplam atif: {result['total_module_citations']}")

    if args.stats:
        print("\nModul Bazli Sure:Ayet Dagilimi:")
        for mod, count in result["module_counts"].items():
            print(f"  - {mod}: {count}")

    if result["errors"]:
        print(f"\nBASARISIZ ({len(result['errors'])} sorun):")
        for err in result["errors"]:
            print(f"  - {err}")
        return 1

    print("\nBASARILI: Tum dosyalar, baglantilar, basliklar ve ayet indeksleri dogrulandi.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
