# Seguridad y privacidad

Lo que hay que saber antes de poner en marcha el bot original (v1.16.6).

## Quién puede usarlo

- Solo los identificadores de `TELEGRAM_ADMIN`. Se comprueba en **cada** comando,
  fichero, texto, foto con texto y pulsación de botón (`is_authorized`).
- Con `TELEGRAM_GROUP`, un administrador puede usarlo en ese grupo o en su chat
  privado con el bot; en cualquier otro chat, no.
- A quien no está autorizado le responde con su identificador y lo apunta en el log.
- En grupos ignora los comandos dirigidos a otro bot (`/start@OtroBot`) y no responde a
  enlaces que no sean torrents, para no molestar.
- No acepta como administrador al usuario anónimo de los grupos (`1087968824`).

## El token del bot

- El token va en la URL de cada petición a Telegram, así que aparece en muchos
  mensajes de error. `logger.py` lo **oculta** (`<token>`) en todo lo que se escribe:
  los mensajes del bot, lo que registra `telebot` y las excepciones no capturadas de
  cualquier hilo. También oculta cualquier texto con forma de token.
- Aun así, **no compartir el `.env`** ni el compose con el token.

## Acceso al gestor

- El bot necesita usuario y contraseña del gestor con permisos completos (puede borrar
  torrents **con sus datos**). Mejor un usuario dedicado cuando el gestor lo permita
  (Synology lo recomienda expresamente).
- No toca el disco directamente: todo pasa por la API del gestor. No hay que montarle
  las carpetas de descargas.
- **Download Station por https** acepta cualquier certificado (desactiva la comprobación
  porque DSM trae uno autofirmado). En una red de casa es razonable; no exponerlo por
  Internet así.
- Si el gestor rechaza las credenciales, el bot espera cada vez más antes de reintentar,
  para no provocar un bloqueo de su IP.

## Descarga de URLs

Si un administrador envía una URL, el bot la descarga desde el contenedor para ver si es
un `.torrent` (máx. 10 MB, 60 s, 5 redirecciones seguidas a mano, corta en cuanto el
contenido no puede ser un torrent). Solo lo hace para usuarios autorizados, pero
significa que el contenedor hará peticiones a cualquier dirección que se le envíe,
también de la red local.

## Estadísticas anónimas (telemetría)

**Están activadas por defecto y no se pregunta antes.** Desde la v1.7.0 el bot envía
una vez al día un resumen a `https://telemetry.dgongut.com/v1/ping`; las cifras son
públicas en [stats.dgongut.com/torrent-controller-bot](https://stats.dgongut.com/torrent-controller-bot).

- **Qué se envía:** un identificador aleatorio de instalación, versión del bot,
  arquitectura, gestor y su versión principal, número de torrents, qué ajustes están
  activados (sí/no), número de administradores, si hay grupo, cuántas veces al día se usó
  cada comando y cada botón, y cómo llegan los torrents (fichero, magnet o URL).
- **Qué no se envía:** nombres de torrents, rutas, categorías, trackers, direcciones del
  gestor ni identificadores de Telegram. El servidor descarta todo lo que no esté en su
  lista (`projects/torrent-controller-bot.yaml` del repo
  [dgongut/telemetry](https://github.com/dgongut/telemetry)).
- **Cuándo no se envía:** si `/config` no es un volumen, si el bot lleva menos de 10
  minutos en marcha, o si está desactivada.
- **Cómo se desactiva:** `TELEMETRY=false` en el compose (recomendado: queda fijado aunque
  se borre `/config`) o en `/settings` → Estadísticas anónimas. Al desactivarla se borra
  el identificador. En esa misma pantalla, «Ver qué se envía» enseña el próximo envío.

## Otras conexiones a Internet

- `api.telegram.org` (necesaria).
- `donate.dgongut.com/donors.json`, solo al usar `/donors`.
- La URL de un `.torrent`, solo cuando se envía una.
- La imagen de producción descarga el código del bot desde GitHub **al construirse**, no
  al ejecutarse.

## Recomendaciones para uso personal

1. `TELEMETRY=false`.
2. Un usuario del gestor solo para el bot.
3. Fijar la versión de la imagen (`:1.16.6`) en vez de `latest` y actualizar a mano tras
   leer las notas de la release.
4. No poner el bot en grupos con gente ajena: cualquier administrador puede borrar datos.
