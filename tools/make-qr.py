"""QR code that opens the home page (eliraz.co.il), for print: letters, business cards, the office door.
Writes assets/img/qr-eliraz.svg (sharp at any size) and assets/img/qr-eliraz.png (1200px).
Run once after changing the address:  pip install segno && python3 tools/make-qr.py"""
from pathlib import Path
import segno

ROOT = Path(__file__).resolve().parent.parent
URL = "https://eliraz.co.il/"
qr = segno.make(URL, error="m", micro=False)
qr.save(ROOT / "assets/img/qr-eliraz.svg", scale=10, border=2, dark="#111111", light="#ffffff", xmldecl=False, svgns=True)
qr.save(ROOT / "assets/img/qr-eliraz.png", scale=40, border=2, dark="#111111", light="#ffffff")
print("wrote assets/img/qr-eliraz.svg and .png for", URL)
