# Taller de Arrebol

Aquí se hacen los videos. No forma parte de la tienda publicada.

## Productos (lo lee la tienda en vivo)

- `catalogo.json`: la lista de productos y looks que muestra la tienda. Al subirlo a la rama `taller` la página cambia sola en unos 5 minutos, **sin gastar créditos de Netlify**. Nunca escribir aquí costos, ganancias ni surtidores: es público.
- `"man":1` en un producto: Miguel Ángel lo cambió a mano. La tarea diaria NO le cambia precio, foto, textos ni agotado; si el precio público del surtidor quedó distinto o la ganancia muy baja, solo lo avisa en el reporte. Si la historia de git muestra un cambio hecho por él sin `man`, también se respeta: se le pone `man:1`, se actualiza la hoja y se rehacen los videos con ese producto.
- `img/n-*.jpg`: fotos de productos nuevos (640x800, menos de 200 KB, licencia libre). Las `i-*` viejas viven en la tienda. Todas llevan `il: 1`.
- `node revisar.js /ruta/a/la/tienda`: tiene que decir BIEN antes de subir.
- `node sincroniza.js /ruta/a/la/tienda`: copia el catálogo a `productos.js` (el respaldo). Solo los domingos: subir la tienda gasta 15 créditos.
- `exporta.js`: camino contrario; no se usa a diario.

## Videos (uno por hora, de 8:00 a. m. a 9:00 p. m.)

**Intercalados, pedido por Miguel Ángel: hora impar = 3D (`-3d-` en el nombre), hora par = con fotos.**

- `tres.py`: motor 3D propio. Envases genéricos sin marca (labial, gloss, pestañina, compacto, frasco, lápiz, brocha, tarro) y escenas (agua, podio, orbita, ciudad con metrocable, trazo, duelo). `python3 tres.py` hace una hoja de prueba en /tmp/3d.jpg. Usa numba.
- `python3 fabrica.py 7 --3d` llena horas impares; `python3 fabrica.py 7 --foto`, las pares. Sin opción, las dos.
- Un video 3D tarda entre 2 y 10 minutos: correr `render.py` en segundo plano.

- `python3 fabrica.py 14`: escribe 14 guiones distintos y los pone en `videos/calendario.json` en las horas libres que siguen.
- `python3 render.py`: hace los .mp4 que falten.
- `viral.py`: arma un reel. `python3 viral.py videos/NNN.json /tmp/x.mp4 --cuadros /tmp/c` saca solo los cuadros para mirarlos.
- `videos/calendario.json`: fecha, video y texto. `programado: true` cuando ya está en Buffer.
- `fotos/f-*.jpg`: fotos verticales para los ganchos (Unsplash). Mientras más haya, más distintos se ven los videos.
- Se suben a Buffer desde `https://raw.githubusercontent.com/melissma/bbmm/<commit>/videos/ARCHIVO.mp4`.
- `afiche.py` y `video.py`: carrusel y formato viejo.
- `BITACORA.md`: qué se cambió y qué se publicó cada día.
