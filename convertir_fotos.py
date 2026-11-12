# Convierte /in/* a WebP de 1200 px de ancho máx., orientación corregida y sin metadatos.
import os, sys
from PIL import Image, ImageOps
ANCHO = 1200
for f in sorted(os.listdir('/in')):
    base = os.path.splitext(f)[0].lower()
    im = ImageOps.exif_transpose(Image.open(os.path.join('/in', f)))
    # Transparencia -> fondo blanco (los PNG recortados traen basura en la zona transparente)
    if im.mode in ('RGBA', 'LA') or 'transparency' in im.info:
        im = im.convert('RGBA'); fondo = Image.new('RGB', im.size, 'white'); fondo.paste(im, mask=im.getchannel('A')); im = fondo
    else:
        im = im.convert('RGB')
    if im.width > ANCHO:
        im = im.resize((ANCHO, round(im.height * ANCHO / im.width)), Image.LANCZOS)
    out = os.path.join('/out', base + '.webp')
    im.save(out, 'WEBP', quality=80, method=6)
    print(f'{f:32} {os.path.getsize(os.path.join("/in", f))//1024:6} KB -> {base}.webp {im.width}x{im.height} {os.path.getsize(out)//1024} KB')
