"""Ghi ai_images/boxes.xml từ work/boxes_pass1.py và vẽ ảnh kiểm tra ra work/check/."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "work"))
from simkit.cvat import write_xml                      # noqa: E402
from boxes_pass1 import B                              # noqa: E402

AI = ROOT / "ai_images"
sizes = {p.name: Image.open(p).size for p in sorted(AI.glob("*.png"))}
assert set(sizes) == set(B), (set(sizes) ^ set(B))

found, n = {}, 0
for name, (w, h) in sizes.items():
    rows = []
    for label, x1, y1, x2, y2, occ, trunc in B[name]:
        x1, y1 = max(0, x1), max(0, y1)
        x2, y2 = min(w, x2), min(h, y2)
        assert x1 < x2 and y1 < y2, (name, label)
        rows.append({"label": label, "bounds": [x1, y1, x2, y2], "occluded": str(occ),
                     "attributes": {"truncated": "true" if trunc else "false", "source": "fixed"}})
    found[name] = rows; n += len(rows)
write_xml(AI / "boxes.xml", "Day17-ai-images", sizes, found)
print("boxes:", n, "images:", len(sizes))

COL = {"person": (255, 60, 60), "car": (60, 180, 255), "bus": (90, 255, 90)}
out = ROOT / "work/check"; out.mkdir(exist_ok=True)
for name, (w, h) in sizes.items():
    im = Image.open(AI / name).convert("RGB").resize((w * 2, h * 2), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for r in found[name]:
        x1, y1, x2, y2 = [v * 2 for v in r["bounds"]]
        c = COL[r["label"]]
        d.rectangle([x1, y1, x2 - 1, y2 - 1], outline=c, width=2)
        tag = r["label"] + ("*" if r["occluded"] == "1" else "")
        d.rectangle([x1, max(0, y1 - 13), x1 + 8 * len(tag), y1], fill=c)
        d.text((x1 + 2, max(0, y1 - 12)), tag, fill=(0, 0, 0))
    im.convert("RGB").save((out / name).with_suffix(".jpg"), quality=90)
print("check images ->", out)
