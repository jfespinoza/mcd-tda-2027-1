## 01

En el modelo del disco, el sensor rechaza radios menores que $0.6$. ¿Qué probabilidad tiene un intento de ser aceptado?
- $0.4$ :: El radio de un punto uniforme por área no tiene distribución uniforme. Usa la razón de áreas.
+ $0.64$ :: El disco excluido ocupa una fracción 0.6² del área total.
- $0.36$ :: Esa es la probabilidad de rechazo. Falta tomar el complemento.

Se reunieron veinte posiciones aceptadas en exactamente veinte intentos. ¿Qué se deduce en el modelo con radio de corte $1/2$?
+ Es compatible con los dos mecanismos. :: En la corona ocurre siempre y en el disco tiene probabilidad (3/4)²⁰. La evidencia cambia las plausibilidades relativas.
- Queda demostrado el muestreo directo. :: Una sucesión de veinte aceptaciones es improbable pero posible en el disco.
- Los dos mecanismos asignan la misma probabilidad al número de intentos. :: Las leyes coinciden para las posiciones aceptadas. El número de intentos aporta información extra.

Se añade la profundidad a una distancia superficial mediante la norma euclidiana del par de diferencias. Con las mismas filas y escala fija, ¿qué puede pasar con $\beta_0$?
- Solo disminuir o mantenerse. :: Todas las distancias pueden crecer, por lo que podrían perderse aristas.
- Necesariamente aumenta. :: Las aristas eliminadas pueden ser redundantes o no eliminarse ninguna.
+ Aumentar o mantenerse. :: La nueva red es un subgrafo con los mismos vértices. No aparece ninguna conexión nueva.

Una ruta de seis lugares sigue conexa tras abrir una puerta. ¿Qué dato pone a prueba una mejora de accesibilidad entre dos sitios concretos?
- El número total de componentes antes y después. :: Sigue valiendo uno. No indica cuánto se recorre.
+ El costo de la ruta permitida más corta para quien hará el trayecto. :: Hay que identificar el par, las restricciones reales y las unidades de costo.
- Solo las coordenadas de los dos sitios. :: Las coordenadas omiten restricciones de circulación.

Un sistema de préstamos registra únicamente solicitudes aceptadas. ¿Qué pregunta parece responder el archivo y qué consulta al personal permitiría comprobar si tu interpretación es defendible?

## 02

Las caras máximas son $ABC$ y $BCD$. ¿Cuántas aristas distintas hay?
- 6 :: La arista BC pertenece a ambas caras. Se cuenta una sola vez.
- 4 :: La intersección contiene BC. No basta contar los lados exteriores.
+ 5 :: AB, AC, BC, BD y CD son las cinco aristas.

En un rectángulo de lados tres y cuatro, ¿cuál es la barra de grado uno de Rips euclidiano por diámetro?
+ $[4,5)$ :: El lado largo cierra el contorno y las diagonales entran con todas las caras en cinco.
- $[3,5)$ :: En tres hay solo dos aristas opuestas.
- $[4,5]$ :: En cinco ya están las caras que rellenan el ciclo.

Para un equilátero de lado dos, ¿en qué diámetro se incorpora la cara de Čech?
- $2$ :: En dos solo se tocan las parejas de discos. Esa es la entrada de la cara en Rips.
+ $4/\sqrt3$ :: El radio del disco circunscrito es 2/√3. El parámetro común es su doble.
- $2/\sqrt3$ :: Ese es el radio necesario. La pregunta usa diámetro.

Una biblioteca devuelve $a=9$ como valor de radio al cuadrado en alfa. ¿Qué escala corresponde al diámetro?
- $18$ :: Primero hay que tomar la raíz cuadrada.
- $3$ :: Tres es el radio. Falta convertir al parámetro común.
+ $6$ :: Dos veces la raíz cuadrada de nueve vale seis.

Un equipo solo tiene contratos bilaterales entre organizaciones. ¿Qué significaría completar todas las cliques y qué dato permitiría construir otro complejo con el mismo grafo?

## 03

En el disco de dos triángulos se borra una cara de dimensión dos y se conservan las cinco aristas. ¿Cuánto vale $\beta_1$?
- 2 :: Esa es la dimensión del espacio de ciclos antes de dividir por las fronteras.
+ 1 :: Hay dos ciclos independientes y queda una frontera independiente.
- 0 :: Una única cara no rellena los dos ciclos independientes.

Compara $[1,7)$ con $[1,4),[4,7)$. ¿Qué distingue las dos colecciones?
+ El rango del mapa de 2 a 6. :: En la primera colección hay una barra que conecta las escalas. En la otra no la hay.
- El valor de Betti en 4. :: Una barra acaba y otra empieza en ese valor. Ambas colecciones dan uno.
- El área bajo la curva de Betti. :: Las curvas de Betti coinciden en todas las escalas.

Para Rips sobre seis vértices de un hexágono regular de radio uno, ¿qué aparece en $s=\sqrt3$?
- Un símplice de cinco dimensiones. :: Todavía faltan las tres aristas entre vértices opuestos.
- Un ciclo de grado uno sin caras. :: Ya aparecieron ocho triángulos. El contorno dejó de dar una clase de grado uno.
+ La frontera de un octaedro. :: Las cliques permiten elegir a lo sumo un vértice de cada par de antípodas.

En una reducción de frontera aparece un par con el mismo valor de entrada para sus dos símplices. ¿Qué debe pasar?
- Debe representarse como una barra esencial. :: Una pareja finita no es esencial.
+ Se omite en el código de barras de longitud positiva. :: Ambos extremos son el mismo valor. El intervalo semiabierto es vacío.
- Debe cambiarse ligeramente la escala para separarlos. :: Romper un empate alteraría el objeto estudiado. Se permite un orden interno para el algoritmo.

Si dos personas entregan ciclos con soportes diferentes para el mismo intervalo, ¿cómo probarías en una escala común que representan la misma clase? ¿Qué necesitarías para hablar de la misma estructura física?

## 04

Diez puntos de un diagrama tienen persistencia $0.6$. El otro está vacío. Con norma máxima en el plano, ¿cuánto valen $d_B$ y $W_1$?
- $0.6$ y $6$ :: Cada punto cuesta la mitad de su persistencia al ir a la diagonal.
- $0.3$ y $0.3$ :: En Wasserstein de orden uno se suman los diez costos.
+ $0.3$ y $3$ :: El máximo de los costos es 0.3 y la suma es 3.

Si cada punto se mueve a lo sumo dos metros, ¿qué garantiza la cota para Rips por diámetro?
+ $d_B\le4$ m. :: Una distancia por pares puede cambiar por el movimiento de ambos extremos.
- $d_B=4$ m. :: Es una cota superior. Una traslación rígida da distancia cero.
- Toda barra de longitud cuatro metros seguirá presente. :: Para excluir el emparejamiento con la diagonal hace falta longitud estrictamente mayor que ocho según esta cota.

¿Qué debe poder considerar un cálculo completo de $H_2$ en Rips?
- Solo las aristas. :: Son suficientes para conocer la regla del complejo, pero hay que tratar también las fronteras superiores.
+ Las fronteras de tetraedros. :: Las columnas de grado tres generan las fronteras que pueden anular clases de grado dos. Pueden tratarse de forma implícita.
- Basta omitir todas las caras por encima de dimensión dos. :: Esa truncación puede dejar clases artificialmente esenciales.

Un grupo ensaya doce escalas y reporta solo la que maximiza una diferencia. ¿Cómo se incorpora esa búsqueda en una prueba de permutación?
+ Se repite la misma selección en cada permutación admisible. :: Hay que contrastar el mismo estadístico y justificar la intercambiabilidad bajo el nulo.
- Se fija la ganadora al permutar los mismos datos. :: Se omite la ventaja de haber buscado el mayor valor en los datos originales.
- Se permutan siempre todas las filas individuales. :: La unidad permutable depende de la dependencia entre registros y del diseño.

Tu sensor cambia de precisión y, además, se deja de registrar una zona completa. ¿Qué parte podrías controlar con una cota de perturbación y qué parte requiere información sobre el diseño de muestreo?

## 05

En el toro de la unidad con $f=x$, ¿cuántas componentes tienen el nivel cero y el subnivel cero, respectivamente?
- Una y dos. :: Las dos circunferencias del corte se conectan a través de la porción con x negativa.
+ Dos y una. :: En el corte hay dos signos separados de y. En el subnivel ya se pueden unir por el lado izquierdo.
- Dos y dos. :: La conectividad del subnivel puede usar alturas inferiores.

¿Por qué $f=z$ en ese mismo toro no es una función de Morse?
- Porque el dominio es compacto. :: La compacidad es compatible con funciones de Morse.
- Porque el toro tiene género uno. :: La altura horizontal ya da una función de Morse en el mismo dominio.
+ Porque hay circunferencias enteras de puntos críticos degenerados. :: Moverse en la dirección de la circunferencia crítica deja una dirección nula en la hessiana.

Un vértice compartido por cuatro píxeles con valores $2,4,7,9$ entra en el subnivel de cuadrados cerrados al valor...
+ $2$. :: Entra junto con la primera de sus cofaces cuadradas.
- $9$. :: El máximo aparece en otra construcción cuando una celda hereda el valor de sus vértices.
- $5.5$. :: Un promedio no garantiza que el vértice esté disponible cuando entra la primera cara.

En Mapper tres grupos comparten una misma observación. ¿Qué contiene su nervio completo?
- Solo las tres aristas del contorno. :: Eso describe la restricción al 1-esqueleto.
+ Una cara triangular junto con todas sus caras. :: La intersección triple no es vacía.
- Un punto por cada valor distinto de la lente. :: Los vértices representan grupos de las preimágenes.

Una bifurcación cambia de posición al repetir el diseño gráfico de una red. ¿Cómo comprobarías, con los integrantes de cada nodo, si el análisis realmente cambió?

## 06

¿Qué ocurre con el primer panorama de las barras $[1,4),[4,7)$ en $t=4$?
+ Vale cero. :: En el extremo de un triángulo su altura es cero. La curva de Betti, en cambio, vale uno ahí.
- Vale uno. :: Estás contando barras vivas. El panorama ordena alturas.
- Vale tres. :: Eso pasaría con la barra única de uno a siete.

Si multiplicas todos los extremos por tres, ¿qué pasa con la suma de áreas de todos los panoramas y la entropía, para un diagrama no vacío de barras finitas positivas?
- El área se triplica y la entropía se triplica. :: Cada área es proporcional al cuadrado de la persistencia. Los cocientes de longitudes se conservan.
- Ambas permanecen constantes. :: Cambian tanto la base como la altura de cada triángulo.
+ El área se multiplica por nueve y la entropía permanece igual. :: La entropía solo usa las proporciones y las áreas escalan de forma cuadrática.

¿Qué control barato distingue la torre de Shrikhande en el ejemplo?
- El número de vértices. :: Cada red tiene dieciséis vértices.
+ La cantidad de componentes en el subgrafo de los vecinos de un vértice. :: En una red hay dos triángulos separados y en la otra un solo ciclo de seis.
- El número de aristas. :: Ambas redes son regulares de grado seis y tienen 48 aristas.

Se busca generalizar a instrumentos nuevos. ¿Cuándo debe aprenderse la escala de cada variable?
- Una vez sobre todas las mediciones para que sean comparables. :: Eso usa la distribución de los equipos de evaluación.
+ En el entrenamiento de cada partición por instrumento. :: Una misma transformación aprendida solo en entrenamiento se aplica luego a los instrumentos reservados.
- Por separado sobre todas las réplicas de cada instrumento de prueba, aunque en producción llegue una sola. :: Ese diseño depende de información futura que no estará disponible.

Un clasificador topológico mejora al añadir el número de puntos por nube. ¿Qué comparación te permitiría saber si la mejora procede del muestreo, de la geometría o de ambos?

## 07

Una serie de 100 valores se transforma con $m=4$ y $\tau=3$, sin extensión periódica y con avance de uno. ¿Cuántos vectores se forman?
- 88 :: Hay tres separaciones entre cuatro coordenadas, no cuatro.
- 100 :: Las últimas posiciones no tienen todas las observaciones futuras requeridas.
+ 91 :: Cada vector abarca nueve pasos. Los inicios posibles son de 0 a 90.

Para una señal cosenoidal de periodo 24, ¿qué retardo entre los siguientes produce una recta en dos coordenadas?
- 6 :: La matriz es invertible y conserva el círculo en este caso.
+ 12 :: Las dos coordenadas son opuestas. El determinante se anula.
- 3 :: Se obtiene una elipse no degenerada.

Las dos familias de cuadrados dan los mismos diagramas para cada tiempo. En $u=0.75$ y $s=3.25$, ¿qué se identifica sin etiquetas?
+ Hay una clase viva. :: Las dos muertes son 2.5 y 3.5. La etiqueta del cuadrado depende de la historia.
- La clase viva pertenece a A. :: Es verdad para el cruce pero falla en el retorno.
- Hay dos clases vivas porque hubo una colisión. :: Ya pasó una de las dos muertes en esa escala.

Dos complejos sucesivos intercambian aristas. Sus vértices se identifican de forma justificable. ¿Qué construcción siempre ofrece las inclusiones anunciadas?
- $K_0\to K_1$ por inclusión directa. :: Pueden faltar en el segundo complejo aristas que tenía el primero.
- Ordenar los tiempos y suponer que toda cara se conserva. :: Eso sería otra filtración que acumula contactos pasados.
+ $K_0\to K_0\cup K_1\leftarrow K_1$. :: Cada complejo está contenido en la unión de sus familias de caras.

Si un proveedor cambia la forma de agregar las lecturas cada hora, ¿cuántas ventanas pueden verse afectadas por una lectura y qué comparación sería injusta entre los dos periodos?

## 08

Una tabla reproducida coincide exactamente con la original. ¿Qué se ha comprobado?
- La originalidad del hallazgo. :: La prioridad requiere una búsqueda y una comparación de antecedentes.
+ La coincidencia numérica para los datos y condiciones probados. :: El mismo error de modelado puede repetirse. Hace falta otra prueba para examinarlo.
- Que la hipótesis causal es correcta. :: El diseño y los mecanismos rivales siguen requiriendo evidencia.

La referencia es $0.7320508$ y se fijó una tolerancia absoluta $10^{-5}$, con tolerancia relativa cero. ¿Cuál de estos resultados pasa?
+ $0.732049$. :: El error absoluto es 0.0000018 y queda dentro del límite.
- $0.7321$. :: La diferencia es 0.0000492. El redondeo visual oculta una discrepancia superior a la tolerancia.
- $0.733$. :: El error supera la tolerancia por casi dos órdenes de magnitud.

¿Qué es suficiente para documentar que se consultó la cobertura de una revista en un índice determinado?
- El logotipo del índice en la portada de la revista. :: El logotipo no muestra cobertura vigente ni distingue títulos parecidos.
- El nombre que devuelve un asistente de IA y una métrica de popularidad. :: Verifica el registro directamente. El nombre puede corresponder a otro título.
+ Título e ISSN cotejados en la ficha del índice, cobertura, enlace y fecha. :: Es evidencia de la consulta en esa fecha. Hay que revisar el registro al enviar.

¿Qué respuesta cabe si la alternativa sencilla iguala al método topológico en tu comparación?
- Cambiar el indicador hasta obtener una ventaja y presentarlo como el previsto. :: Cualquier cambio posterior se declara como exploratorio y requiere validación independiente.
+ Informar el resultado, su precisión y costo, y acotar qué aporta cada método. :: Una ausencia de ventaja observada no es por sí misma una demostración de equivalencia.
- Concluir que el TDA nunca es útil para ese tipo de datos. :: La comparación se refiere al diseño y los métodos ensayados.

Una organización quiere convertir tu figura en una regla de decisión. ¿Qué consecuencias tiene equivocarse, quién puede objetar y qué evidencia falta antes de recomendar su uso?
