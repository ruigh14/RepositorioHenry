"""PDF de una hoja por plan (Día 1 y Día 2) de Mariano: partes, ejercicio con foto y link al video, series × repeticiones y aclaración.
`python3 pdf.py` → Mariano_Plan_1.pdf y Mariano_Plan_2.pdf (usa programa.json y las fotos de ../fotos)."""
import json, re, base64, html, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
P = json.load(open(H / "programa.json")); V = P["videos"]
FONT = (H / "../../../fuentes/design-system/fonts").resolve()

def foto(n):
    m = re.search(r"(?:youtu\.be/|v=|shorts/)([\w-]{11})", V[n]); f = H / "../fotos" / f"{m.group(1)}.jpg"
    return "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode()

def plan(i):
    dias = [d["entreno"] for w in P["semanas"] for d in w["dias"] if d.get("entreno")]
    e1 = [e for e in dias if e["nombre"].startswith(f"Día {i}")]
    s1, s2 = e1[0], e1[1]   # semana 1 y semana 2
    rows = ""
    for b1, b2 in zip(s1["bloques"], s2["bloques"]):
        rows += f'<h2>{html.escape(b1["t"])}</h2><div class="g">'
        for a, b in zip(b1["items"], b2["items"]):
            dos = f'{a["s"]} × {a["o"]}'
            if b["o"] != a["o"]: dos += f'<span class="up">Semanas 2 y 3: {html.escape(b["o"])}</span>'
            nota = f'<div class="n">{html.escape(a["nota"])}</div>' if a.get("nota") else ""
            rows += (f'<a class="ex" href="{V[a["n"]]}"><img src="{foto(a["n"])}"><div><b>{html.escape(a["n"])}</b>'
                     f'<div class="d">{dos}</div>{nota}<div class="v">▶ Ver video</div></div></a>')
        rows += "</div>"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:I;src:url(file://{FONT}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:I;font-weight:700;src:url(file://{FONT}/inter-latin-700-normal.woff2)}}
@font-face{{font-family:I;font-weight:900;src:url(file://{FONT}/inter-latin-900-normal.woff2)}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{font-family:I;color:#111;width:210mm;height:297mm;padding:9mm 10mm;overflow:hidden}}
header{{background:#111;color:#fff;border-radius:3mm;padding:4mm 5mm;display:flex;justify-content:space-between;align-items:center}}
header h1{{font-weight:900;font-size:19pt}}header h1 span{{color:#e0242b}}header p{{font-size:9.5pt;text-align:right;line-height:1.35}}
h2{{font-size:10.5pt;font-weight:900;text-transform:uppercase;color:#e0242b;margin:3.2mm 0 1.6mm;border-bottom:.4mm solid #e0242b;padding-bottom:.8mm}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:1.8mm}}
.ex{{display:flex;gap:2.5mm;align-items:center;text-decoration:none;color:inherit;background:#f3f3f3;border-radius:2mm;padding:1.6mm}}
.ex img{{width:27mm;height:15.2mm;object-fit:cover;border-radius:1.4mm;flex:none}}
.ex b{{font-size:9.6pt;display:block;line-height:1.15}}.d{{font-size:9pt;margin-top:.5mm}}
.up{{display:block;font-size:7.8pt;color:#555}}.n{{font-size:7.8pt;color:#555;font-style:italic}}
.v{{font-size:7.8pt;color:#e0242b;font-weight:700;margin-top:.4mm}}
footer{{font-size:8.3pt;color:#444;margin-top:3mm;line-height:1.4}}
</style></head><body><header><h1>MÉTODO <span>40</span> · Plan {i}</h1>
<p><b>Mariano · {html.escape(s1["nombre"])}</b><br>3 semanas · desde el lunes 28/12</p></header>{rows}
<footer>Partes centrales en circuito: hacé un ejercicio detrás del otro y repetí la vuelta según las series. Pausa de 40 s entre ejercicios.
Intensidad: semana 1, terminá cada serie sintiendo que te quedan 4 repeticiones más (RIR 4); semanas 2 y 3, que te quedan 3 (RIR 3).
Tocá la foto o "Ver video" para ver cómo se hace.</footer></body></html>"""

for i in (1, 2):
    (H / f".plan{i}.html").write_text(plan(i))
subprocess.run(["node", "-e", """
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const i of [1,2]){await p.goto('file://'+process.argv[1]+'/.plan'+i+'.html');await p.waitForTimeout(300);
const h=await p.evaluate(()=>document.body.scrollHeight);console.log('plan',i,'alto',h);
await p.pdf({path:process.argv[1]+'/Mariano_Plan_'+i+'.pdf',format:'A4',printBackground:true});}await b.close();})();""", str(H)], check=True)
for i in (1, 2): (H / f".plan{i}.html").unlink()
