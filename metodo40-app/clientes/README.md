# Clientes de MÉTODO 40 (app con su programa de Harbiz)

Cada cliente tiene su carpeta con:
- `armar_programa.py` → `programa.json`: copia de su programa de Harbiz (semanas, días, bloques, ejercicios, series, objetivo, pausa, nota) y el video de cada ejercicio (de la biblioteca de Nacho en Harbiz).
- `acceso.json`: solo la huella SHA-256 de su contraseña (en mayúsculas). La contraseña no se guarda en el repositorio.
- `artifact.txt`: el link de su app.
- Foto de cada ejercicio: un cuadro de su video de YouTube, guardado en `clientes/fotos/<id>.jpg` (lo baja `build.py`; necesita img.youtube.com habilitado en el entorno). Si falta alguna foto, el build se frena: así todos los ejercicios tienen foto siempre.

Armar o actualizar: `cd metodo40-app/app && python3 build.py <clave>` → `dist-<clave>/index.html`, y volver a subir ese archivo al mismo artifact (mismo link: los datos del cliente quedan en su celular).
Cambios que Nacho pide solo para la app (no están en Harbiz) van en `armar_programa.py`, en el bloque "Agregado por Nacho en la app", para que no se pierdan al actualizar desde Harbiz (Nicolás: Día 3 de gimnasio en las 4 semanas y RIR 4-3-3-4).
La actualización es MANUAL: cuando Nacho dice "actualizá <cliente>", se vuelve a leer el programa en Harbiz (list_programs + get_program con expand, semana por semana), se reescribe `armar_programa.py` y se vuelve a subir.

| Cliente | Programa en Harbiz | Link |
|---|---|---|
| Nicolás (`nicolas`) | PLAN fuerza (id YZezb8m8mNTiih2tQ), arranca el lunes 28/12/2026 | https://claude.ai/artifact/1trLimuQGvr9dXxqEph4Dx |
| Mariano (`mariano`) | Armado en la app (Día 3 de Nicolás + Día 2 nuevo, 2 días de gimnasio, 3 semanas), arranca el lunes 28/12/2026; no está en Harbiz | https://claude.ai/artifact/5VvTWZGCKt2qQEPmbaLDBP |

## Dominio propio: app.metodorenova.fit
`build.py <clave>` también arma `metodo40-app/sitio/` (portada sin lista de clientes + `/<clave>/index.html` + robots.txt que pide no indexar). Esa carpeta se sube a Netlify (sitio conectado al subdominio `app` de metodorenova.fit con un CNAME en Namecheap; el dominio raíz y `www` siguen siendo de la tienda de Impultienda: no tocarlos). Link de cada cliente: `https://app.metodorenova.fit/<clave>/`.
