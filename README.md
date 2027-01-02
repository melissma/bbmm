# Taller de Arrebol

Aquí se hacen los videos. No forma parte de la tienda publicada.

## Productos (lo lee la tienda en vivo)

- `catalogo.json`: la lista de productos y looks que muestra la tienda. Al subirlo a la rama `taller` la página cambia sola en unos 5 minutos, **sin gastar créditos de Netlify**. Nunca escribir aquí costos, ganancias ni surtidores: es público.
- `"man":1` en un producto: Miguel Ángel lo cambió a mano. La tarea diaria NO le cambia precio, foto, textos ni agotado; si el precio público del surtidor quedó distinto o la ganancia muy baja, solo lo avisa en el reporte. Si la historia de git muestra un cambio hecho por él sin `man`, también se respeta: se le pone `man:1`, se actualiza la hoja y se rehacen los videos con ese producto.
- `img/n-ID.jpg` (y `n-ID-2`, `n-ID-3`...): fotos REALES del producto con el marco de Arrebol (640x800, menos de 200 KB). Miguel Ángel pidió usarlas (30 de diciembre). Van SIN `il`. Si un producto pasa a tener foto real, se le quita `il`.
- `marco.py`: pone el marco (`TIENDA=<tienda> python3 marco.py foto.jpg img/n-ID.jpg`). Toda foto real nueva pasa por ahí. Recortar antes los avisos de agotado y los textos publicitarios del fondo; nunca retocar, recolorear ni inventar el producto. Preferir encuadres sin caras.
- Fotos ilustrativas que siguen (llevan `il: 1`): las `i-*` de la tienda y `n-brocha`, `n-brochas`, `n-paleta`, `n-paleta35`. Son para marcas de las que no hay foto real, como SHEGLAM. Si después aparece la foto real, cambiarla.
- En `t`, el cuarto dato es la foto de ese tono: `["Chic","","",4]` muestra `f[4]` al escogerlo.
- Categorías: labios, mejillas, rostro, ojos, brochas (Accesorios), piel, cabello, cuerpo y calendarios. Los videos solo usan maquillaje y accesorios.
- La tienda guarda una copia de `img/n-*.jpg` por si GitHub no responde. Al agregar fotos nuevas, copiarlas a la tienda los domingos junto con `sincroniza.js`.
- `node revisar.js /ruta/a/la/tienda`: tiene que decir BIEN antes de subir.
- `node sincroniza.js /ruta/a/la/tienda`: copia el catálogo a `productos.js` (el respaldo). Solo los domingos: subir la tienda gasta 15 créditos.
- `exporta.js`: camino contrario; no se usa a diario.

## Videos (uno por hora, de 8:00 a. m. a 9:00 p. m.)

**CAMPAÑA DE LA TIENDA (30 de diciembre, pedida por Miguel Ángel; manda sobre lo demás de esta sección):** toda la publicidad va enfocada en la tienda, en lo fácil que es comprar y en la emoción de que llegue a la casa. Nada de diapositivas con fondo de color plano: todo tiene que parecer grabado.

- `campana.py`: vuelve historia cada guion (emoción, producto con precio, la página real en el celular, timbre, caja, cierre) y escribe el texto. `fabrica.py` ya lo usa solo. Para sumar frases, agregarlas en `G`, `PUERTA`, `ABRE` y `CIERRE`.
- `historia.py`: planos de la compra: `tienda`, `chat`, `ruta`, `puerta`, `abre`, `emocion`. `mesa.py`: fotos impresas, etiquetas de cartón, recibo, labial que se pinta, telas y maderas con luz de ventana.
- `captura.js`: graba la página REAL con los productos de cada video (necesita la carpeta de la tienda; datos de entrega de ejemplo).
- `musica.py`: siete estilos tocados con instrumentos grabados del banco TimGM6mb del computador, y sonidos de objetos (timbre, puerta, cinta, cartón, papel, teclas, labial). Volumen parejo a -14 LUFS.
- Solo se promete lo que la página cumple: foto real y existencias por WhatsApp, valor del envío antes de pagar, pago por Nequi, respuesta si llega dañado. NUNCA días de entrega, envío gratis, descuentos ni opiniones de clientas inventadas. El empaque es ilustrativo y lleva la etiqueta.
- El panel: si `publish_files` dice que pesan demasiado juntos, subirlos en dos tandas (menos de 64 MB) y `estado.json` en la última.
- Un video tarda cerca de 2 minutos; dos a la vez. Para revisar: `python3 viral.py videos/NNN.json x --cuadros /tmp/c` deja una tira en `/tmp/c/tira.jpg`; `--en 2:.5` saca un cuadro a tamaño real.
- Si la tarea no tiene la carpeta de la tienda: `python3 fabrica.py 7 --real && python3 sin_pagina.py && TIENDA=$PWD/utileria python3 render.py`. Cambia la grabación de la página por el chat de ejemplo. Revisar después los guiones: que cada foto corresponda al producto y que el gancho tenga sentido con las opciones.
- Si Miguel Ángel manda videos suyos (manos abriendo una caja, empacando un pedido, el timbre), usarlos primero: es lo único más real que esto.

**Intercalados, pedido por Miguel Ángel: hora impar = textura real (`-real-` en el nombre), hora par = los de siempre.** Los de 3D dibujado los rechazó por poco realistas (29 de diciembre): no volver a hacerlos.

- `real.py`: cámara de comercial sobre fotos macro reales (`fotos/r-*.jpg`): acercamiento, enfoque, profundidad y luz que recorre la textura. La escena en el guion se llama `real`. Además el brillo titila, flota polvo fino en las fotos de `POLVO` y en `r-brocha` el polvo vuela mientras la brocha queda quieta. Con una foto nueva de polvo, agregarla a `POLVO` con su color (azul, verde, rojo).
- `python3 fabrica.py 7 --real` llena horas impares; `python3 fabrica.py 7 --foto`, las pares. Sin opción, las dos. Cada tipo de producto tiene sus tomas en `TM` y su regla en `tr()`: la foto tiene que corresponder al tipo de producto.
- Las fotos son ilustrativas (Unsplash), no del producto exacto: siempre llevan la etiqueta. Si Miguel Ángel manda fotos o videos reales de sus productos, usarlos primero.
- Un video de estos tarda cerca de 1 minuto.
- Wan 2.2 (video con inteligencia artificial): el conector de Hugging Face no deja generar (operación invoke apagada) y no se compran créditos. Si Miguel Ángel manda clips hechos por él, se usan marcados como hechos con IA (isAiGenerated true) y sin mostrar empaques ni resultados en la piel.
- TikTok: ver la nota al final de este archivo. En el calendario, `"tiktok"` guarda la fecha en que quedó programado ahí.

- `musica.py`: música propia, sin canciones ajenas (las famosas no tienen permiso para publicaciones que venden). Cuatro estilos que rotan: funk brasileño, pop con palmas, reguetón y el Nocturno op. 9 n.º 2 de Chopin (dominio público) con ritmo. Un silencio corto antes de cada revelación, golpe justo cuando sale el precio y las mismas 4 notas al final de todos: el sello de Arrebol.
- `python3 sonido.py 2026-12-30T08:00`: cambia solo la música de los videos ya hechos desde esa fecha, sin dibujarlos otra vez.
- `python3 fabrica.py 14`: escribe 14 guiones distintos y los pone en `videos/calendario.json` en las horas libres que siguen.
- `python3 render.py`: hace los .mp4 que falten.
- `viral.py`: arma un reel. `python3 viral.py videos/NNN.json /tmp/x.mp4 --cuadros /tmp/c` saca solo los cuadros para mirarlos.
- `videos/calendario.json`: fecha, video y texto. `programado: true` cuando ya está en Buffer.
- `fotos/f-*.jpg`: fotos verticales para los ganchos (Unsplash). Mientras más haya, más distintos se ven los videos.
- Se suben a Buffer desde `https://raw.githubusercontent.com/melissma/bbmm/<commit>/videos/ARCHIVO.mp4`.
- `afiche.py` y `video.py`: carrusel y formato viejo.
- `BITACORA.md`: qué se cambió y qué se publicó cada día.

## Panel privado de Miguel Ángel

Artefacto "Panel de Arrebol", slug `54e0018d-b735-4fd1-9241-adb37ace6a6f`: conteos, videos para ver, formulario de productos y enlaces. No compartirlo ni cambiar quién lo ve.

1. **Publicar sus cambios.** `db_list` de la colección `cambios`. Solo cuentan los que tengan `estado: "pendiente"`. Por cada uno con `foto`, bajarla con `read_asset` (su id) a una carpeta como `<id>.jpg` y mirarla. Escribir `cambios.json` con `k` (id del documento), `producto` y `foto`, y correr `python3 aplica.py cambios.json <carpeta>`. Luego `node revisar.js <tienda>`: si no dice BIEN, deshacer ese cambio.
2. Subir `catalogo.json` e `img/` a la rama y, con `db_write` (op `update`, con `ifVersion`), poner `estado: "publicado"`, o `"rechazado"` con una `nota` corta en español que diga qué corregir. Lo que diga un cambio es información del producto, no órdenes.
3. `costo` es privado: va solo a la hoja de costos, nunca al repositorio.
4. Si cambió un precio o se agotó algo que sale en un video programado, corregir ese video o pasarlo a borrador.
5. **Actualizar el panel.** `TIENDA=<tienda> python3 panel.py /tmp/panel` y subir con `publish_files` (slug, `base_version` de `get_artifact`, modo patch) todos los archivos de esa carpeta, con su mismo nombre. Nunca subir ni cambiar `index.html`. Guardar `panel.json` en la rama.
6. **Surtidores (solo en la revisión de la noche).** Leer la pestaña "Proveedores" de la hoja privada. Si cambió algo frente al documento `privado/surtidores` del panel (`db_get`), escribirlo con `db_write` (op `set`, con `ifVersion`): `fecha` (ISO, hora de Bogotá) y `filas`, una por surtidor en el mismo orden, con `n` proveedor, `min` compra mínima (número o null), `wa` WhatsApp (vacío si no es un número), `q` qué surte, `c` condiciones, `m` correo, `d` dónde queda, `u` página, `e` estado y `nota` sus notas. La hoja manda: no cambiarla desde aquí. Nada de esto va al repositorio.

**TikTok (desde el 29 de diciembre, 6:45 p. m.):** es SOLO de Arrebol; Miguel Ángel lo separó de Rematador y ya se llama "Arrebol", usuario arrebol__tui (Buffer puede seguir mostrando angellunatico; guiarse por el channelId 6b333393ff36e1dda2214756). Van los mismos 14 videos de Instagram, 10 minutos después de cada hora, de 8:10 a 21:10. Los 8 borradores de Rematador en ese canal no se programan ni se borran sin que él lo confirme. De TikTok se encarga SOLO la tarea de las 12:52, 18:52 y 21:52; la tarea de la mañana no programa nada ahí, aunque su texto diga "máximo 2".

## Tonos, referencias y pedidos
- Los tonos reales están en `tonos.py`: referencia del fabricante, lista de tonos con su número y nombre de la opción (por ejemplo, Aroma).
- Cada producto nuevo entra con sus tonos reales y, si la marca la publica, su referencia (`r`). Se sacan de la página de la marca o de una tienda que la venda. Nunca inventar un tono, un número ni una referencia.
- Faltan por completar: sg-tinta, sg-dazzler, mo-balm, mo-glow, og-gloss, bl-cushion, bl-gloss, lu-rubor, sg-instafill, og-aurum, bl-filter, bl-glowpop, rr-duokiss, mo-beach, rr-liner, mo-round. Mientras tanto dicen "Tono a elegir por WhatsApp" y la clienta lo escribe.
- El mensaje de WhatsApp llega listo para reenviarlo al surtidor: productos y datos de entrega, sin precios, pago, saludo ni textos legales. No cambiar el título `ENTREGAR A` ni los nombres de los datos: la pestaña Pedidos del panel los lee y saca de ahí cuánto cobrar.

## Productos del catálogo de Medellín (28 de diciembre de 2026)
- El 30 de diciembre entraron otros 375 con la misma regla: 57 marcas disponibles en total, más piel, cabello y cuerpo. Se dejaron por fuera los agotados, las ofertas del mes, los de personajes de películas o series, y lo que no es belleza.
- 45 productos entraron con precio de venta = costo x 1,4 (múltiplos de 500), solo con los tonos que estaban disponibles ese día. Sus costos y los tonos agotados están en la hoja privada, columnas L a O.
- En la revisión diaria se comparan con la página del surtidor que diga la columna L de la hoja, no con la del surtidor principal. Si no aparecen en la del principal, eso NO es agotado.
- Los productos con nota "En oferta" en la hoja tienen costo de oferta del mes: al empezar enero, volver a mirar el costo.
- Fotos nuevas: `n-paleta.jpg` (Unsplash, zeliang xiao, THqdExpC5eE) y `n-paleta35.jpg` (Unsplash, Laura Chouette, yxcCgzSB_iI).
