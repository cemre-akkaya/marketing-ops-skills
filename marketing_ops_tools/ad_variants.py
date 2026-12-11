#!/usr/bin/env python3
"""ad-variants: turn one approved master image into 9:16, 4:5, and 1:1 ad files.

Naming convention: <MARKET>_<LANG>_<ROUTE>_<concept>_<format>_<version>.png
Example: US_EN_R2_craft-detail_916_v1.png

How each size is built (never stretches):
  * same aspect ratio as master -> resized only
  * master taller than target   -> cropped around the centre of the 9:16 safe band
                                   (14%..65% of height), keeping words inside safe zones
  * master wider than target    -> padded. For 9:16 the master is fitted inside the safe band
                                   (top 14% and bottom 35% left clear for Reels/Stories UI);
                                   padding uses the master's edge colour when uniform, else a
                                   blurred, darkened cover fill.

Every output also gets a review copy with safe-zone guides drawn on (`review/*_GUIDE.png`, never
for upload), a contact sheet, UI-zone sharp-edge collision metrics, and a human checklist.
Local files only; never uploads.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any

TARGETS = {"916": (1080, 1920), "45": (1080, 1350), "11": (1080, 1080)}
LABELS = {"916": "9:16", "45": "4:5", "11": "1:1"}
SAFE_TOP, SAFE_BOTTOM = 0.14, 0.35  # 9:16 Reels/Stories UI overlay zones

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageStat

    HAVE_PIL = True
except ImportError:  # pragma: no cover
    HAVE_PIL = False

CHECKLIST = [
    "Non-English markets: have a native writer rewrite idioms (not literal translation), then re-run with --language <CODE> on the localized master.",
    "Safe zones: on every 9:16 file, keep headlines, prices, and logos out of the orange UI zones shown on the _GUIDE image.",
    "Crop check: open each cropped file and confirm no word, price, or pack edge was clipped.",
    "Pad check: if text on a padded 9:16 reads under ~40 px on 1080px width, build a native 9:16 layout.",
    "Policy check: run final copy through ad-policy-check before upload.",
    "Landing page & stock: verify the destination URL resolves and the featured SKU passes stock-cover checks.",
    "Ad naming: use the output filename stem as the ad name so weekly read-outs group cleanly by route and concept.",
]


def format_filename(
    market: str, language: str, route: str, concept: str, fmt: str, version: str, ext: str = ".png"
) -> str:
    return f"{market}_{language}_{route}_{concept}_{fmt}_{version}{ext}"


def validate_name_parts(
    market: str, language: str, route: str, concept: str, version: str
) -> list[str]:
    errors: list[str] = []
    if not re.fullmatch(r"[A-Z]{2}", market):
        errors.append("market must be a 2-letter ISO code (e.g. US, UK, AE)")
    if not re.fullmatch(r"[A-Z]{2}", language):
        errors.append("language must be a 2-letter code (e.g. EN, AR, DE)")
    if not re.fullmatch(r"R[1-9]", route):
        errors.append("route must look like R1..R9")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", concept):
        errors.append("concept must be lowercase words joined by hyphens (e.g. craft-detail)")
    if not re.fullmatch(r"v\d+", version):
        errors.append("version must look like v1, v2")
    return errors


def edge_colour(im: Image.Image) -> tuple[tuple[int, int, int], bool]:
    """Median colour of a 12px border, and whether the border is uniform enough to pad with."""
    w, h = im.size
    b = min(12, max(1, min(w, h) // 4))
    strips = [
        im.crop((0, 0, w, b)),
        im.crop((0, h - b, w, h)),
        im.crop((0, 0, b, h)),
        im.crop((w - b, 0, w, h)),
    ]
    stats = [ImageStat.Stat(s.convert("RGB")) for s in strips]
    med = tuple(int(sum(s.median[i] for s in stats) / 4) for i in range(3))
    spread = max(max(s.stddev) for s in stats)
    return med, spread < 12


def make_background(im: Image.Image, size: tuple[int, int], bg: str) -> Image.Image:
    if bg.startswith("#"):
        return Image.new("RGB", size, bg)
    col, plain = edge_colour(im)
    if bg == "auto" and plain:
        return Image.new("RGB", size, col)
    w_out, h_out = size
    scale = max(w_out / im.width, h_out / im.height)
    cov = im.resize((int(im.width * scale) + 1, int(im.height * scale) + 1), Image.LANCZOS)
    left, top = (cov.width - w_out) // 2, (cov.height - h_out) // 2
    cov = cov.crop((left, top, left + w_out, top + h_out)).filter(ImageFilter.GaussianBlur(40))
    return Image.blend(cov, Image.new("RGB", size, (0, 0, 0)), 0.35)


def make_variant(
    im: Image.Image,
    fmt: str,
    mode: str = "auto",
    bg: str = "auto",
    focus: float | None = None,
) -> tuple[Image.Image, str, tuple[int, int, int, int]]:
    w_out, h_out = TARGETS[fmt]
    tr, mr = w_out / h_out, im.width / im.height
    if abs(tr - mr) < 0.01:
        return im.resize((w_out, h_out), Image.LANCZOS), "resized", (0, 0, w_out, h_out)
    taller = mr < tr
    if mode == "crop" or (mode == "auto" and taller):
        scale = max(w_out / im.width, h_out / im.height)
        resized = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        cy = (focus if focus is not None else (SAFE_TOP + (1 - SAFE_BOTTOM)) / 2) * resized.height
        top = int(min(max(cy - h_out / 2, 0), resized.height - h_out))
        left = (resized.width - w_out) // 2
        return (
            resized.crop((left, top, left + w_out, top + h_out)),
            "cropped",
            (-left, -top, resized.width - left, resized.height - top),
        )
    canvas = make_background(im, (w_out, h_out), bg)
    if fmt == "916":
        box_top, box_h = int(h_out * SAFE_TOP), int(h_out * (1 - SAFE_TOP - SAFE_BOTTOM))
    else:
        box_top, box_h = 0, h_out
    scale = min(w_out / im.width, box_h / im.height)
    resized = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x, y = (w_out - resized.width) // 2, box_top + (box_h - resized.height) // 2
    canvas.paste(resized, (x, y))
    how = "padded into safe band" if fmt == "916" else "padded"
    return canvas, how, (x, y, x + resized.width, y + resized.height)


def draw_guide(img: Image.Image, fmt: str, rect: tuple[int, int, int, int]) -> Image.Image:
    base = img.convert("RGBA")
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w_out, h_out = base.size
    if fmt == "916":
        draw.rectangle((0, 0, w_out, int(h_out * SAFE_TOP)), fill=(232, 125, 64, 110))
        draw.rectangle((0, int(h_out * (1 - SAFE_BOTTOM)), w_out, h_out), fill=(232, 125, 64, 110))
        draw.text((16, 12), "UI ZONE (top 14%): keep text out", fill=(255, 255, 255, 255))
        draw.text(
            (16, int(h_out * (1 - SAFE_BOTTOM)) + 12),
            "UI ZONE (bottom 35%): captions, CTA, buttons cover this",
            fill=(255, 255, 255, 255),
        )
    draw.rectangle(rect, outline=(26, 58, 58, 255), width=4)
    return Image.alpha_composite(base, overlay).convert("RGB")


def ui_zone_detail(img: Image.Image, fmt: str) -> tuple[float, float] | None:
    """Share of sharp-edge pixels inside the 9:16 UI overlay zones."""
    if fmt != "916":
        return None
    w_out, h_out = img.size
    edges = img.convert("L").filter(ImageFilter.FIND_EDGES)

    def share(box: tuple[int, int, int, int]) -> float:
        hist = edges.crop(box).histogram()
        return sum(hist[61:]) / max(sum(hist), 1)

    return (
        round(share((0, 0, w_out, int(h_out * SAFE_TOP))), 3),
        round(share((0, int(h_out * (1 - SAFE_BOTTOM)), w_out, h_out)), 3),
    )


def lost_share(fmt: str, rect: tuple[int, int, int, int]) -> float:
    """Share of the master cut off by a crop."""
    w_out, h_out = TARGETS[fmt]
    cw, ch = rect[2] - rect[0], rect[3] - rect[1]
    vis = max(min(rect[2], w_out) - max(rect[0], 0), 0) * max(
        min(rect[3], h_out) - max(rect[1], 0), 0
    )
    return 1 - vis / (cw * ch) if cw * ch else 0.0


def generate_variants(
    master: Path,
    out_dir: Path,
    *,
    market: str,
    language: str,
    route: str,
    concept: str,
    version: str = "v1",
    mode: str = "auto",
    bg: str = "auto",
    focus: float | None = None,
) -> dict[str, Any]:
    if not HAVE_PIL:
        raise RuntimeError("Pillow is required: pip install Pillow")
    errs = validate_name_parts(market, language, route, concept, version)
    if errs:
        raise ValueError("; ".join(errs))

    (out_dir / "review").mkdir(parents=True, exist_ok=True)
    im = Image.open(master).convert("RGB")
    rows: list[dict[str, Any]] = []

    for fmt in TARGETS:
        img, how, rect = make_variant(im, fmt, mode=mode, bg=bg, focus=focus)
        fn = out_dir / format_filename(market, language, route, concept, fmt, version, ".png")
        img.save(fn, optimize=True)
        guide_fn = out_dir / "review" / format_filename(
            market, language, route, concept, fmt, version, "_GUIDE.png"
        )
        draw_guide(img, fmt, rect).save(guide_fn)
        rows.append(
            {
                "format": LABELS[fmt],
                "file": fn.name,
                "how": how,
                "in_ui_zone": ui_zone_detail(img, fmt),
                "cropped_off": round(lost_share(fmt, rect), 3) if how == "cropped" else 0.0,
            }
        )

    thumbs = [Image.open(out_dir / r["file"]) for r in rows]
    th = 640
    scaled = [t.resize((int(t.width * th / t.height), th)) for t in thumbs]
    sheet = Image.new("RGB", (sum(t.width for t in scaled) + 40 * (len(scaled) + 1), th + 80), (247, 243, 236))
    x = 40
    draw = ImageDraw.Draw(sheet)
    for t, r in zip(scaled, rows):
        sheet.paste(t, (x, 40))
        draw.text((x, 12), f"{r['format']}  {r['how']}", fill=(26, 58, 58))
        x += t.width + 40
    sheet.save(out_dir / "review" / f"{market}_{language}_{route}_{concept}_{version}_CONTACT.png")

    stamp = dt.date.today().isoformat()
    lines = [
        f"# Ad variants: {concept} ({market} {language} {route} {version}), {stamp}",
        "",
        f"**Master:** `{master.name}` {im.width}x{im.height} · **mode:** {mode}. Local files only.",
        "",
        "| Format | File | How it was made | Detail in 9:16 UI zones (top / bottom) | Master cropped off |",
        "|---|---|---|---|---|",
    ]
    for r in rows:
        z = r["in_ui_zone"]
        if isinstance(z, tuple):
            zs = f"{z[0]:.1%} / {z[1]:.1%}" + (" [!] move captions" if max(z) > 0.015 else "")
        else:
            zs = "-"
        c = r["cropped_off"]
        cs = f"{c:.0%}" + (" [!]" if c > 0.05 else "")
        lines.append(f"| {r['format']} | `{r['file']}` | {r['how']} | {zs} | {cs} |")
    lines += ["", "## Human checklist", ""] + [f"- [ ] {item}" for item in CHECKLIST]
    (out_dir / "README.md").write_text("\n".join(lines) + "\n")
    manifest = {"master": str(master), "size": list(im.size), "rows": rows}
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description="Generate 9:16, 4:5, and 1:1 ad variants with safe-zone guides.")
    ap.add_argument("--master", required=True)
    ap.add_argument("--market", required=True, type=str.upper)
    ap.add_argument("--language", required=True, type=str.upper)
    ap.add_argument("--route", required=True, type=str.upper)
    ap.add_argument("--concept", required=True, type=str.lower)
    ap.add_argument("--version", default="v1", type=str.lower)
    ap.add_argument("--mode", default="auto", choices=["auto", "crop", "pad"])
    ap.add_argument("--bg", default="auto")
    ap.add_argument("--focus", type=float)
    ap.add_argument("--out")
    a = ap.parse_args(argv)

    master = Path(a.master).expanduser().resolve()
    if not master.exists():
        sys.exit(f"master not found: {master}")
    stamp = dt.date.today().isoformat()
    out = Path(a.out) if a.out else Path("out") / f"{stamp}_{a.market}_{a.language}_{a.route}_{a.concept}_{a.version}"
    manifest = generate_variants(
        master,
        out,
        market=a.market,
        language=a.language,
        route=a.route,
        concept=a.concept,
        version=a.version,
        mode=a.mode,
        bg=a.bg,
        focus=a.focus,
    )
    print(f"wrote {out}")
    for r in manifest["rows"]:
        print(f"  {r['format']} {r['file']} ({r['how']}) ui={r['in_ui_zone']} cropped={r['cropped_off']}")


if __name__ == "__main__":
    main()
