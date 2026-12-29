# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-12-29-peliculas-ano-entre-corchetes.md`](docs/historial/2026-12-29-peliculas-ano-entre-corchetes.md).

**Fecha:** 29 de diciembre de 2026

**Estado:** `main` es la versión propia, con su imagen pública en
`ghcr.io/tolodev87/torrent-controller-bot`, que ya usa el servidor. Las series que ya están en el
disco, y las de nombre parecido, funcionan en Telegram con Transmission. Las películas, también con
el año entre corchetes, funcionan contra un Transmission real de prueba, con Telegram simulado. Las
seis baterías pasan.

**Repo:** fork público `toloDev87/torrent-controller-bot` (topic `cat-bots`). Ramas,
remotos y reglas en `AGENTS.md`.

## Siguiente paso

Con la imagen que incluya el año entre corchetes puesta en el servidor, añadir una película desde
Telegram y ver que llega a su carpeta. Si queda en error, mirar los permisos de esa carpeta.

## Pendientes

- Sin probar con gestores reales: qBittorrent, Deluge y Download Station.
- Opcional: contestar al autor ofreciendo un pull request pequeño solo con lo de ✨.
- Fuera por ahora: títulos traducidos (pedirían TMDB o Plex), unir carpetas ya duplicadas y buscar
  películas en el disco.
