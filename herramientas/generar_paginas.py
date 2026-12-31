"""
Convierte los PDF de menus/ en imágenes por página para menu.html (la portada abre de inmediato).

- Correrlo cada vez que se cambie un PDF: python herramientas/generar_paginas.py
- Después, cambiar "version" en index.html y en menu.html para que nadie vea el menú viejo.

@author Luis Abel Herrera Arrieta - Área de Tecnología e IA, PEYP
"""
import json, sys
from pathlib import Path
import pymupdf
from PIL import Image

MENUS = ['dia-es', 'dia-en', 'noche-es', 'noche-en', 'san-silvestre-es']
raiz = Path(__file__).resolve().parent.parent / 'menus'
for nombre in sys.argv[1:] or MENUS:
    carpeta = raiz / 'paginas' / nombre
    carpeta.mkdir(parents=True, exist_ok=True)
    for viejo in carpeta.glob('*.webp'):
        viejo.unlink()
    doc = pymupdf.open(raiz / f'{nombre}.pdf')
    total = 0
    for i, pagina in enumerate(doc, 1):
        p = pagina.get_pixmap(dpi=210 if nombre == 'san-silvestre-es' else 150)
        destino = carpeta / f'{i:02d}.webp'
        Image.frombytes('RGB', (p.width, p.height), p.samples).save(destino, 'WEBP', quality=78, method=4)
        total += destino.stat().st_size
    print(nombre, len(doc), 'páginas', (p.width, p.height), total // 1024, 'KB')
