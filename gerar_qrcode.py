"""Gera o QR code que leva ao app publicado.

Uso:  pip install "qrcode[pil]"
      python gerar_qrcode.py https://SEU-APP.streamlit.app
"""
import sys

import qrcode

if len(sys.argv) != 2:
    sys.exit("Informe o link do app: python gerar_qrcode.py https://SEU-APP.streamlit.app")

img = qrcode.make(sys.argv[1], box_size=20, border=2)
img.save("qrcode_app.png")
print("QR code salvo em qrcode_app.png. É só colocar no slide!")
