# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-12-02-textos-y-marca-de-donde-se-guarda.md`](docs/historial/2026-12-02-textos-y-marca-de-donde-se-guarda.md).

**Fecha:** 2 de diciembre de 2026

**Estado:** las **plantillas de carpeta** y su menú nuevo, «📂 Dónde se guarda», están
hechos en la rama `plantillas-directorio` (último commit `0711f7a`, subida). Pasan las
seis baterías sin conexión. Falta probar los últimos cambios en Telegram con un gestor
real y abrir el pull request. El autor aún no ha contestado al mensaje del 30 nov.

**Repo:** esta carpeta es el **fork** `toloDev87/torrent-controller-bot` (público, topic
`cat-bots`). `main` = código del autor + nuestra documentación; `upstream` = el repo
oficial. Ramas y reglas en `AGENTS.md`.

## Siguiente paso

1. **Probar la rama con un Transmission de usar y tirar** y el bot en Telegram (lista de
   qué probar en `docs/plantillas-de-directorio.md`). En este Mac no hay Docker ni
   Homebrew: recomendado montarlo aparte en el servidor, solo para pruebas.
2. Escribir al autor (borrador en `docs/plantillas-de-directorio.md`) y abrir el pull
   request desde GitBoard. Avisarle de que cambian su menú y varias de sus pruebas.

## Pendientes

- Buscar las carpetas que ya existen en el disco queda para un posible segundo pull
  request (ver el historial del 1 dic).
- La instalación en el servidor se lleva en el repo del servidor, no aquí.
