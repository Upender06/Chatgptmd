import sys
from PIL import Image, ImageOps
with Image.open(sys.argv[1]) as src, Image.open(sys.argv[2]) as out:
    expected=ImageOps.exif_transpose(src).size
    out.load()
    if out.size != expected or out.format != "PNG":
        raise SystemExit(f"FAIL: expected PNG {expected}, got {out.format} {out.size}")
    print(f"PASS: PNG {out.width} x {out.height}; visual quality review still required.")
