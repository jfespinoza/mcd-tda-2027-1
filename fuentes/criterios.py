"""Criterios que comparten el sitio y los materiales de evaluación."""
WEIGHTS=[
    ("ejercicios","Ejercicios y tareas"),("lecturas","Análisis de artículos"),
    ("resultados","Resultados"),("manuscrito","Manuscrito"),("defensa","Defensa individual")]
RUBRICS={
    "ejercicios":[
        ("Objeto", "Define el complejo, los datos o el mapa pertinente y las convenciones que afectan el resultado.",1),
        ("Argumento", "Justifica los pasos matemáticos o presenta una construcción válida con hipótesis explícitas.",1),
        ("Cálculo", "Da el resultado correcto de la variante individual con extremos, grados y unidades cuando correspondan.",1),
        ("Contraste", "Prueba un caso límite o una alternativa que podría refutar su explicación. Indica qué ocurriría.",1),
        ("Alcance", "Distingue lo demostrado de lo observado y señala una inferencia que quedaría pendiente.",1)],
    "lecturas":[
        ("Localización", "Identifica la versión, la pregunta y una afirmación verificable con página, ecuación, tabla o figura.",2),
        ("Método", "Reconstruye el recorrido desde la unidad observada hasta el resultado. Justifica filtración y parámetros.",2),
        ("Evidencia", "Reconstruye un paso de la prueba o una comparación numérica y distingue lo que únicamente cita.",2),
        ("Objeción", "Exhibe una condición que podría invalidar el argumento y propone una prueba con resultado discriminante.",2),
        ("Transferencia", "Explica qué adoptará o rechazará en su proyecto y defiende la decisión ante una pregunta nueva.",2)],
    "resultados":[
        ("Diseño y datos", "Pregunta acotada, unidades de análisis y de réplica, selección verificable, permisos y cambios respecto al protocolo.",4),
        ("Validez matemática", "Métrica, escala, empates, complejo, campo y grado defendibles. El autor predice y contrasta en clase una variante con un caso de referencia independiente.",4),
        ("Comparación", "El control sencillo responde la misma pregunta bajo información y recursos comparables. Se informa una diferencia interpretable.",4),
        ("Incertidumbre", "Distingue perturbación, variación de muestreo y nulo aplicable. Evalúa el supuesto que más influye en la conclusión.",4),
        ("Trazabilidad y costo", "Una tabla y una figura se vinculan con la versión ejecutada. Registra equipo, tamaños, tiempos, memoria o una cota justificada y límite de escala.",4)],
    "manuscrito":[
        ("Contribución", "Sitúa el aporte frente al antecedente más cercano con fuentes comprobadas. Delimita novedad y relevancia aplicada.",4),
        ("Exposición del método", "El texto permite reconstruir selección, análisis y validación. Explicita decisiones, alternativas y cambios de plan.",4),
        ("Argumento y figuras", "El resultado principal tiene respaldo localizable. Se reportan magnitudes, denominadores, incertidumbre y límites sin extrapolación indebida.",4),
        ("Revisión", "El paquete se puede auditar dentro de sus permisos. Responde cada objeción con evidencia y localiza los cambios o justifica el desacuerdo.",4),
        ("Preparación editorial", "Adapta el formato a una revista, documenta cobertura y políticas, reconoce aportes y uso de IA, y declara disponibilidad y restricciones.",4)],
    "defensa":[
        ("Pregunta", "Explica por qué importa la comparación, cómo se produjo el registro y qué decisión podría afectar.",4),
        ("Dominio matemático", "Reconstruye una definición o cálculo decisivo de su análisis y señala la hipótesis de la que depende.",4),
        ("Prueba inesperada", "Formula una predicción condicionada, la comprueba o delimita su indeterminación y corrige errores a la vista de la evidencia.",4),
        ("Juicio aplicado", "Compara con el método alternativo, argumenta costo y utilidad, y distingue el alcance de dos interpretaciones rivales.",4),
        ("Diálogo y transferencia", "Reformula una objeción con fidelidad y aplica lo aprendido a una condición o dominio nuevo. Reconoce qué dato le falta.",4)]
}
CHECKLIST=[
    "Tengo un manuscrito legible y editable con una afirmación principal acotada.",
    "Localicé el antecedente más cercano y verifiqué sus pasajes en la publicación original.",
    "Documenté la unidad observada, la unidad de inferencia, permisos y límites para compartir.",
    "Conservé una predicción fechada, el protocolo y los cambios posteriores al análisis.",
    "Especifiqué parámetros, unidades, grado, campo, extremos y el tratamiento de observaciones censuradas.",
    "Comparé con una alternativa justa, medí el costo y estudié una fuente de incertidumbre relevante.",
    "Puedo regenerar la figura central y su tabla con tolerancias explícitas y una prueba independiente.",
    "Otra persona ensayó el paquete permitido. Señalé qué pudo reproducir y qué quedó fuera.",
    "Respondí cada observación y registré qué modificó mi conclusión.",
    "Preparé las fichas de dos revistas y adapté el texto a la elegida.",
    "Revisé atribuciones, contribuciones, referencias, licencias y uso de IA.",
    "Puedo separar la decisión académica de cualquier autorización de envío."
]
GUIAS={
    "proyecto":dict(title="Proyecto individual",heading="De la pregunta",accent="al artículo",eyebrow="Proyecto individual",
        description="Construye un argumento que otra persona pueda comprobar. Llegarás al coloquio con un manuscrito aplicado, una figura reproducible y una respuesta a las objeciones de tus pares.",
        cta=("../materiales/proyecto-tda.zip","Descargar plantillas","save"),
        secondary=("#rutas","Explorar preguntas","down"),more=("../evaluacion/index.html","Criterios de evaluación")),
    "evaluacion":dict(title="Evaluación y uso de IA",heading="Cómo se",accent="evalúa",eyebrow="Criterios y evidencias",
        description="Los cinco componentes tienen el mismo peso. La evidencia decisiva es lo que puedes justificar, reproducir y revisar cuando cambia una condición del problema.",
        cta=("#ia","Uso de la IA","down"),secondary=("../materiales/rubricas.pdf","Rúbricas en PDF","save"),more=("../recursos/index.html","Lecturas y cuadernos")),
    "recursos":dict(title="Recursos del curso",heading="Cuadernos y",accent="lecturas",eyebrow="Biblioteca de trabajo",
        description="Abre un cuaderno en Colab, descarga los datos o sigue la lectura de una unidad. Cada referencia lleva una pregunta para orientar la discusión.",
        cta=("#cuadernos","Explorar los cuadernos","down"),secondary=("../materiales/laboratorios-tda.zip","Descargar prácticas y datos","save"),more=("../laboratorio/index.html","Laboratorio interactivo"))
}
