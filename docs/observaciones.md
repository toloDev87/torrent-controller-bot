# Observaciones de la revisión

Lo encontrado al revisar el código de la **v1.16.6** (30 nov 2026). Ninguno de estos
puntos impide usar el bot; sirven para decidir si se adopta tal cual o se adapta.

## Valoración general

- **Código cuidado y muy probado.** Cada decisión está explicada en comentarios, con el
  fallo real que la motivó. Se nota que el autor lo usa y lo prueba con gestores reales
  (las releases dicen qué probó y qué no).
- **Robusto ante fallos**: arranca sin gestor, cola de añadidos persistente, no duplica
  mensajes, no insiste con credenciales malas, oculta el token en los logs, escrituras
  atómicas en `/config`.
- **Arquitectura limpia en los clientes** (interfaz común + capacidades), pero **el bot
  en sí es un único archivo de 8.117 líneas** con un `dispatch_callback` de ~110 ramas
  `elif`. Cambiar algo exige orientarse en ese archivo (ver el mapa de secciones en
  [`arquitectura.md`](arquitectura.md#el-archivo-principal-por-secciones)).

## Riesgos de adoptar el proyecto

| Riesgo | Detalle |
|---|---|
| Un solo autor | Proyecto de `dgongut`, creado el 18 ago 2026. 11 estrellas, 0 forks, sin incidencias abiertas ni cerradas en GitHub |
| Ritmo de cambios muy alto | 45 versiones en 3 meses (de la v0.9.0 a la v1.16.6), a veces varias el mismo día; la v1.16.6 se publicó dos veces |
| Historial poco útil | Cada commit es una versión entera («torrent-controller-bot vX.Y.Z»): no hay commits pequeños para entender un cambio. Las novedades están en las *releases* de GitHub, no en un `CHANGELOG.md` |
| Dependencias fuera de PyPI | `name-parser` y `telemetry` se instalan desde zips de GitHub del mismo autor. Si borra o cambia esos repos, la imagen deja de construirse |
| Telemetría activada por defecto | Sin preguntar. Se desactiva con `TELEMETRY=false` |
| Licencia GPL-3.0 | Un fork modificado que se distribuya tiene que ser GPL-3.0 y publicar su código (uso privado sin distribuir: sin obligaciones) |
| Sin CI de pruebas | Las baterías existen pero el autor no las ejecuta automáticamente (en este fork sí: `fork-image.yml`) |

## Incoherencias y pequeños fallos encontrados

1. **`docker-compose.local.yaml` no monta `tracker_limits.py`.** Monta el resto de
   módulos para la recarga automática, pero no ese: en desarrollo, los cambios en
   `tracker_limits.py` no se ven hasta reconstruir la imagen.
2. **Sección «Solo para desarrolladores» del README desactualizada.** El árbol de
   carpetas no incluye `auto_mover.py`, `add_queue.py`, `tracker_limits.py`,
   `torrent_clients/lazy.py`, `docker-compose.local.yaml` ni las pruebas, y dice que se
   levante con `docker-compose.yaml` «utilizando el `Dockerfile_local`», cuando ese
   compose usa la imagen publicada: el de desarrollo es `docker-compose.local.yaml`.
3. **`docker-compose.yaml`** comenta `TORRENT_CLIENT=transmission # transmission | qbittorrent | deluge`,
   sin `download_station`.
4. **`.env.example`** no incluye `TORRENTS_PER_PAGE` ni `TELEMETRY`.
5. **`Dockerfile_local` instala `debugpy`**, pero nada lo usa (no se abre ningún puerto
   de depuración).
6. **Fijación desigual de dependencias externas**: `requirements.txt` explica que
   `name-parser` se fija a un commit porque una etiqueta «se puede mover», pero
   `telemetry` se fija precisamente a una etiqueta (`client-v1.0.0`).
7. **El `Dockerfile` de producción no usa el código local**: descarga el zip de la
   etiqueta `v${VERSION}` de GitHub. Un fork que lo construya obtendría el código del
   original, no el suyo, salvo que cambie esa URL. En este fork se resuelve con
   `Dockerfile_fork`, sin tocar el del autor.
8. **`CONFIG_PATH` fijo en `/config`** (sin variable). Fuera de Docker obliga a crear esa
   carpeta en la raíz del sistema o a editar `config.py`.
9. **Un `except:` desnudo** al leer `TELEGRAM_THREAD` (`torrent-controller-bot.py`,
   validación inicial). Sin efecto práctico, pero captura cualquier excepción.
10. **El mover automático y las series no se llevaban bien** (encontrado el 9 dic, también
   en el bot original): una serie ya llevada al disco grande hacía que el episodio nuevo se
   descargara directamente allí, y una serie con episodios en los dos discos dejaba de
   colocarse sola. Arreglado en este fork (`download_place`).

Del 1 al 9 no se arreglan a propósito: son detalles de desarrollo, y cada cambio en los
archivos del autor es un posible choque al traer sus versiones nuevas.

## Lo que no se ha podido comprobar

- **Las baterías de pruebas no se han ejecutado** (ver [`pruebas.md`](pruebas.md)).
- **No se ha probado el bot contra ningún gestor real** ni en Telegram.
- Las cifras de rendimiento del autor (más de 10.000 torrents) no se han verificado.
