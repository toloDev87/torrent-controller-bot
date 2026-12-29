# Changelog

## 0.1.1 — 29 dic 2026

- **Películas con el año entre corchetes** (29 dic 2026): `Dune [2021] [1080p]` va a su carpeta de películas, como ya hacía `Dune (2021)`. Antes el bot creía que no tenía año y la dejaba con lo demás.

## 0.1.0 — 29 dic 2026

- **Series que ya están en el disco** (29 dic 2026): con la biblioteca montada en solo lectura, el bot usa la carpeta que ya existe (`The Bear (2022)`) aunque el torrent no diga el año y la serie ya no esté en el gestor, en vez de crear otra. En `/settings` → 📺 Series dice cuántas series ve, o qué carpeta no puede leer. Si solo hay carpetas con un nombre parecido (`The Office (US)` para `The Office`), pregunta: ofrece hasta tres y «➕ Crear carpeta nueva».
- **«Versión propia» en `main`** (9 dic 2026): el autor cerró el pull request sin incorporarlo, así que `main` pasa a ser nuestra versión: código del autor + plantillas de carpeta + arreglos (pack de temporadas, mover con series, una sola vía para colocar descargas, carpetas dobles) + nuestra documentación. Detalle y decisión en [`docs/historial/2026-12-09-version-propia.md`](docs/historial/2026-12-09-version-propia.md). Imagen propia: `ghcr.io/tolodev87/torrent-controller-bot`.
