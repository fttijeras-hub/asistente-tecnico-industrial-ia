"""Asistente técnico industrial con fuentes (versión mínima, sin claves de API).
Recupera fragmentos relevantes de manuales en texto y responde citando la fuente.
La siguiente versión sustituye la recuperación por embeddings + un modelo de lenguaje."""
import math, re, sys
from collections import Counter
from pathlib import Path

STOP=set("el la los las un una unos unas de del en y o a con por para que es se su al lo como más pero sus le ya este esta esto".split())
def tokens(t): return [w for w in re.findall(r"[a-záéíóúñ0-9]+", t.lower()) if w not in STOP and len(w)>2]

class Asistente:
    def __init__(self, carpeta):
        self.fragmentos = []
        for ruta in sorted(Path(carpeta).glob("*.txt")):
            texto = ruta.read_text(encoding="utf-8")
            for i, parrafo in enumerate(p.strip() for p in texto.split("\n\n")):
                if len(parrafo) > 40:
                    self.fragmentos.append({"fuente": ruta.name, "n": i+1, "texto": parrafo, "tf": Counter(tokens(parrafo))})
        n = len(self.fragmentos) or 1
        df = Counter()
        for f in self.fragmentos: df.update(set(f["tf"]))
        self.idf = {t: math.log((n+1)/(c+1))+1 for t, c in df.items()}

    def buscar(self, pregunta, k=3):
        q = Counter(tokens(pregunta))
        puntuados = []
        for f in self.fragmentos:
            coincidencias = [t for t in q if f["tf"].get(t,0) > 0]
            score = sum(q[t]*f["tf"].get(t,0)*self.idf.get(t,1) for t in q)
            # Umbral anti-invención: una sola palabra común no basta como evidencia
            if len(coincidencias) >= 2 or (len(q) <= 2 and coincidencias):
                puntuados.append((score, f))
        return [f for _, f in sorted(puntuados, key=lambda x: -x[0])[:k]]

    def responder(self, pregunta):
        hits = self.buscar(pregunta)
        if not hits:
            return "No he encontrado esa información en los manuales cargados. No invento la respuesta: revisa el manual completo o amplía la documentación."
        lineas = ["Según los manuales cargados:"]
        for f in hits:
            lineas.append(f"- {f['texto']}  [Fuente: {f['fuente']}, fragmento {f['n']}]")
        return "\n".join(lineas)

if __name__ == "__main__":
    a = Asistente(Path(__file__).parent / "manuales")
    pregunta = " ".join(sys.argv[1:]) or "¿Qué hago si el motor se sobrecalienta?"
    print(a.responder(pregunta))
