# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-12-29-series-en-el-disco.md`](docs/historial/2026-12-29-series-en-el-disco.md).

**Fecha:** 29 de diciembre de 2026

**Estado:** `main` es la versión propia, con su imagen pública en
`ghcr.io/tolodev87/torrent-controller-bot`, que ya usa el servidor. Sin commit todavía: el bot
encuentra en el disco las series sin torrents en el gestor, lo cuenta en 📺 Series y, si solo hay
carpetas con un nombre parecido, pregunta. Las seis baterías pasan.

**Repo:** fork público `toloDev87/torrent-controller-bot` (topic `cat-bots`). Ramas,
remotos y reglas en `AGENTS.md`.

## Siguiente paso

Publicar y probar las series que ya están en el disco (el código y la documentación están hechos):

1. Commit y push (un solo commit con todo), y esperar la imagen (Actions → «Fork image»).
2. Montar la carpeta en el servidor (pasos en su repo).
3. Probar en Telegram los dos modos, también con una serie de nombre parecido. 📺 Series tiene que
   decir cuántas series ve; si dice 0 o que no puede leerla, falla el montaje o los permisos.

Fuera: títulos traducidos (pedirían TMDB o Plex), unir carpetas ya duplicadas y películas.

## Pendientes

- Sin probar en Telegram ni con gestores reales. Ni qBittorrent, ni Deluge, ni Download
  Station.
- Un magnet añadido **fuera** del bot no se recoloca si trae carpeta propia: queda una
  carpeta más adentro (`The Matrix (1999)/The.Matrix…/`).
- Opcional: contestar al autor ofreciendo un pull request pequeño solo con lo de ✨.
- Telemetría del autor activada por defecto: decidir si se pone `TELEMETRY=false` en el
  servidor.
