# torrent-controller-bot — Estado actual

> Solo el presente. Mapa de la documentación en [`AGENTS.md`](AGENTS.md). Lo último
> cerrado, en [`docs/historial/2026-12-01-plantillas-de-carpeta.md`](docs/historial/2026-12-01-plantillas-de-carpeta.md).

**Fecha:** 1 de diciembre de 2026

**Estado:** las **plantillas de carpeta** están programadas y revisadas en la rama
`plantillas-directorio` (último commit `6941ffa`, subida): plantilla para las series
nuevas (también con subcarpeta por temporada) y carpeta de películas, una por año por
defecto (`{año}`). Los ajustes salen en los dos modos (automático y preguntando). Pasan
las seis baterías sin conexión. Falta probarlo con un gestor real y abrir el pull
request. El autor aún no ha contestado al mensaje del 30 nov. Detalle en
`docs/plantillas-de-directorio.md`.

**Repo:** esta carpeta es ya el **fork** `toloDev87/torrent-controller-bot` (público,
topic `cat-bots`). `main` = código del autor + nuestra documentación; `upstream` = el
repo oficial. Ramas y reglas en `AGENTS.md`.

## Siguiente paso

1. **Probar la rama con un Transmission de usar y tirar** y el bot en Telegram (lista de
   qué probar en `docs/plantillas-de-directorio.md`). En este Mac no hay Docker ni
   Homebrew: recomendado montarlo aparte en el servidor, solo para pruebas.
2. Escribir al autor (borrador en `docs/plantillas-de-directorio.md`) y abrir el pull
   request desde GitBoard. Avisarle de que se ha cambiado una prueba suya (ver ese
   documento).

## Pendientes

- Buscar las carpetas que ya existen en el disco queda para un posible segundo pull
  request (ver el historial del 1 dic).
- La instalación en el servidor se lleva en el repo del servidor, no aquí.
