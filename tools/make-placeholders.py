"""
Build the ThemeForest download package with placeholder images.

The demo images may only be used in the live preview, so this script copies the
template and replaces every raster image (PNG, JPG, WebP, GIF, ICO) with a neutral
placeholder of the SAME width x height, file name and format. Layouts do not change.
The originals in assets/img are never touched: everything is written to dist/.

Output:
    dist/Kidora-package/
    ├─ Kidora/          the template (placeholder images)
    └─ Documentation/   the documentation (placeholder images)
    dist/Kidora-package.zip

Left out of the package: .git, CLAUDE.md, PROJECT_CONTEXT.md, tools/, dist/,
.gitignore and OS files (.DS_Store, Thumbs.db, desktop.ini).
SVG files (logo, shapes, waves) and favicon.ico are original artwork, not AI images,
so they are copied as they are.

Usage (Python 3.8+ with Pillow:  pip install Pillow):
    python tools/make-placeholders.py
"""

import re
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
PACKAGE = DIST / "Kidora-package"

# Never shipped
EXCLUDE_NAMES = {
    ".git", ".gitignore", ".gitattributes", ".vscode", ".claude", ".idea",
    "CLAUDE.md", "PROJECT_CONTEXT.md", "tools", "dist",
    ".DS_Store", "Thumbs.db", "desktop.ini",
}
RASTER = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico"}
KEEP = {"favicon.ico"}  # original artwork (drawn from favicon.svg): shipped as it is

FILL = (226, 232, 240)  # light grey (#e2e8f0)
TEXT = (100, 116, 139)  # slate grey for the "W x H" label
SEE_THROUGH = 90        # alpha for images that had transparency (overlays stay see-through)


def ignore(directory, names):
    """shutil.copytree filter: skip excluded files and folders."""
    return [n for n in names if n in EXCLUDE_NAMES]


def label_font(size):
    """Default Pillow font at the wanted size (Pillow >= 10.1), else the small bitmap font."""
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def css_backgrounds(root: Path) -> set:
    """File names of images used as CSS backgrounds (page text sits on top of them)."""
    names = set()
    for css in (root / "assets" / "css").glob("*.css"):
        for url in re.findall(r"url\(\s*['\"]?([^'\")]+)", css.read_text(encoding="utf-8", errors="ignore")):
            names.add(Path(url).name.lower())
    return names


def placeholder(src: Path, label: bool = True) -> None:
    """Overwrite src (a copy inside dist/) with a placeholder of the same size and format."""
    with Image.open(src) as original:
        width, height = original.size
        fmt = original.format
        # only images with really transparent pixels count (many opaque PNGs carry an alpha channel)
        rgba = original.convert("RGBA")
        has_alpha = rgba.getextrema()[3][0] < 255
        ico_sizes = sorted(set(original.info.get("sizes", {(width, height)}))) if fmt == "ICO" else None

    mode = "RGBA" if has_alpha or fmt == "ICO" else "RGB"
    if mode == "RGB":
        background = FILL
    else:
        background = FILL + ((SEE_THROUGH,) if has_alpha else (255,))
    img = Image.new(mode, (width, height), background)

    # "1200 x 800" in the middle of solid placeholders (photos), when there is room.
    # Not on see-through images or CSS backgrounds: the label would sit behind page text.
    if label and not has_alpha and width >= 60 and height >= 24:
        draw = ImageDraw.Draw(img)
        font = label_font(max(10, min(64, min(width, height) // 6)))
        text = f"{width} x {height}"
        box = draw.textbbox((0, 0), text, font=font)
        if box[2] - box[0] < width - 8:
            pos = ((width - (box[2] - box[0])) / 2 - box[0], (height - (box[3] - box[1])) / 2 - box[1])
            draw.text(pos, text, font=font, fill=TEXT + ((255,) if mode == "RGBA" else ()))

    if fmt == "JPEG":
        img.save(src, "JPEG", quality=85, optimize=True)
    elif fmt == "WEBP":
        img.save(src, "WEBP", quality=85)
    elif fmt == "ICO":
        img.save(src, "ICO", sizes=ico_sizes)
    elif fmt == "GIF":
        img.convert("P").save(src, "GIF")
    else:
        img.save(src, "PNG", optimize=True)


def check(src_root: Path, out_root: Path) -> int:
    """Self-check: every raster image has the same size and format as its original."""
    count = 0
    for out in out_root.rglob("*"):
        if out.suffix.lower() not in RASTER or out.name in KEEP:
            continue
        original = src_root / out.relative_to(out_root)
        with Image.open(original) as a, Image.open(out) as b:
            assert a.size == b.size and a.format == b.format, f"mismatch: {out}"
        count += 1
    return count


def main() -> int:
    if PACKAGE.exists():
        shutil.rmtree(PACKAGE)
    template_out = PACKAGE / "Kidora"
    docs_out = PACKAGE / "Documentation"

    # 1. Copy: the template without its documentation folder, and the documentation on its own
    shutil.copytree(ROOT, template_out, ignore=lambda d, n: ignore(d, n) + (["documentation"] if Path(d) == ROOT else []))
    shutil.copytree(ROOT / "documentation", docs_out, ignore=ignore)

    # 2. Replace every raster image with a placeholder
    no_label = css_backgrounds(ROOT)
    for folder in (template_out, docs_out):
        for path in folder.rglob("*"):
            if path.suffix.lower() in RASTER and path.name not in KEEP:
                placeholder(path, label=path.name.lower() not in no_label)

    # 3. Self-check, then zip
    images = check(ROOT, template_out) + check(ROOT / "documentation", docs_out)
    leftovers = [p for p in PACKAGE.rglob("*") if p.name in EXCLUDE_NAMES]
    assert not leftovers, f"excluded files found in the package: {leftovers}"

    zip_path = shutil.make_archive(str(PACKAGE), "zip", root_dir=DIST, base_dir=PACKAGE.name)
    size = Path(zip_path).stat().st_size
    print(f"{images} images replaced with placeholders (same size, name and format).")
    print(f"Package: {PACKAGE}")
    print(f"Zip:     {zip_path} ({size / 1024 / 1024:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
