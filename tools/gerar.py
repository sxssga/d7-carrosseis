#!/usr/bin/env python3
"""Gera um carrossel D7 (JPG 1080x1350) a partir de um JSON de slides.

uso:  python3 tools/gerar.py exemplos/2026-12-07-bitcoin.json AAAA-MM-DD/slug
antes: (cd tools && npm install)   # baixa as fontes

JSON: {"slug": "...", "slides": [{"fundo": "g1|g2|g3", "extra": "<html>", "corpo": "<html>"}]}
  extra = elementos soltos atras do texto (palavra fantasma, chips)
  corpo = conteudo do slide; {{ic:nome}} insere um icone de tools/icones.json
"""
import json, re, subprocess, sys, pathlib
from PIL import Image

T = pathlib.Path(__file__).resolve().parent
F = T / "node_modules/@fontsource"
SG, JB = (F / "space-grotesk/files").as_uri(), (F / "jetbrains-mono/files").as_uri()
FONTS = "".join(
    f"@font-face{{font-family:SG;font-weight:{w};src:url('{SG}/space-grotesk-latin-{w}-normal.woff2')}}" for w in (400, 500, 700)
) + f"@font-face{{font-family:JB;font-weight:500;src:url('{JB}/jetbrains-mono-latin-500-normal.woff2')}}"
CSS = FONTS + (T / "d7.css").read_text(encoding="utf-8")
ICONES = json.loads((T / "icones.json").read_text(encoding="utf-8"))

def icone(m):
    return f'<div class="ic"><svg viewBox="0 0 24 24">{ICONES[m.group(1)]}</svg></div>'

def pagina(s, i, n):
    prog = "".join(f'<b class="{"on" if j <= i else ""}"></b>' for j in range(n))
    corpo = re.sub(r"\{\{ic:(\w+)\}\}", icone, s["corpo"])
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body><div class="bg {s["fundo"]}"></div>{s.get("extra","")}'
            f'<div class="frame"><div class="top"><div class="logo"><i>D7</i>D7 Foundation</div><div class="prog">{prog}</div>'
            f'<div class="n">{i+1:02d}/{n:02d}</div></div><div class="mid">{corpo}</div></div></body>')

def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
    n = len(spec["slides"]); feitos = []
    for i, s in enumerate(spec["slides"]):
        h, png, jpg = out / f"_{i}.html", out / f"_{i}.png", out / f"{i+1:02d}.jpg"
        h.write_text(pagina(s, i, n), encoding="utf-8")
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--window-size=1080,1350", "--virtual-time-budget=3000",
                        f"--screenshot={png}", h.as_uri()], check=True, capture_output=True)
        Image.open(png).convert("RGB").save(jpg, quality=95, subsampling=0, optimize=True)
        h.unlink(); png.unlink(); feitos.append(jpg)
    # folha de conferencia (nao vai para o Instagram)
    W, H = 540, 675; cols = 4; rows = -(-n // cols)
    folha = Image.new("RGB", (W * cols, H * rows), "#050608")
    for i, f in enumerate(feitos):
        folha.paste(Image.open(f).resize((W, H)), ((i % cols) * W, (i // cols) * H))
    folha.save(out / "_visao-geral.jpg", quality=88)
    print("\n".join(map(str, feitos)))

if __name__ == "__main__":
    main()
