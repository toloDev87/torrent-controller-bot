# 30-11-2026 — Investigación del bot, propuesta al autor y fork

## Investigación

- Revisado a fondo `dgongut/torrent-controller-bot` v1.16.6 (`5e553df`) y sus dos
  dependencias del mismo autor (`name-parser` 1.1.0 y `telemetry` client-v1.0.0).
  Resultado en `docs/` (funcionalidades, instalación, arquitectura, clientes, pruebas,
  seguridad y observaciones).
- Las baterías de pruebas **no se ejecutaron**: los permisos de la sesión bloquearon lanzar
  código descargado de un tercero. Las dependencias sí se instalaron e importaron bien.

## Instalación

- Se decidió cómo instalar el bot en un servidor propio (Transmission + bot en Docker).
  Ese plan se documenta en el repo del servidor, no aquí: este fork es público.

## Lo que el bot oficial no hace

- **Películas por año** (`/Peliculas/{año}`): no hay reglas de carpeta por tipo; solo una
  carpeta automática fija (o una categoría en qBittorrent).
- **Series:** sí lleva episodios a la carpeta de su serie y temporada, y las temporadas
  completas a la de la serie, pero **solo encuentra carpetas mirando otros torrents de su
  propio gestor**, no el disco. Con un Transmission nuevo no conocería las series existentes.

## Propuesta al autor

- Idea: **plantillas de directorio** (detalle en `docs/plantillas-de-directorio.md`).
- Mensaje enviado al autor por Telegram el 30-11-2026. A la espera de respuesta.

## Repo

- El repo anterior de GitHub `toloDev87/torrent-controller-bot` lo había creado GitBoard
  vacío y no era un fork, así que no servía para pull requests: el usuario lo borró.
- El 30-11-2026 se creó el **fork real** con el mismo nombre (topic `cat-bots`) y esta
  carpeta pasó a ser ese fork: `main` = código del autor + esta documentación. Los dos
  commits anteriores (solo documentación) se descartaron, porque todo su contenido pasó
  al fork o al repo del servidor. El `README.md` propio se quitó (queda el del autor).
