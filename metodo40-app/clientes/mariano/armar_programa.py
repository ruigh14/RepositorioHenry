"""Programa de Mariano (23/12/2026, pedido por Nacho): 3 semanas, arranca el lunes 28/12/2026, 2 días de gimnasio.
Día 1 - Gimnasio = el Día 3 - Gimnasio de Nicolás. Día 2 - Gimnasio = ejercicios básicos y simples parecidos.
RIR 4 / 3 / 3. Semanas 2 y 3 suben 2 repeticiones en los ejercicios con r2. No está en Harbiz.
`python3 armar_programa.py && cd ../../app && python3 build.py mariano`"""
import json
B = lambda t, *items: {"t": t, "items": [dict(zip(("n", "s", "o", "p", "nota"), (list(i) + [""])[:5])) for i in items]}
CALOR = lambda: B("Entrada en calor aeróbica 5 a 10 minutos", ("Circunducción de hombro", "2", "3 repeticiones adelante y atrás por brazo", "10"),
                  ("Movilidad escapular", "2", "8 repeticiones", "10"), ("Rotaciones de tronco", "2", "4 repeticiones por lado", "10"),
                  ("Movilidad de cadera", "2", "4 repeticiones por lado", "10", "Hacer el movimiento amplio y controlado"))
ELONG = lambda: B("Elongación final (parado)", ("Estiramiento cuádriceps", "1", "15 segundos por pierna", "10"), ("Estiramiento gemelos", "1", "15 segundos por pierna", "10"),
                  ("Estiramiento pectoral", "1", "15 segundos por brazo", "10"), ("Estiramiento tríceps", "1", "15 segundos por brazo", "10"))

def dia1(semana):
    mas = 2 if semana in (2, 3) else 0
    r = lambda n: f"{n} repeticiones"; r2 = lambda n: f"{n + mas} repeticiones"
    return {"nombre": "Día 1 - Gimnasio", "bloques": [CALOR(),
        B("Parte central 1", ("Prensa", "3", r2(8), "40"), ("Press militar en máquina", "3", r(8), "40"), ("Crunch abdominal", "3", r2(10), "40")),
        B("Parte central 2", ("Posteriores en máquina", "3", r2(10), "40"), ("Remo en máquina", "3", r(8), "40"), ("Tríceps en polea", "3", r2(10), "40")),
        B("Parte central 3", ("Press pecho en máquina", "3", r(8), "40"), ("Face pull", "3", r2(10), "40")), ELONG()]}

def dia2(semana):
    mas = 2 if semana in (2, 3) else 0
    r = lambda n: f"{n} repeticiones"; r2 = lambda n: f"{n + mas} repeticiones"
    s = f"{15 + (5 if mas else 0)} segundos"
    return {"nombre": "Día 2 - Gimnasio", "bloques": [CALOR(),
        B("Parte central 1", ("Sentadilla en copa", "3", r(8), "40"), ("Jalón al pecho", "3", r(8), "40"), ("Plancha alta", "3", s, "40")),
        B("Parte central 2", ("Peso muerto con mancuernas", "3", r(8), "40"), ("Apertura a 45° con mancuernas", "3", r2(10), "40"), ("Curl de bíceps con mancuernas", "3", r2(10), "40")),
        B("Parte central 3", ("Curl isquiotibial sentado", "3", r2(10), "40"), ("Vuelo lateral en polea", "3", r2(10), "40")), ELONG()]}

CAMINAR = "Caminata intensa de entre 20 a 30 minutos."
RIR = {1: 4, 2: 3, 3: 3}
SEMANAS = []
for n in (1, 2, 3):
    o = 7 * (n - 1)
    SEMANAS.append({"semana": n, "rir": RIR[n], "dias": [{"dia": 1 + o, "entreno": dia1(n)}, {"dia": 3 + o, "cardio": CAMINAR},
                                                           {"dia": 4 + o, "entreno": dia2(n)}, {"dia": 6 + o, "cardio": CAMINAR}]})
VIDEOS = {
 "Circunducción de hombro": "https://youtu.be/2LWFYoBjS5I", "Movilidad escapular": "https://youtu.be/kctm9ouv5GU", "Rotaciones de tronco": "https://youtu.be/8ZhHlY4Aq_Y",
 "Movilidad de cadera": "https://youtu.be/5zdTIdhtZjU", "Prensa": "https://youtu.be/ddfmGBWmB88", "Press militar en máquina": "https://youtu.be/epNNDB486H4",
 "Crunch abdominal": "https://youtu.be/dCXP5MiZQNc", "Posteriores en máquina": "https://www.youtube.com/shorts/lIFgDnqn0nM", "Remo en máquina": "https://youtu.be/tgio-MKb4P8",
 "Tríceps en polea": "https://www.youtube.com/watch?v=KQL18Jw9-r4", "Press pecho en máquina": "https://youtu.be/NwxHu5BSiKQ", "Face pull": "https://youtu.be/R1FeK4isaHE",
 "Sentadilla en copa": "https://youtu.be/4vdE4BQJdIM", "Jalón al pecho": "https://youtu.be/JnydM6cjiSc", "Plancha alta": "https://youtu.be/OsO8HdLap-o",
 "Peso muerto con mancuernas": "https://youtu.be/W5FS9E0Lib4", "Apertura a 45° con mancuernas": "https://youtu.be/TOIr5rfpMII",
 "Curl de bíceps con mancuernas": "https://youtu.be/ToxLEnNgKXA", "Curl isquiotibial sentado": "https://youtu.be/8I7lYLxvAf0", "Vuelo lateral en polea": "https://youtu.be/wv1UPx6dhjE",
 "Estiramiento cuádriceps": "https://youtu.be/U7PnWGfijZk", "Estiramiento gemelos": "https://youtu.be/bEzz535i95Q", "Estiramiento pectoral": "https://youtu.be/5reQDGL1cA4",
 "Estiramiento tríceps": "https://youtu.be/w9VqoLEVe8Y",
}
json.dump({"cliente": "Mariano", "programa": "PLAN fuerza", "descripcion": "3 semanas de gimnasio", "inicio": "2026-12-28",
           "semanas": SEMANAS, "videos": VIDEOS}, open("programa.json", "w"), ensure_ascii=False, indent=1)
print("ok")
