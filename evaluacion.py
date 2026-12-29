"""Evaluación: ¿recupera el fragmento correcto y rechaza lo que no está en los manuales?"""
from asistente import Asistente
from pathlib import Path
a = Asistente(Path(__file__).parent / "manuales")
casos = [
 ("¿Por qué sale el producto demasiado grueso del clasificador?", "clasificador"),
 ("¿Qué hago si el sinfín se atasca?", "sinfín"),
 ("La bomba de agua pierde presión, ¿qué reviso?", "bomba"),
 ("¿Qué pasa si aumento la velocidad del rotor selector?", "rotor"),
 ("¿Cada cuánto limpio las rejillas del motor?", "rejillas"),
 ("¿Cuál es el precio del producto micronizado?", None),
 ("¿Quién es el director de la planta?", None),
]
aciertos = 0
for pregunta, esperado in casos:
    hits = a.buscar(pregunta, k=1)
    texto = hits[0]["texto"].lower() if hits else ""
    ok = (esperado is None and not hits) or (esperado and esperado in texto)
    # rechazo correcto exige que la respuesta no cite nada
    if esperado is None:
        ok = "No he encontrado" in a.responder(pregunta)
    aciertos += ok
    print(("OK  " if ok else "FALLO"), pregunta)
print(f"\nResultado: {aciertos}/{len(casos)} casos correctos")
