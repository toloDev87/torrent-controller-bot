# Pruebas

El proyecto original tiene **ocho baterías de pruebas** (unas 12.400 líneas). No usan
pytest: cada una es un script que se lanza con `python3 <archivo>` desde la raíz del
repo y que trae sus propios dobles (un Telegram falso y gestores falsos).

En el repo del autor **no hay CI que las ejecute**: su único workflow publica el README
en Docker Hub. Las releases dicen en «🧪 Probado con» qué probó a mano y con qué gestores.
**En este fork**, `.github/workflows/fork-image.yml` pasa las seis baterías sin conexión
(`LANGUAGE=ES`) en cada subida de código a `main`, y solo si pasan publica la imagen.

## Sin conexión (se pueden lanzar siempre)

| Archivo | Líneas | Qué prueba |
|---|---:|---|
| `test_clients.py` | 1.653 | Cada adaptador de gestor contra una imitación de la API real de ese gestor |
| `test_synology.py` | 2.053 | Download Station contra un DSM falso (no hay NAS para probar), incluidos movimientos largos y reinicios |
| `test_auto_mover.py` | 818 | Las decisiones de `auto_mover.py` y el mover dentro del bot con un cliente falso |
| `test_monitor.py` | 2.571 | El monitor: completados, errores, externos, reinicios del gestor, verificaciones… |
| `test_callbacks.py` | 2.638 | Recorre **todas las pantallas** alcanzables desde el panel y comprueba que ningún botón pasa de 64 bytes (Telegram rechaza el teclado entero si uno se pasa) |
| `test_series_dirs.py` | 2.556 | Detección de series en `name_parser` y la carpeta de la serie en el bot |

## Contra gestores reales (opcionales)

| Archivo | Líneas | Qué prueba |
|---|---:|---|
| `test_clients_live.py` | 567 | Los adaptadores contra gestores reales. Solo habla con los que se indiquen en variables de entorno. **Añade y borra torrents propios: usar solo gestores de usar y tirar** |
| `test_bot_live.py` | 244 | El bot entero con el cliente real; genera torrents pequeños al vuelo |

## Cómo lanzarlas

```bash
uv venv -p 3.12 && uv pip install -r requirements.txt
LOCALE_PATH=./locale .venv/bin/python test_clients.py
LOCALE_PATH=./locale .venv/bin/python test_callbacks.py
# … y el resto de baterías sin conexión
```

## Estado comprobado

- **30 nov 2026:** se instalaron las dependencias en un entorno aislado (Python 3.12) y
  se importaron bien `telebot`, `transmission_rpc`, `name_parser` y `telemetry`.
  Las baterías no se llegaron a ejecutar: los permisos de la sesión bloquearon
  lanzar código descargado de un tercero.
- **30 nov 2026 (v1.16.6):** las seis baterías sin conexión pasan, en unos 45 s en total:
  `test_clients` 319 comprobaciones, `test_synology` 328, `test_auto_mover` 310,
  `test_monitor` 2.028, `test_callbacks` 7.926 pantallas y `test_series_dirs` 592. Los
  `WARNING` que salen son esperados: las pruebas simulan fallos a propósito. Las baterías
  `*_live.py` no se han lanzado (necesitan un gestor de usar y tirar, p. ej. Transmission
  en Docker).
- **1 dic 2026 (rama `plantillas-directorio`):** las seis pasan con las plantillas de
  carpeta. `test_series_dirs` sube a 740 comprobaciones (148 nuevas, sección «4. FOLDER
  TEMPLATES») y `test_callbacks` recorre 7.961 pantallas. Las pruebas nuevas fallan si
  se rompe el código a propósito. Sigue sin probarse contra un gestor real.
- **2 dic 2026 (rama `plantillas-directorio`, menú nuevo):** las seis pasan.
  `test_series_dirs` sube a 844 comprobaciones y `test_callbacks` recorre 7.971 pantallas.
  Con `LANGUAGE=EN`, `test_callbacks` da dos fallos, también antes de este cambio: espera
  `T1` (temporada) y en inglés sale `S1` (season). Es solo la prueba y no se toca. Sigue
  sin probarse contra un gestor real.
- **2 dic 2026 (rama `plantillas-directorio`, commit `0711f7a`):** las seis pasan.
  `test_series_dirs` sube a 869 comprobaciones y `test_callbacks` recorre 7.971 pantallas.
  Con `LANGUAGE=EN`, `test_series_dirs` da cuatro fallos, los mismos que antes de este
  commit. Las baterías no se han lanzado contra un gestor real.
- **3 dic 2026 (rama `plantillas-directorio`, commit `0711f7a`):** las seis pasan con
  `LANGUAGE=ES`, con los mismos números. Con `LANGUAGE=EN`, los dos fallos de
  `test_callbacks` también salen en el código del autor; los cuatro de `test_series_dirs`
  son de comprobaciones nuestras, que esperan textos en español (en el original pasa). Los
  resultados que da el bot ahí son los correctos en inglés. Probado a mano en Telegram con Transmission; las
  baterías `*_live.py` siguen sin lanzarse.
- **9 dic 2026 (`main`, versión propia):** las seis pasan con `LANGUAGE=ES`.
  `test_series_dirs` sube a 930 comprobaciones (pack de temporadas, mover con series,
  películas añadidas fuera, carpeta propia del torrent y el interruptor movido) y
  `test_callbacks` recorre 7.976 pantallas. Nuestras cuatro comprobaciones que fallaban en
  inglés ya pasan; con `LANGUAGE=EN` solo quedan los fallos del autor (uno en
  `test_callbacks` y otro en `test_monitor`, que esperan `T1`/`T2` y salen `S1`/`S2`).
  Sin probar contra gestores reales.
- **29 dic 2026 (series en el disco):** las seis pasan. `test_series_dirs` sube a 1.012
  comprobaciones; las nuevas usan carpetas reales en un directorio temporal. Con la
  imagen publicada, probado también en Telegram con Transmission.
- **29 dic 2026 (año entre corchetes):** las seis pasan; `test_series_dirs` sube a 1.021
  comprobaciones. **Primera vez contra un Transmission real** (4.1.5, de usar y tirar, en un
  Mac): pasan `test_bot_live` (7) y `test_clients_live` (35; sin la parte de torrents con
  datos, que pide `TCB_LIVE_TRANSMISSION_EXEC`). Además, con películas de mentira descargadas
  de verdad, se comprobaron en el disco el modo automático, Deshacer, «Preguntarme», las
  subcarpetas y lo añadido fuera del bot. Sin Docker: `brew fetch --deps transmission-cli` y
  extraer los paquetes en una carpeta temporal, sin instalar.
