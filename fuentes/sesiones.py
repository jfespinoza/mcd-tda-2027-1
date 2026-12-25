"""Secuencia de encuentros efectivos. La pérdida de una fecha desplaza la cola."""
from types import SimpleNamespace
from catalogo import UNITS

SESIONES=[]
def sesion(titulo,pregunta,base,taller,discusion,salida,*,lab=None,nb=None,entrega="",prepara="",minutos=None):
    n=len(SESIONES)+1
    assert bool(entrega)==(n==28), "El proyecto es la única entrega"
    u=next(u for u in UNITS if u.first<=n<=u.last)
    tiempos=minutos or ["00–10","10–35","35–75","75–105","105–120"]
    agenda=list(zip(tiempos,(pregunta,base,taller,discusion,salida),strict=True))
    SESIONES.append(SimpleNamespace(n=n,id=f"{n:02}",title=titulo,unit=u.id,question=pregunta,agenda=agenda,
                                    outcome=salida,lab=lab,book=nb,entrega=entrega,prepara=prepara))

sesion("¿Retiramos el sensor del centro?",
    "Una nube en forma de anillo lleva semanas sin cambiar. Alguien propone retirar el sensor central. ¿Qué necesitaría saber quien toma esa decisión?",
    "Dibuja el paso del fenómeno al registro. Contrasta muestreo en una corona con muestreo en un disco y omisión central. Elige qué significa detener la toma de datos.",
    "En parejas, una persona controla el registro y otra dispone de una consulta. Cambien de papel. Comparen dos historias con la misma distribución observable y una predicción de IA.",
    "Lleven el desacuerdo a los intereses del grupo. ¿Quién pierde visibilidad en cada sistema de registro? ¿Qué conoce la persona que genera el dato y qué estamos inventando en su nombre?",
    "Busca una situación propia donde una ausencia pueda ser consecuencia del registro. Puedes guardar tu primera intuición en privado y volver a ella cuando te sirva.",
    lab="observacion",
    nb="01",
    prepara="Piensa en algo que te gustaría entender y en una observación que suele faltar.")

sesion("Un mapa para otra persona",
    "¿Una ruta corta en el plano le sirve a quien debe recorrerla? Acuerden una necesidad concreta sin pedir información personal.",
    "Distingan distancia euclidiana, longitud de una ruta permitida y disimilitud. Calculen un camino mínimo y una componente del grafo a un umbral elegido.",
    "En parejas, con un plano o desde el aula, verifiquen una conexión que el dibujo deja ambigua. Quien conoce el acceso puede decir que no lo sabe. Usen el simulador si no es posible observarlo.",
    "La otra persona propone un trayecto para el siguiente intercambio de material. Si resulta inviable, reparen el grafo. No pidan desplazamientos ni información de salud. Comparen con el caso abstracto.",
    "¿Para qué pregunta el mapa original seguía siendo suficiente? Identifica qué distancia usa tu fuente de datos y para quién podría ser inadecuada.",
    lab="pasillos",
    nb="01",
    prepara="Puedes usar un plano esquemático o la red de seis vértices del laboratorio.")

sesion("Una pregunta por la que valga la pena investigar",
    "¿A quién le importaría una respuesta y qué haría de otro modo? Cada persona propone un problema real o un interés todavía impreciso.",
    "Distingue observación, unidad independiente y decisión. Compara la aportación que imaginas con la de un método barato y una revisión bibliográfica cercana.",
    "Abre tu investigación. Busca una muestra accesible, identifica quién puede explicar su origen y reserva una alternativa. Si el acceso tarda, usa una muestra pública para aprender la técnica.",
    "Clínica. En mesas de dos o tres, una persona pide ayuda para elegir entre dos preguntas. Quien escucha explica qué le impediría usar la respuesta y propone un recorte.",
    "Piensa quién usaría el resultado y para qué. Si te ayuda, esboza en privado dos finales incompatibles, ambos por comprobar. Consulta la política editorial antes de usar IA en la redacción.",
    prepara="Trae cualquier pregunta de tu área. Si todavía no tienes datos, hay rutas con datos públicos.")

sesion("Seis minutos en común",
    "¿Podemos disponer de tres recursos a la vez si cada pareja coincide durante noventa segundos?",
    "Construye el complejo simplicial de coincidencias y compáralo con el de cliques. Define el umbral mínimo de tramos comunes y justifica el cierre por caras.",
    "Con el simulador o con papel reconstruyan dos agendas con los mismos tiempos individuales y por parejas. Prueben qué cambia al exigir dos tramos. Con IA pueden enumerar todas las soluciones.",
    "De 80 a 100 prueben Seis minutos. En cuatro tramos de noventa segundos elijan cuándo abrir el mapa, el cálculo y la discusión de una decisión real. Pueden detenerse para seguir una duda útil.",
    "¿En qué situación de tu proyecto una cara añadida por completar cliques afirmaría una coincidencia sin evidencia? ¿Cuándo es la convención que necesitas?",
    lab="agenda",
    nb="02",
    prepara="Puedes traer una decisión que te interese tomar con ayuda de un mapa o una red.")

sesion("Cuándo se rellena una vuelta",
    "Un rectángulo de lados dos y tres se observa a resoluciones crecientes. ¿Qué cambia al añadir de golpe todas las aristas empatadas?",
    "Ordena por diámetro. Distingue el complejo de Rips de su grafo. Sigue el contorno desde tres hasta la diagonal de longitud raíz de trece.",
    "Usen el simulador y el cuaderno para cambiar la métrica o repetir puntos. Discutan con la IA por qué dos ordenamientos pueden dar parejas diferentes y las mismas barras positivas.",
    "Tomen una decisión de filtración en una muestra propia o prestada. Si un grupo de valores entra empatado, compartan cómo tratarlo sin introducir tiempo artificial.",
    "Lleva la convención de escala y las unidades a tu borrador de métodos si te sirven.",
    lab="rips",
    nb="02",
    prepara="Elige una medida de cercanía y una posible regla de entrada.")

sesion("La cobertura que sí se puede prometer",
    "Tres estaciones se alcanzan por parejas. ¿Basta para afirmar que hay una zona cubierta por las tres?",
    "Compara Rips, Čech y alfa sobre un equilátero unitario. Deriva los radios de contacto por parejas y de intersección triple. Convierte el radio al cuadrado en diámetro.",
    "Cambia solo el alcance de un sensor. Distingue una prueba por intersección de una inspección del dibujo. Después elige una regla de construcción defendible para tu investigación.",
    "Consulta con el docente. Aclaren qué observaciones están disponibles, qué permisos faltan y cómo comprobar la interpretación con un ejemplo mínimo. El profesor ayuda a conseguir una alternativa.",
    "Si aún falta acceso, reduce el alcance sin abandonar la pregunta que te interesa. Acuerda con quién retomar la conversación.",
    lab="cech",
    nb="02",
    prepara="Ten a la mano una muestra permitida o la ruta de respaldo.")

sesion("Del conteo a la frontera",
    "¿Qué significa que una vuelta exista en un grafo pero desaparezca en el complejo? Dibuja dos rellenos.",
    "Trabaja sobre el campo de dos elementos. Construye cadenas y fronteras, verifica que dos fronteras sucesivas dan cero y forma el cociente de ciclos por fronteras.",
    "En parejas, una persona elige una cadena y otra representa la misma clase sumándole una frontera. Contrasten el cálculo a mano con columnas de una matriz pequeña.",
    "Prueben una explicación generada sobre el significado de un representante. ¿Qué cambiaría si la figura del artículo coloreara otro ciclo de la misma clase?",
    "Usa una figura propia o del laboratorio para distinguir la clase matemática de la localización que interesa a quien interpreta los datos.",
    lab="reduccion",
    nb="03",
    prepara="Puedes revisar suma de vectores sobre dos elementos en el cuaderno.")

sesion("Una cavidad hecha con puntos del plano",
    "El hexágono está en el plano. ¿Cómo puede haber una clase de grado dos en su complejo de Rips?",
    "Calcula las tres longitudes críticas y reconoce el octaedro. Discute por qué omitir tetraedros puede inventar una clase persistente en grado dos.",
    "En la mesa del séptimo punto, una persona modifica la muestra y otra elige qué dato pedir para decidir si cambia el resultado. Pueden pedir ayuda o construir un contraejemplo juntos.",
    "Comparen dos ubicaciones con la misma respuesta homológica. ¿Qué interpretación de una figura de su investigación requeriría información que el diagrama perdió?",
    "Localiza una explicación geométrica que suene plausible y precisa el objeto en el que realmente vive la clase.",
    lab="hexagono",
    nb="04",
    prepara="Puedes usar las piezas recortables y el hexágono impreso.")

sesion("Reducir, verificar y ahorrar trabajo",
    "¿Qué necesitamos guardar si nos interesan los extremos de una barra? ¿Y si otra persona quiere localizar un ciclo?",
    "Reduce columnas sobre el campo de dos elementos. Lee el pivote, la pareja y los nacimientos sin muerte. Distingue una matriz reducida de un cambio de base.",
    "Programa o audita una reducción pequeña con asistencia. Compara el cálculo habitual y la omisión de columnas ya determinadas. Revisa el caso con y sin una cara.",
    "Una pareja pide una base y otra solo el diagrama. Usen el algoritmo que convenga a cada una. Si hace falta, consulten el argumento de Bauer y el ejemplo del cuaderno.",
    "Elige qué objetos necesita conservar tu código para que alguien pueda revisar tu interpretación después.",
    lab="reduccion",
    nb="03",
    prepara="Abre el cuaderno o trae una matriz de frontera pequeña.")

sesion("Qué sobrevivió de una escala a otra",
    "¿Una clase en cada escala significa que una misma clase llega desde el inicio hasta el fin?",
    "Reconstruye los mapas inducidos, la función de rango y las barras bajo las hipótesis finitas del curso. Relaciona intervalo, diagrama y curva de Betti.",
    "La mesa de ciclos permite pasar del rango al núcleo. Elige qué información pedir según la pregunta del colega. Usa parte del taller para el método de tu proyecto.",
    "Clínica. Muestra el objeto que elegiste para tu investigación. ¿Conserva lo que le importa a tu lector? Decidan qué comparación podría resolver una duda de interpretación antes de examinar datos reservados.",
    "Deja en tu método una distinción que evite intercambiar resumen, mapa y clase. Ajusta tu plan de comparación si la pregunta cambió.",
    lab="panoramas",
    nb="04",
    prepara="Elige una figura o un ejemplo donde no esté claro qué significa conservar una estructura.")

sesion("Cuánto cuesta emparejar dos diagramas",
    "Dos diagramas casi coinciden salvo por varias barras pequeñas. ¿Preferirías pagar por el peor cambio o por todos?",
    "Construye un emparejamiento con la diagonal y norma infinito. Contrasta cuello de botella y Wasserstein con exponente especificado. Separa censura y clases esenciales.",
    "Muevan un punto y comparen con Persim. Un colega construye muchas barras cortas y otro una barra desplazada. Cambien la función de pérdida sin cambiar la pregunta.",
    "Vuelvan al dominio aplicado. Traduzcan las unidades y decidan qué cambio tendría consecuencias. Si falta esa información, identifiquen a quién preguntar.",
    "Elige una discrepancia que consideres relevante y explica qué defectos no detectaría tu distancia.",
    lab="estabilidad",
    nb="05",
    prepara="Ten a mano dos versiones de una medición o trabaja con el ejemplo preparado.")

sesion("El ruido que la garantía no cubre",
    "¿Qué diferencia hay entre mover todas las estaciones unos centímetros y perder las que estaban en un barrio?",
    "Para puntos etiquetados desplazados a lo sumo ε, acota la variación de los diámetros por 2ε. Aclara las hipótesis de estabilidad y el costo de ir a la diagonal.",
    "Contrasten la cota con una traslación, una perturbación y una omisión. Recuperen el sensor o el termómetro si ayuda a distinguir el fenómeno del registro.",
    "Quien conoce los datos propone un error verosímil. Con ayuda humana o de IA construyan un caso donde ese error importe y otro en el que la decisión no cambie.",
    "Ajusta la afirmación de robustez de tu artículo. Si la cota es inconcluyente, conserva la incertidumbre.",
    lab="estabilidad",
    nb="05",
    prepara="Trae una posible fuente de error de tu campo. Puede ser una hipótesis.")

sesion("El cálculo que sí cabe",
    "Si una biblioteca pudiera completar el cálculo en segundos, ¿qué resultado seguiría sin responder la pregunta?",
    "Cuenta símplices por dimensión y estima memoria. Distingue el tamaño del complejo, el almacenamiento efectivo y el tiempo de reducción. Discute truncamiento y aproximación.",
    "Mide un caso que quepa con holgura. Compara una submuestra, una escala límite o una construcción de baja dimensión. Expresa qué cambia en la garantía.",
    "Intercambien presupuestos reales de cómputo y una duda del artículo. Busquen el cálculo más pequeño que podría volver innecesario el más costoso.",
    "Guarda una comparación reproducible con unidades y señala qué incertidumbre añadiría el ahorro.",
    lab="costo",
    nb="05",
    prepara="No ejecutes el cálculo grande para averiguar si cabe. Usa el simulador primero.")

sesion("La comparación que puede ganar el rival",
    "Si una línea base reproduce el resultado, ¿qué conocimiento aporta todavía tu análisis?",
    "Contrasta las fusiones en grado cero con un árbol de expansión mínima. Distingue equivalencia matemática, comparación empírica y ausencia de potencia.",
    "En el catálogo del golfo, cambia el recorte o el modelo de referencia. Después intenta producir una figura pequeña de tu investigación y una alternativa que compita en condiciones comparables.",
    "Clínica. ¿Vale la pena continuar con TDA? Prueben un control que contenga precisamente la diferencia que importa al destinatario. Detectar otra señal plantada no basta. Decidan si acotar la pregunta o cambiar el método.",
    "Reformula el aporte. Si el método barato gana, el problema aplicado sigue abierto a una investigación rigurosa.",
    lab="golfo",
    nb="06",
    prepara="Lleva algo que no esté funcionando o una discrepancia entre figura e interpretación.")

sesion("La observación que incomoda",
    "¿Borrarías una observación porque acorta una barra? Piensa en un error de captura y en una visita real a un sitio poco registrado.",
    "En un octágono con centro, calculen el lado y las distancias al segundo vecino. Distingan un corte fijo de una bifiltración del recorrido por grado. Anticipen cuándo aparece un cono.",
    "Con el simulador y el cuaderno 17, comparen las barras. Una persona propone un filtro y otra cambia un registro central por tres próximos. Pueden usar IA para buscar el mejor argumento contrario.",
    "Investiga si sabes de dónde vienen los registros raros de tu proyecto. Distingue coincidencia espacial de duplicación. Si la fuente no lo aclara, conserva los dos escenarios y pregunta a quién dejaría fuera cada decisión.",
    "Reescribe una frase de alcance. Si el problema pide componentes de conjuntos de nivel, sigue la ruta de Reeb. Si pide persistencia en varias escalas, compara cortes y mapas.",
    lab="densidad",
    nb="17",
    prepara="Elige una regla de inclusión que acostumbres aplicar, por ejemplo quitar duplicados.")

sesion("Quién conecta los píxeles",
    "En una imagen con contacto por las esquinas, ¿qué significaría permitir el paso? Decídanlo antes de elegir la implementación.",
    "Contrasta filtraciones por subnivel, tipos de celda, borde y conectividad. Calcula la característica de Euler en un ejemplo plano sin homología de grado dos.",
    "En una imagen propia, sintética o de la galería comparen dos convenciones de conectividad. Si trabajan con otra clase de datos, estudien su análogo de una relación omitida o añadida.",
    "Una persona interpreta un componente desde el dominio y otra localiza qué parte de esa interpretación viene de la convención computacional. Revisen el pie de la figura.",
    "Justifica el borde y la unidad de resolución que necesita entender el lector.",
    lab="cubico",
    nb="07",
    prepara="Puedes usar la imagen de ejemplo sin instalar software.")

sesion("Aprender una técnica cuando hace falta",
    "¿Qué tendría que explicar una rama para que valiera la pena aprender Mapper? Elijan una pregunta que el grupo todavía no sabe resolver.",
    "Usa la función altura y el grafo de Reeb como contraste conceptual. En Mapper distingue lente, cubierta, agrupamiento, intersecciones y pertenencia de los registros.",
    "Elijan una laguna real del proyecto. Ensayen aprender una técnica con IA y una fuente original. Construyan un caso mínimo donde el método cambie la decisión y otro donde sobre.",
    "Tiempo de proyecto. Intenta usar lo que aprendiste. Si alguien quiere, comparen en qué momento fue más útil el ejemplo pequeño, la fuente original o la IA. Decide qué estudiar después y qué puedes omitir.",
    "¿En qué orden buscarías hoy una definición, una consecuencia, un contraejemplo y código? Conserva la estrategia que te sirvió.",
    lab="mapper",
    nb="07",
    prepara="Trae una técnica que te intrigue y una pregunta para la que quizá no sea necesaria.")

sesion("La forma después del resumen",
    "Si dos grupos comparten una misma persistencia total, ¿qué afirmación sí podría distinguirlos?",
    "Construye las funciones tienda y el k-ésimo máximo del panorama. Compara una imagen de persistencia, una curva de Betti y una estadística escalar.",
    "Comparen dos grupos con el mismo panorama medio. Empiecen por una explicación con IA o por un dibujo de seis filas. Reúnan las barras en las mismas unidades y cambien el solapamiento. ¿Qué se perdería también al promediar otra representación aditiva por barra?",
    "¿Una visita por sitio activo o una por barra? Pregunten a quien usaría una figura qué necesita y ensayen el promedio del producto de dos alturas por sitio. Comparen con el producto de promedios.",
    "En tu proyecto, piensa qué pregunta quedaría sin respuesta si solo conservases el promedio y qué información hace falta guardar por unidad.",
    lab="promedios",
    nb="08",
    prepara="Puedes partir de una barra de longitud seis y de dos consecutivas de longitud tres.")

sesion("Un competidor demasiado sencillo",
    "¿Si la homología distingue dos redes hace falta calcularla para decidir entre ellas?",
    "Compara grados, distancias sin etiquetas, espectro de adyacencia y homología de complejos de cliques. Distingue un contraejemplo de un resultado general de predicción.",
    "Busquen una regla local que también distinga las dos redes. Comparen el acceso a la información y el costo. Cambien el par o el objetivo si una regla fue construida a la medida.",
    "Apliquen esa crítica al método rival de un compañero. La IA puede proponer la alternativa más fuerte que se le ocurra. Decidan si la comparación sería justa.",
    "Usa parte del tiempo para ejecutar el rival o demostrar que contesta exactamente la misma pregunta.",
    lab="redes",
    nb="09",
    prepara="Abre un resultado cuyo valor agregado todavía no entiendas.")

sesion("Un resultado que otro pueda usar",
    "¿Cómo cambia la conclusión cuando se predice una estación nueva en vez de otra medición de una estación conocida?",
    "Rastrea la unidad independiente, la partición, la fuga por ventanas y el ajuste de parámetros. Discute cómo conservar una comparación justa.",
    "Intercambien una figura o una ejecución pequeña. En cada mesa, quien lee dice qué creía poder hacer con el resultado y examina una explicación alternativa.",
    "Clínica. El autor utiliza doce minutos en la verificación que considere más informativa. Puede rechazar una sugerencia. Comuniquen qué aprendieron de ese uso, incluso si el análisis sigue abierto.",
    "Elige una frase que ahora se pueda precisar y una comprobación realista para el siguiente tramo.",
    nb="09",
    prepara="Trae lo que se pueda compartir, aunque todavía sea una figura que no sale.")

sesion("Un ciclo reconstruido desde el tiempo",
    "¿El lazo en una nube de retardos pertenece a la señal, al calendario de captura o a la ventana?",
    "Deriven el comportamiento de una sinusoide con dos coordenadas retardadas. Identifiquen casos degenerados. No presupongan que una serie finita cumple las hipótesis de un teorema de encaje.",
    "Comparen el simulador, una señal sintética y una serie de Hermosillo. Cambien retardo y ventana. Comparen con un armónico o la autocorrelación.",
    "Quien conoce los registros propone una alteración del calendario o de la estacionalidad. Construyan un control que conserve la dependencia relevante.",
    "Si tu pregunta no es temporal, localiza otra decisión de muestreo que pueda inducir estructura. Reserva tiempo para escribir la limitación.",
    lab="retardos",
    nb="10",
    prepara="Elige un ritmo que conozcas o usa la serie pública de temperatura.")

sesion("Cuál de los dos ciclos continuó",
    "Dadas dos historias de diagramas que coinciden en cada instante, ¿qué información adicional necesitarías para seguir la misma entidad?",
    "Distingue una familia de filtraciones, un vineyard, una sucesión de diagramas y una matriz de conteos. Examina qué permite identificar una correspondencia en un cruce.",
    "Sigan dos trayectorias etiquetadas, oculten las etiquetas y reconstruyan historias compatibles. Distingan emparejar diagramas de actualizar una filtración con identidad conocida.",
    "Pidan a otra persona que interprete una animación o una figura de su trabajo. ¿Qué identidad dio por supuesta? Localicen el dato de seguimiento que la haría verificable.",
    "Refina la leyenda o el procedimiento para indicar exactamente qué se sigue y en qué parte hay ambigüedad.",
    lab="vineyards",
    nb="11",
    prepara="Puedes trabajar con dos trayectorias que se cruzan sin usar datos propios.")

sesion("Cambian los datos, cambian los mapas",
    "Si se agregan y eliminan relaciones, ¿qué significa que una característica continúe?",
    "Contrasta las flechas de un zigzag con dos parámetros crecientes. Distingue las dimensiones de los grupos del rango de los mapas inducidos.",
    "Con dos complejos y su unión construyan un caso de relevo y uno de continuidad. Conecten con los cortes de densidad. Si su proyecto es estático, exploren una elección de modelo que cambie sus resultados.",
    "Tiempo de proyecto. Si les sirve, vuelvan a la objeción de la sesión 20 y decidan qué puede sostener la versión actual. Si un control falla, acuerden qué parte rescatar y qué no afirmar.",
    "Reúne lo que ya puede leer otra persona. Reserva tiempo para discutir el antecedente que más se parece al resultado.",
    lab="zigzag",
    nb="16",
    prepara="Trae una duda de interpretación o una comparación a la que quieras volver.")

sesion("El artículo empieza por una frase",
    "Si tuvieras que retirar la figura más vistosa, ¿qué quedaría del aporte científico?",
    "Lee el trabajo más cercano disponible y ubica lo que sí demuestra. Distingue mecanismo nuevo, aplicación, comparación y delimitación de una práctica.",
    "En tiempo protegido de escritura conecta resumen, métodos y resultados. Elige una revista indizada compatible con el alcance, los datos y la política de IA.",
    "Un colega lee el pasaje que más te sirve revisar. Sin explicaciones previas reconstruye lo que entiende y dónde buscaría su respaldo. Acuerden qué podrá reproducir.",
    "Facilita una figura, una explicación o un ejemplo permitido. Si el proyecto todavía cambia de rumbo, la consulta se centra en lo que falta para recuperarlo.",
    nb="12",
    prepara="Usa el borrador que tengas y la fuente original del antecedente más próximo.")

sesion("Lo que se rompe al cambiar de manos",
    "¿Qué parte de un resultado depende de un conocimiento que solo tiene quien escribió el código?",
    "Acuerden una tolerancia con unidades y una vía de reproducción autorizada. Separen coincidencia numérica, corrección del procedimiento e interpretación.",
    "Prueben una ejecución ajena en un entorno limpio o con un ejemplo pequeño. Antes de pedir ayuda localicen el primer punto donde falte información. Nunca intercambien material restringido.",
    "El colega decide qué puede usar y explica la limitación más importante. El autor puede discrepar. Corrijan juntos un fallo o prueben un supuesto en el tiempo restante.",
    "Incorpora lo que necesita un lector independiente para rastrear el resultado. Explica cualquier parte que solo se haya probado en un sustituto.",
    nb="12",
    prepara="Retoma el intercambio de la sesión 24 o usa el ejemplo de reproducción del curso.")

sesion("Reescribir después del desacuerdo",
    "Elige una objeción que al principio te pareció equivocada. ¿Qué tendría que ser cierto para que fuera importante?",
    "Distingan error de cálculo, límite de observación y diferencia legítima de objetivos. Identifiquen qué consecuencia observable los separaría.",
    "Tiempo de escritura y análisis. Corrijan, repliquen o acoten una afirmación. Si un colega discrepa de cómo quedó formulada su objeción, invítenlo a reformularla.",
    "Tiempo de proyecto. Decide si conviene pedir más información o si basta razonar con la que tienes. Puedes conversar con otra persona sobre una pregunta parecida y decidir si vale la pena cambiar tu manera de aprender.",
    "Ajusta la afirmación que sostienes ahora. Si te sirve, recupera en privado una estrategia de aprendizaje que quieras conservar o cambiar.",
    nb="12",
    prepara="Trae una frase que todavía te resulte difícil escribir con precisión.")

sesion("Taller de lectores y autores",
    "¿Qué frase de tu investigación podría inducir a otra persona a actuar de manera equivocada? Elige una lectura que te ayude.",
    "Revisen una figura y su leyenda sin el párrafo que la rodea. Diferencien lo que el gráfico muestra de lo que el lector infiere sobre la población.",
    "En mesas simultáneas, dediquen treinta minutos a las dudas elegidas por sus autores y diez a contrastar un caso con la IA o con otra mesa. Se puede participar por escrito.",
    "Usen el resto del taller para corregir el análisis o el texto. El profesor circula para atender los obstáculos que requieran matemáticas, cómputo o criterio editorial.",
    "Elige qué conservar y qué reformular antes de terminar. No hay exposición programada ni preguntas de acreditación.",
    prepara="Escoge un pasaje que pueda beneficiarse de lectores reales. Puedes usar una reconstrucción sin datos sensibles.")

sesion("La afirmación que firmamos",
    "Volvamos a la primera discusión. ¿Qué pregunta harías hoy a la persona que decidió dónde colocar el sensor?",
    "Compartan si lo desean un caso en que el TDA resultó indispensable y otro en que una pregunta más sencilla bastó. Respeten la confidencialidad.",
    "Termina tu investigación en tiempo de taller. Revisa la cadena entre datos, construcción matemática, evidencia, conclusión y límites. Pide una última lectura si la necesitas.",
    "Comprueba el archivo final y que los materiales autorizados alcancen para sostener el argumento. Aclara contribuciones, referencias, atribuciones, uso de IA y permisos.",
    "Entrega el proyecto individual terminado en el canal acordado. El envío a una revista es una decisión posterior del autor y requiere las autorizaciones que correspondan.",
    prepara="Trae tu artículo y el material que permite comprobarlo. Queda tiempo en clase para cerrar y realizar la única entrega.",
    entrega="Única entrega · Proyecto individual final")

EXTENSIONES=[
    ("Clínica editorial","Verificar requisitos de la revista elegida, rehacer una figura y revisar la carta de presentación."),
    ("Reproducción externa","Cambiar de entorno, contrastar un segundo resultado y anotar diferencias de versiones."),
    ("Otra escala, otro orden","Estudiar una bifiltración pequeña por radio y densidad, y comparar dos caminos monótonos."),
    ("Devolver el resultado","Preparar una explicación para quien genera o usa los datos y ensayarla con otra persona sin divulgar material reservado."),
]

# Sesiones independientes. Se ofrecen solo si queda tiempo después del cierre.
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
