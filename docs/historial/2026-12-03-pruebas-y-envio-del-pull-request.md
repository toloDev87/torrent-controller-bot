# Pruebas en Telegram y envío del pull request (3 dic 2026)

Pull request: [dgongut/torrent-controller-bot#1](https://github.com/dgongut/torrent-controller-bot/pull/1),
rama `plantillas-directorio`, commit `0711f7a`. Cómo funciona:
[`../plantillas-de-directorio.md`](../plantillas-de-directorio.md).

## Qué probó el usuario (Transmission y Telegram)

| Prueba | Resultado |
|---|---|
| Varias películas y una serie nueva de tres temporadas | Bien |
| ↩️ Deshacer en una película | Bien |
| «Preguntarme»: la carpeta de la plantilla, la primera y con ✨ | Bien |
| Un capítulo de una temporada nueva, en una serie que ya estaba | Bien: `Season 4`, al lado |
| Menú: el ✅ en lo elegido y ningún `/Season` en azul | Bien |
| Ajustes anteriores conservados | Sin confirmar. En el código solo se añaden tres ajustes; no se quita ni se renombra ninguno |

## Decisiones del usuario

- **La carpeta que trae el torrent se queda como está.** Un pack de temporada queda en
  `Serie/Season 1/Serie - Season 1/`. Se valoró no crear `Season` cuando el torrent ya trae
  carpeta, pero complicaba mucho el bot y no lo arreglaba todo: un capítulo con carpeta
  propia seguiría igual. El pull request lo cuenta como limitación conocida.
- **El pull request se envía sin esperar respuesta del autor** al mensaje del 30 nov.

## Aclarado

- **El año puede no coincidir con el que se ve.** Un `.torrent` tiene dos nombres: el del
  archivo, que sale en la pregunta, y el de dentro, que usa el bot para elegir la carpeta
  (ya era así en el original). Se vio un caso con 2025 fuera y 2024 dentro. No es un fallo.
- **En «Preguntarme» siguen saliendo Series y Películas:** de ahí sale la carpeta con ✨.
  «Lo demás» se oculta porque solo se usa en automático.
