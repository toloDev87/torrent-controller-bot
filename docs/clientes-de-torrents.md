# Clientes de torrents

Cómo habla el bot original con cada gestor (carpeta `torrent_clients/`). Todos
implementan la interfaz `TorrentClient` de `base.py`; el detalle de esa interfaz
está en [`arquitectura.md`](arquitectura.md#interfaz-común-de-clientes).

Añadir un gestor nuevo = una clase que implemente `TorrentClient`, sus capacidades
como atributos de clase y una entrada en `factory.py`.

## Resumen

| | Transmission | qBittorrent | Deluge | Download Station |
|---|---|---|---|---|
| Archivo | `transmission_client.py` | `qbittorrent_client.py` | `deluge_client.py` | `synology_client.py` |
| API | RPC de Transmission | Web API v2 (`/api/v2`) | JSON-RPC de la Web UI (`/json`) | API web de DSM (`/webapi`) |
| Librería | `transmission-rpc` | `requests` | `requests` | `requests` |
| Puerto por defecto | 9091 | 8080 | 8112 | 5000 / 5001 |
| Credenciales | usuario + contraseña | usuario + contraseña | **solo contraseña** | usuario + contraseña de DSM |
| Capacidades desactivadas | — | prioridad baja de archivos | modo tortuga | renombrar, verificar, reanunciar, ratio, velocidad por torrent, modo tortuga, última actividad |

## Transmission

- Pide al listar solo los campos ligeros (`LIGHT_FIELDS`) para que con miles de
  torrents la respuesta sea pequeña; el detalle pide también archivos, pares y trackers.
- Distingue **401** (usuario o contraseña mal) de **403** (Transmission no deja entrar
  a la IP del bot por su lista blanca, aunque la contraseña sea buena).
- El progreso se calcula con los **bytes que faltan**, no solo el porcentaje: un torrent
  enorme al 99,999 % no se da por terminado.
- **Mientras mueve datos entre discos no responde a nada.** El bot da error de conexión
  hasta que termina; lo enviado mientras tanto va a la cola. Las órdenes de mover
  tienen un tiempo de espera largo (300 s).
- Modo de ratio: global, propio del torrent o sin límite (`seedRatioMode` 0/1/2).
- Al quitar al llegar al límite, solo cuenta el límite de **ratio**.

## qBittorrent

- Para saber qué hash tiene lo que acaba de añadir, le pone una **etiqueta temporal**
  `tcb-xxxxxxxx` y luego la borra (con `deleteTags`, para que no se acumulen). Al
  arrancar limpia las que quedaran. qBittorrent 5.x ya devuelve el id añadido.
- Compatible con 4.x y 5.x: en 5.x `pause/resume` pasaron a llamarse `stop/start` y
  el bot prueba los dos.
- Usa `sync/maindata` (cambios incrementales) para listar rápido; tras cambiar un nombre
  o un límite lee esos campos de `torrents/info` porque `sync` tarda en reflejarlos.
- Pide los hashes en grupos de 100 para no pasarse del tamaño de URL de un proxy
  (nginx corta a 8 KB).
- Detecta si delante hay un proxy o una página de login que responde 200 con HTML.
- **Categorías** y **gestión automática** (*Automatic Torrent Management*): un torrent
  auto-gestionado toma la carpeta de su categoría; cambiarle la categoría **mueve los
  ficheros**. Por eso en esos torrents el botón «mover» se cambia por «categoría», y el
  mover automático y la carpeta de la serie no los tocan.
- Sin prioridad «baja» de archivos: no se baja, normal o alta.
- Espacio libre: qBittorrent 5.3 lo dice de cualquier carpeta; uno más antiguo solo de
  su carpeta de descargas por defecto (afecta al mover automático).
- Límite de ratio **y de tiempo compartiendo** (configurado en el propio gestor).
- Banea la IP tras **5 logins fallidos**: el bot deja de insistir si se le rechaza.

## Deluge

- Habla con la **Web UI**, no con el demonio directamente. La Web UI tiene que estar
  conectada al demonio; si el demonio se reinicia, la Web UI se queda desconectada y
  cada llamada se cuelga: el bot vuelve a iniciar sesión y a conectar solo.
- Solo usa **contraseña** (la de la Web UI). `TORRENT_CLIENT_USER` se ignora.
- **Sin modo tortuga.**
- El ratio global **se copia en cada torrent al añadirlo**: no hay torrents que «sigan»
  el ajuste del gestor. Cambiar el ratio global solo afecta a los nuevos.
- Solo cuenta las estadísticas de la **sesión** (desde que arrancó el demonio).
- Los trackers se ven por su dominio (`tracker.ejemplo.org` sale como `ejemplo.org`).
- Las etiquetas necesitan el plugin Label y no tienen carpeta, así que el bot no las usa.
- **Deluge 2.2** a veces borra un torrent solo a medias; desde entonces no lista ni
  guarda nada hasta reiniciar el demonio. El bot lo detecta (`RestartRequiredError`)
  y lo dice, en vez de reintentar.

## Download Station (Synology)

Es el cliente más grande (≈1.900 líneas) porque la API de Download Station hace muy
poco y el bot completa lo que falta con **File Station**.

- **Usuario de DSM** dedicado, sin verificación en dos pasos, con permisos de
  Download Station y File Station.
- Por **https** desactiva la comprobación del certificado (DSM trae uno autofirmado).
- **No puede**: renombrar (la API no tiene ese campo; renombrar en disco rompe la tarea
  en la siguiente verificación de DSM), verificar, reanunciar, límites por torrent ni
  modo tortuga. Solo hay ratio y velocidad **globales**.
- **Borrar con datos** y **mover** se hacen con File Station. Un movimiento grande dura
  más que la llamada que lo pide, así que el bot apunta los movimientos sin terminar en
  `/config/download_station_moves.json` para no darlos por terminados tras un reinicio.
- Mover un torrent que comparte lo deja unos segundos en espera y con una verificación
  rápida: es lo normal en DSM.
- Las rutas son **relativas a la carpeta compartida** (`Downloads`, `video/pelis`). El bot
  crea la carpeta si no existe, salvo que sea una carpeta compartida.
- Lista **todas** las tareas, también descargas HTTP/FTP; a esas DSM no deja cambiarles
  el destino una vez terminadas.
- Elegir archivos necesita **DSM 7**, y el tamaño de la tarea sigue contando los archivos
  que no se bajan.
- No dice cuándo fue la última actividad, así que no se puede ordenar por eso.
- DSM bloquea la IP tras **10 logins fallidos en 5 minutos**.
