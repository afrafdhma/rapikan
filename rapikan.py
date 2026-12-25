#!/usr/bin/env python3
"""rapikan - perapi folder unduhan berdasarkan jenis file dengan dry-run & undo."""

import argparse
import json
import os
import shutil
from typing import Dict, List, Optional

CATEGORIES: Dict[str, List[str]] = {
    "Gambar": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"],
    "Dokumen": [".pdf", ".doc", ".docx", ".txt", ".md", ".xls", ".xlsx", ".csv", ".ppt", ".pptx"],
    "Video": [".mp4", ".mkv", ".avi", ".mov", ".webm"],
    "Audio": [".mp3", ".wav", ".flac", ".ogg", ".m4a"],
    "Arsip": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Kode": [".py", ".js", ".ts", ".go", ".rs", ".java", ".c", ".cpp", ".html", ".css", ".json"],
}

LOG_FILENAME = ".rapikan_log.json"


def categorize(filename: str) -> str:
    ext = os.path.splitext(filename)[1].lower()
    for category, exts in CATEGORIES.items():
        if ext in exts:
            return category
    return "Lainnya"


def _unique_dest(dest_path: str) -> str:
    if not os.path.exists(dest_path):
        return dest_path
    base, ext = os.path.splitext(dest_path)
    counter = 1
    while os.path.exists(f"{base}_{counter}{ext}"):
        counter += 1
    return f"{base}_{counter}{ext}"


def organize_folder(folder: str, dry_run: bool = False) -> List[Dict[str, str]]:
    """Mengelompokkan file di folder ke subfolder kategori."""
    moves: List[Dict[str, str]] = []
    for name in sorted(os.listdir(folder)):
        if name == LOG_FILENAME or name.startswith("."):
            continue
        src = os.path.join(folder, name)
        if not os.path.isfile(src):
            continue
        cat = categorize(name)
        target_dir = os.path.join(folder, cat)
        dst = _unique_dest(os.path.join(target_dir, name))
        moves.append({"src": src, "dst": dst, "category": cat})
        if not dry_run:
            os.makedirs(target_dir, exist_ok=True)
            shutil.move(src, dst)

    if not dry_run and moves:
        log_path = os.path.join(folder, LOG_FILENAME)
        with open(log_path, "w", encoding="utf-8") as f:
            json.dump(moves, f, indent=2, ensure_ascii=False)
    return moves


def undo_last(folder: str) -> List[Dict[str, str]]:
    """Mengembalikan perpindahan terakhir berdasarkan log."""
    log_path = os.path.join(folder, LOG_FILENAME)
    if not os.path.exists(log_path):
        return []
    with open(log_path, "r", encoding="utf-8") as f:
        moves = json.load(f)

    reverted: List[Dict[str, str]] = []
    for item in reversed(moves):
        src, dst = item["src"], item["dst"]
        if os.path.exists(dst):
            os.makedirs(os.path.dirname(src), exist_ok=True)
            shutil.move(dst, src)
            reverted.append(item)
            parent = os.path.dirname(dst)
            if os.path.isdir(parent) and not os.listdir(parent):
                os.rmdir(parent)

    os.remove(log_path)
    return reverted


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Perapi folder berdasarkan jenis file.")
    parser.add_argument("folder", help="Path folder yang akan dirapikan")
    parser.add_argument("--dry-run", action="store_true", help="Simulasi tanpa memindahkan file")
    parser.add_argument("--undo", action="store_true", help="Batalkan perapian terakhir")
    args = parser.parse_args(argv)

    if args.undo:
        reverted = undo_last(args.folder)
        print(f"Undo selesai: {len(reverted)} file dikembalikan.")
        return 0

    moves = organize_folder(args.folder, dry_run=args.dry_run)
    prefix = "[DRY-RUN] " if args.dry_run else ""
    for m in moves:
        print(f"{prefix}{os.path.basename(m['src'])} -> {m['category']}/")
    print(f"Total: {len(moves)} file.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
