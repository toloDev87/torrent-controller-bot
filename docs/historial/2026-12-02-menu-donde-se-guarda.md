# Menú «Dónde se guarda»: decisiones (2 dic 2026)

Rama `plantillas-directorio`, commit `434b29b`. Cómo funciona ahora:
[`../plantillas-de-directorio.md`](../plantillas-de-directorio.md).

## El problema

Con Transmission y las plantillas, «Al añadir» pasaba de 5 a 9 botones, todos con la misma
importancia. Además había que escribir plantillas como `{titulo}[ ({año})]`.

## Decisiones del usuario

- **Por tipo de descarga:** Series, Películas y Lo demás, cada una con su pantalla.
- **En Ajustes, «📂 Dónde se guarda»**, sin decir el modo al lado.
- **Dos botones de modo:** «Automático» y «Preguntarme».
- **El orden se elige con un ejemplo.** Escribirlo queda en «Personalizado».
- **Los campos se muestran en español** (`{año}`), aunque se admiten en los dos idiomas.
- **Todo en nuestra rama**, también lo que cambia el menú del autor.

## Arreglado de paso

- `/Season` salía en azul porque Telegram lo tomaba por un comando. Ahora los ejemplos
  van como código.

## Decidido sin preguntar

- Sin categorías, «Lo demás» abre directamente la elección de carpeta.
- Con categoría automática, la pantalla solo dice que decide ella.
- Los botones del menú viejo que queden en mensajes antiguos siguen cambiando el modo.
- Los dos fallos de `test_callbacks.py` en inglés se dejan: son de la prueba del autor,
  no del bot.
