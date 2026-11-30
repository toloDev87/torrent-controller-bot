# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-11-30-investigacion-y-propuesta.md`](docs/historial/2026-11-30-investigacion-y-propuesta.md).

**Fecha:** 30 de noviembre de 2026

**Estado:** investigación del bot original
[dgongut/torrent-controller-bot](https://github.com/dgongut/torrent-controller-bot)
v1.16.6 terminada y documentada en `docs/`. Enviada al autor por Telegram la idea de
**plantillas de directorio** (`docs/plantillas-de-directorio.md`); a la espera de su
respuesta.

**Repo:** esta carpeta es ya el **fork** `toloDev87/torrent-controller-bot` (público,
topic `cat-bots`). `main` = código del autor + nuestra documentación; `upstream` = el
repo oficial. Ramas y reglas en `AGENTS.md`.

## Siguiente paso

1. **Esperar la respuesta del autor** (si tarda, enviarle las tres preguntas de
   `docs/plantillas-de-directorio.md`, con el enfoque de ampliar «Carpeta de series
   nuevas») y ajustar el diseño a lo que diga.
2. Crear la rama `plantillas-directorio` desde `upstream/main` y programarlo siguiendo
   `docs/plantillas-de-directorio.md`.

## Pendientes

- Para probar el pull request con un gestor real hará falta un Transmission de usar y tirar (nunca el de uso diario: las pruebas añaden y borran torrents). En este Mac no se instala Docker. Las baterías sin conexión ya pasan (`docs/pruebas.md`).
- La instalación en el servidor se lleva en el repo del servidor, no aquí.
