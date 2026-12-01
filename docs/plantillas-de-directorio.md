# Propuesta: plantillas de carpeta

Funcionalidad que se propone al autor con un pull request. **Estado (1 dic 2026):**
programada y revisada en la rama `plantillas-directorio` (commits `8a5506e` y `6941ffa`,
ya subidos) y probada sin conexión. Falta probarla con un gestor real y abrir el pull request. El autor no ha
contestado todavía al mensaje del 30 nov. Cómo se llegó aquí y lo descartado:
[`historial/2026-12-01-plantillas-de-carpeta.md`](historial/2026-12-01-plantillas-de-carpeta.md).

## Qué hace

En `/settings` → 📥 Al añadir, en los dos modos. Con la descarga automática, la carpeta
se usa directamente; en el modo «preguntando», sale la primera con ✨. En este modo la
pantalla muestra «Carpeta de series nuevas» y «Carpeta de películas» (con «sin fijar» si
no hay ninguna) y sus plantillas; las opciones propias del modo automático siguen ocultas.

| Ajuste | Por defecto | Ejemplo |
|---|---|---|
| ✏️ Plantilla de carpeta de series (debajo de «Carpeta de series nuevas») | `{title}[ ({year})]`, lo de siempre | `{titulo}/Temporada {temporada}` → `/ssd/SERIES/The Bear/Temporada 3` |
| 🎬 Carpeta de películas | Sin fijar (no hace nada) | `/media/PELIS` |
| ✏️ Plantilla de carpeta de películas | `{year}`, una carpeta por año | `{titulo} ({año})` → `/media/PELIS/The Matrix (1999)` |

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
  carpeta conserva la suya (con nombre limpio si está el renombrado automático).

## Código (rama `plantillas-directorio`)

- `torrent-controller-bot.py`: sección `FOLDER TEMPLATES` (`validate_dir_template`,
  `render_dir_levels`, `series_dir_fields`, `new_series_levels`, `movie_fields`,
  `movie_target`, `dir_template_problem`); `add_context` manda las películas;
  `add_suggestions` pone el ✨; `build_settings_add` usa `add_new_series_dir_rows` y
  `add_movie_dir_rows` en los dos modos; pantallas `movDir*` y `dirTpl*`;
  `template_error_text` sale del manejo de texto.
- `bot_settings.py`: `new_series_template`, `movie_dir`, `movie_dir_template`.
- `locale/*.json`: 27 textos nuevos en los dos idiomas.
- `test_series_dirs.py`: sección «4. FOLDER TEMPLATES» (160 comprobaciones; la batería
  entera, 752). **Se ha cambiado una prueba del autor:** «without the automatic download
  its options are hidden» comprobaba que en el modo «preguntando» no sale ninguna opción;
  ahora admite las dos carpetas de plantilla. Hay que decírselo en el pull request.
- `README.md` y `README.en.md`: apartado «Plantillas de carpeta» y línea en la lista.
- Sin tocar `VERSION` ni la telemetría, y sin tocar `name-parser`.

## Pendiente antes del pull request

1. **Probar con un Transmission de usar y tirar** (nunca el de uso diario) y en Telegram:
   series nuevas con temporada, película con `{año}`, ↩️ Deshacer y el ✨ a mano.
2. Si el autor ha cambiado el código mientras tanto: «Traer cambios del original» en la
   rama y volver a pasar las seis baterías.
3. Abrir el pull request en GitBoard («Crear pull request»), título en español,
   contando qué se probó («🧪 Probado con…», como hace él).

## Preguntas para el autor (en el pull request o por Telegram)

1. ¿Le encaja como ampliación de «Carpeta de series nuevas» más una carpeta de películas?
2. La validación de rutas está en el bot, trozo a trozo con `validate_template`, sin
   tocar `name-parser`. ¿Le parece bien así?
3. En el modo «preguntando», la pantalla de ajustes enseña ahora las dos carpetas y sus
   plantillas (antes no salía ninguna opción). ¿Le parece bien, o prefiere otro sitio?

Borrador del mensaje de Telegram:

> ¡Hola! Ya tengo lista la idea de las plantillas de carpeta, como ampliación de
> «Carpeta de series nuevas»: una plantilla para el nombre de la carpeta de cada serie
> nueva (también con subcarpeta por temporada, `{titulo}/Temporada {temporada}`) y una
> carpeta de películas con su plantilla (por ejemplo `{año}`). Vacías, todo sigue igual.
> Pasa tus seis baterías y he añadido pruebas en `test_series_dirs.py`. ¿Te mando el PR?
