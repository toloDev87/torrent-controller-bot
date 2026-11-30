# Propuesta: plantillas de directorio

Funcionalidad que se quiere añadir al bot original y proponer al autor con un pull
request. **Estado (30 nov 2026):** idea enviada al autor por Telegram; a la espera de
su respuesta antes de programar nada.

## La idea

Igual que las plantillas de renombrado, unas plantillas que decidan **a qué carpeta va
cada descarga**, con los mismos campos que ya saca `name_parser`:

| Tipo | Plantilla de ejemplo | Resultado |
|---|---|---|
| Película | `/media/Peliculas/{año}` | `/media/Peliculas/1999` |
| Episodio | `/media/Series/{titulo}/Temporada {temporada}` | `/media/Series/The Bear/Temporada 3` |
| Temporada completa | `/media/Series/{titulo}` | `/media/Series/The Bear` |

Si las carpetas de series existentes se llaman igual que el título que saca el bot, los
episodios caen en ellas aunque el bot no tenga torrents de esa serie (hoy solo encuentra
la carpeta de una serie mirando otros torrents del gestor, nunca el disco).

## Diseño propuesto

- **Prioridad:** carpeta donde ya está la serie (lo actual) → plantilla → carpeta
  automática de siempre (también si a la plantilla le falta un dato, como el año).
- **Dónde se aplica:** con la descarga automática (`start_add_flow`) y como carpeta
  sugerida con ✨ al elegir carpeta a mano.
- **Plantillas vacías = desactivado**, como las de renombrado. Ajustes nuevos en
  `bot_settings.DEFAULTS`, por ejemplo `dir_template_movie`, `dir_template_series` y
  `dir_template_season`.
- **Motor:** reutilizar `parse_metadata` y `render_template` de `name_parser`.

## Enfoque recomendado (30 nov 2026)

Revisado el código: con la descarga automática y `auto_move_series`, el bot ya manda
cada serie nueva a `<new_series_dir>/Título (Año)` (`new_series_folder`), con
protecciones (`claim_new_series_folder`, `new_series_folder_taken`,
`new_series_dir_problem`). Por eso conviene plantearlo como **ampliación** de eso, no
como un sistema aparte: que una plantilla pueda cambiar ese nombre fijo (vacía = igual
que hoy) y añadir lo que no existe, una **plantilla para películas**.

Lo decidimos nosotros sin preguntar: con categoría automática de qBittorrent manda la
categoría; si falta un dato, carpeta de siempre; los títulos se limpian con
`_FOLDER_UNSAFE`, como ya hace el bot; Synology ya crea las carpetas que faltan.

## Preguntas abiertas para el autor

1. ¿Le encaja como ampliación de «Carpeta de series nuevas» más una plantilla para
   películas?
2. ¿Subcarpeta de temporada (`Series/{titulo}/Temporada {temporada}`) sí o no? Complica
   reconocer la carpeta de la serie; se puede dejar fuera al principio.
3. ¿En el bot o en `name-parser` (compartido con DropBot)? `validate_template` rechaza
   la `/` (`invalid_char`). Recomendación: en el bot.

Borrador del mensaje de Telegram (si hace falta insistir):

> ¡Hola! Sobre lo de las plantillas de carpeta que te comenté: he estado mirando cómo
> funciona «Carpeta de series nuevas» y creo que encaja mejor como ampliación de eso que
> como algo aparte. Antes de ponerme, tres preguntas rápidas:
> 1. ¿Te parece bien que se pueda cambiar con una plantilla el nombre `Título (Año)` de
>    las series nuevas (si no se toca, sigue igual) y añadir una plantilla parecida para
>    películas?
> 2. ¿Incluimos subcarpeta por temporada (`Series/{titulo}/Temporada {temporada}`) o lo
>    dejamos fuera para empezar?
> 3. ¿Lo hago todo en el bot o prefieres que la parte de validar rutas vaya en name-parser?
>
> Si te encaja, te lo mando en un PR pequeño, con su batería de pruebas.

## Cómo hacer el pull request

1. Esperar la respuesta del autor y ajustar el diseño a lo que diga.
2. Trabajar en la rama `plantillas-directorio` de este fork (creado el 30-11-2026),
   sacada de `upstream/main`, nunca de `main`, que lleva nuestra documentación.
3. Seguir su estilo: comentarios en inglés que expliquen el porqué, tabuladores, textos
   en `locale/es.json` y `locale/en.json`, README en los dos idiomas respetando las
   marcas `dockerhub:skip`/`dockerhub:only`, una batería de pruebas en su formato y sin
   tocar `VERSION`.
4. Pasar sus seis baterías sin conexión (sobre todo `test_callbacks.py`, límite de 64
   bytes por botón) y probarlo con Transmission en Docker; contarlo en el pull request
   («🧪 Probado con…», como hace él en sus releases).
5. No añadir métricas de telemetría (habría que declararlas en `dgongut/telemetry`).
6. Pull request pequeño y rápido: el archivo principal cambia casi a diario.

En sus otros bots (DropBot, docker-controller-bot) acepta pull requests de otras personas,
con títulos en español. En este todavía no ha recibido ninguno.
