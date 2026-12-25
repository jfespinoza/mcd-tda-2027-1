"""Secuencia de encuentros efectivos. La pérdida de una fecha desplaza la cola."""
from types import SimpleNamespace
from catalogo import UNITS

SESIONES=[]
def sesion(titulo,pregunta,base,taller,discusion,salida,*,lab=None,nb=None,entrega="",prepara="",minutos=None):
    n=len(SESIONES)+1
    u=next(u for u in UNITS if u.first<=n<=u.last)
    tiempos=minutos or ["00–10","10–35","35–75","75–105","105–120"]
    agenda=list(zip(tiempos,(pregunta,base,taller,discusion,salida),strict=True))
    SESIONES.append(SimpleNamespace(n=n,id=f"{n:02}",title=titulo,unit=u.id,question=pregunta,agenda=agenda,
                                    outcome=salida,lab=lab,book=nb,entrega=entrega,prepara=prepara))

sesion("¿Falta algo en el centro?",
    "Una nube tiene forma de corona. Escribe dos historias que podrían producirla y señala tu confianza en cada explicación.",
    "Dibuja el proceso que va del fenómeno al registro y del registro a una decisión. Revisa un informe convincente con un salto lógico. Señala su primera frase injustificada.",
    "Por parejas, una persona controla el sensor y otra pide una sola medición. Repitan con papeles invertidos. Distingan una consulta al sensor de otra muestra de puntos aceptados.",
    "Compara las leyes condicionales. Confronta tu explicación con la de un asistente de IA o con el informe de práctica. Decide a quién afectaría el error de interpretación.",
    "Entrega a tu yo de fin de curso la predicción original, la evidencia que faltaba y dos problemas de tu interés. Conserva el diagnóstico en privado.",
    lab="observacion",nb="01",prepara="Lee el informe de práctica. Trae papel y un ejemplo de un dato que nunca llegó a registrarse.")

sesion("Quién decide qué está cerca",
    "¿A qué distancia está un aula de otra para quien recorre el pasillo y para quien consulta un plano?",
    "Define métrica, disimilitud, unidades y vecindades. Contrasta una matriz de distancias etiquetada con un histograma de sus entradas.",
    "Dos personas describen por separado seis lugares del edificio y las conexiones que observan. Sin fotografiar personas ni registrar trayectorias, construyan dos gráficos de accesibilidad. Se admite la alternativa sobre plano de la unidad.",
    "Intercambien solo las matrices. Una pregunta al observador debe explicar una discrepancia. Repitan la comparación regional con distancia superficial y con profundidad.",
    "Anota el par que cambió de vecindad, a quién representa tu distancia y una situación en que sea inadecuada.",
    lab="pasillos",nb="01",prepara="Identifica una variable cuya unidad o escala modificaría el resultado.")

sesion("Dos proyectos y una decisión",
    "Si no pudieras calcular homología, ¿cómo responderías a cada una de tus dos preguntas?",
    "Separa la unidad de observación de la unidad de inferencia. Identifica una contribución verificable, permisos y un plan para quedar sin datos.",
    "Compara dos posibles proyectos. Examina una fila de datos, bosqueja una figura y busca un antecedente aplicado. Asigna el artículo A sobre métodos y el B sobre el dominio.",
    "En grupos pequeños, cada colega formula el mejor argumento para descartar una ruta. El autor reconstruye el argumento antes de responder.",
    "Elige pregunta, alternativa y fuente de respaldo. Anota los permisos pendientes. Contrasta dos políticas sobre IA antes de escribir.",
    prepara="Reúne dos posibles fuentes de datos y una referencia que se pueda abrir. No compartas datos restringidos.")

sesion("Del grafo al complejo",
    "¿Tres relaciones por pares implican que existe una relación entre las tres personas a la vez?",
    "Construye un complejo simplicial abstracto a partir de sus caras máximas. Distingue clausura por caras, 1-esqueleto, complejo de cliques y realización geométrica.",
    "Representa el cuadrado con tarjetas. Agrega aristas, luego caras. Corrige una lista que viola el orden de la filtración y comprueba qué se dibuja cuando dos aristas se cruzan.",
    "Recupera el ejemplo de los pasillos. Discute si una terna mutuamente conectada debe rellenarse. Propón una relación triple que no se infiere de la red.",
    "Entrega dos complejos distintos con el mismo grafo y explica la diferencia para tu dominio.",
    lab="rips",nb="02",prepara="Trae la matriz o el esquema de seis lugares de la sesión 02.")

sesion("Rips y los empates",
    "En un cuadrado de lado uno, ¿puede existir un instante con una única diagonal si la distancia es euclidiana?",
    "Ordena símplices por diámetro y, en caso de empate, caras antes que cofaces. Distingue los pasos internos de una implementación de las escalas de la filtración.",
    "Calcula el complejo en los tres umbrales del cuadrado. Cambia a las métricas de Manhattan y del máximo. Repite con un rectángulo y anticipa el efecto de una perturbación.",
    "Una persona defiende que la clase observada es estable. La otra debe pedirle una escala, una métrica y un sentido preciso de estabilidad.",
    "Resuelve individualmente una variante con empates. Justifica cuándo aparece la cara y qué dice eso del problema inicial.",
    lab="rips",nb="02",entrega="Ejercicio 1 · Filtraciones",prepara="Sin ejecutar código, ordena las seis distancias del cuadrado unitario.")

sesion("Cubrir, intersectar y reconstruir",
    "Tres discos se cortan por pares. ¿Qué observación decidiría si hay un punto común?",
    "Explica el nervio de una familia de conjuntos, el papel de las intersecciones convexas y los supuestos del teorema del nervio. Contrasta Čech, Rips y alfa.",
    "Deriva el umbral del equilátero, dibuja las regiones de Voronoi y contrasta con GUDHI tras convertir radios al cuadrado a diámetros. Varía la posición del tercer sensor y predice el alcance mínimo que necesita.",
    "Revisa tu plan de datos con una pareja. Acuerden qué se puede compartir, qué requiere permiso y cómo se reconocerán las contribuciones.",
    "Escribe la sección de datos y justifica tu filtración. Deja por escrito el acuerdo de acceso y uso. Si el acceso no está confirmado, activa el respaldo.",
    lab="cech",nb="02",prepara="Localiza la licencia o autorización de tu fuente de datos y verifica que puedes trabajar con una muestra.")

sesion("Fronteras y ciclos",
    "Al sumar dos triángulos que comparten una arista, ¿qué queda en la frontera?",
    "Construye los espacios de cadenas sobre el campo de dos elementos, define el operador frontera y demuestra que dos fronteras sucesivas dan cero.",
    "Arma las matrices de un disco formado por dos triángulos. Borra una cara sin borrar las aristas. Calcula rangos, bases de ciclos y de fronteras.",
    "Intercambia una cadena con un compañero. Pide un certificado de que sea ciclo y otro de que sea frontera. Identifica la diferencia entre ambos certificados.",
    "Escribe una cadena que sea ciclo pero no frontera en un complejo y que se vuelva frontera al añadir una cara.",
    lab="reduccion",nb="03",prepara="Repasa núcleo, imagen, rango y cociente con el ejemplo resuelto en la unidad 03.")

sesion("Una cavidad en el plano",
    "Seis puntos de una hoja de papel, ¿pueden dar una clase de dimensión dos?",
    "Enumera los símplices del hexágono de radio uno. Reconoce la frontera del octaedro, calcula Euler y justifica la dimensión que hay que construir para estudiar H₂.",
    "Seis estudiantes o seis fichas representan los vértices. Una séptima ficha se mueve al centro. Con diámetros de conexión 1, √3 y 2, comprueba cómo cambian los intervalos.",
    "Una pareja recibe solo las barras de grados uno y dos. La otra guarda las posiciones A y B. Pidan un único dato que deshaga la ambigüedad.",
    "Resuelve la variante individual y explica por qué una cavidad abstracta no implica una cavidad física.",
    lab="hexagono",nb="03",entrega="Ejercicio 2 · Homología",prepara="Trae seis fichas iguales y una distinta. Anticipa qué pasará al añadir el centro.")

sesion("Reducir para emparejar",
    "Si dos columnas terminan en la misma fila, ¿qué cambia al sumarlas módulo dos?",
    "Relaciona la matriz de frontera ordenada, los pivotes y las parejas de nacimiento y muerte. Distingue columna reducida de ciclo representante.",
    "Reduce el cuadrado a mano por turnos. Antes de usar una biblioteca, ejecuta la implementación de referencia. Permuta vértices y registra qué cambia.",
    "Audita la frase de una IA que atribuye identidad física al símplice de nacimiento. Busca dos representantes de la misma clase.",
    "Guarda un caso de prueba reproducible con empates y documenta una salida esperada que un código incorrecto no superaría.",
    lab="reduccion",nb="03",prepara="Forma las cuatro primeras columnas no vacías y revisa el ejemplo de reducción.")

sesion("De inclusiones a intervalos",
    "Si β₁ vale uno en dos escalas, ¿necesariamente sobrevivió la misma clase?",
    "Construye el módulo de persistencia por inclusiones y mapas inducidos. Enuncia la descomposición para filtraciones finitas sobre un campo. Lee rango persistente, barras, diagrama y multiplicidad.",
    "Contrasta dos códigos de barras con la misma curva de Betti. En el artículo A reconstruye qué se filtró, qué se conservó y qué se omitió.",
    "Defiende ante un colega una afirmación del artículo, con página o figura localizada. Sustituye la filtración por una rival y anticipa qué conclusión entraría en duda.",
    "Entrega la lectura A y una primera sección de métodos con el plan del proyecto antes de evaluar los datos reservados.",
    lab="panoramas",nb="04",entrega="Análisis del artículo A · Protocolo inicial",prepara="Lee el artículo A completo. Trae una figura y una afirmación comprobable con localizador.")

sesion("La diagonal también cuenta",
    "¿Cuánto cuesta borrar una barra de longitud seis?",
    "Deriva la distancia a la diagonal en norma máxima. Compara cuello de botella y Wasserstein con un emparejamiento pequeño y barras esenciales separadas.",
    "Construye emparejamientos manuales. Agrega diez barras cortas y compara los costos máximo y acumulado. Verifica con Persim.",
    "Una pareja objeta que siempre se debe unir cada punto con su vecino más cercano. Presenta un caso en que colisionan las asignaciones.",
    "Selecciona una distancia y justifica qué errores tolerará y cuáles acumulará.",
    lab="estabilidad",nb="05",prepara="Dibuja los puntos (1,3), (2,7) y sus proyecciones en la diagonal.")

sesion("Qué garantiza la estabilidad",
    "¿Puede ser estable un hueco producido por el instrumento de medición?",
    "Deriva el entrelazado de subniveles y la cota para nubes etiquetadas desplazadas. Separa esas deducciones del teorema de estabilidad citado.",
    "Mueve un punto, añade un atípico y elimina una región. Para cada operación decide si hay una cota útil. Aplica la misma pregunta a un mecanismo de registro nuevo.",
    "Vuelve al sensor de la primera sesión. Un compañero propone una explicación rival que produzca diagramas parecidos. Determinen si el problema es estabilidad o identificación.",
    "Entrega una cota con sus hipótesis, una verificación numérica y una conclusión que la cota no permite.",
    lab="estabilidad",nb="05",entrega="Ejercicio 3 · Estabilidad y transferencia",prepara="Recupera tu diagnóstico inicial sin modificarlo. Prepara una perturbación relevante para tu tema.")

sesion("El presupuesto de cómputo",
    "¿Qué impide calcular H₂ de mil puntos por enumeración directa en una computadora portátil?",
    "Calcula combinaciones, estima memoria y compara almacenamiento explícito, cálculo implícito y reducción dispersa. Para H₀ demuestra la equivalencia con Kruskal.",
    "Corre un piloto pequeño con dos tamaños. Compara tiempo, tamaño de complejos y error de submuestreo. Decide el grado y el corte de escala antes de aumentar n.",
    "Intercambia un presupuesto con quien haya elegido otra biblioteca. Revisa unidades, memoria máxima disponible y una condición objetiva para detener el cálculo.",
    "Añade al protocolo una tabla de costos, un límite de recursos y una alternativa que pueda ejecutarse en CPU.",
    lab="costo",nb="05",prepara="Trae un piloto de tamaño pequeño y una estimación razonada de las necesidades de memoria.")

sesion("Una comparación que puede perderse",
    "¿Qué resultado real te haría retirar tu afirmación principal?",
    "Distingue variación de muestreo, ruido de medición, nulo científico y método alternativo. Justifica la unidad de intercambio o de remuestreo.",
    "Reproduce la conectividad del catálogo del golfo. Muestra al grupo tu primera figura con una alternativa de bajo costo y una perturbación elegida antes de calcular.",
    "El colega pregunta por una decisión de registro que la figura no revela. Cambien solo esa decisión. Defiende continuar, acotar o abandonar la ventaja topológica.",
    "Cierra el protocolo con una comparación justa y una figura preliminar. Documenta todo cambio respecto del plan inicial.",
    lab="golfo",nb="06",entrega="Primera figura y dictamen de viabilidad",prepara="Trae una figura piloto, su código mínimo y el resultado del método alternativo.")

sesion("Altura, niveles y gráficas de Reeb",
    "¿Cuántas componentes puede tener el corte de un toro por un plano?",
    "Identifica puntos críticos no degenerados, índice y valores críticos. Construye el cociente de Reeb de la altura horizontal en el toro de revolución.",
    "Dibuja cada corte antes de mover el plano. Separa componentes del nivel y del subnivel. Repite el razonamiento con altura vertical e identifica la hipótesis que falla.",
    "Una pareja intenta reconstruir el objeto a partir de la gráfica. La otra señala qué se perdió. Relacionen el cociente con una función pertinente para su proyecto.",
    "Entrega una gráfica anotada con las cuatro alturas críticas y un ejemplo de información que el cociente descarta.",
    lab="reeb",nb="07",prepara="Dibuja tres cortes distintos de una cámara de llanta atravesada por un plano.")

sesion("Qué conecta un píxel",
    "¿Se tocan dos regiones que comparten solamente una esquina?",
    "Construye filtraciones cúbicas por subniveles y superniveles. Distingue valores asignados a vértices de valores en celdas máximas. Revisa la convención de la biblioteca.",
    "Pinta, abre y vuelve a cerrar un anillo en la cuadrícula. Calcula Euler a mano. Contrasta la curva de Betti con el diagrama obtenido en GUDHI.",
    "Interpreta la imagen como material poroso y luego como una red de calles. ¿En qué sentido cambiaría el contacto relevante? Analiza el borde de observación.",
    "Escribe una especificación de conectividad, polaridad y borde que otra persona pueda implementar sin adivinar.",
    lab="cubico",nb="07",prepara="Trae una imagen no sensible o usa la matriz sintética del cuaderno.")

sesion("Qué ve Mapper",
    "¿De cuántas maneras puede desaparecer una rama sin modificar los datos originales?",
    "Construye una lente, una cubierta del rango y grupos en preimágenes. Distingue la gráfica dibujada del nervio y de una gráfica de Reeb.",
    "En dos equipos, analiza la misma nube con lentes distintas. Define antes del cálculo qué rama buscarás. Repite variando un solo parámetro por vez.",
    "Intercambia solo las redes. Solicita miembros de un nodo y revisa su interpretación en las variables originales. Busca una afirmación social que una agrupación visual no sustenta.",
    "Presenta dos redes compatibles con la misma muestra e identifica una conclusión que resista el cambio de cubierta.",
    lab="mapper",nb="07",prepara="Elige una función escalar interpretable y una alternativa plausible para el mismo conjunto.")

sesion("Qué queda al resumir barras",
    "¿Qué información se conserva al promediar diagramas transformados en funciones?",
    "Deriva los panoramas a partir de funciones triangulares. Compara curvas de Betti, imágenes de persistencia y entropía. Trata por separado intervalos esenciales.",
    "Construye dos códigos con igual curva de Betti y panoramas distintos. Cambia la resolución de una imagen de persistencia y el peso de barras cortas.",
    "Cada persona elige y descarta un resumen de su proyecto. Su pareja intenta construir dos entradas que el resumen elegido confunda.",
    "Documenta unidad, dominio, resolución y una pérdida de información de la representación empleada.",
    lab="panoramas",nb="08",prepara="Dibuja las funciones triangulares de [0,4) y [2,6). Señala el cruce.")

sesion("Qué distingue la homología",
    "Dos redes tienen el mismo espectro de adyacencia. ¿Cómo buscarías una diferencia sin conocer sus etiquetas?",
    "Compara el grafo de la torre con el de Shrikhande. Distingue datos originales, estadísticos de control y complejos asociados a la distancia de camino mínimo.",
    "Calcula el espacio de ciclos de cada grafo y el efecto de las caras. Busca después una prueba menos costosa en una sola vecindad. Contrasta con la simulación por grupos.",
    "Una persona presenta el mejor argumento favorable al TDA. La otra debe proponer un control que no use homología. Cambien de posición sin cambiar la evidencia.",
    "Resuelve individualmente una variante y define qué comparación hace informativa una victoria topológica.",
    lab="redes",nb="09",entrega="Ejercicio 4 · Elección de representación",prepara="Lista invariantes de una red que puedas calcular sin enumerar símplices.")

sesion("Cuándo confiar en una mejora",
    "¿Cuántas observaciones independientes tienes si cada instrumento produjo veinte ventanas superpuestas?",
    "Define partición por grupos, orden temporal, validación anidada y ajuste del preprocesamiento dentro del entrenamiento. Distingue modelos base, topológico e híbrido.",
    "Detecta la fuga deliberada del cuaderno 09. Revisa en el artículo B el muestreo, el comparador y la validación. Formula una crítica que cambiaría una conclusión.",
    "Cada autor entrega a un colega una figura piloto y un comando. Durante la ejecución guarda silencio. Registra el primer fallo y pide una objeción científica que pueda cambiar el análisis.",
    "Entrega la lectura B y un informe que distinga error, entorno e interpretación. Acuerda qué prueba resolverá la objeción antes de la sesión 23.",
    nb="09",entrega="Análisis del artículo B · Ensayo de reproducción",prepara="Trae el artículo B y un paquete mínimo sin datos privados que pueda procesarse en diez minutos.")

sesion("De la señal a la nube",
    "¿Puede un cambio de retardo borrar un ciclo de una señal perfectamente periódica?",
    "Deriva la transformación bidimensional de una sinusoide. Distingue retardo, dimensión de inmersión, longitud de ventana y paso. Examina las condiciones de una reconstrucción dinámica.",
    "Compara un cuarto y medio periodo. Añade ruido, permuta el orden y construye un control que conserve dependencia de corto alcance.",
    "Traza la frontera temporal de entrenamiento. Identifica ventanas que atraviesan el corte y discute si se debe descartar información a ambos lados.",
    "Entrega un esquema temporal válido o una justificación de por qué tu problema no permite una reconstrucción por retardos.",
    lab="retardos",nb="10",prepara="Trae una serie sin datos personales o usa la sinusoide de periodo 24.")

sesion("Qué sigue una trayectoria",
    "Si dos intervalos tienen los mismos extremos en un instante, ¿cómo sabrías qué característica sobrevivió?",
    "Define una familia continua de funciones de filtración sobre un complejo fijo. Explica el cambio de orden por transposiciones y el alcance de la continuidad de los diagramas.",
    "Recorre la familia de los dos cuadrados. Oculta las etiquetas. Compara cruce y retorno en el instante de colisión. Reconstruye después la familia radial del séptimo punto.",
    "Dos compañeros defienden asignaciones distintas de identidad. Un tercero debe pedir una observación externa que las distinga.",
    "Escribe una frase válida sobre el movimiento del diagrama y una segunda frase que requeriría seguimiento físico.",
    lab="vineyards",nb="11",prepara="Traza dos caminos continuos entre los mismos pares de puntos sin etiquetar.")

sesion("Escala, tiempo y decisiones finales",
    "Si cambian tanto las observaciones como la escala, ¿qué inclusiones siguen disponibles?",
    "Construye una matriz CROCKER. Contrasta conteos de Betti, familias continuas, zigzag con uniones y persistencia multiparamétrica. Explicita los mapas que requiere cada enfoque.",
    "Compara dos historias con la misma matriz de Betti. Cada autor anticipa un cambio propuesto por el profesor sobre un ejemplo de su proyecto y lo contrasta. Completa la última comparación prevista y registra el costo.",
    "Un colega defiende la interpretación más conservadora de tu figura. Tú debes decidir qué frase puede quedar en el resumen y qué pregunta sigue abierta.",
    "Responde a la objeción de la sesión 20. Congela los resultados y la versión del código. Entrega la figura central, la alternativa, la sensibilidad y las limitaciones.",
    lab="zigzag",nb="16",entrega="Resultados del proyecto individual",prepara="Trae una tabla de resultados vinculada a la versión del código y al protocolo.")

sesion("Del resultado a una contribución",
    "¿Qué oración de tu artículo dejaría de ser cierta si se eliminara la figura principal?",
    "Distingue contribución, novedad y prioridad. Revisa antecedentes por título, identificador y pasaje. Verifica alcance, índice, cobertura, cuotas y políticas de dos posibles revistas.",
    "Escribe resumen y pie de figura de forma que alguien pueda auditar denominadores y unidades. Enlaza cada afirmación con un cálculo o una fuente.",
    "Una pareja revisa a ciegas la ficha de revista. La otra intenta encontrar una condición de exclusión o un antecedente que obligue a acotar la contribución.",
    "Intercambia un borrador completo y una matriz de afirmaciones con evidencia, alcance y reserva.",
    nb="12",prepara="Integra lo escrito desde la sesión 06. Reúne la búsqueda fechada de antecedentes, dos revistas candidatas y la respuesta a la objeción de la sesión 20.")

sesion("Reproducción en un entorno limpio",
    "¿Cuál es el paso más frágil de tu figura y cómo sabrá otra persona si la reprodujo?",
    "Asigna revisores en círculo, acuerda tolerancias y verifica qué puede compartirse. Cada persona entrega instrucciones, dependencias y un conjunto autorizado.",
    "Ejecuta la figura de la persona siguiente sin ayuda del autor. Registra el primer fallo o la diferencia numérica y conserva el entorno. Si faltan permisos, usa un sustituto autorizado y limita el alcance del dictamen.",
    "Reúnete con el autor, reformula su afirmación y pide cambiar una decisión. Ambos predicen el efecto. Ejecuten el cambio si el presupuesto lo permite.",
    "Devuelve un dictamen breve con evidencia, una objeción mayor y una recomendación específica. El docente es responsable de evaluar.",
    nb="12",entrega="Dictamen de reproducción",prepara="Lee el borrador recibido. Prepara una ejecución de hasta 15 minutos, con un comando, semilla y salida de referencia.",
    minutos=["00–10","10–25","25–75","75–105","105–120"])

sesion("Respuesta al dictamen",
    "¿Qué objeción puede cambiar la conclusión y cuál modifica solo la presentación?",
    "Resuelve individualmente el caso de transferencia final antes de consultar herramientas. Compara después con el diagnóstico inicial sin alterar ninguno.",
    "Responde cada comentario con evidencia, localización del cambio o desacuerdo razonado. Revisa contribuciones, licencias, tratamiento de IA y disponibilidad de datos.",
    "Ensaya la defensa con un cambio de supuesto. Una persona ajena al proyecto explica la conclusión y el autor identifica una posible lectura errónea.",
    "Entrega el manuscrito congelado, la respuesta al dictamen y el paquete reproducible. Separa la decisión de envío de la evaluación académica.",
    nb="12",entrega="Manuscrito individual y respuesta a revisión",prepara="Llega con el dictamen leído y un borrador de respuesta. Lleva el diagnóstico de la sesión 01.")

sesion("Coloquio de investigación I",
    "¿Qué decisión de modelado tiene mayor influencia sobre la primera mitad de los proyectos?",
    "Se acuerdan turnos y condiciones equivalentes para las preguntas. Quienes no presentan preparan una pregunta sobre una decisión concreta y su efecto.",
    "Primera mitad de las defensas del día. Cada autor explica su figura, recibe una perturbación inédita, anticipa el cambio y muestra o razona la comprobación.",
    "Segunda mitad de las defensas del día. El público distingue objeciones a la matemática, al dato y al uso propuesto. Cada respuesta aclara un límite.",
    "Cada autor identifica una revisión necesaria antes de un eventual envío. El grupo registra una decisión que ahora tomaría de otra manera.",
    entrega="Presentación individual · Primer bloque",prepara="Prepara una exposición de siete minutos, la figura en formato estático y una alternativa si no hay conexión.",
    minutos=["00–04","04–08","08–59","59–110","110–120"])

sesion("Coloquio de investigación II",
    "¿Qué decisión cambiarías hoy al analizar una nube de datos que acabas de recibir?",
    "Se confirman los mismos tiempos y criterios. El grupo recupera una pregunta pendiente del primer coloquio y la traduce a otro dominio.",
    "Primera mitad de las defensas del día. Predice y defiende el efecto de una modificación. Muestra cómo quedaron separados desarrollo y evaluación.",
    "Segunda mitad de las defensas del día. Delimita el resultado que permanece y qué dato nuevo permitiría avanzar.",
    "Contrasta la decisión inicial con la final. Cada persona se lleva un dictamen editorial privado y una pregunta que aplicará fuera del curso.",
    entrega="Presentación individual · Segundo bloque",prepara="Quienes presentan preparan el mismo formato del primer bloque. Los demás llevan una pregunta de transferencia.",
    minutos=["00–04","04–08","08–59","59–110","110–120"])

EXTENSIONES=[
    ("Clínica editorial","Verificar requisitos de la revista elegida, rehacer una figura y revisar la carta de presentación."),
    ("Reproducción externa","Cambiar de entorno, contrastar un segundo resultado y anotar diferencias de versiones."),
    ("Otra escala, otro orden","Estudiar una bifiltración pequeña por radio y densidad, y comparar dos caminos monótonos."),
    ("Devolver el resultado","Preparar una explicación para quien genera o usa los datos y ensayarla con otra persona sin divulgar material reservado."),
]

# Sesiones independientes. Se ofrecen solo si queda tiempo después del coloquio.
TALLERES=[]

def ampliar(pregunta, prepara, pasos, registro, recurso, url):
    i = len(TALLERES)
    titulo, resumen = EXTENSIONES[i]
    minutos = ["00–10","10–35","35–75","75–105","105–120"]
    TALLERES.append(SimpleNamespace(id=f"A{i+1}", title=titulo, summary=resumen, question=pregunta,
        prepara=prepara, agenda=list(zip(minutos,pasos,strict=True)), registro=registro, resource=recurso, path=url))


ampliar(
    "¿Qué le permitiría decidir a una editora que tu manuscrito pertenece a su revista?",
    "Trae el artículo congelado, las fichas de las revistas y un trabajo reciente comparable. Conserva el original.",
    [
        "Intercambien títulos y resúmenes permitidos. Cada colega anota la audiencia que infiere y qué aportación buscaría en el texto.",
        "Contrasta esa lectura con el alcance y el tipo de artículo de la revista. Verifica título, ISSN, cobertura y fecha. Identifica una causa concreta para descartar el destino.",
        "Rehaz una figura para las dimensiones editoriales. Conserva denominador, unidades e incertidumbre. Redacta una carta breve con pregunta, hallazgo, diferencia frente al antecedente y pertinencia.",
        "Otra persona reconstruye la conclusión usando únicamente figura y pie. Compara su frase con la carta. Si las dos difieren, identifica el primer punto en que el lector debió adivinar.",
        "Conserva una versión nueva, la razón del cambio y una condición para enviarla. No realices el envío en clase.",
    ],
    ("¿Qué lector se beneficiaría del resultado y por qué?","¿Qué reserva o permiso falta antes de considerar el envío?"),
    "Fichas de revistas", "proyecto/index.html#revista")

ampliar(
    "¿Qué parte del artículo podría seguir siendo falsa aunque se reprodujera la primera figura?",
    "Elige una segunda cifra verificable, un paquete permitido y una referencia independiente. Presupuesta hasta 15 minutos de ejecución.",
    [
        "Selecciona una cifra cuya discrepancia cambiaría el resumen. Anota valor esperado, precisión, unidades y tolerancias antes de ejecutar.",
        "Intercambia con una persona nueva. Verifiquen permisos y código antes de abrir un entorno aislado autorizado. Registra versiones e identifica qué pasos podrían variar.",
        "Corre el paquete sin indicaciones de la persona autora. Contrasta un segundo valor con un cálculo manual, otra implementación o una cota demostrada. Guarda el primer desacuerdo.",
        "Cambien una condición a la vez. Distingan una variación por redondeo, una decisión del algoritmo y un cambio científico. Expliquen qué coincidencia seguiría siendo poco informativa.",
        "Anota si la segunda cifra se sostuvo, qué comprobaste y qué queda fuera. Si faltó acceso, documenta el límite y ensaya el ejemplo sintético del cuaderno 12.",
    ],
    ("Valor esperado, observado, tolerancias y referencia independiente","¿Qué error podría sobrevivir a las dos ejecuciones?"),
    "Prueba de reproducción", "unidades/08/index.html#replica")

ampliar(
    "¿Pueden dos rutas dar respuestas diferentes aunque las dos respeten las inclusiones?",
    "Dibuja dos cuadrados unitarios separados. Prepara el simulador de bifiltraciones o el cuaderno 16. Usa F₂ y Rips por diámetro.",
    [
        "Predice qué pasa con H₁ si se admite el centro de un cuadrado justo cuando ya están sus cuatro lados. Especifica las caras que se añaden.",
        "En el nivel 0 admite solo el cuadrado izquierdo. En 1 admite ambos y un centro. Repite poniendo el centro en el otro cuadrado. Compara las dos tablas de Betti para escalas 0, 1/√2, 1 y √2.",
        "Calcula el rango de la inclusión vertical en escala 1 en ambos casos. Justifica qué ciclo es frontera sumando triángulos. Traza primero una ruta que suba en 1 y después otra que suba en 0.",
        "Intercambia solo las barras de una ruta, con sus índices. La pareja intenta distinguir qué centro se añadió. Pide una flecha que resuelva el desacuerdo y verifica su efecto en el simulador.",
        "Traslada la construcción a una regla de admisión por densidad. Explica qué valores deben permanecer fijos para conservar inclusiones y por qué un índice de paso no mide duración física.",
    ],
    ("¿Qué mapa distingue a los dos centros? Da una cadena que lo certifique.","¿Qué información perdió la ruta elegida?"),
    "Simulador de bifiltraciones", "laboratorio/bifiltracion/index.html")

ampliar(
    "¿Podría otra persona tomar una mala decisión a partir de una cifra tuya perfectamente correcta?",
    "Trae una figura permitida o usa el ejemplo de las 72 cabeceras de Sonora. Trabajen por parejas o tríos dentro del aula.",
    [
        "Quien produjo la figura escribe qué uso defendería y uno que no podría justificar. Otra persona anota qué acción tomaría al verla. Aún no comparen las respuestas.",
        "Identifiquen en el original la unidad de observación, el denominador y una decisión de selección. Antes de preguntar, indiquen qué respuesta les haría cambiar de acción.",
        "Para las cabeceras, a 40 km, contrasten la fracción de puntos aislados con la de habitantes de las cabeceras aisladas. Revisen qué cambia al asignar a cada punto toda la población municipal.",
        "Devuelvan la explicación a quien calculó la cifra. Que confirme o corrija su interpretación. Pidan a una tercera persona un escenario donde la conclusión exceda lo que mide la distancia.",
        "Redacta un mensaje de cuatro oraciones con la decisión, el indicador, su alcance y una reserva. Registra si el intercambio cambió algo y por qué. El mensaje queda dentro del grupo.",
    ],
    ("Acción inferida al inicio y dato que pudo modificarla","¿A quién deja fuera el indicador? ¿Qué frase exige corrección?"),
    "Cabeceras de Sonora", "laboratorio/cabeceras/index.html")
