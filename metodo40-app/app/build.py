"""App MÉTODO 40. Con un argumento (p. ej. `python3 build.py nicolas`) arma la app de ese cliente desde
../clientes/<clave>/programa.json (su programa de Harbiz) → dist-<clave>/artifact.html; contraseña en ../clientes/<clave>/acceso.json.
Sin argumento: la app general (versión con planificación anual). Arma dist/index.html desde app.html con:
- la planificación de cada objetivo (../planificacion/*.json, generados por generar.py),
- los ejercicios con foto, técnica y video (fuentes/ebook/hombres.py: misma fuente que los ebooks),
- la paleta MÉTODO 40 (tokens --m40-* del design system) y la huella del código de acceso (CODIGO_APP).
Uso: cd metodo40-app/app && python3 build.py → dist/index.html + dist/img/ (se publica la carpeta dist/)."""
import base64, hashlib, json, os, re, runpy, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
tokens = (ROOT / "fuentes/design-system/tokens.css").read_text(encoding="utf-8")
raiz = ":root{" + "".join(re.findall(r"(--m40-[\w-]+:[^;]+;)", tokens)) + "}"

argv = sys.argv; sys.argv = ["hombres.py", "casa"]
g = runpy.run_path(str(ROOT / "fuentes/ebook/hombres.py"), run_name="app")
sys.argv = argv
CAMPOS = ("img", "n", "mus", "how", "evita", "princ", "mat", "url")

planes = {}
for f in sorted((HERE.parent / "planificacion").glob("*.json")):
    planes[f.stem] = json.loads(f.read_text(encoding="utf-8"))
usados = set()
for p in planes.values():
    for m in p["meses"]:
        for lugar in m["rutinas"].values():
            for r in lugar.values():
                usados |= {e["id"] for e in r["entrada_en_calor"] + r["elongacion"]} | {e["id"] for b in r["centrales"] for e in b}
    for zonas in p["dolores"].values():
        for c in zonas.values():
            usados |= set(c) | set(c.values())
falta = [i for i in usados if i not in g["E"]]
assert not falta, f"ejercicios sin ficha en hombres.py: {falta}"
EJ = {i: dict(zip(CAMPOS, g["E"][i])) for i in sorted(usados)}

dist = HERE / "dist"; (dist / "img").mkdir(parents=True, exist_ok=True)
for i in usados:
    src = ROOT / "fuentes/ebook/img/m40" / (g["E"][i][0] + ".jpg")
    if src.exists():
        shutil.copy(src, dist / "img" / src.name)

logo = "data:image/png;base64," + base64.b64encode((ROOT / "fuentes/tablero/logo_renova.png").read_bytes()).decode()
DATOS = {"planes": planes, "ej": EJ, "hash": hashlib.sha256(g["CODIGO_APP"].strip().upper().encode()).hexdigest(),
         "wa": "https://wa.me/5491133209619"}
html = ((HERE / "app.html").read_text(encoding="utf-8").replace("/*TOKENS*/", raiz)
        .replace("/*DATOS*/", json.dumps(DATOS, ensure_ascii=False)).replace("/*LOGO*/", logo))
(dist / "index.html").write_text(html, encoding="utf-8")
# Versión para publicar como Artifact de claude.ai (sin doctype/html/head/body: el visor los agrega)
art = re.sub(r"<!doctype html>|</?html[^>]*>|</?head>|</?body>|<meta charset[^>]*>|<meta name=\"viewport\"[^>]*>", "", html)
(dist / "artifact.html").write_text(art.strip() + "\n", encoding="utf-8")
(dist / "_headers").write_text("/*\n  Referrer-Policy: strict-origin-when-cross-origin\n", encoding="utf-8")
print("dist/index.html ·", len(html) // 1024, "KB ·", len(usados), "ejercicios")


def fotos_videos(videos):
    """Foto de cada ejercicio = cuadro del video de YouTube (mqdefault, 320×180), guardada en clientes/fotos/<id>.jpg.
    Se baja una sola vez (necesita img.youtube.com habilitado en el entorno); si falta alguna, el build se frena."""
    import subprocess
    carpeta = HERE.parent / "clientes" / "fotos"; carpeta.mkdir(exist_ok=True)
    out, faltan = {}, []
    for nombre, url in videos.items():
        m = re.search(r"(?:youtu\.be/|v=|shorts/)([\w-]{11})", url)
        if not m: faltan.append(nombre); continue
        f = carpeta / f"{m.group(1)}.jpg"
        if not f.exists():
            subprocess.run(["curl", "-sf", "--max-time", "20", "-o", str(f), f"https://img.youtube.com/vi/{m.group(1)}/mqdefault.jpg"])
        if f.exists() and f.stat().st_size > 1000:
            from PIL import Image; import io
            im = Image.open(f).convert("RGB"); im.thumbnail((240, 240)); buf = io.BytesIO(); im.save(buf, "JPEG", quality=72)
            out[nombre] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
        else:
            f.unlink(missing_ok=True); faltan.append(nombre)
    if faltan:
        sys.exit("Faltan fotos de: " + ", ".join(faltan))
    return out


def cliente(clave):
    """App de un cliente: su programa de Harbiz, contraseña propia y su propio almacenamiento en el celular."""
    cdir = HERE.parent / "clientes" / clave
    prog = json.loads((cdir / "programa.json").read_text(encoding="utf-8"))
    acc = json.loads((cdir / "acceso.json").read_text(encoding="utf-8"))
    app = (HERE / "app.html").read_text(encoding="utf-8")
    estilo = app[app.index("<style>"):app.index("</style>") + 8]
    graf = app[app.index("function linea("):app.index("let grafMed")]
    fotos = fotos_videos(prog["videos"])
    datos = {"fotos": fotos, "programa": prog, "clave": clave, "nombre": prog["cliente"], "hash": acc["hash"], "wa": "https://wa.me/5491133209619"}
    h = ((HERE / "cliente.html").read_text(encoding="utf-8").replace("/*ESTILO*/", estilo.replace("/*TOKENS*/", raiz))
         .replace("/*GRAFICOS*/", graf).replace("/*DATOS*/", json.dumps(datos, ensure_ascii=False))
         .replace("/*LOGO*/", logo).replace("/*NOMBRE*/", prog["cliente"]))
    out = HERE / f"dist-{clave}"; out.mkdir(exist_ok=True)
    (out / "index.html").write_text(h, encoding="utf-8")
    art = re.sub(r"<!doctype html>|</?html[^>]*>|</?head>|</?body>|<meta charset[^>]*>|<meta name=\"viewport\"[^>]*>", "", h)
    (out / "artifact.html").write_text(art.strip() + "\n", encoding="utf-8")
    print(f"dist-{clave}/index.html ·", len(h) // 1024, "KB")
    sitio(clave, h)


def sitio(clave, h):
    """Carpeta para subir a Netlify (app.metodorenova.fit): /<clave>/ por cliente y una portada sin lista de clientes."""
    s = HERE.parent / "sitio"; (s / clave).mkdir(parents=True, exist_ok=True)
    (s / clave / "index.html").write_text(h, encoding="utf-8")
    (s / "index.html").write_text(f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MÉTODO 40 · RENOVA</title><meta name="robots" content="noindex"><style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#0E0F10;color:#fff;font:17px/1.5 system-ui,sans-serif;text-align:center;padding:24px}}
img{{width:180px}}b{{display:block;font-size:22px;letter-spacing:.08em;margin:10px 0}}p{{color:#bbb;max-width:320px}}</style></head>
<body><div><img src="{logo}" alt="RENOVA"><b>MÉTODO 40</b><p>Entrá con el link personal que te pasó Nacho.</p></div></body></html>""", encoding="utf-8")
    (s / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")


if len(sys.argv) > 1:
    cliente(sys.argv[1])
