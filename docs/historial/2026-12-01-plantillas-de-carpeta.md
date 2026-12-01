# Plantillas de carpeta: diseño y decisiones (1 dic 2026)

Cómo se llegó a lo programado en la rama `plantillas-directorio` (commit `8a5506e`).
El estado actual está en [`../plantillas-de-directorio.md`](../plantillas-de-directorio.md).

## De la idea al enfoque

- **Idea inicial (30 nov):** plantillas que deciden la carpeta de cada descarga, con
  rutas completas (`/media/Peliculas/{año}`) y tres plantillas (película, episodio,
  temporada).
- **Enfoque (30 nov):** el bot ya manda cada serie nueva a `<new_series_dir>/Título (Año)`
  con protecciones (`claim_new_series_folder`, `new_series_folder_taken`,
  `new_series_dir_problem`). Mejor **ampliar eso** que montar un sistema aparte: una
  plantilla cambia ese nombre fijo y se añade otra para películas.
- **La carpeta principal se elige con botones** y la plantilla solo da el nombre de lo
  que va dentro: nada de escribir rutas completas.

## Decisiones del usuario (1 dic)

- **Imprescindibles desde el principio:** subcarpeta por temporada y películas por año.
  Por eso la plantilla admite `/` para separar carpetas.
- **Todo configurable**, vacío por defecto: sin tocar nada, el bot hace lo de siempre.
- **Buscar en el disco las carpetas que ya existen** (montando la biblioteca de solo
  lectura o preguntando a Plex/Jellyfin): fuera de este pull request; posible segundo.
- **Películas:** el usuario usará la plantilla `{año}` (sin carpeta por película).

## Descartado al programar

**Usar la carpeta que trae el torrent como último nivel** (guardar un pack en
`Series/The Bear` y renombrar su carpeta a `Temporada 2`). Se aprobó el 1 dic, pero al
leer el código salieron dos problemas:

1. El bot apuntaría la serie en `Series/The Bear`, así que el siguiente episodio suelto
   de la temporada 2 caería ahí y no en `Temporada 2`.
2. Choca con el renombrado automático, que también renombra esa carpeta.

Se deja la carpeta del torrent dentro de la de la plantilla, como ya pasa con las series
nuevas. Sacar los vídeos de esa carpeta no es posible con Transmission ni Download
Station sin que el torrent deje de compartirse (solo renombran en el sitio).

## Decidido sin preguntar

- Con categoría automática de qBittorrent manda la categoría.
- Si a un torrent le falta un dato, se queda en la última carpeta que se puede formar.
- Los nombres se limpian con `_FOLDER_UNSAFE`, como ya hacía el bot.
- Si el gestor no puede crear la carpeta, se descarga donde iba y el mensaje lo dice.
- Si la carpeta ya existe en el disco, el gestor la usa: no da error.
