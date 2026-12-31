# Sereno Licores
Tienda de licores a domicilio en Medellín. Solo mayores de 18 años. Sin conexión a redes sociales.
- `catalogo.json`: lo que muestra la tienda (precio `p`, agotado `"ag":1`, oculto `"off":1`). Al subirlo a la rama `licores` la página cambia sola en unos minutos.
- `productos.js`: respaldo del mismo catálogo. Se genera igual que catalogo.json.
- `taller/video.py`: hace los videos verticales desde `taller/guiones/*.json`. Los dos avisos legales van en todos los cuadros.
- **Este repositorio es público: nunca escribir costos, ganancias ni surtidores.**
- Reglas: sin personas en los videos, sin invitar a tomar en exceso, sin reseñas ni descuentos inventados, siempre los avisos de la Ley 124 de 1994 y la Ley 30 de 1986.
## Fotos (Unsplash, licencia libre, código de cada foto)
whisky-hielo bmtSB0q10FA, whisky-cubo _AqEYlX0e9o, whisky-marmol TSkUCyCuVH4, ron-copa hopjk8Iq6wk, whisky-tallado UqUgkS_4rvE, gin-lima nQMdkTVrnlk, limon lgSbiibLxhM, tonica JhWDWwMAt_U, anis MYLElrR1w7I, copas 6QPxdU3wzTo, vino-ola MXMs8q2OjeA, vino-chorro IhOamKjNWwI (vino-chorro-oscuro es la misma, oscurecida), cerveza-espuma NfjfNQV47OU, cerveza-macro vsx22PmcrgU, cerveza-vaso Qy2KMPRV3X4, espumoso uxvVbyD-nzo (recortada sin la marca), coctel 7hHRTw_-1SY, hielo oKC6s0f_IkM.
Letras Bitter y DM Sans, licencia libre OFL.
## Panel
`panel/index.html` es la página del panel privado (sus datos no están aquí). `taller/publica.py` pasa los cambios del panel a `catalogo.json`.
En el panel, `cambiado` igual a `2026-12-29T20:00:00Z` es la carga inicial: no cuenta como un cambio hecho por Miguel Ángel.
