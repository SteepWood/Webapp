#!/usr/bin/env python3
"""Clean and crop the owner-supplied photos into ready-to-install blog images.

- Removes the small generator badge (top-left) and the corner text mark on the staircase image
  by inpainting, then crops and downsizes (never upscales) to the final slot sizes.
- Strips all source metadata, then writes honest IPTC/XMP: DigitalSourceType trainedAlgorithmicMedia,
  caption "Illustrative image ...", creator SteepWood.
Output: images/ready/public/blog/{slug}/{slot}.jpg
Usage: python3 scripts/prepare_user_photos.py /path/to/attachments
"""
import sys, pathlib, subprocess, json
import numpy as np, cv2
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "images" / "source"
OUT = ROOT / "images" / "ready" / "public" / "blog"
SIZES = {"hero": (1600, 1000), "og": (1200, 630), "inline-01": (1200, 900),
         "inline-02": (1200, 900), "inline-wide": (1600, 1000)}
F = {
 "A": "ai-design-7710264784566288390.webp", "B": "ai-design-7710265366206939142.png",
 "C": "ai-design-7710265415268040756.png", "D": "ai-design-7710267979023351814.webp",
 "E": "ai-design-7710268418057928756.webp", "F": "ai-design-7710268867330752513.webp",
 "G": "ai-design-7710269146834960385.webp", "H": "ai-design-7710269726617927686.webp",
 "I": "ai-design-7710272835045982214.webp", "J": "ai-design-7710273185320534022.png",
 "K": "steepwood_alfresco_outdoor_timber_kitchen.webp", "L": "steepwood_architectural_staircase_joinery.webp",
 "M": "steepwood_architectural_wine_cellar_bar_joinery.webp", "O": "steepwood_contemporary_entryway_foyer_joinery.webp",
 "Q": "steepwood_kitchen_joinery_enhanced.webp",
}
# (slug, slot, letter, horizontal focus 0..1, vertical focus 0..1)
PLAN = [
 ("office-fitout-north-sydney", "hero", "B", .5, .5), ("office-fitout-north-sydney", "og", "B", .5, .7),
 ("outdoor-kitchen-newcastle", "hero", "K", .55, .5), ("outdoor-kitchen-newcastle", "og", "K", .6, .7),
 ("custom-kitchens-terrigal-erina", "hero", "Q", .55, .5), ("custom-kitchens-terrigal-erina", "og", "Q", .55, .7),
 ("bar-fitout-sydney", "hero", "I", .5, .5), ("bar-fitout-sydney", "og", "I", .55, .7),
 ("home-office-joinery-hills-district", "hero", "E", .4, .5), ("home-office-joinery-hills-district", "og", "E", .4, .7),
 ("home-office-joinery-hills-district", "inline-wide", "J", .5, .5),
 ("office-fitout-wollongong", "hero", "C", .45, .5), ("office-fitout-wollongong", "og", "C", .45, .7),
 ("cellar-door-fitout-hunter-valley", "hero", "M", .55, .5), ("cellar-door-fitout-hunter-valley", "og", "M", .6, .7),
 ("timber-slat-wall-sydney", "hero", "F", .5, .5), ("timber-slat-wall-sydney", "og", "F", .5, .7),
 ("timber-slat-wall-sydney", "inline-01", "G", .55, .5), ("timber-slat-wall-sydney", "inline-02", "O", .45, .5),
 ("timber-slat-wall-sydney", "inline-wide", "L", .6, .5),
 ("reception-desk-sydney", "hero", "A", .55, .5), ("reception-desk-sydney", "og", "A", .5, .7),
 ("reception-desk-sydney", "inline-01", "D", .55, .5),
 ("barber-shop-fitout-newcastle", "hero", "H", .5, .5), ("barber-shop-fitout-newcastle", "og", "H", .5, .7),
]

def clean(letter):
    im = np.array(Image.open(SRC / F[letter]).convert("RGB"))[:, :, ::-1].copy()
    h, w = im.shape[:2]
    mask = np.zeros((h, w), np.uint8)
    mask[int(h * .01):int(h * .075), int(w * .004):int(w * .042)] = 255      # generator badge
    if letter == "L":
        mask[int(h * .955):int(h * .99), int(w * .004):int(w * .10)] = 255   # corner text mark
    im = cv2.inpaint(im, mask, 9, cv2.INPAINT_TELEA)
    return Image.fromarray(im[:, :, ::-1])

def crop(img, tw, th, fx, fy):
    w, h = img.size
    r = tw / th
    if w / h > r:
        cw, ch = int(h * r), h
    else:
        cw, ch = w, int(w / r)
    x = int((w - cw) * fx); y = int((h - ch) * fy)
    out = img.crop((x, y, x + cw, y + ch))
    return out.resize((tw, th), Image.LANCZOS) if cw > tw else out

def save(img, path, budget):
    for q in (86, 82, 78, 74, 70, 66):
        img.save(path, "JPEG", quality=q, optimize=True, progressive=True)
        if path.stat().st_size <= budget:
            return q
    return q

def main():
    meta = json.loads((ROOT / "images" / "image-metadata.json").read_text()) if (ROOT / "images" / "image-metadata.json").exists() else []
    bykey = {(m["slug"], m["slot"]): m for m in meta}
    cache = {}
    for slug, slot, letter, fx, fy in PLAN:
        if letter not in cache:
            cache[letter] = clean(letter)
        tw, th = SIZES[slot]
        d = OUT / slug; d.mkdir(parents=True, exist_ok=True)
        p = d / f"{slot}.jpg"
        q = save(crop(cache[letter], tw, th, fx, fy), p, 400_000 if tw == 1600 else 250_000)
        m = bykey.get((slug, slot), {})
        alt = m.get("alt", ""); cap = m.get("caption", "Illustrative image from SteepWood.")
        subprocess.run(["exiftool", "-q", "-overwrite_original", "-all=",
            f"-XMP-iptcExt:DigitalSourceType=http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia",
            f"-XMP-dc:Description={cap}", f"-IPTC:Caption-Abstract={cap}", f"-XMP-dc:Title={alt}",
            "-XMP-dc:Creator=SteepWood", "-IPTC:By-line=SteepWood", "-XMP-photoshop:Credit=SteepWood (Pavit Pty Ltd t/as SteepWood)",
            "-XMP-dc:Rights=Copyright SteepWood. All rights reserved.", "-IPTC:CopyrightNotice=Copyright SteepWood. All rights reserved.",
            f"-XMP-iptcCore:Location={m.get('city','')}", "-XMP-photoshop:State=New South Wales", "-XMP-photoshop:Country=Australia",
            "-XMP-xmpRights:WebStatement=https://steepwood.com.au/", str(p)], check=True)
        print(f"{slug:40s} {slot:12s} {letter} q{q} {p.stat().st_size//1024} KB")

if __name__ == "__main__":
    main()
