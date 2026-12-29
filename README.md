# Taller de Arrebol

Aquí se hacen los videos. No forma parte de la tienda publicada.

- `video.py`: hace un video vertical con los precios y fotos de la tienda. Uso: `TIENDA=/ruta/a/la/tienda python3 video.py videos/NNN.json videos/NNN.mp4`
- `videos/`: guion (`.json`) y video (`.mp4`) de cada publicación.
- `BITACORA.md`: qué se cambió y qué se publicó cada día.
- `revisar.js`: revisa `productos.js` antes de publicar. Uso: `node revisar.js /ruta/a/la/tienda`
- Los `.mp4` se suben a Buffer desde su dirección `raw.githubusercontent.com/melissma/bbmm/taller/videos/...`
- `afiche.py`: carrusel de Instagram de 3 imágenes. Uso: `python3 afiche.py videos/cNN.json videos/cNN`
- `viral.py`: reels por escenas (gancho, producto, tip, lista, elige, adivina, tonos, total, cierre). Mira el encabezado del archivo y los guiones 005 a 020.
- `fotos/`: fotos verticales de licencia libre (Unsplash) para los ganchos.
- `videos/calendario.json`: fecha y texto de cada video. `programado: true` cuando ya está en Buffer.
