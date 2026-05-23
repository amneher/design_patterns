#!/usr/bin/env python3
"""Scaffold a design pattern implementation for selected languages."""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"
VALID_CATEGORIES = {"behavioral", "creational", "structural"}
VALID_LANGUAGES = {"python", "rust"}


def to_pascal_case(value: str) -> str:
    return "".join(part.capitalize() for part in value.split("_") if part)


def to_title(value: str) -> str:
    return " ".join(part.capitalize() for part in value.split("_") if part)


def render(template_text: str, values: dict[str, str]) -> str:
    content = template_text
    for key, value in values.items():
        content = content.replace(f"{{{{{key}}}}}", value)
    return content


def ensure_file(path: Path, content: str, force: bool) -> None:
    if path.exists() and not force:
        raise FileExistsError(f"refusing to overwrite existing file: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def touch_init(path: Path) -> None:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")


def scaffold_python(category: str, pattern: str, values: dict[str, str], force: bool) -> None:
    pattern_root = ROOT / category / pattern
    impl_path = pattern_root / "python" / f"{pattern}.py"
    init_category = ROOT / category / "__init__.py"
    init_pattern = pattern_root / "__init__.py"
    init_language = pattern_root / "python" / "__init__.py"
    test_path = ROOT / "tests" / category / f"test_{pattern}.py"
    tests_init = ROOT / "tests" / "__init__.py"
    tests_category_init = ROOT / "tests" / category / "__init__.py"

    impl_template = (TEMPLATES / "python" / "pattern.py.tmpl").read_text(encoding="utf-8")
    test_template = (TEMPLATES / "python" / "test_pattern.py.tmpl").read_text(encoding="utf-8")

    ensure_file(impl_path, render(impl_template, values), force)

    class_name = f"{values['CLASS_NAME']}Example"
    export_line = (
        f'from .{pattern} import {class_name} as {class_name}\n__all__ = ["{class_name}"]\n'
    )
    ensure_file(init_language, export_line, force)

    touch_init(init_category)
    touch_init(init_pattern)
    touch_init(tests_init)
    touch_init(tests_category_init)
    ensure_file(test_path, render(test_template, values), force)


def scaffold_rust(category: str, pattern: str, values: dict[str, str], force: bool) -> None:
    pattern_root = ROOT / category / pattern / "rust"
    cargo_tmpl = (TEMPLATES / "rust" / "Cargo.toml.tmpl").read_text(encoding="utf-8")
    lib_tmpl = (TEMPLATES / "rust" / "lib.rs.tmpl").read_text(encoding="utf-8")
    main_tmpl = (TEMPLATES / "rust" / "main.rs.tmpl").read_text(encoding="utf-8")

    ensure_file(pattern_root / "Cargo.toml", render(cargo_tmpl, values), force)
    ensure_file(pattern_root / "src" / "lib.rs", render(lib_tmpl, values), force)
    ensure_file(pattern_root / "src" / "main.rs", render(main_tmpl, values), force)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scaffold a pattern")
    parser.add_argument("--category", required=True, choices=sorted(VALID_CATEGORIES))
    parser.add_argument("--pattern", required=True)
    parser.add_argument(
        "--languages",
        default="python,rust",
        help="Comma-separated list: python,rust",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    category = args.category.strip().lower()
    pattern = args.pattern.strip().lower().replace("-", "_")
    languages = [item.strip().lower() for item in args.languages.split(",") if item.strip()]

    if category not in VALID_CATEGORIES:
        raise ValueError(f"invalid category: {category}")
    invalid_langs = [lang for lang in languages if lang not in VALID_LANGUAGES]
    if invalid_langs:
        raise ValueError(f"invalid languages: {', '.join(invalid_langs)}")

    values = {
        "CATEGORY": category,
        "PATTERN_SNAKE": pattern,
        "PATTERN_KEBAB": pattern.replace("_", "-"),
        "PATTERN_TITLE": to_title(pattern),
        "CLASS_NAME": to_pascal_case(pattern),
    }

    if "python" in languages:
        scaffold_python(category, pattern, values, force=args.force)
    if "rust" in languages:
        scaffold_rust(category, pattern, values, force=args.force)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
