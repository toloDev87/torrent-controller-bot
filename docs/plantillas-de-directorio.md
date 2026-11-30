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

## Preguntas abiertas para el autor

1. ¿En el bot o en `name-parser` (compartido con DropBot)? `validate_template` rechaza
   la `/` (`invalid_char`): hace falta un validador de rutas que además limpie los
   valores (un título «AC/DC» no puede crear subcarpetas).
2. «Carpeta de series nuevas» (`new_series_dir`) ya es una plantilla fija
   (`<carpeta>/{titulo}[ ({año})]`): ¿conviven o las plantillas la sustituyen?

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
