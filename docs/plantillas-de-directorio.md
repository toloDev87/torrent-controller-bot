# Plantillas de carpeta y dónde va cada descarga

Lo que nuestra versión añade al bot del autor. **Estado (9 dic 2026):** en `main`. El
autor cerró el pull request
[dgongut/torrent-controller-bot#1](https://github.com/dgongut/torrent-controller-bot/pull/1)
sin incorporarlo. Cómo se llegó aquí:
[diseño (1 dic)](historial/2026-12-01-plantillas-de-carpeta.md),
[menú (2 dic)](historial/2026-12-02-menu-donde-se-guarda.md),
[textos y ✅ (2 dic)](historial/2026-12-02-textos-y-marca-de-donde-se-guarda.md),
[pruebas y envío (3 dic)](historial/2026-12-03-pruebas-y-envio-del-pull-request.md) y
[versión propia y arreglos (9 dic)](historial/2026-12-09-version-propia.md).

## Qué hace

En `/settings` → **📂 Dónde se guarda** (antes «📥 Al añadir»).

| Pantalla | Qué tiene |
|---|---|
| Dónde se guarda | «Automático» o «Preguntarme», una línea con la carpeta de cada cosa y, en automático, «También lo añadido fuera del bot» (series y películas) |
| 📺 Series | Cambiar carpeta principal, cambiar subcarpetas y guardar cada serie en su carpeta |
| 🎬 Películas | Cambiar carpeta principal y cambiar subcarpetas |
| 📦 Lo demás (solo en automático) | La carpeta y, si el gestor las usa, la categoría |

- **Automático:** usa la carpeta directamente. **Preguntarme:** la ofrece la primera, con ✨.
- **Con «Guardar cada serie en su carpeta» apagado,** en automático las series van con lo
  demás y el resto de sus botones se oculta.
- **Lo que el bot no reconoce** (por ejemplo, una película sin año) va, en automático, a
  «Lo demás», no a la carpeta principal.
- **La carpeta o la categoría en uso lleva ✅ en su lista.** Si no hay ninguna, lo lleva la
  primera opción.
- **«Cambiar subcarpetas» sale al elegir carpeta.** Sin carpeta de películas no cambia nada.
- **Si hay una categoría automática,** ella decide la carpeta de todo lo que se añade
  desde el bot. La pantalla lo avisa.

En «Cambiar subcarpetas» se elige un ejemplo. En el bot salen como «Ejemplo 1: …»:

| Series | Películas |
|---|---|
| `Breaking Bad (2008)` (por defecto) | `1999` (por defecto) |
| `Breaking Bad (2008)/Season 1` | `The Matrix (1999)` |
| ✏️ Personalizado | `1999/The Matrix (1999)` |
| | ✏️ Personalizado |

Los campos se aceptan en español e inglés (`{año}` y `{year}` son lo mismo). Se muestran
en el idioma del bot. En «Personalizado»:

- `/` separa carpetas. Campos: `{titulo}`, `{año}` y, en series, `{temporada}`
  (`{temporada.2}` → `01`). Los corchetes, como en las de renombrado.
- **Series:** la primera carpeta tiene que llevar el título y, dentro, como mucho una de
  temporada; si no, el bot rechaza la plantilla (no volvería a encontrar la serie). La
  temporada siguiente va al lado (`Temporada 4`); un pack de varias temporadas, a la
  carpeta de la serie. Una serie que ya tiene carpeta sigue yendo a ella.
- **Películas:** solo lo que es película sin dudas (año + vídeo; en un magnet, el nombre
  tiene que decir resolución, origen o códec). El año vale también entre corchetes
  (`Dune [2021] [1080p]`). Mensaje con ↩️ Deshacer.
- **A mano:** la carpeta de la plantilla sale la primera, con ✨.
- **Carpeta propia del torrent:** si la última carpeta de la plantilla es la de la película
  (lleva `{titulo}`) o la de la temporada de un pack de una sola temporada, y el torrent
  trae carpeta propia, se usa la suya en vez de meterla dentro (`PELIS/The.Matrix…/`, no
  `PELIS/The Matrix (1999)/The.Matrix…/`). Con `.torrent` se sabe al añadir; un magnet se
  recoloca al llegar sus datos. Con `{año}` no cambia nada: queda `PELIS/1999/The.Matrix…/`.
  **Límite:** un magnet añadido fuera del bot no se recoloca (queda una carpeta más adentro).

## Cómo se decide dónde va cada descarga

- **Una sola vía:** `auto_place` decide para lo que añade el bot y para lo añadido fuera
  (con «También lo añadido fuera del bot»). Primero la serie (la carpeta donde ya está o
  una nueva) y, si no, la película. Lo añadido fuera solo se mueve si cayó en la carpeta
  general de descargas o en la del gestor: si alguien lo puso en otro sitio, se respeta.
- **Carpetas de temporada:** la carpeta de la serie que contiene carpetas de temporada no
  cuenta como otro sitio (un pack `S01-S03` en `The Bear/` junto a `The Bear/Season 1`).
  Una serie de la carpeta de series nuevas que solo tiene un pack recibe la carpeta de
  temporada de la plantilla. Si ya hay carpetas de temporada con otro nombre, se respetan.
- **Mover automático:** lo que iría a una carpeta del destino (`/media/SERIES/The Bear`)
  se descarga en la misma del origen (`/ssd/SERIES/The Bear`), y el mover lo lleva después.
  Una serie con episodios en los dos discos cuenta como un solo sitio.

## Las series que ya están en el disco

Además del gestor y las favoritas, el bot mira las carpetas que hay dentro de la carpeta
de series (y, con el mover automático, en la equivalente del destino). Así encuentra una
serie cuyos torrents ya se borraron.

- **Hace falta montar la biblioteca** en el contenedor del bot (ver
  [instalación](instalacion-y-configuracion.md)). Si no puede leerla, decide solo con el
  gestor, como antes.
- **Se comprueba en 📺 Series:** la pantalla dice cuántas series ve en el disco, o qué
  carpeta no puede leer. Un 0 con la biblioteca llena es que el montaje apunta a otro sitio.
- **Mismo título, con o sin año:** si hay una sola carpeta, la usa. Si hay varias
  (`Doctor Who (1963)` y `(2005)`), pregunta. También si hay duplicadas de antes
  (`The Bear` y `The Bear (2022)`): preguntará hasta que se unan.
- **Nombre parecido** (`The Office US` y `The Office`, una errata, el mismo título con otro
  año): nunca se elige sola. En automático se descarga en la carpeta general y el mensaje
  ofrece hasta tres carpetas, «➕ Crear carpeta nueva» y cancelar; en «Preguntarme», salen las
  primeras. Se comparan sin tildes, signos, artículo inicial ni país final (`US`, `UK`), y con
  otros números en el título no son la misma. **Límites:** pregunta en cada episodio si se elige
  una parecida, y puede preguntar de más con series que se llevan una letra (`The Crown` y
  `The Crow`). No reconoce títulos traducidos.
- **Temporadas:** usa la carpeta de esa temporada o le da el mismo estilo de nombre que a
  las demás (`Season 01` → `Season 03`). Si no hay ninguna, manda la plantilla.
- **No cuentan** las carpetas con nombre de descarga (`The.Bear.S02.1080p…`), las ocultas
  ni las del NAS (`@eaDir`, `#recycle`).
- La lista se guarda dos minutos: una carpeta creada a mano puede tardar eso en contar.

## Código

- Carpetas del disco: `series_library.py` (solo lee), `library_roots` (dónde mirar),
  `library_dirs`, que las pasa a `series_lookup` como si fueran favoritas, y
  `library_status`, el aviso de 📺 Series.
- Parecidas: `similar_shows` y `SIMILAR_RATIO` (el listón, 0,86) en `series_library.py`;
  `similar_series_dirs` las pasa a carpetas, `series_target` no crea carpeta si las hay, y las
  ofrecen `series_suggestion` (al añadir) y `add_suggestions` (al preguntar).
- Dónde va cada descarga: `auto_place` (la vía única), `placed_candidates` (temporadas y
  mover sobre lo que da `name_parser`), `download_place` (mover), `item_folder_parent` y
  `place_in_parent_later` (carpeta propia del torrent), `external_place` y
  `move_external_to_place` (lo añadido fuera).
- `torrent-controller-bot.py`, sección `FOLDER TEMPLATES`: `validate_dir_template`,
  `render_dir_levels`, `movie_target`, `dir_template_problem`… Los órdenes ofrecidos están
  en `DIR_TEMPLATE_PRESETS`; `canonical_template` y `localized_template` cambian el idioma
  de los campos. `add_suggestions` pone el ✨.
- Pantallas: `build_settings_add`, `build_settings_add_series`, `build_settings_add_movies`,
  `build_settings_add_other` y `build_dir_order`. El ✅ lo ponen `build_dir_markup` (`current`) y `mark_button`. Botones nuevos: `addMode`, `movDir*` y
  `dirTpl*`.
- `bot_settings.py`: `new_series_template`, `movie_dir`, `movie_dir_template`.
- `locale/*.json`: textos nuevos en los dos idiomas. Se quitan los del menú viejo.
- `test_series_dirs.py`: sección «4. FOLDER TEMPLATES» (la batería entera, 1.012
  comprobaciones). Cambian varias pruebas del autor: las de las pantallas de ajustes de
  esta parte y la del interruptor de lo añadido fuera.
- `README.md` y `README.en.md`: apartados «Plantillas de carpeta» y «Series que ya están en el
  disco», y sus líneas en la lista.
- Sin tocar `VERSION` ni la telemetría, y sin tocar `name-parser`.
