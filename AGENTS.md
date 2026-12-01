# Instrucciones para agentes

## Contexto

Este repo es el **fork** de **[dgongut/torrent-controller-bot](https://github.com/dgongut/torrent-controller-bot)**
(GPL-3.0), un bot de Telegram en Python para controlar Transmission, qBittorrent,
Deluge o Download Station de Synology. Versión estudiada: **v1.16.6**
(commit `5e553df`, 27 nov 2026).

Objetivo: proponer al autor una función nueva (**plantillas de directorio**) con un
pull request. El código es del autor; lo nuestro es la documentación (`AGENTS.md`,
`CLAUDE.md`, `PLAN.md`, `docs/`). El `README.md` es el del autor: no tocarlo en `main`.

**El fork es público.** Aquí no van datos de ningún servidor (nombres, rutas reales,
IPs, configuración). Dónde y cómo se instala el bot se documenta en el repo de ese
servidor, nunca aquí.

Lee `PLAN.md` antes de trabajar. El resto, según la tarea:

| Documento | Contenido |
|---|---|
| `docs/funcionalidades.md` | Comandos, funciones, automatismos y matriz por gestor |
| `docs/instalacion-y-configuracion.md` | Variables de entorno, Docker, `/config`, Synology, ejecución local |
| `docs/arquitectura.md` | Módulos, mapa del archivo principal, hilos, flujos y persistencia |
| `docs/clientes-de-torrents.md` | Particularidades de cada gestor |
| `docs/pruebas.md` | Las ocho baterías de pruebas y cómo lanzarlas |
| `docs/seguridad-y-privacidad.md` | Autorización, token, telemetría y recomendaciones |
| `docs/observaciones.md` | Riesgos, incoherencias y fallos encontrados en la revisión |
| `docs/plantillas-de-directorio.md` | Plantillas de carpeta: qué hace, código de la rama, pendientes del pull request y preguntas al autor |
| `docs/historial/` | Lo cerrado: investigación y decisiones |

## Ramas y remotos

| Nombre | Qué es |
|---|---|
| `origin` | Este fork (`toloDev87/torrent-controller-bot`) |
| `upstream` | El repo oficial del autor. Solo se lee: su dirección de subida está anulada a propósito |
| `main` | Código del autor + nuestra documentación. Se pone al día con `git pull upstream main` (en GitBoard, «Traer cambios del original») |
| `plantillas-directorio` | Rama del pull request. Sale de `upstream/main` y lleva **solo** el cambio, sin nuestra documentación |

- Toda rama de pull request sale de `upstream/main`, nunca de `main` (en GitBoard,
  «Nueva rama…» desde `upstream/main`; luego «Publicar rama» y «Crear pull request»).
- Si el autor cambia el código mientras dura el pull request: «Traer cambios del
  original» en la rama del pull request (una mezcla; vale igual que `git rebase`).
- El usuario trabaja con GitBoard: usar sus nombres de opciones al explicarle pasos.

## Trabajar con el código

```bash
uv venv -p 3.12 && uv pip install -r requirements.txt
LOCALE_PATH=./locale .venv/bin/python test_clients.py   # una batería
```

- Sin `pyproject.toml`, sin pytest, sin linter: cada `test_*.py` es un script.
- Las baterías `*_live.py` hablan con gestores reales y **añaden y borran torrents**:
  solo contra gestores de usar y tirar.
- Las dependencias `name_parser` y `telemetry` vienen de GitHub del mismo autor
  (`dgongut/name-parser`, `dgongut/telemetry`).

## Datos clave del código

- Punto de entrada: `torrent-controller-bot.py` (8.117 líneas, todo el bot).
- Interfaz de gestores: `torrent_clients/base.py`; uno nuevo se registra en `factory.py`.
- Persistencia: JSON en `/config` (ruta fija). Sin base de datos.
- Telemetría activada por defecto: `TELEMETRY=false` para desactivarla.
- Textos en `locale/es.json` y `locale/en.json` (las dos con las mismas claves).

## Reglas

- Documentación y comunicación en español; código y comentarios en inglés, con el
  estilo del autor (tabuladores, comentarios que explican el porqué).
- Mantener GPL-3.0 y el aviso de autoría. No tocar `VERSION` ni números de versión.
- El workflow `.github/workflows/dockerhub-description.yml` es del autor: en el fork
  no hace falta activar GitHub Actions.
- Nunca `git commit` ni `git push`: los hace el usuario.
- Hook global de pre-commit con gitleaks: nunca guardar tokens ni contraseñas reales
  (`.env` fuera de git).

## Documentación del repo

Esquema común: `README.md` (el del autor), `AGENTS.md` (agentes; `CLAUDE.md` solo
contiene `@AGENTS.md`), `PLAN.md` (solo el presente, corto), `docs/<tema>.md` y
`docs/historial/` (lo cerrado). Al cerrar una sesión, actualizar `PLAN.md` y el
documento de `docs/` afectado; lo que sale de `PLAN.md` va a `docs/historial/`.
