#!/usr/bin/env python3
"""
Generate all 81 Anycons Bright Patch SVGs, render 512x512 RGBA PNG drawables,
generate Blueprint/Nova/ADW XML resources (appfilter.xml, drawable.xml, icon_pack.xml),
and build docs/patch_preview_sheet.png.

Usage:
  # Full generation (creates svg/*.svg, renders PNGs, writes XMLs & preview sheet):
  python3 tools/generate_icons.py

  # CI / rebuild mode (re-renders existing svg/*.svg -> res/drawable-nodpi/*.png only):
  python3 tools/generate_icons.py --render-only
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from io import BytesIO
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

import numpy as np
import resvg_py
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
SVG_DIR = REPO_ROOT / "svg"
RES_DIR = REPO_ROOT / "app" / "src" / "main" / "res"
ASSETS_DIR = REPO_ROOT / "app" / "src" / "main" / "assets"
DRAWABLE_DIR = RES_DIR / "drawable-nodpi"
DOCS_DIR = REPO_ROOT / "docs"
MANIFEST_JSON = REPO_ROOT / "tools" / "apps_manifest.json"

FONT_CANDIDATES = [
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
]


def existing_font_files() -> list[str]:
    return [f for f in FONT_CANDIDATES if os.path.exists(f)]


def load_pil_font(size: int) -> Any:
    for fp in existing_font_files():
        try:
            return ImageFont.truetype(fp, size=size)
        except Exception:
            continue
    return ImageFont.load_default()


def render_svg_to_png(svg_str: str, out_png: Path, size: int = 512) -> None:
    png_bytes = resvg_py.svg_to_bytes(
        svg_string=svg_str,
        width=size,
        height=size,
        font_files=existing_font_files() or None,
    )
    out_png.parent.mkdir(parents=True, exist_ok=True)
    out_png.write_bytes(png_bytes)


def wrap_bright_svg(bg_hex: str, inner_markup: str) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">\n'
        f'  <circle cx="256" cy="256" r="240" fill="{bg_hex}"/>\n'
        f'  {inner_markup.strip()}\n'
        '</svg>\n'
    )


def build_mono_vector_svg(raw_svg: str, bg_hex: str, target_px: float) -> str:
    """
    Convert an official Android 13+ monochrome VectorDrawable SVG into a standalone
    Anycons Bright 512x512 SVG: white-filled shape with uniform ~16px charcoal outer outline
    (via paint-order='stroke fill'), centered & scaled cleanly to target_px inside r=240.
    """
    vb_m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', raw_svg)
    vw = float(vb_m.group(1)) if vb_m else 108.0
    vh = float(vb_m.group(2)) if vb_m else 108.0

    # Extract inner elements after opening <svg ...> and before </svg>
    inner = re.sub(r"^<svg[^>]*>", "", raw_svg).strip()
    inner = re.sub(r"</svg>$", "", inner).strip()

    # Force opaque black fill on probe render to compute exact alpha bounding box
    probe_inner = re.sub(r'fill="[^"]*"', 'fill="#000000"', inner)
    probe_inner = re.sub(r'fill-opacity="[^"]*"', 'fill-opacity="1.0"', probe_inner)
    probe_svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" width="256" height="256">{probe_inner}</svg>'
    probe_png = resvg_py.svg_to_bytes(svg_string=probe_svg, width=256, height=256)
    alpha = np.asarray(Image.open(BytesIO(probe_png)).convert("RGBA"))[:, :, 3]
    ys, xs = np.where(alpha > 20)
    if len(xs) == 0:
        bx1, by1, bx2, by2 = 0.0, 0.0, vw, vh
    else:
        bx1 = float(xs.min()) / 256.0 * vw
        bx2 = float(xs.max() + 1) / 256.0 * vw
        by1 = float(ys.min()) / 256.0 * vh
        by2 = float(ys.max() + 1) / 256.0 * vh

    bw = max(bx2 - bx1, 1e-3)
    bh = max(by2 - by1, 1e-3)
    bcx = (bx1 + bx2) * 0.5
    bcy = (by1 + by2) * 0.5
    scale = target_px / max(bw, bh)
    sw = round(32.0 / scale, 3)  # paint-order="stroke fill" -> half visible outside = ~16px charcoal border

    styled = re.sub(r'fill="[^"]*"', 'fill="#FFFFFF"', inner)
    styled = re.sub(r'fill-opacity="[^"]*"', 'fill-opacity="1"', styled)
    styled = re.sub(r'stroke="[^"]*"', 'stroke="#1A1D24"', styled)
    styled = re.sub(r'stroke-opacity="[^"]*"', 'stroke-opacity="1"', styled)
    styled = re.sub(r'stroke-width="[^"]*"', f'stroke-width="{sw}"', styled)
    styled = styled.replace("<path ", '<path paint-order="stroke fill" ')

    tx = round(256.0 - bcx * scale, 3)
    ty = round(256.0 - bcy * scale, 3)
    group = f'<g transform="translate({tx} {ty}) scale({scale:.5f})">{styled}</g>'
    return wrap_bright_svg(bg_hex, group)


def write_android_xmls(apps: list[dict[str, Any]]) -> None:
    (RES_DIR / "xml").mkdir(parents=True, exist_ok=True)
    (RES_DIR / "values").mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. appfilter.xml (both res/xml/ and assets/ for universal launcher support)
    af_lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        "<resources>",
        "    <!-- Anycons Bright Patch for Niagara Launcher (81 apps) -->",
        "",
    ]
    for a in apps:
        comment = a["display_name"].replace("--", "-")
        comp = f"ComponentInfo{{{a['packageName']}/{a['activityName']}}}"
        af_lines.append(f"    <!-- {xml_escape(comment)} -->")
        af_lines.append(
            f'    <item\n'
            f'        component="{xml_escape(comp)}"\n'
            f'        drawable="{xml_escape(a["drawable"])}" />'
        )
    af_lines.extend(["", "</resources>", ""])
    af_text = "\n".join(af_lines)
    (RES_DIR / "xml" / "appfilter.xml").write_text(af_text, encoding="utf-8")
    (ASSETS_DIR / "appfilter.xml").write_text(af_text, encoding="utf-8")

    # 2. drawable.xml (categorized icon browser for Niagara icon picker)
    dups = [a for a in apps if a["category"] == "duplicate_template"]
    others = [a for a in apps if a["category"] != "duplicate_template"]
    dr_lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        "<resources>",
        "    <version>1</version>",
        f'    <category title="重复模板修复 ({len(dups)})" />',
    ]
    for a in dups:
        dr_lines.append(f'    <item drawable="{xml_escape(a["drawable"])}" />')
    dr_lines.append(f'    <category title="独苗与增补修复 ({len(others)})" />')
    for a in others:
        dr_lines.append(f'    <item drawable="{xml_escape(a["drawable"])}" />')
    dr_lines.extend(["</resources>", ""])
    dr_text = "\n".join(dr_lines)
    (RES_DIR / "xml" / "drawable.xml").write_text(dr_text, encoding="utf-8")
    (ASSETS_DIR / "drawable.xml").write_text(dr_text, encoding="utf-8")

    # 3. values/icon_pack.xml (standard Blueprint/CandyBar string-arrays)
    ip_lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        "<resources>",
        '    <string-array name="icon_pack" translatable="false">',
    ]
    for a in apps:
        ip_lines.append(f'        <item>{xml_escape(a["drawable"])}</item>')
    ip_lines.append("    </string-array>")
    ip_lines.append('    <string-array name="all_icons" translatable="false">')
    for a in apps:
        ip_lines.append(f'        <item>{xml_escape(a["drawable"])}</item>')
    ip_lines.extend(["    </string-array>", "</resources>", ""])
    (RES_DIR / "values" / "icon_pack.xml").write_text("\n".join(ip_lines), encoding="utf-8")
    print(f"[XML] Wrote appfilter.xml, drawable.xml (res/xml + assets), and values/icon_pack.xml ({len(apps)} items).")


def build_preview_sheet(apps: list[dict[str, Any]], orig_meta: dict[str, dict[str, Any]]) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    cols = 6
    rows = math.ceil(len(apps) / cols)
    card_w = 270
    card_h = 186
    pad = 14
    margin = 24
    header_h = 84
    cw = margin * 2 + cols * card_w + (cols - 1) * pad
    ch = margin * 2 + header_h + rows * card_h + (rows - 1) * pad

    sheet = Image.new("RGB", (cw, ch), (22, 24, 29))
    draw = ImageDraw.Draw(sheet)
    f_title = load_pil_font(28)
    f_sub = load_pil_font(15)
    f_name = load_pil_font(15)
    f_small = load_pil_font(11)

    draw.text((margin, margin), "Anycons Bright Patch — 81 枚增补图标新旧对比总览", fill=(245, 247, 250), font=f_title)
    draw.text(
        (margin, margin + 42),
        "每卡从左到右：旧版 Niagara 通用图标  |  官方原 App 图标  →  新版 Anycons Bright 专属补丁图标 (512×512)",
        fill=(165, 175, 190),
        font=f_sub,
    )

    for idx, a in enumerate(apps):
        r_i, c_i = divmod(idx, cols)
        x = margin + c_i * (card_w + pad)
        y = margin + header_h + r_i * (card_h + pad)
        border = (78, 92, 118) if a["category"] == "duplicate_template" else (82, 146, 112)
        draw.rounded_rectangle([x, y, x + card_w, y + card_h], radius=12, fill=(32, 36, 44), outline=border, width=2)

        badge = f"#{idx + 1:02d} {'模板' if a['category'] == 'duplicate_template' else '独苗'}"
        badge_col = (232, 108, 108) if a["category"] == "duplicate_template" else (104, 198, 132)
        draw.text((x + 10, y + 7), badge, fill=badge_col, font=f_small)
        draw.text((x + 68, y + 7), a["display_name"][:14], fill=(242, 244, 248), font=f_name)

        # Left stacked: Old Niagara icon (52x52) + Original logo (52x52)
        meta = orig_meta.get(a["packageName"], {})
        old_p = meta.get("old_icon_path", "")
        orig_p = meta.get("orig_icon_path", "")

        def paste_thumb(path_s: str, px: int, py: int, sz: int) -> None:
            if path_s and os.path.exists(path_s):
                im = Image.open(path_s).convert("RGBA").resize((sz, sz), Image.Resampling.LANCZOS)
                bg = Image.new("RGBA", (sz, sz), (42, 46, 56, 255))
                bg = Image.alpha_composite(bg, im).convert("RGB")
                sheet.paste(bg, (px, py))
            else:
                draw.rounded_rectangle([px, py, px + sz, py + sz], radius=8, outline=(85, 92, 108), width=1)
                draw.text((px + 12, py + 18), "—", fill=(120, 128, 140), font=f_small)

        paste_thumb(old_p, x + 14, y + 36, 54)
        paste_thumb(orig_p, x + 14, y + 98, 54)
        draw.text((x + 78, y + 80), "→", fill=(180, 192, 210), font=f_title)

        # Right large: New Anycons Bright 512px PNG rendered to 118x118 over dark card
        new_p = DRAWABLE_DIR / f"{a['drawable']}.png"
        new_im = Image.open(new_p).convert("RGBA").resize((118, 118), Image.Resampling.LANCZOS)
        card_bg = Image.new("RGBA", (118, 118), (32, 36, 44, 255))
        card_bg = Image.alpha_composite(card_bg, new_im).convert("RGB")
        sheet.paste(card_bg, (x + 126, y + 34))

        draw.text((x + 12, y + 162), f"{a['drawable']}  ({a['packageName'][:22]})", fill=(140, 152, 170), font=f_small)

    out_p = DOCS_DIR / "patch_preview_sheet.png"
    sheet.save(out_p)
    print(f"[PREVIEW] Saved comparison sheet: {out_p} ({sheet.size[0]}x{sheet.size[1]})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate and render Anycons Bright Patch SVGs & Android XMLs.")
    parser.add_argument("--render-only", action="store_true", help="Re-render existing svg/*.svg into res/drawable-nodpi/*.png.")
    parser.add_argument("--work-dir", default="", help="Optional directory containing target_apps_81.json and orig_icons/vectors.json.")
    args = parser.parse_args()

    SVG_DIR.mkdir(parents=True, exist_ok=True)
    DRAWABLE_DIR.mkdir(parents=True, exist_ok=True)

    if args.render_only:
        svg_files = sorted(SVG_DIR.glob("*.svg"))
        if not svg_files:
            raise RuntimeError(f"No SVGs found in {SVG_DIR}")
        for sf in svg_files:
            render_svg_to_png(sf.read_text(encoding="utf-8"), DRAWABLE_DIR / f"{sf.stem}.png", size=512)
        print(f"[RENDER-ONLY] Rendered {len(svg_files)} SVGs -> {DRAWABLE_DIR}")
        return 0

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from icon_catalog import BESPOKE_ICONS, MONO_VECTOR_SPEC

    work_dir = Path(args.work_dir) if args.work_dir else None
    orig_meta: dict[str, dict[str, Any]] = {}
    if work_dir and (work_dir / "target_apps_81.json").exists():
        raw_targets = json.loads((work_dir / "target_apps_81.json").read_text(encoding="utf-8"))
        apps = [
            {
                "display_name": t["display_name"],
                "packageName": t["packageName"],
                "activityName": t["activityName"],
                "drawable": t["drawable"],
                "category": t["category"],
            }
            for t in raw_targets
        ]
        orig_meta = {t["packageName"]: t for t in raw_targets}
        MANIFEST_JSON.write_text(json.dumps(apps, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        apps = json.loads(MANIFEST_JSON.read_text(encoding="utf-8"))

    vectors_path = (work_dir / "orig_icons" / "vectors.json") if work_dir else None
    vectors_map = json.loads(vectors_path.read_text(encoding="utf-8")) if (vectors_path and vectors_path.exists()) else {}

    # Generate all 81 app icons
    for a in apps:
        dr = a["drawable"]
        pkg = a["packageName"]
        if dr in MONO_VECTOR_SPEC:
            bg_hex, target_px = MONO_VECTOR_SPEC[dr]
            vec_entry = vectors_map.get(pkg, {})
            raw_svg = vec_entry.get("svg_mono") or vec_entry.get("svg_fg")
            if raw_svg:
                svg_str = build_mono_vector_svg(raw_svg, bg_hex, target_px)
            elif (SVG_DIR / f"{dr}.svg").exists():
                svg_str = (SVG_DIR / f"{dr}.svg").read_text(encoding="utf-8")
            else:
                raise RuntimeError(f"Missing extracted monochrome vector for {dr} ({pkg})")
        elif dr in BESPOKE_ICONS:
            bg_hex, body = BESPOKE_ICONS[dr]
            svg_str = wrap_bright_svg(bg_hex, body)
        else:
            raise RuntimeError(f"No icon design registered for drawable={dr} ({a['display_name']} / {pkg})")

        (SVG_DIR / f"{dr}.svg").write_text(svg_str, encoding="utf-8")
        render_svg_to_png(svg_str, DRAWABLE_DIR / f"{dr}.png", size=512)

    # Generate pack logo ic_pack_logo
    logo_bg, logo_body = BESPOKE_ICONS["ic_pack_logo"]
    logo_svg = wrap_bright_svg(logo_bg, logo_body)
    (SVG_DIR / "ic_pack_logo.svg").write_text(logo_svg, encoding="utf-8")
    render_svg_to_png(logo_svg, DRAWABLE_DIR / "ic_pack_logo.png", size=512)

    print(f"[ICONS] Generated & rendered {len(apps)} app icons + ic_pack_logo (512x512 RGBA).")
    write_android_xmls(apps)
    build_preview_sheet(apps, orig_meta)
    return 0


if __name__ == "__main__":
    sys.exit(main())
