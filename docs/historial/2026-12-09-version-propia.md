# 9 dic 2026 — El autor cierra el pull request: versión propia

## Lo que pasó

El 4 dic el autor cerró el pull request
[dgongut/torrent-controller-bot#1](https://github.com/dgongut/torrent-controller-bot/pull/1)
sin incorporarlo. Sus motivos:

- **Películas:** en modo automático, lo que no es serie ya va a la carpeta por defecto.
  Adivinar qué es una película falla (`Planet.Earth.II.2016…` acabaría en `Películas/2016`).
- **Subcarpetas por temporada:** Plex, Jellyfin y Kodi sacan la temporada del nombre del
  archivo. Y encontró un fallo: un pack `S01-S03` en `The Bear/`, junto a
  `The Bear/Season 1`, hacía que la serie estuviera «en varias carpetas» y los episodios
  siguientes dejaban de colocarse solos.
- **Plantillas personalizadas:** quiere un bot sencillo; ordenar la biblioteca a ese nivel
  es terreno de Sonarr y Radarr.

Le gustó una parte: en modo «Preguntarme», ofrecer primero con ✨ la carpeta de una serie
nueva. Dijo que quizá la incorpore y que citaría al autor de la idea.

## Decisión

Se descartaron Sonarr y Radarr (el usuario quiere seguir con las funciones del bot) y
también usar el bot oficial tal cual. **`main` pasa a ser la versión propia**: el código
del autor, nuestras plantillas de carpeta y nuestra documentación. Las versiones nuevas del
autor se traen con «Traer cambios del original» en `main`, cuando interese (no con cada
versión), resolviendo los choques y pasando las baterías.

Regla que sale de aquí: **tocar el código del autor lo justo**. Cada cambio en sus
archivos es un posible choque al traer sus versiones; por eso no se arreglaron los
detalles menores de `docs/observaciones.md`.

## Lo hecho

1. **Mezcla** de la rama `plantillas-directorio` (commit `0711f7a`) en `main`, sin choques.
2. **Fallo del pack de temporadas** (el que encontró el autor): la carpeta de la serie que
   contiene carpetas de temporada ya no cuenta como otro sitio. Una serie que solo tenía un
   pack recibe la carpeta de temporada de la plantilla; si ya tiene carpetas de temporada
   con otro nombre (`Season 1` frente a `Temporada`), se respetan.
3. **Mover automático + series** (fallo también del bot original): con el mover activo,
   una serie en el disco grande hacía que el episodio nuevo se descargara directamente
   allí, y una serie con episodios en los dos discos dejaba de colocarse sola. Ahora lo que
   va a una carpeta del destino del mover se descarga en la misma carpeta del origen
   (`download_place`). Vale también para películas y para la carpeta de series nuevas.
4. **Una sola vía** (`auto_place`): una función decide dónde va cada descarga (serie
   conocida, serie nueva o película), la añada el bot o llegue de fuera. Antes, las
   películas añadidas fuera del bot no se colocaban.
5. **Carpetas dobles**: si la última carpeta de la plantilla es la de la película (lleva
   `{titulo}`) o la de la temporada de un pack de una temporada, y el torrent trae carpeta
   propia, se usa la suya. Con `.torrent` se decide al añadir; con un magnet, se recoloca
   al llegar sus datos (`place_in_parent_later`).
6. **Menú**: «También lo añadido fuera del bot» pasa a la pantalla principal de
   «📂 Dónde se guarda» (vale para series y películas) y apagar «Guardar cada serie en su
   carpeta» ya no la apaga.
7. **Pruebas en inglés**: las cuatro comprobaciones nuestras que esperaban textos en
   español ya comparan con el idioma del bot.
8. **Imagen propia**: `Dockerfile_fork` (construye con el código del repo) y el workflow
   `.github/workflows/fork-image.yml`, que pasa las seis baterías y, si pasan, publica
   `ghcr.io/tolodev87/torrent-controller-bot` (`latest`, `<versión>-fork` y `sha-…`),
   para amd64 y arm64. No se tocaron el `Dockerfile` ni el workflow del autor.

## Comprobado y sin comprobar

- Las seis baterías pasan con `LANGUAGE=ES`; `test_series_dirs` llega a 930
  comprobaciones y `test_callbacks` a 7.976 pantallas. Con `LANGUAGE=EN` fallan una
  comprobación de `test_callbacks` y otra de `test_monitor`, que fallan igual en el código
  del autor (esperan `T1`/`T2` de temporada y en inglés sale `S1`/`S2`).
- La imagen no se construyó en local (este Mac no tiene Docker) ni se revisó el workflow
  con `actionlint` (los permisos no dejaron descargarlo); se validó el YAML y se
  ejecutaron sus comandos.
- Sin probar en Telegram ni con gestores reales.
