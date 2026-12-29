# Series que ya están en el disco (29 dic 2026)

**Resultado:** el bot usa la carpeta que ya existe en el disco aunque el torrent no diga el
año. Cómo funciona, en [plantillas de carpeta](../plantillas-de-directorio.md).

**Causa:** no era el año (la comparación ya acepta que falte). El bot solo buscaba entre los
torrents que siguen en el gestor y las favoritas, así que una serie con los torrents
borrados parecía nueva.

## Decisiones

- **Montar la biblioteca en solo lectura** en vez de preguntar a Plex: más simple y sin claves.
- **Una sola carpeta con el mismo título se usa sin preguntar**, aunque falte el año.
- **Una carpeta solo parecida nunca se elegirá sola:** se pregunta (sesión 3).

## Trampas encontradas

- Una carpeta `The.Bear.S02.1080p…` es el contenido de un torrent, no la de la serie: el
  comparador la daría por buena y propondría `The.Bear.S03.1080p…`. Se descartan.
- Un torrent suelto en la carpeta de series se habría mandado dentro de su propia carpeta.
- Para nombrar una temporada nueva hay que fijarse en `Season 01`, no en `Season 10`, que no
  dice si los números llevan cero delante.

## Sesión 2: el aviso en 📺 Series

**Resultado:** la pantalla dice cuántas series ve el bot en el disco o qué carpeta no puede leer.
Sin él, un montaje mal puesto no daba ninguna señal.

**Riesgo aceptado:** si la biblioteca está en un disco de red que se cuelga, el bot puede quedarse
esperando al leerla. Antes no tocaba ese disco.

## Sesión 3: las parecidas

**Resultado:** con carpetas de nombre parecido no se crea otra: se ofrecen hasta tres y «➕ Crear
carpeta nueva», al añadir y al preguntar.

**El listón (0,86)** se ajustó con unos cien pares de títulos conocidos, no con la biblioteca del
servidor: «Severence» da 0,89 y «Law & Order SVU» con «Law & Order», 0,84. Si pregunta de más o de
menos, se cambia en `SIMILAR_RATIO`.

**Trampas:** el artículo solo se quita al principio («Suits LA» no es «Suits»). La carpeta de
temporada de una parecida salía con el número de otra (`Season 01` para la 3): hay que pasarla por
`series_dir_candidates` con el nombre de esa serie, que es quien cambia el número.

## Sesión 4: cierre

**Resultado:** apartado «Series que ya están en el disco» en los dos README, que aún decían que el
bot no podía saber que existía una serie sin torrents. Avisa de que hace falta la imagen de este
fork. Las seis baterías pasan.

## Publicado y probado

**Resultado:** con la imagen nueva y la biblioteca montada en el servidor, 📺 Series cuenta las
series del disco, y las pruebas en Telegram con Transmission salen bien.
