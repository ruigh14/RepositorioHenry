"""Genera la planificación anual de MÉTODO 40 (app) a partir de reglas fijas.
Uso: cd metodo40-app/planificacion && python3 generar.py → base.json (para la app) y base.md (para revisar).
Estructura de cada sesión: entrada en calor → central 1..N → elongación. Ejercicios = ids de fuentes/ebook/hombres.py (con video de Harbiz)."""
import json, re
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "fuentes/ebook/hombres.py"
NOMBRE = dict(re.findall(r'^\s+"(\w+)": \("\w+", "([^"]+)"', SRC.read_text(encoding="utf-8"), re.M))

CALOR = ["mov_cadera", "mov_escapular", "cat_cow", "mov_baston", "circ_cadera"]          # 5 ejercicios × 40 s
ELONG = ["el_gigante", "el_isquios", "el_espalda_baja", "el_pectoral", "el_hombro", "el_abductores"]  # 30 s c/u

# Rutinas por variante: cada rutina = lista de bloques centrales (central 1, 2, 3…).
# Central 1: básicos pesados · Central 2: complementarios · Central 3: accesorios + zona media.
RUT = {
 "casa": {
  1: {"A": [["sentadilla_copa", "flexiones"], ["elevacion_cadera_cajon", "remo_unilateral"], ["press_hombros_arrodillado", "plancha_frontal"]],
      "B": [["swing", "remo_unilateral"], ["sentadilla_sumo", "fondos_banco"], ["vuelo_posterior", "curl_biceps", "bicho_muerto_botella"]],
      "C": [["sentadilla_cajon", "push_press"], ["puente_peso", "renegade_row"], ["elevaciones_laterales", "plancha_lateral"]]},
  2: {"A": [["sentadilla_cajon", "flex_inclinadas"], ["puente_peso", "remo_unilateral"], ["elevaciones_laterales", "bird_dog"]],
      "B": [["sentadilla_sumo", "renegade_row"], ["elevacion_cadera_cajon", "flexiones"], ["vuelo_posterior", "curl_biceps", "press_pallof"]],
      "C": [["sentadilla_copa", "push_press"], ["swing", "remo_unilateral"], ["fondos_banco", "bicho_alt", "plancha_lateral"]]},
 },
 "gimnasio": {   # como Nacho en Harbiz: A Tren superior · B Tren inferior · C Full body
  1: {"A": [["press_plano", "elevaciones_laterales", "curl_biceps"], ["jalones", "triceps_soga", "face_pull"], ["press_frances", "biceps_polea"]],
      "B": [["sentadilla_barra", "pm_rumano_maquina", "ext_cuadriceps"], ["elevacion_cadera_cajon", "curl_isquio", "plancha_frontal"], ["prensa", "bicho_muerto_disco"]],
      "C": [["sentadilla_copa", "remo_polea_baja", "mountain"], ["press_45_barra", "elevacion_cadera_cajon", "fondos_banco", "plancha_lateral"], ["biceps_martillo", "press_pallof"]]},
  2: {"A": [["press_45_barra", "elevaciones_laterales", "biceps_martillo"], ["remo_45_barra", "triceps_soga", "face_pull"], ["press_militar_maquina", "biceps_polea"]],
      "B": [["peso_muerto_barra", "hack", "ext_cuadriceps"], ["puente_peso", "curl_isquio", "plancha_frontal"], ["prensa", "bicho_alt"]],
      "C": [["sentadilla_barra", "jalones", "mountain"], ["press_plano", "pm_rumano_maquina", "press_frances", "plancha_lateral"], ["curl_biceps", "press_pallof"]]},
 },
}
NOMBRE_RUT = {"casa": {"A": "Cuerpo completo A", "B": "Cuerpo completo B", "C": "Cuerpo completo C"},
              "gimnasio": {"A": "Tren superior", "B": "Tren inferior", "C": "Full body"}}


# Periodización ondulada semanal en todos los objetivos: semanas 1, 2 y 3 aumentan (la 3 es la más intensa);
# la 4 es descarga: carga y repeticiones 15 % por debajo de la semana 1.
# Cada mes: (mes, fase, objetivo del mes, variante, series, reps sem 1-2-3, RIR sem 1-2-3, descanso central 1)
OBJETIVOS = {
 "base": ("Base general y mantenimiento", [
  (1, "Adaptación", "Aprender la técnica y crear el hábito", 1, 2, ("15", "12", "10"), ("4", "3", "3"), "60 s"),
  (2, "Adaptación", "Consolidar técnica y subir un poco la carga", 1, 3, ("12", "10", "8"), ("3", "3", "2"), "75 s"),
  (3, "Base de fuerza", "Más peso con buena técnica", 1, 3, ("10", "8", "6"), ("3", "2", "2"), "90 s"),
  (4, "Fuerza", "Primer bloque más pesado", 1, 4, ("8", "6", "5"), ("3", "2", "1-2"), "2 min"),
  (5, "Músculo", "Volumen moderado para ganar o mantener músculo", 1, 4, ("12", "10", "8"), ("3", "2", "2"), "90 s"),
  (6, "Consolidación + evaluación", "Afianzar y medir progreso (semana 4: test)", 1, 3, ("10", "8", "6"), ("3", "2", "2"), "2 min"),
  (7, "Nuevo estímulo", "Cambian los ejercicios: adaptarse a la variante 2", 2, 3, ("12", "10", "8"), ("3", "3", "2"), "75 s"),
  (8, "Fuerza", "Segundo bloque pesado", 2, 4, ("8", "6", "5"), ("3", "2", "1-2"), "2 min"),
  (9, "Densidad", "Mismo trabajo en menos tiempo (descansos cortos)", 2, 3, ("15", "12", "10"), ("3", "2", "2"), "45 s"),
  (10, "Músculo", "Segundo bloque de volumen", 2, 4, ("12", "10", "8"), ("3", "2", "2"), "90 s"),
  (11, "Fuerza", "El mes más exigente del año", 2, 4, ("6", "5", "4"), ("2", "2", "1"), "2-3 min"),
  (12, "Mantenimiento + evaluación anual", "Bajar exigencia, test final y preparar el año 2", 2, 3, ("10", "8", "6"), ("3", "3", "2"), "2 min")], None),
 "hipertrofia": ("Hipertrofia", [
  (1, "Adaptación", "Técnica y primeras cargas para crecer", 1, 3, ("15", "12", "10"), ("3", "3", "2"), "75 s"),
  (2, "Acumulación", "Sumar volumen: más series de trabajo", 1, 4, ("12", "10", "8"), ("3", "2", "2"), "90 s"),
  (3, "Acumulación", "Mismo volumen, más cerca del fallo", 1, 4, ("12", "10", "8"), ("2", "2", "1-2"), "90 s"),
  (4, "Intensificación", "Más peso para sostener el crecimiento", 1, 4, ("10", "8", "6"), ("2", "2", "1"), "2 min"),
  (5, "Acumulación", "Repeticiones altas y bombeo", 1, 4, ("15", "12", "10"), ("2", "2", "1"), "75 s"),
  (6, "Intensificación + evaluación", "Medir progreso (semana 4: medidas y test)", 1, 4, ("10", "8", "6"), ("2", "1-2", "1"), "2 min"),
  (7, "Nuevo estímulo", "Cambian los ejercicios: variante 2", 2, 3, ("12", "10", "8"), ("3", "2", "2"), "90 s"),
  (8, "Acumulación", "Volumen alto con los ejercicios nuevos", 2, 4, ("12", "10", "8"), ("2", "2", "1-2"), "90 s"),
  (9, "Metabólico", "Series largas y descansos cortos", 2, 4, ("15", "12", "10"), ("2", "1-2", "1"), "60 s"),
  (10, "Intensificación", "Cargas altas para seguir creciendo", 2, 4, ("10", "8", "6"), ("2", "2", "1"), "2 min"),
  (11, "Pico de volumen", "El mes con más series del año", 2, 5, ("12", "10", "8"), ("2", "1-2", "1"), "90 s"),
  (12, "Consolidación + evaluación anual", "Afianzar lo ganado y medir el año", 2, 3, ("10", "8", "6"), ("3", "2", "2"), "2 min")], None),
 "fuerza": ("Ganar fuerza", [
  (1, "Adaptación técnica", "Dominar la técnica de los básicos", 1, 3, ("10", "8", "6"), ("4", "3", "3"), "90 s"),
  (2, "Base de fuerza", "Primeras cargas pesadas", 1, 4, ("8", "6", "5"), ("3", "3", "2"), "2 min"),
  (3, "Fuerza", "Menos repeticiones, más kilos", 1, 4, ("6", "5", "4"), ("3", "2", "2"), "2-3 min"),
  (4, "Hipertrofia de apoyo", "Más músculo para levantar más", 1, 4, ("10", "8", "6"), ("3", "2", "2"), "90 s"),
  (5, "Fuerza", "Bloque pesado", 1, 5, ("5", "4", "3"), ("3", "2", "2"), "3 min"),
  (6, "Evaluación", "Test de fuerza en la semana 4", 1, 3, ("5", "3", "2"), ("3", "2", "2"), "3 min"),
  (7, "Nuevo estímulo", "Cambian los ejercicios: variante 2", 2, 3, ("8", "6", "5"), ("3", "3", "2"), "2 min"),
  (8, "Fuerza", "Bloque pesado con los ejercicios nuevos", 2, 4, ("6", "5", "4"), ("3", "2", "2"), "2-3 min"),
  (9, "Hipertrofia de apoyo", "Recargar músculo y articulaciones", 2, 4, ("10", "8", "6"), ("3", "2", "2"), "90 s"),
  (10, "Fuerza", "Bloque más pesado del año", 2, 5, ("5", "4", "3"), ("3", "2", "1-2"), "3 min"),
  (11, "Pico", "Llegar al máximo con técnica perfecta", 2, 5, ("4", "3", "2"), ("2", "2", "1"), "3 min"),
  (12, "Evaluación anual + mantenimiento", "Test final y bajar exigencia", 2, 3, ("5", "3", "2"), ("3", "3", "2"), "3 min")], None),
 "bajar": ("Bajar de peso", [
  (1, "Adaptación", "Crear el hábito y aprender la técnica", 1, 2, ("15", "12", "12"), ("4", "3", "3"), "45 s"),
  (2, "Base", "Más trabajo con descansos cortos", 1, 3, ("15", "12", "10"), ("3", "3", "2"), "45 s"),
  (3, "Densidad", "Mismo trabajo en menos tiempo", 1, 3, ("12", "12", "10"), ("3", "2", "2"), "45 s"),
  (4, "Fuerza", "Cargas más altas para no perder músculo", 1, 3, ("10", "8", "6"), ("3", "2", "2"), "90 s"),
  (5, "Circuito", "Encadenar ejercicios con poco descanso", 1, 3, ("15", "12", "12"), ("3", "2", "2"), "30 s"),
  (6, "Evaluación", "Medir peso, cintura y fuerza (semana 4)", 1, 3, ("12", "10", "8"), ("3", "2", "2"), "60 s"),
  (7, "Nuevo estímulo", "Cambian los ejercicios: variante 2", 2, 3, ("15", "12", "10"), ("3", "3", "2"), "45 s"),
  (8, "Densidad", "Más trabajo por minuto", 2, 3, ("12", "12", "10"), ("3", "2", "2"), "45 s"),
  (9, "Fuerza", "Cuidar el músculo con cargas altas", 2, 4, ("10", "8", "6"), ("3", "2", "2"), "90 s"),
  (10, "Circuito", "El mes con más gasto del año", 2, 3, ("15", "15", "12"), ("3", "2", "2"), "30 s"),
  (11, "Densidad", "Sostener el ritmo con más series", 2, 4, ("12", "10", "10"), ("2", "2", "2"), "45 s"),
  (12, "Mantenimiento + evaluación anual", "Sostener lo logrado y medir el año", 2, 3, ("12", "10", "8"), ("3", "3", "2"), "60 s")],
  lambda m: "Cardio al final: " + ("20" if m <= 3 else "25" if m <= 6 else "30") + " min de caminata rápida, bici o elíptico, a un ritmo que te deje hablar."),
}


def semanas(series, reps, rir):
    """Doble progresión con RIR (como Nacho en Harbiz): los ejercicios del mes no cambian, cambia la dosis.
    Básico (1.er ejercicio de cada parte central) y accesorios: semana 1 rango con RIR alto, semana 2 tope del rango,
    semana 3 tope del rango con más peso y RIR más bajo; semana 4 descarga: 15 % menos de peso y repeticiones."""
    bl, bh, al, ah = reps[2], reps[1], reps[1], reps[0]   # rango del básico y de los accesorios
    r4 = lambda x: str(max(1, round(int(x) * 0.85)))
    return [
        {"semana": 1, "series": series, "basico": f"{bl}-{bh}", "accesorio": al, "rir": rir[0], "nota": "Arrancá con un peso que te deje el RIR indicado"},
        {"semana": 2, "series": series, "basico": bh, "accesorio": f"{al}-{ah}", "rir": rir[1], "nota": "Mismo peso, más repeticiones"},
        {"semana": 3, "series": series, "basico": bh, "accesorio": ah, "rir": rir[2], "nota": "Subí el peso: la semana más intensa del mes"},
        {"semana": 4, "series": series, "basico": r4(bh), "accesorio": r4(al), "rir": "4", "nota": "Descarga: 15 % menos de peso y de repeticiones"},
    ]


NIVEL = {  # ajustes por nivel (por años de entrenamiento continuo)
 "basico": {"centrales": 2, "series": 0, "rir": "+1", "duracion": "40 min"},
 "intermedio": {"centrales": 3, "series": 0, "rir": "0", "duracion": "60 min"},
 "avanzado": {"centrales": 3, "series": 1, "rir": "0", "duracion": "60 min"},
}

# Dolores: el usuario marca la zona → rutina sin impacto, nivel básico y estos cambios.
DOLOR = {
 "rodilla": {"swing": "puente_peso", "sentadilla_copa": "sentadilla_cajon", "sentadilla_sumo": "sentadilla_cajon", "sentadilla_barra": "prensa",
             "hack": "prensa", "ext_cuadriceps": "curl_isquio", "push_press": "press_hombros_arrodillado", "mountain": "plancha_frontal"},
 "lumbar": {"peso_muerto_barra": "elevacion_cadera_cajon", "swing": "puente_peso", "remo_45_barra": "remo_polea_baja", "renegade_row": "remo_unilateral",
            "push_press": "press_militar_maquina", "sentadilla_barra": "prensa", "pm_rumano_maquina": "puente_peso"},
 "hombro": {"press_hombros_arrodillado": "face_pull", "push_press": "vuelo_posterior", "press_militar_maquina": "face_pull", "fondos_banco": "triceps_soga",
            "press_plano": "flex_inclinadas", "press_45_barra": "flex_inclinadas", "flexiones": "flex_inclinadas", "renegade_row": "remo_unilateral"},
}


# En casa no hay poleas ni máquinas: estos cambios reemplazan a los de arriba
DOLOR_CASA = {"lumbar": {"push_press": "press_hombros_arrodillado"},
              "hombro": {"press_hombros_arrodillado": "vuelo_posterior", "fondos_banco": "press_frances"}}
SOLO_GYM = {i for v in RUT["gimnasio"].values() for r in v.values() for b in r for i in b} - {i for v in RUT["casa"].values() for r in v.values() for b in r for i in b} - {"press_frances"}


def dolores(lugar):
    out = {}
    for z, c in DOLOR.items():
        c = {**c, **(DOLOR_CASA.get(z, {}) if lugar == "casa" else {})}
        if lugar == "casa":
            c = {a: b for a, b in c.items() if a not in SOLO_GYM}
            assert not [b for b in c.values() if b in SOLO_GYM], (z, c)
        out[z] = c
    return out


def ej(i):
    assert i in NOMBRE, f"ejercicio sin video en hombres.py: {i}"
    return {"id": i, "nombre": NOMBRE[i]}


def plan(oid):
    nombre, MESES, extra = OBJETIVOS[oid]
    meses = []
    for m, fase, obj, var, series, reps, rir, desc in MESES:
        series = 4 if m == 1 else 3                                   # Nacho: 3 series fijas, 4 en la adaptación
        pesado = int(reps[2]) <= 5
        meses.append({"mes": m, "fase": fase, "objetivo": obj, "variante": var,
                      "descanso": {"ejercicio": "90 s" if pesado else ("30 s" if oid == "bajar" else "50 s"), "parte": "2 min"},
                      "nombres": NOMBRE_RUT,
                      "extra": extra(m) if extra else None,
                      "semanas": semanas(series, reps, rir),
                      "rutinas": {lugar: {r: {"entrada_en_calor": [ej(i) for i in CALOR],
                                              "centrales": [[ej(i) for i in b] for b in bloques],
                                              "elongacion": [ej(i) for i in ELONG]}
                                          for r, bloques in RUT[lugar][var].items()} for lugar in RUT}})
    return {"objetivo": oid, "nombre": nombre, "rotacion": "3 días: A → B → C (gimnasio: tren superior, tren inferior, full body); 2 días: A → B. Si entrena más días sigue la rotación",
            "frecuencia": "2 a 3 por semana", "cardio_dias_libres": ["Caminar al menos 30 minutos a buen ritmo", "Subir escaleras: 3 a 4 series de 10 a 15 escalones"], "niveles": NIVEL, "dolores": {l: dolores(l) for l in RUT}, "meses": meses}


def md(p):
    L = [f"# {p['nombre']} · planificación de 12 meses", "",
         "Cada sesión (como en Harbiz): **entrada en calor** aeróbica 5-10 min + movilidad (2 × 6) → **parte central 1, 2 y 3** en circuito (3 series; 4 en el mes 1; 2 min entre partes) → **elongación** (2 × 15 s). Días sin fuerza: caminata o escaleras.",
         f"Frecuencia {p['frecuencia']}, rotación {p['rotacion']}.",
         "**Doble progresión con RIR:** semana 1 rango con RIR alto, semana 2 tope del rango con el mismo peso, semana 3 más peso y RIR más bajo (la más intensa), semana 4 descarga −15 %. Básico = primer ejercicio de cada parte central.", "",
         "| Mes | Fase | Variante | Semana 1 | Semana 2 | Semana 3 (pico) | Semana 4 (−15 %) | Pausa entre ejercicios |", "|---|---|---|---|---|---|---|---|"]
    for m in p["meses"]:
        w = m["semanas"]
        c = [f"{x['series']} × {x['basico']} / {x['accesorio']} · RIR {x['rir']}" for x in w[:3]] + [f"{w[3]['series']} × {w[3]['basico']} / {w[3]['accesorio']} · −15 %"]
        L.append(f"| {m['mes']} | {m['fase']} | {m['variante']} | " + " | ".join(c) + f" | {m['descanso']['ejercicio']} |")
    if p["meses"][0].get("extra"):
        L += ["", "**Cardio al final de cada sesión:** meses 1-3: 20 min · meses 4-6: 25 min · meses 7-12: 30 min (caminata rápida, bici o elíptico, a un ritmo que te deje hablar)."]
    L += ["", "**Niveles:** básico = 2 centrales, 1 serie menos y RIR +1 (40-45 min) · intermedio = 3 centrales (50-60 min) · avanzado = 3 centrales y 1 serie más.", ""]
    for lugar in RUT:
        for var in (1, 2):
            L.append(f"## {lugar.capitalize()} · variante {var} (meses {'1-6' if var == 1 else '7-12'})")
            for r, bloques in RUT[lugar][var].items():
                L.append(f"- **Rutina {r}:** " + " · ".join(f"Central {k}: " + ", ".join(NOMBRE[i] for i in b) for k, b in enumerate(bloques, 1)))
            L.append("")
    L.append("## Dolores (cambios automáticos; además: sin impacto y nivel básico)")
    for lugar, zonas in p["dolores"].items():
        L.append(f"### {lugar.capitalize()}")
        for z, cambios in zonas.items():
            L.append(f"- **{z.capitalize()}:** " + "; ".join(f"{NOMBRE[a]} → {NOMBRE[b]}" for a, b in cambios.items()))
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    for oid in OBJETIVOS:
        p = plan(oid)
        Path(f"{oid}.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
        Path(f"{oid}.md").write_text(md(p), encoding="utf-8")
        print("ok", oid, len(p["meses"]), "meses")
