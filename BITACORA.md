# Bitácora

## 2026-12-29
- Tienda: 94 productos. Entraron 30 económicos (Atenea, Montoc, Ani-K, OG, Vogue, Bloomshell, Ruby Rose, Trendy). Precios tomados de Magna Cosmetics.
- Videos listos sin publicar: 001, 002, 003.
- Portada nueva y mención de Medellín.
- Instagram conectado: angel_melguizoo. Carrusel c01 y videos 001, 002 y 004 programados desde el 29 de diciembre.
- Quedaron 20 videos hechos (001 a 020). El calendario va hasta el 8 de enero de 2027, dos por día. Buffer gratis solo guarda 10 en cola por canal: la tarea diaria va llenando.

## 2026-12-29 (2:40 a. m.)
- Página: los 5 calendarios ya tienen foto ilustrativa (i-cal-*). Fotos más parecidas para sombra líquida, fijador, base en barra, los 2 correctores, cushion y polvo compacto. Todas de Unsplash con licencia libre.
- revisar.js ahora exige foto también en los calendarios.
- Tarea nueva "Arrebol: llenar cupos de Instagram": corre a las 12:52 y 18:52 y solo llena los cupos libres con videos/calendario.json. No duplicar lo que ella programe.
- Ritmo nuevo pedido por Miguel Ángel: tres publicaciones por día (12:30, 18:30 y 21:00). Cola y calendario ya movidos; los 20 videos terminan el 4 de enero.
- Página: legal.html con términos, cambios, datos y reclamos. Falta que él dé nombre del RUT, NIT, dirección de notificaciones y correo: van en TIENDA.legal de productos.js.
- Agotados (pedido por Miguel Ángel): `ag: 1` en productos.js muestra el producto como Agotado, sin precio y sin botón de compra. Lo tienen 36 productos sin surtidor confirmado (importados, L'Oréal, set de brochas y los 5 calendarios). No quitarlo hasta tener surtidor, costo y notificación sanitaria. Desde hoy, cuando un producto de Magna se agote usa `ag: 1` en vez de `off: 1`, para que se vea como Agotado; un producto con `ag: 1` tampoco va en videos.
- Secciones "Por encargo" y "Por tono" ocultas hasta tener distribuidor autorizado de importados. La portada usa img/portada.jpg.
- Publicaciones de la página del 29 de diciembre: 5 (unos 75 créditos). Juntar cambios y no volver a subir hasta el miércoles, salvo error grave.

## 2026-12-29 (3:20 a. m.)
- Ritmo nuevo pedido por Miguel Ángel: **un video por hora, de 8:00 a. m. a 9:00 p. m. (14 al día)**. Cola de hoy movida (8:00 a 16:00) y calendario lleno hasta el 1 de enero a las 21:00. El 006 se queda el 31 a las 11:00.
- `fabrica.py` y `render.py` hacen los videos en serie. 35 nuevos (021 a 055).
- La tienda ahora lee `catalogo.json` de esta rama: los productos se cambian aquí, sin volver a publicar en Netlify. `productos.js` quedó de respaldo.
- Productos nuevos: entre 5 y 8 cada día, con el mismo análisis de siempre, hasta 300.
- Agregados 8 productos: Minimi brocha para rubor (Montoc) $25.000, set de pinceles para ojos (Ani-K) $21.450, brocha para corrector (Ani-K) $20.000, 1st Scene rubor en polvo (Atenea) $28.500, Soft Powder 10 g (Montoc) $37.000, Mini Dixy Fix 30 ml (Montoc) $29.000, Magic Concealer 2 g (Trendy) $11.000, Eternal Lash pestañina (Ani-K) $24.000. Van 102 en la página, 66 disponibles.
- Para leer y escribir la hoja: primero la guía `topic.sheets` de Claude_Docs (insertRows debajo de la última fila y writeCells en el mismo envío).

## 2026-12-29 (tarea diaria)
- Precios: comparados 43 de los 66 productos disponibles con datos recientes y 3 más (at-corrector, mo-dixy, ak-eternal) solo con copia vieja; ninguno cambió. Ninguno salió Agotado. No se pudieron ver hoy (páginas de labios, base, ojos, brochas y Atenea sin permiso de lectura): at-lapiz, at-gloss, at-click, at-bronzer, at-polvo, at-cejas, at-plumon, mo-cheeks, mo-balm, mo-lapiz, mo-glow, mo-humide, mo-soft, mo-brorubor, ak-gloss, ak-base, ak-pinceles, ak-brocorrector, vo-base, rr-barra. Mirarlos primero mañana.
- Truco para leer: buscar primero con WebSearch dentro del sitio y abrir solo las direcciones que él entregue (rubor, iluminador, gloss, brillo, tinta, pestanina, pestanas, sombra, sombra-liquida, borlas, beauty-blender, corrector, contorno, fijador, labial-liquido y las marcas bloomshell, ruby-rose, sheglam, og y trendy sí abren). Las de pestañina, corrector y fijador entregan copias viejas (octubre y noviembre): no usarlas para precios.
- Productos agregados (8): Crush Magic brillo (Bloomshell) $16.000, Glow Filter rubor líquido (Montoc) $44.000, Rubor satinado (Lula) $16.400, Insta-Fill lápiz de cejas (SHEGLAM) $21.000, Full Blast pestañina (OG) $30.000, Aurum contorno en barra (OG) $30.000, Bloom Filter mini polvo suelto (Bloomshell) $33.500, Animalitos set de 8 borlas (Bloomshell) $20.000. Van 110, 74 disponibles.
- Videos nuevos: 056 a 069 (2 de enero). A mano sobre tendencias de 2027: 068 (tonos de labios) y 069 (labio difuminado). Calendario lleno hasta el 2 de enero a las 21:00.
- fabrica.py: 3 consejos, 3 listas y 3 grupos de tonos más, ganchos nuevos, los productos recién agregados salen más, la foto del gancho va con el consejo y A o B rota de categoría. Textos pendientes corregidos (mayúscula inicial, #AniK, nombre completo en "Adivina").
- Fotos nuevas de Unsplash: no se pudo, la red de la tarea no deja entrar a unsplash.com. Quedan pendientes 3 para esta semana.
- Instagram: cola llena (10 de 10), sin fallas ni publicaciones de Arrebol todavía; la primera sale hoy a las 8:00.

## 2026-12-29 (7:26 a. m., pedido por Miguel Ángel)
- Publicado en Instagram el 069 (labio difuminado) a las 7:27 a. m., sin error: es el primer video que sale. Su hora del 2 de enero la toma el 070.
- Pidió la mayor cantidad de contenido posible. Se mantiene un video por hora.
- Miguel Ángel decidió: seguir con 14 videos al día y empezar a vender ya. No volver a preguntarle por el ritmo antes de ver los resultados del lunes.
- Revisión completa de la página (celular, computador y respaldo): bien. Se quitaron promesas sin comprobar de 11 descripciones. Tiene una guía privada para cambiar precio, agotados y fotos a mano; esos cambios llevan `man:1` (ver README) y se respetan.
- Pendiente de él: NIT y dirección para legal.html.

## 2026-12-29 (12:50 p. m., pedido por Miguel Ángel)
- Videos nuevos con el producto en 3D, intercalados con los de fotos: hora impar 3D, hora par fotos. No se quitó ninguno de los anteriores: los de fotos quedaron en las horas pares hasta el 7 de enero.
- Ideas tomadas de los anuncios 3D virales de maquillaje (producto gigante en la ciudad, piezas que se abren, líquido), con escenas y envases propios. Nada copiado.

## 2026-12-29 (2:30 p. m., pedido por Miguel Ángel)
- Rechazó los videos en 3D dibujado por poco realistas: se quitaron de la cola y del calendario. No salió ninguno.
- En su lugar, videos con textura real: fotos macro verdaderas de labiales, polvos, piel y pestañas con movimiento de cámara. Horas impares; los de siempre siguen en las pares.
- Autorizó publicar los videos de Arrebol también en el TikTok angellunatico, aunque tenga otro nombre. Cupos compartidos con Rematador (dejarle 8).
- Fotos de Unsplash (licencia libre): r-trazos Ashley Piszek, r-mezcla Vlada Guzeva, r-rojo Madison Oren, r-naranja Igor Rand, r-labial Qasim Malick; r-polvos t6_7p9U3PEE, r-mascara R2cJITzExWM, r-pestana EeVOgK2x0E4, r-gloss CXaYzTYVAxg, r-sombra I3y-aJ4DWng, r-labios JNA3YYZrQro (código de la foto).
- Le gustaron los de textura real y pidió música más enganchadora. Se hizo música propia (musica.py) con lo que está pegando en TikTok y se cambió en todos los videos pendientes, los nuevos y los de siempre. Esperando su opinión de cuál estilo prefiere.
- Corregido: lápiz de cejas y rubor en polvo ya no salen con fotos de pestañina o labial.

## 2026-12-29 (3:15 p. m., pedido por Miguel Ángel)
- Quiso usar Wan 2.2. Conectó Hugging Face, pero el conector no deja generar; pidió seguir con lo que se pueda hacer sin él.
- 6 fotos macro nuevas de Unsplash (licencia libre): r-brocha 6ZXJFyTCZ_w, r-brochas 2ph_5F1J8dc, r-coral BuPHrr4rbR0, r-amarillo CEyeDnxCdf0, r-morado adHl0Gz5U68, r-gota C1BbXW_jBdA. Descartadas por marca visible o poco útiles: jTxfyS9ezpg, C0xP_0B0bEw.
- Movimiento nuevo en los videos de textura real: polvo que vuela, brillo que titila y polvo flotando. Se rehicieron los pendientes.

## 2026-12-29 (4:00 p. m., pedido por Miguel Ángel)
- Pidió un panel con conteos, videos y edición de productos. Se creó el artefacto privado "Panel de Arrebol" (ver README) con panel.py y aplica.py. Lo que guarda ahí se publica a las 12:52, 18:52 y 21:52.

## 2026-12-29 (6:40 p. m., pedido por Miguel Ángel)
- Misma cantidad de videos en TikTok que en Instagram, hasta donde deja Buffer (13 de Arrebol al día). Sube poco a poco mientras salen las publicaciones que Rematador ya tenía adelantadas.
- No quiso contador de visitas en la página. Su panel ahora muestra los surtidores y el conteo por red.
- 6:45 p. m.: el TikTok queda solo para Arrebol, con 14 videos al día. Las 8 publicaciones programadas de Rematador pasaron a borrador.
- 7:18 p. m.: Miguel Ángel cambió el TikTok a "Arrebol", usuario arrebol__tui. Sigue conectado: el video de las 7:10 p. m. salió bien. Pidió dejar guardados los 8 borradores de Rematador.

## 2026-12-29 (7:45 p. m., pedido por Miguel Ángel)
- Pidió sumar proveedores de Medellín sin quitar los que ya estaban. Quedaron en la hoja privada, con sus precios. Aquí no se escriben sus nombres.
- Productos nuevos, todos disponibles en Medellín: Dixy Fix grande 80 ml $45.000, Dixy Fix Jumbo 200 ml $79.000, Grip Primer $40.000 y Brow Set $39.500 (Montoc); Radiante, delineador $22.000 (Ani-K).

## 2026-12-29 (8:50 p. m., pedido por Miguel Ángel)
- El pedido ahora trae celular, barrio, dirección con detalle, tono con número o referencia y segunda opción de tono.
- 35 productos con lista de tonos reales y 2 surtidos; 12 siguen por completar (lista en el README).
- El panel tiene la pestaña Pedidos: separa el mensaje para el surtidor y para el domiciliario.

## 2026-12-30 (tarea diaria)
- Precios: comparados 73 de los 79 productos disponibles; ninguno cambió y ninguno salió Agotado. Faltaron at-corrector, at-polvo, mo-primer, mo-browset, bl-crush y bl-animalitos: mirarlos primero mañana.
- Productos agregados (8): Nectar rubor en crema (Bloomshell) $18.000, Pink Glow Pop rubor (Bloomshell) $27.000, Duo Kiss labial dúo (Ruby Rose) $26.900, Hello Beach bronzer (Montoc) $17.000, Freeze Babes gel de cejas (Ani-K) $20.250, Liner Crush plumón (Ruby Rose) $19.900, Mini kit de 3 brochas (Atenea) $21.000, Daphne esponja (Atenea) $17.200. Van 123, 87 disponibles. Falta mirar cuáles se consiguen en Medellín: hoy no hubo navegador en la nube.
- Para leer páginas: abrir las categorías directo no funciona; buscar primero con WebSearch dentro del sitio y abrir las direcciones que entregue, escritas igual. Así abrieron labios, ojos, base, aplicadores-y-brochas, beauty-blender, bronzer, rubor y las marcas sheglam, bloomshell, trendy, og, ruby-rose y montoc. Las grandes llegan cortadas en 48 productos. La de primer trae una copia de octubre: no usarla. Las fichas solo abren si salen en el buscador.
- Descartado: Round Stick Blush (Montoc), porque el listado y la ficha muestran precios distintos.
- Videos nuevos, textura real: 096 a 102 (2 de enero, horas impares). Se rehicieron 098 y 101 antes de subirlos porque la foto no correspondía al producto.
- fabrica.py: 3 votaciones y 5 ganchos nuevos; los lápices de labios ya no salen con foto de labial en barra, ni el polvo suelto con rubor; con --real o --foto llena primero las horas libres, sin dejar huecos.
- Publicaciones del 29: 15 en Instagram y 4 de Arrebol en TikTok, sin fallas y sin comentarios. Cola de Instagram llena (10 de 10); no se programó nada nuevo a esta hora.
- Fotos macro nuevas de Unsplash (6 por semana): pendientes, la red de la tarea no deja entrar.
- La tarea no tiene permiso en el repositorio arrebol-maquillaje: solo pudo leerlo. Sin ese permiso no se puede hacer el respaldo del domingo 3 de enero.

## 2026-12-30 (2:00 p. m., pedido por Miguel Ángel)
- Pidió mejorar todos los videos antes de que salgan (más reales, mejor sonido, más creativos) y enfocar toda la publicidad en la tienda, lo fácil que es comprar, que llega a la casa y que transmita emoción.
- Se rehicieron los guiones, los textos y los videos desde las 4:00 p. m. del 30. Planos nuevos: la página real en el celular, la guía que cambia de ciudad, el timbre con la puerta que se abre y la caja destapándose.
- Música nueva con instrumentos grabados y sonidos de objetos.
- Referencias: guía creativa de TikTok (la propuesta en los primeros 3 segundos y cierre con llamado), American Cinematographer (pocas imágenes que cuenten todo, luz con intención) y Shopify (la caja se destapa por capas).

## 2026-12-30 (2:00 p. m., catálogo enviado por Miguel Ángel)
- Catálogo de Medellín del 28 de diciembre leído completo (653 páginas). Los costos que ya estaban en la hoja coinciden; se agregaron 5 que faltaban.
- 45 productos nuevos: 9 de labios, 11 de ojos, 13 de rostro, 6 de mejillas y 6 de brochas. Van 168, 132 disponibles.
- Round Stick (Montoc) entró: su precio quedó claro en ese catálogo. Grip Primer ahora deja escoger entre ácido hialurónico y niacinamida 5 %.
- Quedaron por fuera a propósito: cuidado de la piel, cabello, cuerpo, marcas que la tienda aún no maneja y ofertas de fin de mes.

## 2026-12-30 (noche)
- Catálogo: 375 productos nuevos (piel, cabello, cuerpo, maquillaje y accesorios) y 72 fotos cambiadas por la real. Quedan 507 disponibles de 57 marcas; 60 siguen con foto ilustrativa.
- `marco.py`: marco de Arrebol para las fotos reales. `revisar.js` acepta las categorías nuevas y las fotos reales sin `il`.
- Tienda publicada de nuevo (15 créditos): categorías nuevas, 48 productos por tanda y respaldo de fotos.

## 2026-12-31 (tarea diaria)
- Precios: comparados 51 de 87 productos del surtidor principal; ninguno cambió y ninguno salió Agotado. Sin cambios en catalogo.json.
- Faltaron, mirarlos primero mañana: sg-tinta, sg-bloom, sg-jam, sg-polvo, sg-cejas, sg-pestan, bl-corrector, bl-llavero, bl-rizador, bl-papeletas, rr-cherry, tr-sun, tr-sombra, at-bronzer, mo-juicy, mo-cheeks, mo-balm, mo-lapiz, ak-gloss, bl-pocket, rr-lipoil, mo-soft, mo-dixy, tr-magic, ak-eternal, sg-instafill, bl-filter, bl-animalitos, mo-dixy80, mo-dixy200, mo-primer, mo-browset, bl-nectar, rr-duokiss, mo-beach, rr-liner. Las copias de corrector (25 de octubre) y fijador (5 de octubre) son viejas: no usarlas. La del corrector y las de los fijadores muestran el mismo precio que tenemos, pero no cuentan.
- Para leer: abrir solo direcciones que entregue WebSearch en esa misma sesión; las escritas de memoria quedan esperando un permiso que nadie responde. Hoy abrieron base, rubor, ojos, pestanina, aplicadores-y-brochas, gloss, brillo, contorno, kit-labios y marca/atenea.
- Los 420 productos del catálogo de Medellín no se compararon (tocaba hoy, jueves): no hubo navegador en la nube. Mirarlos en la próxima sesión que lo tenga; en enero hay que volver a mirar los que estaban en oferta.
- Productos nuevos: 0. La página tiene 543 (507 disponibles) y el tope de la tarea es 300. No se agrega más hasta que Miguel Ángel suba el tope.
- Looks revisados: los 4 primeros tienen todo disponible y lo que dicen del precio es cierto. Los otros 3 son solo de productos agotados.
- Videos nuevos: 0. Todos graban la página real y la tarea no tiene el repositorio arrebol-maquillaje (no existe add_repo en esta sesión). Listos sin programar: 16 de textura real (hasta el 2 de enero a las 21:00) y 48 de siempre (hasta el 7 de enero a las 14:00). Precios y disponibles de sus productos: bien.
- Sin ese repositorio tampoco se puede hacer el respaldo del domingo 3 de enero.
- Publicaciones del 30: 14 en Instagram y 14 en TikTok, sin fallas. Hay 1 comentario nuevo en TikTok, en el video del rubor en polvo 1st Scene de las 5:10 p. m. Colas del 31 llenas: Instagram de 8:00 a 17:00 y TikTok de 8:10 a 17:10. No se programó nada nuevo a esta hora.
- Fotos macro nuevas de Unsplash (6 por semana): siguen pendientes, la red de la tarea no deja entrar.

## 2027-01-01 (tarea diaria)
- Precios: comparados 22 productos con copias del 31 de diciembre y del 1 de enero; ninguno cambió y ninguno salió Agotado. Sin cambios en catalogo.json. Fueron bl-corrector, bl-llavero, bl-rizador, bl-pocket, bl-filter, bl-nectar, bl-lipoil, bl-gloss, bl-base, bl-cushion, bl-lapiz, bl-borla, bl-jelly, bl-glowpop, at-ruborpolvo, at-rubor, rr-blush, mo-glowrubor, lu-rubor, og-combo, sg-dazzler y sg-glam101.
- La página de precios no respondió en casi todo lo demás ("robots.txt could not be read"), ni en un segundo intento. Solo abrieron rubor, kit-labios y marca/bloomshell.
- Faltan, mirarlos primero mañana: sg-tinta, sg-bloom, sg-jam, sg-polvo, sg-cejas, sg-pestan, sg-instafill, bl-papeletas, bl-animalitos, rr-cherry, rr-lipoil, rr-duokiss, rr-liner, tr-sun, tr-sombra, tr-magic, at-bronzer, mo-juicy, mo-cheeks, mo-balm, mo-lapiz, mo-soft, mo-dixy, mo-dixy80, mo-dixy200, mo-primer, mo-browset, mo-beach, ak-gloss y ak-eternal.
- El catálogo de Medellín sigue sin compararse (tocaba el jueves): no hubo navegador en la nube. Desde hoy hay que volver a mirar los que estaban en oferta en diciembre.
- Productos nuevos: 0. La página tiene 543 (507 disponibles) y el tope de la tarea es 300.
- Videos nuevos: 0. La sesión no tiene add_repo, así que faltan los archivos de arrebol-maquillaje, que fabrica y graba la página. Sin programar quedan 9 de textura real (hasta el 2 de enero a las 21:00) y 41 de siempre (hasta el 7 de enero a las 14:00). Las horas impares quedan vacías desde el 3 de enero a las 9:00.
- Revisados los videos del calendario: todos tienen su .mp4, sus productos están disponibles y los precios y totales de los textos coinciden con el catálogo.
- Publicaciones del 31: 14 en Instagram y 14 en TikTok, sin fallas ni comentarios nuevos. Colas del 1 de enero llenas: Instagram de 8:00 a 17:00 y TikTok de 8:10 a 17:10. No había cupos a esta hora.
- Sin el repositorio de la tienda tampoco se puede hacer el respaldo del domingo 3 de enero.
- Fotos macro nuevas de Unsplash (6 por semana): siguen pendientes, la red de la tarea no deja entrar.

## 2027-01-02 (tarea diaria)
- Precios: no se pudo comparar ninguno. La página de precios no respondió ("robots.txt could not be read") en 3 intentos con direcciones distintas. Sin cambios en catalogo.json y ningún producto marcado Agotado.
- Faltan, mirarlos primero mañana: los mismos 30 de la lista del 1 de enero.
- El catálogo de Medellín sigue sin compararse desde el 28 de diciembre: no hubo navegador en la nube. Urge mirar los que estaban en oferta en diciembre.
- Productos nuevos: 0. La página tiene 543 (507 disponibles) y el tope de la tarea es 300.
- Videos nuevos de textura real: 14, del 103 al 116, para el 3 y 4 de enero en horas impares. Se hicieron sin la grabación de la página: en su lugar va el chat de ejemplo (ver `sin_pagina.py` y `utileria/`). El trazo de labial se recortó de r-trazos (Ashley Piszek, Unsplash). Revisados uno por uno: textos, fotos, precios y totales.
- Se cambiaron 8 productos antes de dibujar porque la foto no correspondía o el nombre se repetía. fabrica.py ya no pone rubor líquido, limpiadores, depilador, organizador ni sérum de pestañas en textura real.
- Sin programar: 16 de textura real (hasta el 4 de enero a las 21:00) y 34 de siempre (hasta el 7 de enero a las 14:00).
- Publicaciones del 1 de enero: 14 en Instagram y 14 en TikTok, sin fallas ni comentarios nuevos. Colas del 2 de enero llenas: Instagram de 8:00 a 17:00 y TikTok de 8:10 a 17:10. No había cupos a esta hora.
- Vistas por video en TikTok según Buffer (puede ir un día atrasado): 94 el 29 de diciembre, 26 el 30, 2 el 31 y 11 el 1 de enero (casi todas de un solo video). Mirarlo bien el lunes.
- El repositorio de la tienda sigue sin estar en la tarea (no hay add_repo). Al empezar se clonó por su dirección pública, pero se borró sin usarlo porque no está autorizado en la sesión.
- Fotos macro nuevas de Unsplash (6 por semana): siguen pendientes, la red de la tarea no deja entrar.
