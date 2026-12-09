# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-12-09-version-propia.md`](docs/historial/2026-12-09-version-propia.md).

**Fecha:** 9 de diciembre de 2026

**Estado:** el autor cerró el pull request, así que **`main` es ahora la versión propia**:
código del autor + plantillas de carpeta + arreglos (pack de temporadas, mover con series,
una sola vía para colocar descargas, carpetas dobles) + nuestra documentación. Las seis
baterías pasan. Preparado el workflow que publica la imagen en
`ghcr.io/tolodev87/torrent-controller-bot`, pero aún no se ha ejecutado en GitHub.

**Repo:** fork público `toloDev87/torrent-controller-bot` (topic `cat-bots`). Ramas,
remotos y reglas en `AGENTS.md`.

## Siguiente paso

1. Hacer el commit (es una mezcla) y subirlo con GitBoard.
2. En GitHub: activar Actions en el fork, desactivar el workflow del autor
   «Docker Hub description» y, cuando salga la primera imagen, hacerla pública
   (Packages → `torrent-controller-bot` → Package settings).
3. En el repo del servidor: cambiar la imagen oficial por la nuestra y probar en Telegram
   las plantillas, el mover con series y lo añadido fuera del bot.

## Pendientes

- Sin probar en Telegram ni con gestores reales. Ni qBittorrent, ni Deluge, ni Download
  Station.
- Un magnet añadido **fuera** del bot no se recoloca si trae carpeta propia: queda una
  carpeta más adentro (`The Matrix (1999)/The.Matrix…/`).
- Opcional: contestar al autor ofreciendo un pull request pequeño solo con lo de ✨.
- La rama `plantillas-directorio` ya se puede borrar (el pull request está cerrado).
- Telemetría del autor activada por defecto: decidir si se pone `TELEMETRY=false` en el
  servidor.
- Buscar las carpetas que ya existen en el disco: idea aparcada (historial del 1 dic).
