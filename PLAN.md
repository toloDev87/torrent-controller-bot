# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-12-03-pruebas-y-envio-del-pull-request.md`](docs/historial/2026-12-03-pruebas-y-envio-del-pull-request.md).

**Fecha:** 3 de diciembre de 2026

**Estado:** el pull request de las **plantillas de carpeta** está enviado y abierto:
[dgongut/torrent-controller-bot#1](https://github.com/dgongut/torrent-controller-bot/pull/1)
(rama `plantillas-directorio`, último commit `0711f7a`). Probado en Telegram con
Transmission. Falta la respuesta del autor.

**Repo:** esta carpeta es el **fork** `toloDev87/torrent-controller-bot` (público, topic
`cat-bots`). `main` = código del autor + nuestra documentación; `upstream` = el repo
oficial. Ramas y reglas en `AGENTS.md`.

## Siguiente paso

1. Mirar si el autor ha contestado en el pull request (o por Telegram).
2. Si pide cambios: hacerlos en `plantillas-directorio` y subirlos. El pull request se
   actualiza solo.

## Pendientes

- **No borrar la rama `plantillas-directorio`** mientras el pull request esté abierto: se
  cerraría.
- Si se vuelve a tocar la rama: cuatro comprobaciones nuestras de `test_series_dirs.py`
  fallan con `LANGUAGE=EN`, porque esperan textos en español. Es solo la prueba, pero el
  pull request no lo cuenta (detalle en `docs/pruebas.md`).
- Sin probar con gestores reales: qBittorrent, Deluge y Download Station.
- Buscar las carpetas que ya existen en el disco queda para un posible segundo pull
  request (ver el historial del 1 dic).
- La instalación en el servidor se lleva en el repo del servidor, no aquí.
