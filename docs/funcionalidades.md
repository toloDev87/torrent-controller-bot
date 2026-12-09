# Funcionalidades

Lo que hace el bot original en la **v1.16.6**. Fuente: su `README.md`, el código y
las notas de las releases de GitHub (el proyecto no tiene `CHANGELOG.md`: las
novedades de cada versión están en sus *releases*).

Lo que añade nuestra versión (carpeta de películas, subcarpetas por plantilla, carpetas de
temporada, mover con series y lo añadido fuera del bot) está en
[`plantillas-de-directorio.md`](plantillas-de-directorio.md).

## Comandos

| Comando | Qué hace |
|---|---|
| `/start` | Panel con el estado general y los torrents agrupados por estado |
| `/list` | Listado completo con filtros y páginas |
| `/find texto` | Busca por nombre o ruta, sin importar mayúsculas ni tildes (ver abajo) |
| `/add` | Explica cómo añadir; basta con enviar un `.torrent`, un magnet o una URL |
| `/settings` | Ajustes del gestor y del bot |
| `/tortuga` · `/turtle` | Activa o desactiva el modo tortuga (solo Transmission y qBittorrent) |
| `/version` | Versión del bot y gestor conectado |
| `/help` | Lista de comandos |
| `/donate` · `/donors` | Donar al autor y lista de donantes |

Casi todo lo demás se hace con **botones** debajo de los mensajes (unas 110
acciones distintas). Las pantallas «vivas» (panel, listados, detalle, archivos) se
repintan solas cada 2 segundos durante 1 minuto; después hay un botón de actualizar.

### Búsqueda (`/find`)

- Cada palabra puede ir en cualquier orden y en cualquier parte del nombre:
  `casa papel` encuentra `La.Casa.de.Papel`.
- Entre comillas, frase exacta: `"la casa"`.
- Un término con `/` es una ruta y tiene que aparecer tal cual: `/ssd/peliculas`.

## Gestión de torrents

- **Listados** con filtros: todos, descargando, compartiendo, subiendo ahora,
  bajando ahora, pausados, completados, en cola, comprobando y con error. También
  por **tracker** y por **categoría** (qBittorrent).
- **Ordenar** por fecha, nombre, tamaño, progreso, ratio, velocidad o última actividad.
- **Detalle** de cada torrent: progreso, pares, tracker, límites, errores…
- **Acciones**: pausar, reanudar, verificar, reanunciar, mover (con aviso al terminar)
  y borrar (con o sin datos).
- **Acciones masivas** sobre un filtro o búsqueda: las mismas, más fijar ratio,
  velocidad o categoría a todos. La confirmación dice cuántos torrents afecta.
- **Archivos**: navegar por las carpetas del torrent, elegir qué archivos se bajan y
  con qué prioridad (también una carpeta entera).

## Añadir torrents

- Enviando un fichero `.torrent`, un enlace magnet (aunque vaya en mitad de un texto)
  o una URL que apunte a un `.torrent` (máx. 10 MB, 60 s, 5 redirecciones).
- Se elige la carpeta de destino entre las usadas, las favoritas o una nueva. Con
  qBittorrent se puede elegir **categoría**.
- **Descarga automática**: sin preguntar carpeta, a una carpeta fija.
- **Aviso de espacio**: si el torrent puede no caber en el disco.
- **Cola de añadidos**: si el gestor no responde, lo enviado se guarda en disco,
  sobrevive a un reinicio del bot y se reintenta solo (30 s, 1, 2, 5 y 10 min) durante
  24 horas. Se puede cancelar desde el mensaje.

## Renombrado inteligente

Usa la librería [`dgongut/name-parser`](https://github.com/dgongut/name-parser), del
mismo autor (compartida con otro bot suyo, DropBot).

- **Películas**: `The.Matrix.1999.1080p.BluRay.x264.mkv` → `The Matrix (1999) - 1080p.mkv`.
- **Series**: reconoce `S01E03`, `T01E03`, `3x05`, `Cap.103`, `Temporada 1 Capitulo 3`,
  rangos (`S01E01E02`) y packs (`Temporada Completa 1-5`) → `1x03 - Título - 1080p`.
- **Series completas**: renombra de una vez carpeta, subcarpetas de temporada y
  episodios, con vista previa. Los subtítulos se renombran con su vídeo.
- **Plantillas** editables para películas, series y packs de temporada, con campos como
  `{titulo}`, `{año}`, `{temporada.2}` (relleno con ceros) o `{titulo_episodio}`.
- **Renombrado automático** al añadir (opcional: también archivos internos y torrents
  añadidos fuera del bot).
- Todo se hace a través del gestor, así que el torrent sigue compartiendo.

## Automatismos

| Función | Qué hace | Por defecto |
|---|---|---|
| Aviso de completado | Mensaje al terminar una descarga | Activado |
| Aviso de errores | Mensaje cuando un torrent da error | Activado |
| Aviso de ratio alcanzado | Cuando el gestor para un torrent por su límite, con botón para que siga compartiendo | Activado |
| Aviso de añadidos externos | Torrents añadidos desde otra app o la web del gestor | Desactivado |
| Quitar al llegar al límite | Saca del gestor el torrent parado por su límite, sin borrar ficheros | Desactivado |
| Sustituir versión anterior | Si llega una copia mejor con el mismo nombre, al terminar ofrece borrar la antigua (con datos) | Pregunta |
| Carpeta de la serie | Propone (o usa) la carpeta donde ya están los episodios anteriores | Propone |
| Carpeta de series nuevas | Una serie sin episodios va a `<carpeta>/<Nombre de la serie>` | Sin fijar |
| Límites por tracker | Ratio y velocidad para todos los torrents de un tracker, también los nuevos | Sin reglas |
| Mover automático | Ver abajo | Desactivado |

### Mover automático

Pensado para descargar en un disco rápido y pequeño y guardar en otro grande con las
mismas carpetas (como el *mover* de UnRAID). Se configura en `/settings`:

- **Origen** y **destino** (por ejemplo `/ssd` → `/media`; `/ssd/PELICULAS` va a `/media/PELICULAS`).
- **Empezar con menos de** X GB libres (50 por defecto) y **parar al llegar a** Y GB (150).
- **Días terminados**: solo mueve torrents acabados hace al menos N días (7), los más antiguos primero.

Lo comprueba cada 5 minutos. Mueve juntos los torrents que comparten datos
(*cross-seeding*), no toca los que están sin terminar, comprobando o con error, y **se
desactiva solo** si el gestor falla al mover o si el origen no gana espacio. Tiene un
botón para ver qué movería sin hacer nada.

## Qué puede hacer con cada gestor

El bot oculta los botones de lo que el gestor no sabe hacer.

| | Transmission | qBittorrent | Deluge | Download Station |
|:---|:---:|:---:|:---:|:---:|
| Añadir, pausar, listar, filtrar, mover, borrar | ✅ | ✅ | ✅ | ✅ |
| Estadísticas de sesión e históricas | ✅ | ✅ | solo sesión | ❌ |
| Modo tortuga | ✅ | ✅ | ❌ | ❌ |
| Límite de ratio (por torrent y global) | ✅ | ✅ | ✅ (se copia al añadir) | ❌ |
| Límite de velocidad por torrent | ✅ | ✅ | ✅ | ❌ |
| Límites por tracker | ✅ | ✅ | ✅ | ❌ |
| Reanunciar | ✅ | ✅ | ✅ | ❌ |
| Verificar datos | ✅ | ✅ | ✅ | ❌ |
| Renombrar | ✅ | ✅ | ✅ | ❌ |
| Categorías | ❌ | ✅ | ❌ | ❌ |
| Elegir archivos y prioridad | ✅ | ✅ (sin prioridad baja) | ✅ | ✅ (DSM 7) |
| Ordenar por última actividad | ✅ | ✅ | ✅ | ❌ |

Motivos y detalles de cada gestor en [`clientes-de-torrents.md`](clientes-de-torrents.md).

## Otros

- Idiomas: español e inglés (604 textos en cada uno, sincronizados).
- Mensaje al administrador al arrancar, diciendo si conectó con el gestor.
- Pensado para bibliotecas grandes (el autor dice haberlo probado con más de 10.000 torrents).
- Imagen multiarquitectura (amd64, arm64, armv7).
