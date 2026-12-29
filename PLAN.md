# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-12-29-series-en-el-disco.md`](docs/historial/2026-12-29-series-en-el-disco.md).

**Fecha:** 29 de diciembre de 2026

**Estado:** `main` es la versión propia, con su imagen pública en
`ghcr.io/tolodev87/torrent-controller-bot`, que ya usa el servidor. Las series que ya están en el
disco, y las de nombre parecido, funcionan en Telegram con Transmission. Las seis baterías pasan.

**Repo:** fork público `toloDev87/torrent-controller-bot` (topic `cat-bots`). Ramas,
remotos y reglas en `AGENTS.md`.

## Siguiente paso

Decidir si se pone `TELEMETRY=false` en el servidor: la telemetría del autor viene activada.

## Pendientes

- Sin probar con gestores reales: qBittorrent, Deluge y Download Station. Con Transmission, sin
  confirmar las películas ni lo añadido fuera del bot.
- Un magnet añadido **fuera** del bot no se recoloca si trae carpeta propia: queda una
  carpeta más adentro (`The Matrix (1999)/The.Matrix…/`).
- Opcional: contestar al autor ofreciendo un pull request pequeño solo con lo de ✨.
- Fuera por ahora: títulos traducidos (pedirían TMDB o Plex), unir carpetas ya duplicadas y buscar
  películas en el disco.
