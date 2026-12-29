# Instalación y configuración

Cómo se pone en marcha el bot original (v1.16.6). Nuestra versión se instala igual,
cambiando solo la imagen: ver [Imagen propia](#imagen-propia-de-este-fork).

## 1. Crear el bot de Telegram

1. En [@BotFather](https://t.me/BotFather), `/newbot`: un nombre y un usuario que acabe en `bot`.
   **No usar «TCB»** en el nombre ni en el usuario: Telegram lo asocia con drogas y
   puede banear el bot.
2. Guardar el **token** → `TELEGRAM_TOKEN`.
3. Saber tu **identificador** de Telegram (un número): por ejemplo, enviando `/id` a
   [@MissRose_bot](https://t.me/MissRose_bot) → `TELEGRAM_ADMIN`.
4. *(Opcional, grupo)* Añadir el bot a un grupo, hacerlo administrador y obtener el
   identificador del grupo → `TELEGRAM_GROUP`.

## 2. Variables de entorno

| Variable | Obligatoria | Valor |
|---|:---:|---|
| `TELEGRAM_TOKEN` | ✅ | Token del bot |
| `TELEGRAM_ADMIN` | ✅ | Identificador del administrador. Varios separados por comas **solo si se usa un grupo** |
| `TELEGRAM_GROUP` | ❌ | Identificador del grupo (el bot tiene que ser administrador) |
| `TELEGRAM_THREAD` | ❌ | Tema del supergrupo donde van los avisos. Por defecto `1` |
| `TZ` | ✅ | Zona horaria, por ejemplo `Europe/Madrid` |
| `LANGUAGE` | ❌ | `ES` o `EN`. Por defecto `ES`. Otro valor hace que el bot no arranque |
| `TORRENT_CLIENT` | ❌ | `transmission` (por defecto), `qbittorrent`, `deluge` o `download_station` |
| `TORRENT_CLIENT_HOST` | ✅ | IP o nombre del gestor (por defecto `localhost`) |
| `TORRENT_CLIENT_PORT` | ❌ | Por defecto 9091 (Transmission), 8080 (qBittorrent), 8112 (Deluge Web UI), 5000/5001 (DSM) |
| `TORRENT_CLIENT_USER` | ❌ | Usuario del gestor (Deluge no lo usa: solo contraseña) |
| `TORRENT_CLIENT_PASSWORD` | ❌ | Contraseña del gestor |
| `TORRENT_CLIENT_PROTOCOL` | ❌ | `http` (por defecto) o `https` |
| `TORRENT_CLIENT_RPC_PATH` | ❌ | Ruta del RPC: `/transmission/rpc` (Transmission) o `/webapi` (Synology) |
| `TORRENTS_PER_PAGE` | ❌ | Torrents por página, de 1 a 90. Por defecto 10 |
| `TELEMETRY` | ❌ | `false` desactiva las estadísticas anónimas (cualquier valor distinto de `true` también) |

Variables solo para desarrollo, sin documentar en el README original:

| Variable | Para qué |
|---|---|
| `LOCALE_PATH` | Carpeta de las traducciones. Por defecto `/app/locale`; en local, `./locale` |
| `TELEMETRY_DEBUG` | Envía las estadísticas un minuto después de cada arranque, a un servidor local |
| `TELEMETRY_ENDPOINT` | Dirección del servidor de estadísticas |

Si un valor numérico está mal (puerto, `TORRENTS_PER_PAGE`, protocolo), el bot usa el
valor por defecto y lo avisa en el log al arrancar. Las antiguas
`DASHBOARD_REFRESH_SECONDS` y `DASHBOARD_REFRESH_DURATION` ya no se usan.

### Reglas al arrancar

El bot **se cierra** si falta el token o el administrador, si el administrador es el
usuario anónimo de los grupos (`1087968824`), si hay varios administradores sin grupo,
si `TELEGRAM_THREAD` no es un número o si `TORRENT_CLIENT` no existe.

En cambio **arranca aunque el gestor no responda**: avisa en el mensaje de arranque y
se conecta solo en cuanto el gestor contesta. Si el gestor rechaza el usuario o la
contraseña, deja de insistir (reintenta a los 5, 15 y 60 minutos) para no provocar un
bloqueo por intentos fallidos.

## 3. Docker Compose

```yaml
services:
  torrent-controller-bot:
    image: dgongut/torrent-controller-bot:latest
    container_name: torrent-controller-bot
    restart: always
    tty: true
    environment:
      - TELEGRAM_TOKEN=
      - TELEGRAM_ADMIN=
      - TZ=Europe/Madrid
      - TORRENT_CLIENT=transmission
      - TORRENT_CLIENT_HOST=
      - TELEMETRY=false
    volumes:
      - ./config:/config
```

- **Gestor en la misma máquina, fuera de Docker**: `TORRENT_CLIENT_HOST=host.docker.internal`
  y, en Linux, `extra_hosts: ["host.docker.internal:host-gateway"]`.
- **Biblioteca de series (opcional, solo en nuestra versión)**: para que el bot encuentre
  las series que ya no están en el gestor, montar la carpeta de series en solo lectura y
  **con la misma ruta que ve el gestor**: `- /ruta/en/el/servidor/SERIES:/media/SERIES:ro`.
  Con el mover automático, montar la del origen y la del destino.
- **Salud del contenedor**: la imagen trae un *healthcheck* que marca el contenedor
  como enfermo si Telegram lleva 10 minutos sin responder (el bot toca el archivo
  `/tmp/torrent-controller-bot.heartbeat` en cada consulta).
- **Versión fija**: mejor usar una etiqueta concreta (`dgongut/torrent-controller-bot:1.16.6`)
  que `latest`, porque el autor publica versiones casi a diario.

### Imagen propia de este fork

La imagen oficial lleva el código del autor, sin nuestros cambios. La nuestra se publica
en `ghcr.io/tolodev87/torrent-controller-bot` y se usa igual, cambiando `image:`.

- **Cómo se genera:** cada subida de código a `main` lanza
  `.github/workflows/fork-image.yml`, que pasa las seis baterías y, si pasan, construye
  `Dockerfile_fork` (el código del repo, para amd64 y arm64) y la publica.
- **Etiquetas:** `latest`, `<versión del autor>-fork` (por ejemplo `1.16.6-fork`) y
  `sha-<commit>`. Para fijar una versión, mejor `sha-…` o `…-fork` que `latest`.
- **Una sola vez, en GitHub:** activar Actions en el fork (pestaña Actions), desactivar
  allí el workflow del autor «Docker Hub description» (fallaría sin sus claves de Docker
  Hub) y, tras la primera publicación, hacer pública la imagen (Packages →
  `torrent-controller-bot` → Package settings). Si se deja privada, el servidor necesita
  iniciar sesión en `ghcr.io` para descargarla.

## 4. La carpeta `/config`

Es el único volumen necesario. Guarda:

| Archivo | Contenido |
|---|---|
| `settings.json` | Ajustes del bot cambiados desde `/settings` (avisos, automatismos, plantillas, mover, límites por tracker…) |
| `dir_ids.json` | Carpetas que tienen botón, para que los botones antiguos sigan funcionando tras un reinicio (máx. 500) |
| `tracker_limits.json` | Qué torrents ya recibieron la regla de su tracker |
| `add_queue/` | Añadidos pendientes (`<id>.json` y `<id>.torrent`) |
| `telemetry.json` | Identificador de instalación y contadores de uso (solo con telemetría activada) |
| `download_station_moves.json` | Movimientos de Download Station sin terminar (solo con Synology) |

Sin volumen, el bot funciona igual pero **pierde los ajustes** al recrear el contenedor.

## 5. Download Station de Synology

`TORRENT_CLIENT=download_station`. Recomendaciones del autor:

1. Crear en DSM un **usuario dedicado** para el bot.
2. **Sin verificación en dos pasos** (la API de login la rechaza).
3. Permisos de aplicación para **Download Station** y **File Station** (File Station
   se usa para mover, borrar datos, crear carpetas y ver el espacio libre).
4. No hace falta que sea administrador.

Puerto 5000 (http) o 5001 (https, con `TORRENT_CLIENT_PROTOCOL=https`). Las rutas se
escriben **relativas a la carpeta compartida** (`Downloads`, `video/pelis`), no
`/volume1/...`. Más detalles en [`clientes-de-torrents.md`](clientes-de-torrents.md).

## 6. Ejecutar desde el código

En el repo original:

```bash
cp .env.example .env        # y rellenarlo con un bot de pruebas distinto del real
pip install -r requirements.txt
set -a && source .env && set +a
LOCALE_PATH=./locale python3 torrent-controller-bot.py
```

O con Docker y recarga automática al guardar (usa `Dockerfile_local` y `watchmedo`):

```bash
docker compose -f docker-compose.local.yaml up -d --build --force-recreate
```

Ojo: el `Dockerfile` de producción **no copia el código local**, sino que descarga el
zip de la etiqueta `v${VERSION}` de GitHub. Para construir una imagen con cambios
propios hay que usar `Dockerfile_local` o modificar el `Dockerfile`.

El bot escribe sus ajustes en `/config` (ruta fija en `config.py`, no se puede cambiar
con una variable). Fuera de Docker, si esa carpeta no existe o no se puede escribir, el
bot arranca pero no guarda nada: los ajustes se pierden, la cola de añadidos no
funciona y solo deja errores en el log.
