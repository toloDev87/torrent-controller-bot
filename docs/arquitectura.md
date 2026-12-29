# Arquitectura

Cómo está hecho por dentro el bot original (v1.16.6). Rutas relativas a la raíz de
[dgongut/torrent-controller-bot](https://github.com/dgongut/torrent-controller-bot).

## Visión general

```text
 Telegram ──(long polling)──► torrent-controller-bot.py ──► LazyClient ──► Cliente concreto ──(HTTP/RPC)──► Gestor
    ▲                               │     │      │                         (transmission_client,
    │                               │     │      │                          qbittorrent_client,
    └──── MessageQueue ◄────────────┘     │      │                          deluge_client,
          (envía con pausa                │      │                          synology_client)
           y reintentos)                  │      └──► bot_settings / tracker_limits / add_queue ──► /config
                                          └──► name_parser (renombrado)  ·  telemetry (estadísticas)
```

- **Python** sobre **Alpine** en Docker, sin `pyproject.toml`: dependencias en
  `requirements.txt`.
- **Telegram** con `pyTelegramBotAPI` (`telebot`) en modo *long polling*
  (`infinity_polling(timeout=60)`): no necesita puertos abiertos ni webhook.
- **Un solo proceso** con varios hilos. Sin base de datos: estado en memoria y en
  JSON dentro de `/config`.

## Archivos

| Archivo | Líneas | Papel |
|---|---:|---|
| `torrent-controller-bot.py` | 8.117 | Todo el bot: arranque, comandos, botones, pantallas, flujos, monitor |
| `config.py` | 125 | Lee las variables de entorno y define las constantes (tiempos, límites, filtros) |
| `bot_settings.py` | 123 | Ajustes persistentes en `/config/settings.json` |
| `message_queue.py` | 136 | Cola de envíos a Telegram con pausa y reintentos |
| `add_queue.py` | 252 | Cola en disco de añadidos que no llegaron al gestor |
| `tracker_limits.py` | 221 | Reglas de límites por tracker y a qué torrents se aplicaron |
| `auto_mover.py` | 171 | Decisiones del mover automático (lógica pura, sin E/S) |
| `series_library.py` | 131 | Carpetas de series que hay en el disco y cuáles se parecen a un título (solo lee; nuestro, no del autor) |
| `logger.py` | 81 | Log por consola que oculta el token del bot |
| `torrent_clients/base.py` | 527 | Interfaz común `TorrentClient`, tipos y utilidades |
| `torrent_clients/factory.py` | 65 | Elige el cliente según `TORRENT_CLIENT` |
| `torrent_clients/lazy.py` | 146 | Cliente que se conecta cuando el gestor responde |
| `torrent_clients/transmission_client.py` | 562 | Transmission (librería `transmission-rpc`) |
| `torrent_clients/qbittorrent_client.py` | 869 | qBittorrent (Web API v2 con `requests`) |
| `torrent_clients/deluge_client.py` | 789 | Deluge (JSON-RPC de la Web UI con `requests`) |
| `torrent_clients/synology_client.py` | 1.907 | Download Station (API web de DSM con `requests`) |
| `locale/es.json`, `locale/en.json` | 606 | Textos (604 claves en cada idioma) |
| `test_*.py` | ~12.000 | Ocho baterías de pruebas (ver [`pruebas.md`](pruebas.md)) |

## Dependencias

| Paquete | Versión | Origen |
|---|---|---|
| `pyTelegramBotAPI` | 4.37.1 | PyPI |
| `transmission-rpc` | 7.0.12 | PyPI |
| `requests` | 2.34.2 | PyPI |
| `dgongut-name-parser` | 1.1.0 | GitHub del autor, fijado a un **commit** |
| `dgongut-telemetry` | client-v1.0.0 | GitHub del autor, fijado a una **etiqueta** (puede moverse) |

- **`name_parser`** (≈1.500 líneas): reconoce películas y series en un nombre y aplica
  las plantillas de renombrado. También decide si dos nombres son la misma serie y
  qué carpeta proponer (`series_identity`, `series_dir_candidates`, `series_auto_dir`).
- **`telemetry`**: un módulo sin dependencias que envía un resumen diario a
  `telemetry.dgongut.com` (ver [`seguridad-y-privacidad.md`](seguridad-y-privacidad.md)).

## El archivo principal por secciones

`torrent-controller-bot.py` está dividido con comentarios de sección:

| Líneas aprox. | Sección | Qué contiene |
|---|---|---|
| 1–170 | Arranque | Importaciones, traducciones (`get_text`), renombrado, validación de variables, creación del bot y del cliente |
| 171–390 | Utilidades | `build_call`, paginación, `is_authorized`, recorte de textos a 4.096 caracteres, `notify` |
| 389–750 | Contextos en memoria | Búsquedas, filtros, navegación, preguntas pendientes, ids estables de carpetas |
| 752–1.350 | Panel, pantallas vivas, listado y detalle | |
| 1.351–2.100 | Archivos del torrent | Navegar, prioridades, renombrar carpeta/archivos en lote |
| 2.098–2.620 | Trackers y límites | Filtro por tracker, ratio por torrent, límites por tracker |
| 2.621–3.150 | Carpetas y series | Carpetas favoritas, carpeta de la serie, series nuevas |
| 3.153–4.260 | Ajustes y mover automático | `/settings` y toda la pantalla y ejecución del mover |
| 4.258–4.485 | Estadísticas y plantillas | |
| 4.486–5.160 | Añadir torrent y sustituir | Flujo de añadir, renombrado automático, sustituir versión anterior |
| 5.160–5.620 | Cola de añadidos | Qué es un error temporal, reintentos, mensajes |
| 5.620–6.350 | Límites globales, acciones masivas y preguntas | Respuestas a preguntas del bot (rutas, nombres…) y entrega de movimientos |
| 6.354–6.797 | Comandos | `/start`, `/list`, ficheros, enlaces, texto libre |
| 6.797–7.760 | Botones | `handle_callback` y `dispatch_callback`, una cadena de `elif` con ~110 acciones |
| 7.759–8.117 | Monitor y `main` | Monitor de torrents, aviso de arranque, *heartbeat*, menú de comandos |

## Hilos

| Hilo | Qué hace | Ritmo |
|---|---|---|
| Principal | `bot.infinity_polling`: recibe mensajes y pulsaciones | Continuo |
| `MessageQueue` | Envía a Telegram con 0,3 s entre mensajes | Continuo |
| `torrent_monitor` | Detecta completados, errores, añadidos externos, paradas por ratio; aplica límites por tracker; lanza el mover | Cada 30 s (mover, cada 300 s) |
| `add_queue_worker` | Reintenta los añadidos en cola | Según la espera (30 s → 10 min); si no, cada 60 s |
| Telemetría | Envía el resumen diario | Se despierta cada 10 min |
| Puntuales | Pantallas vivas, entrega de movimientos (reintenta cada 60 s hasta 2 h), renombrado diferido de magnets, descarga de URLs | Bajo demanda |

## Flujos importantes

### Botones (`callback_data`)

Cada botón lleva un texto `accion|arg1|arg2…` creado con `build_call`. Telegram
limita ese texto a **64 bytes**, así que lo largo (una búsqueda, un tracker, una
ruta) se guarda en memoria con un **id corto** y el botón solo lleva el id. Las
carpetas y categorías usan un id estable (8 caracteres del SHA-1 del nombre) y se
recuerdan en `/config/dir_ids.json`, para que un botón antiguo nunca mueva datos a
otra carpeta tras un reinicio. Los contextos en memoria caducan en 1 hora; las
preguntas pendientes, en 10 minutos.

### Cliente perezoso (`LazyClient`)

Sustituye al cliente real desde el arranque. Mientras el gestor no responde, cada
llamada intenta conectar y, si falla, lanza el mismo error que un gestor caído (el
resto del bot ya sabe tratarlo). No reintenta antes de 10 s, y si el gestor
**rechaza** las credenciales espera 5, 15 y 60 minutos, porque los gestores bloquean
tras varios fallos (qBittorrent a los 5, DSM a los 10 en 5 minutos). Las capacidades
(`supports_*`) se leen de la clase antes de conectar.

### Interfaz común de clientes

`TorrentClient` (en `base.py`) define lo que el bot puede pedir: listar, detalle,
añadir, pausar, mover, renombrar, límites… Cada gestor declara sus **capacidades**
como atributos de clase (`supports_rename`, `supports_categories`,
`file_priority_levels`…) y el bot oculta los botones de lo que no sabe hacer. Los
errores se normalizan en `TorrentClientError` y subclases:

- `LoginRefusedError`: el gestor rechaza las credenciales (no insistir).
- `PermanentTorrentError`: reintentar no sirve.
- `DuplicateTorrentError`: el torrent ya estaba (lleva su id).
- `RestartRequiredError`: hay que reiniciar el gestor (Deluge 2.2).

El id de cada torrent es el *info hash* (sobrevive a reinicios del gestor). Para saber
qué torrent del gestor corresponde a lo que se acaba de añadir, se calculan los
hashes posibles del magnet o del `.torrent` (`expected_torrent_ids`), incluidos los de
BitTorrent v2.

### Monitor de torrents

Cada 30 s pide la lista y la compara con la anterior:

- La **primera pasada solo crea la referencia**, para no avisar de nada al reiniciar el
  bot. Durante las 10 pasadas siguientes sigue absorbiendo torrents que el gestor ya
  tenía (un gestor recién arrancado los lista poco a poco).
- Distingue **lo que añadió el bot** (registrado en `_bot_added_ids`), lo que llegó de
  la cola o tarde, y lo **externo**.
- **Completado** = progreso 100 % con tamaño > 0, pero ignorando los saltos
  100 → 0 → 100 de una verificación.
- **Parado por límite** = estaba compartiendo y ahora está pausado, salvo que fuera
  forzado (en ese caso lo pausó una persona).
- Detecta un torrent **borrado y vuelto a añadir** con el mismo hash por su fecha de
  alta, y lo trata como nuevo.

### Cola de añadidos

Si añadir falla por un error temporal (tiempo agotado, conexión rechazada), el
torrent se guarda en `/config/add_queue` y el mensaje lo dice. Un hilo lo reintenta
con esperas crecientes (30 s, 1, 2, 5, 10 min) hasta 24 h. Si el monitor ve aparecer
el torrent en el gestor (porque sí llegó), lo da por añadido sin volver a enviarlo.

### Mover automático

`auto_mover.py` solo decide (fácil de probar): filtra los torrents del origen, agrupa
los que comparten datos (misma carpeta y nombre), descarta los no aptos, ordena por
antigüedad y escoge hasta liberar el espacio deseado. El bot ejecuta los movimientos,
vigila que terminen (cada 10 s, hasta 24 h) y se desactiva solo si algo falla.

### Envíos a Telegram

`MessageQueue` respeta el `retry_after` de Telegram cuando limita (error 429) y
**solo reintenta si es seguro que el mensaje no llegó** (fallo al conectar), para no
duplicar mensajes.

## Persistencia

Sin base de datos. Todo se escribe en JSON con escritura atómica (archivo temporal +
`os.replace`). Los ajustes desconocidos se ignoran y los que faltan toman su valor por
defecto, así que actualizar nunca rompe un `settings.json` antiguo. Lista de archivos
en [`instalacion-y-configuracion.md`](instalacion-y-configuracion.md#4-la-carpeta-config).

## Traducciones

`get_text(clave, *args)` busca la clave en el idioma configurado, si no en inglés, y
sustituye `$1`, `$2`… en una sola pasada (para que un nombre con `$2` no se rompa).
Los mensajes usan HTML de Telegram y los nombres se escapan con `html.escape`.

## Estilo del código

- Comentarios y nombres en inglés, muy explicativos (casi cada función cuenta *por qué*
  hace lo que hace y qué fallo real evitó).
- Tabuladores para sangrar.
- Sin tipado, sin linter configurado, sin `pyproject.toml`.
- Sin dependencias de pruebas: cada batería es un script que se ejecuta con `python3`.
