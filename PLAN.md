# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-11-30-investigacion-y-propuesta.md`](docs/historial/2026-11-30-investigacion-y-propuesta.md).

**Fecha:** 1 de diciembre de 2026

**Estado:** investigación del bot original
[dgongut/torrent-controller-bot](https://github.com/dgongut/torrent-controller-bot)
v1.16.6 terminada y documentada en `docs/`. Diseño de las **plantillas de carpeta**
cerrado por nuestra parte (`docs/plantillas-de-directorio.md`): subcarpetas por
temporada y películas por año desde el principio, configurables y vacías por defecto,
y la carpeta propia del torrent como último nivel. Idea enviada al autor por Telegram
el 30 nov; a la espera de su respuesta.

**Repo:** esta carpeta es ya el **fork** `toloDev87/torrent-controller-bot` (público,
topic `cat-bots`). `main` = código del autor + nuestra documentación; `upstream` = el
repo oficial. Ramas y reglas en `AGENTS.md`.

## Siguiente paso

1. **Esperar unos días la respuesta del autor.** Si tarda, enviarle el borrador de
   `docs/plantillas-de-directorio.md` (ya actualizado) y ajustar el diseño a lo que diga.
2. Crear la rama `plantillas-directorio` desde `upstream/main` y programarlo siguiendo
   `docs/plantillas-de-directorio.md`.

## Pendientes

- Para probar el pull request con un gestor real hará falta un Transmission de usar y
  tirar (nunca el de uso diario: las pruebas añaden y borran torrents). En este Mac no
  hay Docker ni Homebrew: recomendado montarlo aparte en el servidor, solo para pruebas.
  Las baterías sin conexión ya pasan (`docs/pruebas.md`).
- Buscar las carpetas que ya existen en el disco queda para un posible segundo pull
  request (ver `docs/plantillas-de-directorio.md`).
- La instalación en el servidor se lleva en el repo del servidor, no aquí.
