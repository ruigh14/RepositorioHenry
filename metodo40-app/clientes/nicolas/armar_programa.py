"""Programa de Nicolás: copia de "PLAN fuerza" de Harbiz (leído el 22/12/2026, actualizado en Harbiz el 21/12/2026 12:56).
Para actualizarlo: volver a leer el programa en Harbiz (get_program con expand) y reescribir este archivo; después
`python3 armar_programa.py && cd ../../app && python3 build.py nicolas`."""
import json, copy
B = lambda t, *items: {"t": t, "items": [dict(zip(("n", "s", "o", "p", "nota"), (list(i) + [""])[:5])) for i in items]}
ELONG1 = B("Elongación final", ("Estiramiento aductor", "1", "15 segundos por pierna", "10"), ("Estiramiento angular de la escápula", "1", "15 segundos por lado", "10"),
           ("Estiramiento escalenos", "1", "15 segundos por lado", "10"), ("Estiramiento paravertebrales", "1", "15 segundos", "10"), ("Estiramiento gemelos", "1", "15 segundos por pierna", "10"))
DIA1 = {"nombre": "Día 1", "bloques": [
    B("Entrada en calor aeróbica 5 a 10 minutos", ("Circunducción de hombro", "2", "3 repeticiones adelante y atrás por brazo", "10"), ("balanceo de pierna frontal", "2", "8 repeticiones por lado", "10"),
      ("Movilidad escapular", "2", "8 repeticiones", "10"), ("Sentadilla lateral sin peso", "2", "4 repeticiones por lado", "10", "Hacer el movimiento amplio y controlado")),
    B("Parte central 1", ("Sentadilla en copa", "3", "8 repeticiones", "40"), ("Flexiones de brazos inclinadas", "3", "8 repeticiones", "40"), ("Crunch abdominal", "3", "10 repeticiones", "40")),
    B("Parte central 2", ("VUELO FRONTAL CON MANCUERNA", "3", "6 repeticiones por lado", "40"), ("Skipping en el lugar", "3", "15 segundos", "40"), ("Remo mentón banda", "3", "8 repeticiones", "40")),
    B("Parte central 3", ("Fondos de tríceps en banco", "3", "Entre 4 a 6 repeticiones", "40"), ("Vitalizaciones con mancerna", "3", "6 repeticiones", "40")),
    ELONG1]}
def dia1(cambios):
    d = copy.deepcopy(DIA1)
    for b in d["bloques"]:
        for it in b["items"]:
            for k, v in cambios.get(it["n"], {}).items(): it[k] = v
    return d
DIA2 = {"nombre": "Día 2 - Semana 1 - Mes 1", "bloques": [
    B("Entrada en calor aeróbica 5 a 10 minutos", ("Apertura de tren superior", "2", "3 repeticiones por lado", "10"), ("Rotaciones de tronco", "2", "4 repeticiones por lado", "10"),
      ("Movilidad escapular", "2", "6 repeticiones", "10"), ("Movilidad de cadera", "2", "4 repeticiones por lado", "10"),
      ("Circunducción externa de cadera", "2", "3 repeticiones por lado", "10", "Hacer el movimiento amplio y controlado"), ("Psoas dinámico", "2", "3 repeticiones por pierna", "10")),
    B("Parte central 1", ("Subidas laterales al cajón", "3", "8 repeticiones por pierna", "30"), ("Press militar con barra", "3", "8 repeticiones", "30"), ("Caminata lateral", "3", "10 pasos para cada lado", "60", "Sin banda: piernas semiflexionadas, sin juntar los pies")),
    B("Parte central 2", ("Peso muerto con barra", "3", "8 repeticiones", "30"), ("Bíceps con barra", "3", "10 repeticiones", "30"), ("Espinales tras nuca", "3", "10 repeticiones", "60")),
    B("Parte central 3", ("Remo unilateral con mancuerna", "3", "8 repeticiones por brazo", "30"), ("Elevación de cadera con barra", "3", "8 repeticiones", "30"), ("Marcha en el lugar", "3", "20 segundos", "60")),
    B("Elongación final", ("Estiramiento ECOM", "1", "15 segundos por lado", "10"), ("Estiramiento paravertebrales", "1", "15 segundos", "10"), ("Estiramiento aductor", "1", "15 segundos por pierna", "10"),
      ("Estiramiento glúteo", "1", "15 segundos por pierna", "10"), ("Estiramiento cuádriceps", "1", "15 segundos por pierna", "10"), ("Estiramiento gemelos", "1", "15 segundos por pierna", "10"))]}
DIA3 = {"nombre": "Día 3 - Semana 1 - Mes 1", "bloques": [
    B("Entrada en calor aeróbica 5 a 10 minutos", ("Circunducción de hombro", "2", "3 repeticiones adelante y atrás por brazo", "10"), ("Cat Cow", "2", "6 repeticiones", "10"),
      ("Bird dog", "2", "5 repeticiones por lado", "10", "Hacer el movimiento amplio y controlado"), ("Movilidad de cadera", "2", "4 repeticiones por lado", "10", "Hacer el movimiento amplio y controlado"),
      ("Movilidad de cadera", "2", "6 repeticiones por lado", "10")),
    B("Parte central 1", ("Sentadilla en copa", "3", "8 repeticiones", "30"), ("Apertura a 45° con mancuernas", "3", "10 repeticiones", "30"), ("Plancha alta", "3", "15 segundos", "60")),
    B("Parte central 2", ("Sentadilla isométrica", "3", "15 segundos", "30"), ("Remo al mentón con barra", "3", "8 repeticiones", "30"), ("Patada lateral con banda", "3", "10 repeticiones por pierna", "60")),
    B("Parte central 3", ("Press francés con mancuernas", "3", "10 repeticiones", "30"), ("Abdominales bicicleta", "3", "10 segundos", "30"), ("Gemelos en Smith", "3", "8 repeticiones", "60")),
    B("Elongación final", ("Estiramiento pectoral", "1", "15 segundos por brazo", "10"), ("Estiramiento aductor", "1", "15 segundos por pierna", "10"), ("Estiramiento tríceps", "1", "15 segundos por brazo", "10"),
      ("Estiramiento cuádriceps", "1", "15 segundos por pierna", "10"), ("Apanasana", "1", "15 segundos", "10"), ("Estiramiento de pose del niño (Child Pose Stretch)", "1", "15 segundos", "10"),
      ("Estiramiento glúteo", "1", "15 segundos por pierna", "10"), ("Estiramiento gemelos", "1", "15 segundos por pierna", "10"))]}
PAUSA = {"nombre": "Pausa activa", "bloques": [B("Bloque de movilidad", ("Circunducción de hombro", "2", "3 repeticiones adelante y atrás por brazo", "10"), ("Rotaciones de tronco", "2", "4 repeticiones por lado", "10"),
    ("Apertura de tren superior", "2", "3 repeticiones por lado", "10"), ("Movilidad escapular", "2", "6 repeticiones", "10"), ("Circunducción externa de cadera", "2", "3 repeticiones por lado", "10"))]}
CAMINAR = "Caminata intensa de entre 20 a 30 minutos."
SEMANAS = [
    {"semana": 1, "dias": [{"dia": 1, "entreno": DIA1}, {"dia": 2, "cardio": CAMINAR, "extra": PAUSA}, {"dia": 3, "entreno": DIA2, "metricas": True, "foto": True},
                           {"dia": 4, "cardio": CAMINAR, "extra": PAUSA}, {"dia": 5, "entreno": DIA3}, {"dia": 6, "cardio": CAMINAR}]},
    {"semana": 2, "dias": [{"dia": 8, "entreno": dia1({"Circunducción de hombro": {"s": "1"}})}]},
    {"semana": 3, "dias": [{"dia": 15, "entreno": dia1({"Sentadilla en copa": {"o": "10 repeticiones"}, "Crunch abdominal": {"o": "12 repeticiones"}, "VUELO FRONTAL CON MANCUERNA": {"o": "8 repeticiones por lado"},
                                                      "Skipping en el lugar": {"o": "18 segundos"}, "Fondos de tríceps en banco": {"o": "Entre 6 a 8 repeticiones"}, "Vitalizaciones con mancerna": {"o": "8 repeticiones"}})}]},
    {"semana": 4, "dias": [{"dia": 22, "entreno": dia1({})}]},
]
# --- Agregado por Nacho en la app (23/12/2026), no está en Harbiz: se mantiene al actualizar ---
# Día 3 de gimnasio (en Harbiz: workouts "Día 3 - Gimnasio - Semanas 1 y 4 (Nicolás)" 3ByKi3aeqYhLfcCoz y "Semanas 2 y 3" XQKwheMXcyqjwzW6u,
# falta sumarlos al programa PLAN fuerza desde Harbiz): reemplaza al Día 3 de la semana 1 y se suma a las semanas 2, 3 y 4.
def dia3_gym(semana):
    # Semanas 2 y 3 suben 2 repeticiones en algunos ejercicios (los que llevan r2); semana 4 vuelve a la semana 1.
    mas = 2 if semana in (2, 3) else 0
    r = lambda n: f"{n} repeticiones"
    r2 = lambda n: f"{n + mas} repeticiones"
    return {"nombre": "Día 3 - Gimnasio", "bloques": [
        B("Entrada en calor aeróbica 5 a 10 minutos", ("Circunducción de hombro", "2", "3 repeticiones adelante y atrás por brazo", "10"), ("Movilidad escapular", "2", "8 repeticiones", "10"),
          ("Rotaciones de tronco", "2", "4 repeticiones por lado", "10"), ("Movilidad de cadera", "2", "4 repeticiones por lado", "10", "Hacer el movimiento amplio y controlado")),
        B("Parte central 1", ("Prensa", "3", r2(8), "40"), ("Press militar en máquina", "3", r(8), "40"), ("Crunch abdominal", "3", r2(10), "40")),
        B("Parte central 2", ("Posteriores en máquina", "3", r2(10), "40"), ("Remo en máquina", "3", r(8), "40"), ("Tríceps en polea", "3", r2(10), "40")),
        B("Parte central 3", ("Press pecho en máquina", "3", r(8), "40"), ("Face pull", "3", r2(10), "40")),
        B("Elongación final (parado)", ("Estiramiento cuádriceps", "1", "15 segundos por pierna", "10"), ("Estiramiento gemelos", "1", "15 segundos por pierna", "10"),
          ("Estiramiento pectoral", "1", "15 segundos por brazo", "10"), ("Estiramiento tríceps", "1", "15 segundos por brazo", "10"))]}
for w in SEMANAS:
    n = w["semana"]
    w["dias"] = [d for d in w["dias"] if not (d.get("entreno") or {}).get("nombre", "").startswith("Día 3")]
    w["dias"].append({"dia": 5 + 7 * (n - 1), "entreno": dia3_gym(n)})
    w["dias"].sort(key=lambda d: d["dia"])
# Nombres en la app (Nacho, 23/12/2026): Día 1 Casa, Día 2 Casa, Día 3 Gimnasio
for w in SEMANAS:
    for d in w["dias"]:
        e = d.get("entreno")
        if e and e["nombre"].startswith("Día 1"): e["nombre"] = "Día 1 - Casa"
        elif e and e["nombre"].startswith("Día 2"): e["nombre"] = "Día 2 - Casa"
        elif e and e["nombre"].startswith("Día 3"): e["nombre"] = "Día 3 - Gimnasio"
# RIR de las partes centrales por semana (Nacho, 23/12/2026)
RIR = {1: 4, 2: 3, 3: 3, 4: 4}
for w in SEMANAS: w["rir"] = RIR[w["semana"]]

VIDEOS = {
 "Circunducción de hombro": "https://youtu.be/2LWFYoBjS5I", "balanceo de pierna frontal": "https://www.youtube.com/watch?v=LuC5h8PdEwk",
 "Sentadilla lateral sin peso": "https://www.youtube.com/watch?v=AhPJmY4v3Z4", "Rotaciones de tronco": "https://youtu.be/8ZhHlY4Aq_Y",
 "Apertura de tren superior": "https://youtu.be/S9S-1-3E4rE", "Circunducción externa de cadera": "https://youtu.be/T-v_pylMgfk",
 "Movilidad de cadera": "https://youtu.be/5zdTIdhtZjU", "Psoas dinámico": "https://youtu.be/s85XuGH1uk4", "Cat Cow": "https://youtu.be/rEosL__rD5k",
 "Sentadilla en copa": "https://youtu.be/4vdE4BQJdIM", "Flexiones de brazos inclinadas": "https://youtu.be/xr_4kJVoShc", "Crunch abdominal": "https://youtu.be/dCXP5MiZQNc",
 "VUELO FRONTAL CON MANCUERNA": "https://youtu.be/ZqM-KBMksoM", "Skipping en el lugar": "https://youtu.be/PyuFTClaUXE", "Remo mentón banda": "https://www.youtube.com/watch?v=ub5uzbMtETA",
 "Fondos de tríceps en banco": "https://youtu.be/FqLq6-WRoqw", "Vitalizaciones con mancerna": "https://youtu.be/pFlnmZznSoA", "Subidas laterales al cajón": "https://youtu.be/UscNUa59RNU",
 "Press militar con barra": "https://youtu.be/a_WNogEI2Wk", "Caminata lateral con banda": "https://youtu.be/9faUDUm7dAc", "Peso muerto con mancuernas": "https://youtu.be/W5FS9E0Lib4",
 "Curl isquiotibial sentado": "https://youtu.be/8I7lYLxvAf0", "Caminata lateral": "https://www.youtube.com/watch?v=sP58KYfQFmI", "Peso muerto con barra": "https://youtu.be/MeXBpLzezlw", "Bíceps con barra": "https://www.youtube.com/watch?v=YrHW1rXdT2s", "Espinales tras nuca": "https://www.youtube.com/shorts/s2gHYfYLCss", "Elevación de cadera con barra": "https://www.youtube.com/watch?v=Pgrrx3GV-4E", "Marcha en el lugar": "https://youtu.be/Zsygt0rh8FQ", "Apertura a 45° con mancuernas": "https://youtu.be/TOIr5rfpMII",
 "Sentadilla isométrica": "https://youtu.be/ary1hRjEg_s", "Remo al mentón con barra": "https://youtu.be/ZloCEUF7IuA", "Patada lateral con banda": "https://youtu.be/baOr4FFm2Vw",
 "Abdominales bicicleta": "https://youtu.be/KURCyY_ctnI", "Gemelos en Smith": "https://youtu.be/fE2qWf0ptNs", "Estiramiento ECOM": "https://youtu.be/KrD60P5vUlg",
 "Estiramiento cuádriceps": "https://youtu.be/U7PnWGfijZk", "Estiramiento pectoral": "https://youtu.be/5reQDGL1cA4", "Estiramiento tríceps": "https://youtu.be/w9VqoLEVe8Y",
 "Apanasana": "https://youtu.be/DzzKlvvf7f4",
 "Prensa": "https://youtu.be/ddfmGBWmB88", "Press militar en máquina": "https://youtu.be/epNNDB486H4", "Posteriores en máquina": "https://www.youtube.com/shorts/lIFgDnqn0nM",
 "Remo en máquina": "https://youtu.be/tgio-MKb4P8", "Tríceps en polea": "https://www.youtube.com/watch?v=KQL18Jw9-r4", "Press pecho en máquina": "https://youtu.be/NwxHu5BSiKQ",
 "Face pull": "https://youtu.be/R1FeK4isaHE", "Estiramiento aductor": "https://youtu.be/f838lUrtV4A", "Estiramiento angular de la escápula": "https://youtu.be/CF5KevLYANU",
 "Estiramiento escalenos": "https://youtu.be/8rmgNbSvyQw", "Estiramiento paravertebrales": "https://youtu.be/Jis9eeV2a40", "Estiramiento glúteo": "https://youtu.be/h8r3IH910Dg",
 "Estiramiento gemelos": "https://youtu.be/bEzz535i95Q",
 "Bird dog": "https://youtu.be/kyNrWqz1iqs", "Curl de bíceps con mancuernas": "https://youtu.be/ToxLEnNgKXA", "Movilidad escapular": "https://youtu.be/kctm9ouv5GU", "Plancha alta": "https://youtu.be/OsO8HdLap-o", "Plancha lateral": "https://youtu.be/bxQgU1eK4dc", "Press francés con mancuernas": "https://youtu.be/bE-34UluKFA", "Remo unilateral con mancuerna": "https://youtu.be/6a1emLHfGYg", "Estiramiento de pose del niño (Child Pose Stretch)": "https://www.youtube.com/watch?v=Y04NwZsuoH4",
}
json.dump({"cliente": "Nicolás", "programa": "PLAN fuerza", "descripcion": "Primer mes de recomposición corporal", "harbiz_actualizado": "2026-12-21", "inicio": "2026-12-28",
           "semanas": SEMANAS, "videos": VIDEOS}, open("programa.json", "w"), ensure_ascii=False, indent=1)
print("ok")
