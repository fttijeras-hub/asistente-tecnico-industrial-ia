# Demo 1: Asistente técnico industrial con fuentes

## Problema
Un técnico de planta pierde tiempo buscando en manuales PDF largos. Un modelo de lenguaje sin control inventa respuestas, algo inaceptable en industria.

## Solución
Asistente que solo responde desde los manuales cargados y cita la fuente de cada afirmación. Si la información no está en los manuales, lo dice en vez de inventarla.

## Cómo probarlo
    python3 asistente.py "¿Qué hago si el motor se sobrecalienta?"
    python3 asistente.py "¿Cada cuánto reviso los rodamientos?"

Sustituye los textos de `manuales/` por manuales reales en texto para probarlo con tu documentación.

## Arquitectura
1. Ingesta: manuales divididos en fragmentos con su fuente.
2. Recuperación: TF-IDF (versión mínima, sin claves ni coste).
3. Respuesta: fragmentos relevantes citados; rechazo explícito si no hay evidencia.

## Siguientes versiones
- Embeddings + base vectorial para recuperación semántica.
- Modelo de lenguaje que redacta la respuesta solo desde los fragmentos citados.
- Evaluación con preguntas de prueba: precisión de citas y tasa de invención.
- Interfaz web y despliegue en cloud con control de costes.

## Qué demuestra en una entrevista
Recuperación de información, diseño anti-invención, trazabilidad de fuentes y criterio industrial: saber cuándo el sistema debe decir «no lo sé».

## Versión 2: planta de micronizados
Manuales de ejemplo de molino, clasificador dinámico, sinfín transportador, bomba de agua y válvula, pensados para una planta de producción de micronizados y grano de piedra. Incluye `evaluacion.py`: batería de preguntas con resultado esperado que mide aciertos de recuperación y rechazos correctos cuando la respuesta no está en los manuales. Ejecutar: `python3 evaluacion.py`.
