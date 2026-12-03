# Propuesta: plantillas de carpeta

Funcionalidad que se propone al autor. **Estado (3 dic 2026):** enviada en el pull request
[dgongut/torrent-controller-bot#1](https://github.com/dgongut/torrent-controller-bot/pull/1),
desde la rama `plantillas-directorio` (commits `8a5506e`, `6941ffa`, `434b29b` y `0711f7a`).
Probada en Telegram con Transmission. Falta la respuesta del autor. Cómo se llegó aquí:
[diseño (1 dic)](historial/2026-12-01-plantillas-de-carpeta.md),
[menú (2 dic)](historial/2026-12-02-menu-donde-se-guarda.md),
[textos y ✅ (2 dic)](historial/2026-12-02-textos-y-marca-de-donde-se-guarda.md) y
[pruebas y envío (3 dic)](historial/2026-12-03-pruebas-y-envio-del-pull-request.md).

## Qué hace

En `/settings` → **📂 Dónde se guarda** (antes «📥 Al añadir»).

| Pantalla | Qué tiene |
|---|---|
| Dónde se guarda | «Automático» o «Preguntarme», y una línea con la carpeta de cada cosa |
| 📺 Series | Cambiar carpeta principal, cambiar subcarpetas, guardar cada serie en su carpeta y «También lo añadido fuera del bot» |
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
  tiene que decir resolución, origen o códec). Mensaje con ↩️ Deshacer.
- **A mano:** la carpeta de la plantilla sale la primera, con ✨.
- **Carpeta propia del torrent:** se queda dentro de la de la plantilla. Con `{año}`, un
  torrent que trae solo el vídeo queda en `/media/PELIS/1999/Película.mkv`; uno con
  carpeta conserva la suya (con nombre limpio si está el renombrado automático). Por eso un
  pack de temporada puede quedar en `Serie/Season 1/Serie - Season 1/` (limitación conocida).

## Código (rama `plantillas-directorio`)

- `torrent-controller-bot.py`, sección `FOLDER TEMPLATES`: `validate_dir_template`,
  `render_dir_levels`, `movie_target`, `dir_template_problem`… Los órdenes ofrecidos están
  en `DIR_TEMPLATE_PRESETS`; `canonical_template` y `localized_template` cambian el idioma
  de los campos. `add_context` manda las películas y `add_suggestions` pone el ✨.
- Pantallas: `build_settings_add`, `build_settings_add_series`, `build_settings_add_movies`,
  `build_settings_add_other` y `build_dir_order`. El ✅ lo ponen `build_dir_markup` (`current`) y `mark_button`. Botones nuevos: `addMode`, `movDir*` y
  `dirTpl*`.
- `bot_settings.py`: `new_series_template`, `movie_dir`, `movie_dir_template`.
- `locale/*.json`: textos nuevos en los dos idiomas. Se quitan los del menú viejo.
- `test_series_dirs.py`: sección «4. FOLDER TEMPLATES» (la batería entera, 869
  comprobaciones). **Cambian varias pruebas del autor:** las de las pantallas de ajustes de
  esta parte. Hay que decírselo en el pull request.
- `README.md` y `README.en.md`: apartado «Plantillas de carpeta» y línea en la lista.
- Sin tocar `VERSION` ni la telemetría, y sin tocar `name-parser`.

## Mientras el pull request esté abierto

- Los cambios que pida el autor se hacen en la rama; al subirlos, se actualiza solo.
- Si el autor cambia su código: «Traer cambios del original» en la rama y volver a pasar
  las seis baterías.
- No borrar la rama.

## Preguntas hechas al autor (en el pull request)

1. ¿Le encaja como ampliación de «Carpeta de series nuevas» más una carpeta de películas?
2. La validación de rutas está en el bot, trozo a trozo con `validate_template`, sin
   tocar `name-parser`. ¿Le parece bien así?
3. Hemos rehecho su menú «Al añadir» por tipo de descarga. ¿Le parece bien, o prefiere el
   suyo con solo los botones nuevos?
