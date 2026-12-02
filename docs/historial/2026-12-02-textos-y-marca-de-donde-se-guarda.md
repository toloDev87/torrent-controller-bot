# Textos y ✅ en «Dónde se guarda»: decisiones (2 dic 2026)

Rama `plantillas-directorio`, commit `0711f7a`. Cómo funciona ahora:
[`../plantillas-de-directorio.md`](../plantillas-de-directorio.md).

## El problema

El usuario vio el menú en su bot y dos cosas le confundían: los nombres «Cambiar carpeta»
y «Cambiar orden», y que la carpeta elegida en «Lo demás» no llevara el ✅.

## Decisiones del usuario

- **«Subcarpetas»** en lugar de «Orden».
- **«Carpeta principal»** en lugar de «Carpeta», en Series y Películas. Se descartó
  «Carpeta por defecto»: parecía que ahí iba lo que el bot no reconoce, y eso va a
  «Lo demás».
- **Los ejemplos van numerados:** «Ejemplo 1: …», en los botones.
- **La carpeta elegida en «Lo demás» lleva ✅.**

## Decidido sin preguntar

- Los números salen también en el texto de encima de los botones.
- El ✅ se añadió también a la carpeta de Series, a la de Películas y a la categoría
  automática, porque les pasaba lo mismo.
- Si no hay nada elegido, el ✅ sale en la primera opción.
- La carpeta en uso sale en la lista aunque se haya escrito a mano.
- «Lo demás» conserva «Cambiar carpeta».
- En el código, los nombres internos siguen diciendo `ORDER`.
