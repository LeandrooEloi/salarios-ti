"""Gera o QR code que leva ao app publicado no Render.

Uso:  pip install "qrcode[pil]"
      python gerar_qrcode.py              (usa o link do app no Render)
      python gerar_qrcode.py OUTRO-LINK   (usa outro link)
"""
import sys

import qrcode

LINK_APP = "https://quanto-valem-suas-skills.onrender.com"

link = sys.argv[1] if len(sys.argv) > 1 else LINK_APP
img = qrcode.make(link, box_size=20, border=2)
img.save("qrcode_app.png")
print(f"QR code de {link} salvo em qrcode_app.png. É só colocar no slide!")
