"""Fichas de interpretación y problemas de los laboratorios."""
from types import SimpleNamespace

EXPERIMENTOS={}
def lab(slug,script,book,before,math,task,key):
    EXPERIMENTOS[slug]=SimpleNamespace(script=script,book=book,before=before,math=math,task=task,key=key)

lab("observacion","observacion","01",
    "Elige una sola consulta. ¿Qué dato te permitiría distinguir un hueco del fenómeno de un hueco del registro?",
    r"""En A, los intentos son uniformes en la corona $1/2\leq \|x\|\leq 1$ y todos se registran. En B son uniformes en el disco unitario y el sensor descarta el centro $\|x\|<1/2$. Cada intento es independiente. En ambos mundos se detiene la toma al reunir el mismo número de registros.

La probabilidad de aceptación en B es la razón de áreas $3/4$. Condicionalmente a la aceptación, la densidad por unidad de área es $4/(3\pi)$ en la corona. Es exactamente la de A. Para simular un radio de esta ley, toma $U$ uniforme en $[0,1]$ y usa $\sqrt{1/4+3U/4}$ junto con un ángulo uniforme independiente.

**Consecuencia.** Todo estadístico de los registros, incluido el diagrama de persistencia, tiene la misma distribución en A y B. Un experimento sobre el sensor cambia la información disponible.""",
    r"""Una persona cierra el registro y la otra escribe su consulta antes de seleccionarla. Tras la revelación, cambien de papel. Repitan con 20 puntos. Si hubo 20 intentos, ¿está probado que el mecanismo fue A? ¿A quién pedirían este dato en un proyecto real?""",
    r"""En B, la probabilidad de aceptar los primeros 20 intentos es $(3/4)^{20}\approx0.00317$. La observación favorece A frente a B, pero aún es posible en B. Un descarte sí excluye A bajo las reglas especificadas.

Una inyección central de calibración distingue ambos sensores porque se supone que son deterministas y que se puede intervenir en su entrada. Pedir más puntos ya aceptados nunca los distingue. En un caso real hay que investigar si el registro de descartes también está incompleto. Escribe quién controla el sensor y quién sería perjudicado por confundir ausencia de registro con ausencia del fenómeno.""")

lab("rips","rips","04",
    r"En un cuadrado de lado 1, ¿cuántas clases de $H_1$ esperas inmediatamente antes y en el instante en que entran las diagonales?",
    r"""Una colección de vértices entra en $\mathrm{VR}_s$ cuando su diámetro es a lo sumo $s$. Para calcular $H_0$ y $H_1$ con coeficientes en $\mathbb F_2$ basta el 2-esqueleto. El simulador ordena las caras por escala, dimensión y lista de vértices. Redondea las distancias a diez decimales para agrupar empates numéricos. El control por eventos visita esos valores.

El trazo naranja es un ciclo representante de una clase viva. En un intervalo finito se toma la frontera reducida de la columna de muerte. En grado cero esto puede dar una suma de dos vértices que se vuelven homólogos al fusionarse sus componentes. Otro representante puede diferir por una frontera. Dos aristas que se cruzan en la pantalla siguen siendo dos aristas del complejo abstracto.

El diagrama muestra los intervalos finitos de longitud positiva. Un punto $(b,d)$ está activo cuando $b\le s<d$. Los círculos abiertos en la representación de barras indican el extremo excluido. La tabla identifica los símplices y las cadenas.""",
    r"""Compara las tres métricas sobre el mismo cuadrado. Luego desactiva los triángulos y ve al último evento. Explica a tu pareja por qué la imagen del grafo completo contiene más clases que la de Rips, aunque las aristas coincidan. Intercambien un CSV de 2 a 18 puntos sin encabezado mediante el editor.""",
    r"""Con distancia euclidiana la barra de $H_1$ es $[1,\sqrt2)$. Con la de Manhattan es $[1,2)$. En la métrica del máximo las seis aristas y las cuatro caras entran a escala 1. Ninguna clase de $H_1$ vive en un intervalo positivo.

Sin caras, el grafo completo de cuatro vértices tiene $\beta_1=6-4+1=3$. Con caras, las fronteras de tres triángulos independientes generan todo el espacio de ciclos. La cuarta frontera es su suma en $\mathbb F_2$.""")

lab("cech","geometria","02",
    "Tres sitios forman un triángulo equilátero. ¿Basta que cada par de discos se toque para que exista una ubicación cubierta por los tres?",
    r"""En este sitio se compara Rips de diámetro $s$ con Čech de radio $s/2$. Una arista de cualquiera de ellos aparece al llegar $s$ a la longitud del lado $\ell$. En Čech se necesita además un punto común para la cara.

El menor disco que contiene los tres vértices tiene radio $\ell/\sqrt3$. Para verlo, sea $g$ el centroide. La media de las tres distancias cuadradas desde $x$ a los vértices vale $\|x-g\|^2+\ell^2/3$. La distancia máxima al cuadrado es al menos esa media. En $g$ se alcanza la cota.""",
    r"""Una pareja sostiene que tres antenas se comunican entre sí y otra que cubren un lugar común. ¿Cuál es el intervalo exacto de diámetros en que difieren las afirmaciones? Explica qué se está suponiendo acerca de los discos.""",
    r"""Para $\ell\le s<2\ell/\sqrt3$ hay tres intersecciones por pares pero falta la triple. La frontera del triángulo da una clase de $H_1$ en Čech. Rips incluye la cara desde $s=\ell$. El argumento supone discos cerrados de igual radio en un plano euclidiano. La cobertura efectiva de una antena exige contrastar ese modelo con mediciones.""")

lab("reduccion","geometria","03",
    "¿Por qué la columna de una arista puede reducirse a cero aunque tenga dos entradas iguales a 1?",
    r"""Las columnas son símplices de un cuadrado unitario con su filtración de Rips, truncada en dimensión dos. Cada columna de frontera tiene un 1 por cara de codimensión uno. En $\mathbb F_2$ dos entradas iguales se cancelan. Si dos columnas no nulas terminan en la misma fila, suma a la actual la columna reducida anterior. El último índice no nulo disminuye estrictamente.

Cuando la columna $j$ queda vacía, nace una clase. Si queda con último 1 en $i$, se empareja $i$ con $j$. La reducción ordena temporalmente los empates para calcular. Una pareja de valores iguales no da una barra de longitud positiva.""",
    r"""Parte de cero y detente tras ocho columnas. Reconstruye la suma que vuelve nula la última arista del contorno. Luego permuta B y C. ¿En qué sentido el resultado es el mismo? ¿Qué falta para estudiar $H_2$?""",
    r"""En el orden inicial la cuarta arista es CD. Su frontera $C+D$ se cancela usando AD, BC y AB ya reducidas. La suma de las cuatro aristas es el contorno. Al permutar cambian números de columna o nombres de símplices. Se conservan los intervalos positivos, entre ellos $[1,\sqrt2)$ en grado uno.

La suma de los cuatro triángulos es un 2-ciclo en el esqueleto. En Rips completo también entra el tetraedro a $\sqrt2$, cuya frontera es precisamente ese ciclo. Truncar puede crear una barra esencial espuria en el grado máximo construido.""")

lab("hexagono","hexagono","03",
    r"Con seis vértices fijos de un hexágono unitario, ¿puedes reconstruir la posición de un séptimo a partir de $H_1$ y $H_2$? Prueba primero sin mostrar las barras.",
    r"""Los seis vértices de la circunferencia de radio 1 tienen distancias $1,\sqrt3,2$. En la escala $\sqrt3$ el grafo contiene todas las aristas excepto las tres que unen antípodas. Sus cliques forman la frontera de un octaedro. Una configuración **plana** produce una clase de $H_2$ en el complejo abstracto.

Sea $R=\max_i\|p-v_i\|$. Para la nube con el punto adicional, los únicos intervalos positivos en grados uno y dos son los siguientes, omitiendo los de extremo derecho menor o igual que el izquierdo.

$$H_1\colon [1,\min(\sqrt3,R)),\qquad H_2\colon [\sqrt3,\min(2,R)).$$

Aquí las barras se obtienen por la fórmula. El cuaderno 03 permite comprobarla por reducción independiente. Una barra que se contrae a la diagonal se omite. Las distancias y los parámetros del control se muestran redondeados.""",
    r"""Asigna a una persona la posición A y a otra la B. Compartan primero solo los intervalos de grados uno y dos. Pidan un dato adicional que permita distinguir las configuraciones. Después desactiven la restricción y varíen el radio en dirección 0°. ¿Qué ocurre en $\sqrt3-1$?""",
    r"""**Demostración.** Antes de 1, las aristas posibles forman una estrella con centro en $p$ y vértices aislados. Para $1\le s<\min(R,2)$, si hay vecinos de $p$ en el hexágono, son un bloque consecutivo propio. Se ve al intersectar la circunferencia con un disco centrado en $p$. Antes de $\sqrt3$ ese bloque induce un camino. Desde $\sqrt3$, un bloque de a lo sumo cinco vértices contiene un vértice cuyo antípoda queda fuera y que, por tanto, es universal en el bloque. En ambos casos el subcomplejo inducido es contráctil.

Añadir el cono de $p$ sobre ese subcomplejo induce isomorfismos en homología positiva por Mayer–Vietoris. Si el bloque es vacío solo se añade un punto. Las inclusiones desde el hexágono conmutan con los cambios de escala. Desde $R$, el vértice $p$ es universal. Desde 2, los seis vértices originales generan un símplice y los vecinos de $p$ generan una cara o el conjunto vacío. En ambos casos se anula la homología positiva. Esto prueba también los extremos en los empates.

A y B tienen $R=1.5$ y radios respectivos $1/2$ y $\sqrt2-\sqrt3/2$. Las distancias al vértice más cercano son diferentes y aparecen como la primera fusión en $H_0$. Con dirección 0° y radio $r$, $R=1+r$. En $r=\sqrt3-1$ se estabiliza el extremo de $H_1$. La barra de $H_2$ tiene longitud positiva solo por encima del umbral. Si $p$ coincide con un vértice, se puede identificar el duplicado sin alterar estas barras positivas.""")

lab("costo","geometria","05",
    "Con mil puntos, ¿cuántos tetraedros distintos podrías tener que considerar al estudiar cavidades?",
    r"""En un complejo de Rips completo de $n$ vértices hay $\binom{n}{k+1}$ símplices de dimensión $k$. Para disponer de las fronteras que matan clases de grado $q$ se requiere información hasta la dimensión $q+1$.

La simulación cuenta con enteros exactos y aplica un supuesto de almacenamiento por símplice. Una barra de altura cero en el eje logarítmico puede representar 1. Los recuentos nulos se omiten y la tabla los distingue. El tamaño estimado **no** predice la memoria ni el tiempo de Ripser. El umbral, la distribución de distancias, el grado, las optimizaciones y los rellenos durante la reducción importan.""",
    r"""Compara $n=1000$ con $n=500$ en grado dos. Si solo te interesan las componentes, diseña una estrategia que evite crear triángulos. ¿Qué evidencia exigirías antes de aceptar un submuestreo?""",
    r"""Hay 41,417,124,750 tetraedros posibles con mil vértices y 2,573,031,125 con quinientos. La razón se aproxima a $2^4$. Para $H_0$, basta procesar aristas por longitud y conservar las fusiones de componentes. Antes de reducir la muestra, estima el radio de cobertura en la métrica de trabajo, repite la selección y examina si la decisión científica sobrevive a la variación.""")


lab("estabilidad","diagramas","05",
    "Si desplazas un punto muy lejos, ¿tiene que crecer indefinidamente la distancia entre diagramas?",
    r"""Para puntos finitos $p=(b,d)$ y $q=(b',d')$, el costo de emparejarlos es $\|p-q\|_\infty=\max\{|b-b'|,|d-d'|\}$. Se permiten copias de la diagonal $\Delta$. La distancia de cuello de botella minimiza el costo **máximo** entre todas las biyecciones aumentadas.

La rutina prueba umbrales de costo y busca un emparejamiento perfecto en el grafo bipartito resultante. Trabaja en un solo grado con barras finitas. Una clase esencial requiere un tratamiento separado.""",
    r"""Encuentra el mejor punto de la diagonal para $(2,8)$. Compara después una barra $[0,2)$ con su trasladada $[20,22)$. ¿En qué difiere esta respuesta del costo de Wasserstein de orden uno?""",
    r"""La función $\max(|2-t|,|8-t|)$ se minimiza en $t=5$ y vale 3. En general, el costo de la diagonal es $(d-b)/2$. En el segundo ejemplo, emparejar directamente cuesta 20. Enviar ambos puntos a la diagonal cuesta 1 bajo el máximo y 2 bajo la suma de costos para Wasserstein de orden uno. La diagonal limita la influencia de barras cortas individuales. Muchas barras cortas pueden acumular un costo apreciable en una suma.""")

lab("reeb","funciones","07",
    r"Al avanzar un plano de izquierda a derecha a través de un toro, ¿cuándo aparece una segunda componente en la sección?",
    r"""El toro está parametrizado por $((2+\cos u)\cos v,(2+\cos u)\sin v,\sin u)$. Usamos la función $f(x,y,z)=x$. Su gráfica de Reeb identifica puntos del **mismo nivel** que pertenecen a la misma componente conexa de ese nivel.

Para $x=c$ quedan $z=\sin u$ y $y=\pm\sqrt{(2+\cos u)^2-c^2}$. Si $|c|<1$, el radicando es estrictamente positivo y hay dos componentes. En $|c|=1$ estas se tocan. Para $1<|c|<3$ las dos ramas se unen por sus extremos y forman una única curva cerrada.

Los niveles críticos son $-3,-1,1,3$. Las curvas naranjas y azules de la vista oblicua representan el mismo corte que el panel de la derecha. La malla es transparente.""",
    r"""Cuenta las componentes del nivel y las del subnivel en $x=0$. Explica por qué la gráfica de Reeb de este ejemplo tiene un solo ciclo si el toro tiene dos clases independientes en grado uno. ¿Qué cambiaría si se usara $z$?""",
    r"""El nivel $x=0$ tiene dos circunferencias. El subnivel $x\le0$ es conexo. La identificación de componentes de nivel colapsa las circunferencias y no conserva todas las clases del toro. La gráfica tiene una bifurcación y una reunión. Con $f=z$, cada nivel regular es una unión de dos circunferencias y los extremos son circunferencias críticas completas. Esa función no es de Morse en el toro de revolución considerado.""")

lab("cubico","funciones","07",
    "¿Son conexos dos píxeles que se tocan únicamente en una esquina?",
    r"""Cada píxel es un cuadrado cerrado. El complejo de subnivel incluye las caras de todos los cuadrados de valor menor o igual que el umbral. Una arista o un vértice compartido entra al mínimo valor de sus cofaces cuadradas.

Para una unión finita de estos cuadrados en el plano, $H_k=0$ para $k\ge2$. Por Euler–Poincaré, $\chi=V-E+F=\beta_0-\beta_1$. El simulador cuenta caras distintas y componentes mediante uniones de vértices. Reconstruye así las curvas de Betti en todos los niveles enteros, sin inferir un emparejamiento de intervalos.""",
    r"""Abre el borde del anillo. ¿En qué nivel se vuelve a cerrar? Prueba el contacto diagonal y predice el resultado de etiquetar la imagen con conectividad de cuatro vecinos. ¿Qué modelo de adyacencia describe mejor una grieta o una red de calles?""",
    r"""Tras abrir el borde, a nivel 1 el contorno queda interrumpido. A nivel 3 todos los píxeles salvo dos entraron. El del centro está rodeado y el de la abertura también. Se ven dos huecos separados. En 4 la imagen entera es un cuadrado. En la diagonal de siete píxeles hay una componente como unión de cuadrados cerrados y siete bajo conectividad de cuatro vecinos. La elección requiere información acerca del contacto físico o de las reglas de circulación.""")

lab("mapper","funciones","07",
    "Si observas un ciclo en la red de Mapper, ¿sabes ya que la nube se muestreó sobre un objeto con un agujero?",
    r"""Una lente lleva los datos a la recta. Cubrimos su rango con intervalos cerrados y de igual longitud. En la preimagen de cada intervalo, los puntos se conectan por distancia euclidiana hasta el umbral elegido. Cada componente obtenida es un nodo.

Dos nodos se unen si comparten una observación. Mostramos el 1-esqueleto del nervio de estos grupos. El eje horizontal indica el índice del intervalo y la posición vertical es convencional. Con suficiente traslape puede haber intersecciones triples. Una cara del nervio completo rellenaría el triángulo correspondiente.""",
    r"""Conserva la misma nube. Prueba las lentes horizontal y radial. Después cambia solo el traslape. Busca un ciclo que desaparezca. ¿Qué variables originales consultarías para interpretar sus nodos?""",
    r"""La lente radial comprime la mayor parte del anillo en un rango pequeño de valores. Variar la cubierta y el enlace puede separar o fusionar grupos. Una arista puede desaparecer por falta de puntos en un traslape, aunque el soporte sea conexo. Antes de interpretar, compara miembros, tamaños, estabilidad ante cubiertas vecinas y sensibilidad al muestreo. Un ciclo en el grafo no certifica una clase persistente del espacio de origen.""")

lab("panoramas","diagramas","08",
    "¿Puedes cambiar la colección de intervalos sin alterar el número de clases vivas en ninguna escala?",
    r"""Para una barra finita $I=[b,d)$ definimos $f_I(t)=\max(0,\min(t-b,d-t))$. El panorama $\lambda_k(t)$ es el k-ésimo mayor valor entre las alturas $f_I(t)$, completadas con ceros. Ordenamos las alturas en cada $t$. Las etiquetas de las barras pueden cambiar de un tramo a otro.

La integral de $f_I$ vale $(d-b)^2/4$. Al sumar los niveles se preserva punto a punto la suma de alturas. La entropía usa las longitudes relativas $p_i=\ell_i/\sum_j\ell_j$ y el logaritmo natural. La vista dibuja los panoramas en una malla y calcula el valor consultado directamente.""",
    r"""Alterna entre una barra larga y dos adyacentes. Evalúa en $t=4$. Compara Betti, primer panorama, entropía y suma de áreas. Explica qué pregunta respondería cada resumen.""",
    r"""Las barras $[1,4)$ y $[4,7)$ tienen la misma curva de Betti que $[1,7)$. En ambas opciones $\beta(4)=1$. El primer panorama vale 0 en la pareja y 3 en la barra larga. Las entropías son $\log 2$ y 0, y las áreas totales $9/2$ y $9$. Saber cuántas clases están vivas no determina si una misma clase atraviesa el instante 4.""")

lab("retardos","datos","10",
    "Una señal sinusoidal perfecta tiene periodo 24. ¿Puede su nube de retardos quedar sobre una recta?",
    r"""Se forman pares $(x_t,x_{t+\tau})$ con índices módulo 24. La señal base es $\cos(2\pi t/24)$. Se puede añadir un segundo armónico, ruido seudoaleatorio acotado y una permutación de los índices. La muestra periódica permite comparar retardos a tamaño fijo.

Con señal pura y $\phi=2\pi\tau/24$, el par es la imagen del círculo unitario por la matriz

$$\begin{pmatrix}1&0\\ \cos\phi&-\sin\phi\end{pmatrix}.$$

El determinante es $-\sin\phi$. Las distancias se redondean a diez decimales antes de construir Rips para evitar microintervalos debidos a trigonometría en precisión finita.""",
    r"""Predice los resultados para $\tau=0,6,12$. Permuta el orden manteniendo los valores. ¿Es esa permutación un buen control para preguntar por periodicidad si la serie original presenta autocorrelación?""",
    r"""Para 0 se obtiene la diagonal y para 12 la antidiagonal. En ambos casos hay puntos repetidos y no aparece una barra positiva en grado uno. Para 6 hay un polígono regular inscrito en la circunferencia. Una permutación destruye también la dependencia local. Solo es pertinente si el nulo admite intercambiabilidad. Para separar periodicidad de autocorrelación de corto alcance se requiere otro control, por ejemplo un proceso temporal calibrado en datos de desarrollo, con sus supuestos explícitos.""")

lab("vineyards","diagramas","11",
    "Dos puntos de un diagrama se encuentran. ¿Los diagramas sin etiquetas indican cuál de los dos siguió cada trayectoria?",
    r"""Hay dos cuadrados disjuntos A y B. Sus vértices entran en 0 y sus cuatro aristas de contorno en 1. La diagonal y sus dos triángulos entran simultáneamente en el valor de muerte asignado a cada cuadrado. Es una familia continua de filtraciones sobre un complejo fijo.

En un modelo las muertes son $2+2u$ y $4-2u$. En el otro son $3-|2u-1|$ y $3+|2u-1|$. Para cada $u\in[0,1]$ los dos diagramas de grado uno coinciden como multiconjuntos. En $u=1/2$ el punto $(1,3)$ tiene multiplicidad dos.

El dibujo es un ejemplo analítico de trayectorias de puntos, con nacimiento fijo. No implementa el algoritmo general de actualización por transposiciones.""",
    r"""Oculta las etiquetas y alterna entre los modelos. Fija $u=0.75$ y $s=3.25$. ¿Cuántas clases viven? ¿A qué cuadrado corresponden? Contrasta el resultado con una matriz que registre solo $\beta_1(s,u)$.""",
    r"""Las muertes son 2.5 y 3.5. Hay una clase viva. Al cruzar pertenece a A y al regresar pertenece a B. Toda la matriz de números de Betti coincide entre modelos, al igual que la película de diagramas sin etiquetas. La identidad del cuadrado requiere información externa. Para datos en tiempos discretos también es necesario justificar qué interpolación o correspondencia se propone.""")

lab("golfo","datos","06",
    "Si descartas eventos de menor magnitud, ¿la última fusión de componentes tiene que ocurrir a una escala mayor?",
    r"""El extracto incluye 158 eventos del [catálogo ComCat del USGS](https://earthquake.usgs.gov/data/comcat/) en un rectángulo que incluye parte del golfo de California. Se usa la magnitud reportada por el catálogo, con varios tipos de magnitud. El [archivo de procedencia](../../datos/procedencia.txt) documenta el corte, los campos y las limitaciones.

La proyección plana usa el origen $(-112^\circ,28.5^\circ)$ y convierte las diferencias angulares en radianes a kilómetros. La alternativa de gran círculo usa una esfera de radio 6,371 km. La tercera combina por Pitágoras la distancia superficial y la diferencia de profundidad. Es una métrica de producto, no la distancia euclidiana tridimensional entre hipocentros.

Kruskal conserva las aristas que fusionan componentes. A escala $s$, $\beta_0(s)$ es el número de puntos menos el número de aristas del árbol de longitud a lo sumo $s$. Los empates se procesan al mismo valor.""",
    r"""Anota la última fusión para magnitudes mínimas 4.5, 5.0 y 5.2 con la distancia plana. ¿Qué evento controla el resultado? Cambia de métrica, contrasta la escala con un diagrama de $H_0$ y decide si hace falta un algoritmo general de persistencia.""",
    r"""Con la proyección plana se obtienen aproximadamente 179.11, 240.05 y 102.94 km. Retirar un puente puede aumentar el umbral. Retirar un vértice aislado puede reducirlo. La última arista y sus identificadores aparecen en el panel y en el CSV descargable. Para esta pregunta basta el árbol de expansión mínima. La selección del catálogo y la geometría del recorte impiden atribuir el salto por sí solo a una causa física. Este ejemplo describe conectividad y no estima riesgo sísmico.""")


lab("redes","redes","09",
    "Dos grafos conexos tienen la misma distribución de distancias, el mismo espectro de adyacencia y el mismo número de triángulos. ¿Cuántas barras de grado uno puede tener cada uno?",
    r"""En el grafo de la torre, dos casillas de un tablero de $4\times4$ se unen si están en la misma fila o columna. En el de Shrikhande se unen dos elementos de $(\mathbb Z/4\mathbb Z)^2$ si su diferencia es $\pm(1,0)$, $\pm(0,1)$ o $\pm(1,1)$. Ambos son [fuertemente regulares de parámetros (16, 6, 2, 2)](https://aeb.win.tue.nl/drg/graphs/Shrikhande.html).

Rips usa la métrica de caminos mínimos del grafo original. Entre 1 incluido y 2 excluido aparece su complejo de cliques. El simulador enumera hasta tetraedros y reduce las fronteras en $\mathbb F_2$. En 2 todos los vértices se unen por pares y se obtiene el símplice completo.""",
    r"""Primero selecciona solo el grafo. Luego devuelve las caras y muestra la homología. Una persona defiende que hace falta TDA para distinguir estas redes. Otra tiene permiso de inspeccionar solamente los seis vecinos de un vértice. ¿Cómo cambia el dictamen?""",
    r"""Sin caras, a escala 1 ambos tienen $\beta_1=48-16+1=33$. Con caras hay 32 triángulos en cada caso. En la torre los ocho tetraedros se intersecan a lo sumo en vértices. Cada uno contribuye tres fronteras independientes, luego $\beta_1=33-24=9$ y $\beta_2=0$.

En Shrikhande no hay tetraedros. Cada arista pertenece a dos caras. La adyacencia de caras por aristas es conexa, pues los vecinos de cada vértice inducen un ciclo y el grafo es conexo. Un 2-ciclo sobre $\mathbb F_2$ contiene todas las caras o ninguna. Así $\beta_2=1$ y $\beta_1=33-31=2$. Las barras positivas de estos grados tienen extremos 1 y 2.

La homología distingue lo que los resúmenes iniciales omiten. Para clasificar exclusivamente estos dos grafos basta contar componentes del subgrafo inducido por los vecinos de cualquier vértice. Esa observación local no recupera las dimensiones de homología en una familia arbitraria.""")


lab("cabeceras","region","13",
    "A 40 km de distancia, ¿esperas que el porcentaje de cabeceras sin vecinas coincida con el porcentaje de habitantes de las 72 cabeceras que viven en ellas?",
    r"""Fuente: INEGI, [Catálogo Único de Claves Geoestadísticas](https://www.inegi.org.mx/servicios/catalogoUnico.html) y Censo de Población y Vivienda 2020. El curso unió datos de municipios y localidades. La [ficha técnica](../../datos/cabeceras.txt) documenta la transformación y sus límites. El análisis es responsabilidad del curso.

La distancia $d$ es de gran círculo en una esfera de radio $6\,371$ km. El dibujo usa una proyección plana local. Una cabecera queda aislada a escala $s$ si $r_i=\min_{j\ne i}d(i,j)>s$. Una componente con dos o más cabeceras puede seguir separada del resto. Por eso el número de aisladas no equivale a $\beta_0$.

La curva azul da el porcentaje de cabeceras aisladas. La naranja usa pesos de población $w_i$. Su valor es $100\sum_{r_i>s}w_i/\sum_i w_i$. Cada curva decrece o permanece constante. Por defecto los pesos corresponden a las localidades cabecera. La opción de imputación asigna la población entera de cada municipio a un punto, una hipótesis deliberadamente fuerte. La tabla desplegable y el CSV permiten consultar los valores.""",
    r"""Una persona informa a un comité que a 40 km solo quedan aisladas alrededor del 15 % de las cabeceras. Otra busca un denominador que cambie la impresión. Reconstruyan las dos cuentas e identifiquen a quiénes deja fuera cada descripción. Cambien la escala a 100 km. ¿Coincide ahora el número de componentes con el de vértices aislados? ¿Qué dato requeriría una pregunta sobre acceso a servicios?""",
    r"""A 40 km hay 22 componentes y 11 puntos aislados de 72, el 15.28 %. En esas 11 localidades residen 1,126,964 de los 2,390,927 habitantes de las 72 cabeceras, el 47.14 %. Al imputar municipios completos el resultado cambia al 42.77 %. Cambió la ponderación, mientras que la topología permaneció fija.

A 100 km hay tres componentes y una sola cabecera aislada. Los demás habitantes de Sonora están ausentes como vértices del análisis. Conocer la ubicación de los servicios, las demás localidades, las rutas transitables y los tiempos de viaje permitiría plantear otra pregunta. Esta práctica describe proximidad geográfica entre puntos de referencia.""")

lab("temperatura","region","14",
    "En la temperatura mensual cerca de Hermosillo, ¿qué cambio esperas al pasar de tres a seis meses de retardo? ¿Qué quedará si retiras el promedio de cada mes calendario?",
    r"""Datos del proyecto Prediction Of Worldwide Energy Resources (POWER) de NASA Langley Research Center, financiado por NASA Earth Science Division. Servicio POWER Daily API v2.10.6, consulta del 25 de diciembre de 2026 UTC. El curso transformó la serie según la [ficha técnica](../../datos/temperatura.txt). Son estimaciones de rejilla para la coordenada elegida.

Los 48 valores mensuales de cada bloque se calculan promediando la variable diaria seleccionada. Para el retardo $\tau$ se forman pares $(x_t,x_{t+\tau})$ sin cerrar la serie circularmente. Por defecto se usan los $48-\tau$ pares posibles. La opción de tamaño fijo conserva los primeros 36 inicios en cada retardo. Se calculan las barras de Rips euclidiano en grado uno sobre $\mathbb F_2$.

Para centrar, a cada enero se le resta el promedio de los cuatro eneros del bloque y así sucesivamente. Las cuatro observaciones de cada mes contribuyen a la referencia. Esta transformación es descriptiva. Un análisis prospectivo requeriría estimar la referencia exclusivamente en el pasado.""",
    r"""Elige 2022–2025, la media de temperaturas y tres meses de retardo. Antes de centrar, indica qué cambia en las unidades de las distancias y qué rasgo del ciclo anual debería debilitarse. Contrasta con seis meses. Repite con 36 pares y pide al equipo vecino que defienda como alternativa la amplitud del primer armónico.""",
    r"""Con tres meses y todos los pares, la mayor persistencia es aproximadamente $7.302$ °C en la serie original y $0.513$ °C al centrar por mes. Con seis meses en la original es $0.582$ °C. El eje sigue en grados Celsius aunque cambien los límites de la gráfica.

Centrar por meses del mismo bloque anula la proyección sobre el primer armónico anual porque sus pesos se repiten cada doce meses. Puede quedar homología de grado uno en la nube de residuos. Una barra pequeña en una sola representación no permite descartar estacionalidad. El cuaderno 14 compara además una referencia de años anteriores.""")

lab("discos","discos","15",
    r"Si doblas el radio de un solo disco, ¿hay una situación en que la última arista y la cara entren al mismo tiempo?",
    r"""Tres sensores tienen alcances diferentes. Queremos saber si hay una ubicación donde los tres puedan registrar simultáneamente una señal. El modelo supone discos cerrados y un mismo factor de ajuste $\lambda$ para los radios.

Sean $c_i$ los centros y $r_i$ los radios iniciales. La última arista del nervio aparece en $\nu$ y la cara en $\mu$, donde

$$\nu=\max_{i<j}\frac{\|c_i-c_j\|}{r_i+r_j},\qquad
\mu=\min_p\max_i\frac{\|p-c_i\|}{r_i}.$$

La condición por pares es necesaria porque todo punto de la intersección triple pertenece a cada pareja. Puede ser insuficiente. La línea discontinua del segundo panel marca el factor actual. Cada barra indica el factor que el sensor necesita para cubrir la cruz. ¿Qué sensor impone la mayor exigencia?

**Cómo verificar una respuesta.** Todo punto $p$ proporciona una cota superior $U=\max_i \|p-c_i\|/r_i$. Escoge pesos $\alpha_i\ge0$ de suma uno y sea $z=\sum_i\alpha_i c_i$. Si $x$ está en todos los discos a factor $\lambda$, entonces

$$\lambda^2\sum_i\alpha_i r_i^2\ge \sum_i\alpha_i\|x-c_i\|^2=\|x-z\|^2+\sum_i\alpha_i\|z-c_i\|^2.$$

Al descartar el término no negativo $\|x-z\|^2$ obtenemos una cota inferior $L$ para $\mu$ al dividir y tomar raíz. Si $L=U$ se certifica el óptimo. El simulador prueba tangencias de pares y puntos de igualdad de las tres razones de distancia. En este último caso, restar las ecuaciones cuadráticas deja dos ecuaciones lineales para el punto en función de $\lambda^2$. Elige un candidato con cotas coincidentes dentro del error numérico. Se puede consultar el certificado bajo la figura. El cuaderno 15 realiza el cálculo por optimización independiente.""",
    r"""Parte del equilátero de lado dos con radios uno. Elige primero "Pares" y después "Común". Sin mover los centros, determina el radio mínimo de C que haría coincidir ambos factores. Luego pulsa "C en (0.6, 0.8)". ¿Qué cambia si el radio de C vale 0.95, 1 o 1.05? Justifica tu predicción sin recurrir al optimizador.""",
    r"""Para el equilátero con radios uno, el centroide está a distancia $2/\sqrt3$ de los tres vértices. Con factor uno los dos primeros discos solo comparten el origen. El radio mínimo de C para cubrirlo a ese factor es $\sqrt3$. Entonces el punto medio de A y B certifica que basta el factor uno.

Con C en $(0.6,0.8)$, la distancia al origen es uno. El radio 0.95 lo deja fuera. Los otros dos radios lo cubren, uno en la frontera y el otro en el interior. En los tres casos C se corta con cada uno de los primeros discos a factor uno. El cambio en la intersección triple no se deduce del número de aristas.""")

lab("pasillos","mapas","01",
    "Se quiere saber si el trayecto de A a D requiere a lo sumo dos tramos. Una persona observó las puertas y la otra puede solicitar una sola medición. ¿Qué dato resolvería la pregunta?",
    r"""La distancia entre dos lugares es la longitud de un camino más corto en la red permitida. Cada tramo vale una unidad y es bidireccional. Las conexiones permanentes forman el camino $A,B,C,F,E,D$. Por ello $\beta_0(1)=1$ con cualquier configuración de las puertas. Una red puede seguir conexa aunque un recorrido se haga mucho más largo.

El segundo panel une todos los vértices cuya distancia en la red es a lo sumo $s$ y rellena las cliques. Una arista de Rips a escala dos puede representar dos tramos seguidos. No afirma que exista una nueva puerta. Antes de estudiar homología, basta comparar las longitudes y las componentes. Regresa a los intervalos en la unidad 03.

Para encontrar las distancias, la matriz empieza con los costos de los tramos directos, ceros en la diagonal e infinito en el resto. Para cada posible vértice intermedio $k$ se actualiza $D_{ij}\leftarrow\min(D_{ij},D_{ik}+D_{kj})$.""",
    r"""Prueba las dos configuraciones con exactamente una puerta. Guarda primero solo el número de componentes y las barras de grado uno. Decide sobre $AD\le 2$. Ahora pregunta por una ruta concreta. ¿Quién podría saber si un tramo está disponible a la hora del recorrido? Diseña una versión donde dos personas tengan distintas redes de paso sin atribuirles características personales.""",
    r"""Sin puertas, $d(A,D)=5$. Con solo $BE$ la distancia es 3. Con $AD$ disponible vale 1. Si hay exactamente una puerta, las dos redes tienen una barra de grado uno $[1,2)$. Con $BE$ el ciclo de cuatro lados se rellena a 2 y los vértices B y E son universales a esa escala. Con $AD$ se forma un hexágono. A 2 quedan sin conectar solo las tres parejas opuestas, lo que da la frontera del octaedro, con $H_1=0$ y $H_2$ de dimensión uno. A 3 ya hay un símplice completo.

Los mismos intervalos de grados cero y uno permiten respuestas opuestas. La distancia etiquetada $AD$ decide. El conocimiento de qué tramos están permitidos y en qué horario requiere una observación distinta.

**Otra decisión.** Dos equipos ficticios quieren ir de A a D sin compartir tramos. Si solo abre $AD$, uno puede usar esa puerta y el otro el recorrido completo. Con solo $BE$ todos deben usar $AB$ y $ED$. Si el objetivo fuera que los equipos viajen juntos, ¿conservarías ese criterio? La longitud de una barra aquí se mide en unidades de distancia, no en tiempo de espera.""")

lab("zigzag","mapas","16",
    "Oculta las barras. Compara las escenas de conservación y reemplazo. ¿Es suficiente conocer las tres dimensiones para saber si una clase sobrevive de un extremo a otro?",
    r"""Hay ocho vértices con etiquetas compartidas. Cada grafo de entrada genera su complejo de cliques. Basta construir las caras hasta dimensión dos para los grados mostrados. Primero se usa $U=X\cup Y$ como unión de complejos. La opción de completar cliques cambia el objeto intermedio y conserva las inclusiones desde ambos extremos.

En homología sobre $\mathbb F_2$ se obtiene $H_q(X)\xrightarrow{f}H_q(U)\xleftarrow{g}H_q(Y)$. Sean $a,b$ los rangos de $f,g$ y $c=\dim(\operatorname{im} f\cap\operatorname{im} g)$. Si $Z_X,Z_Y$ son los espacios de ciclos y $B_U$ el de fronteras en cadenas del universo común, se tiene

$$a=\dim(Z_X+B_U)-\dim B_U,$$
$$c=a+b-\dim(Z_X+Z_Y+B_U)+\dim B_U.$$

La fórmula de $b$ intercambia $X$ por $Y$. Estos cálculos se hacen por eliminación binaria. El [teorema de descomposición en intervalos para zigzag](https://arxiv.org/abs/0812.0197) se aplica aquí a un diagrama finito de espacios vectoriales de dimensión finita.

| Intervalo de posiciones | Multiplicidad |
|---|---|
| $[0,2]$ | $c$ |
| $[0,1]$, $[1,2]$ | $a-c$, $b-c$ |
| $[0,0]$, $[2,2]$ | $\dim H_q(X)-a$, $\dim H_q(Y)-b$ |
| $[1,1]$ | $\dim H_q(U)-a-b+c$ |

Se cuentan **posiciones discretas incluidas**, también para los intervalos de una sola posición. Un sumando cubre los tres índices cuando las dos imágenes de su generador coinciden en U y son distintas de cero. La dimensión común está bien definida. La elección de representantes y su interpretación física exigen información adicional.""",
    r"""Dibuja los contornos $ABCD$ y $EFGH$. En las primeras dos escenas el número de clases en grado uno es $1,2,1$. Identifica las imágenes de las clases de los extremos antes de descubrir las barras. Luego usa la escena del triángulo por partes. ¿Qué cara se inventa al completar la unión?""",
    r"""En la primera escena el contorno $ABCD$ pertenece a ambos extremos y $EFGH$ se completa solo en la unión. Los rangos son $a=b=c=1$. Se obtienen $[0,2]$ y $[1,1]$. En la segunda, los contornos de los extremos pertenecen a sumandos independientes de $H_1(U)$. Ahora $a=b=1$, $c=0$ y se obtienen $[0,1]$ y $[1,2]$. Hasta los rangos de cada flecha coinciden por separado.

En la tercera escena, la unión tiene el contorno de $ABC$, pero el triángulo no pertenece a ningún extremo. Completar cliques introduce la cara y elimina la clase de posición 1. La elección correcta depende del significado de acumular contactos.

**Un cambio más fuerte.** En la escena del anillo se unen dos ciclos y ocho aristas transversales. Antes del cierre, el grafo conexo tiene 16 aristas, 8 vértices y ninguna cara. Su primer número de Betti es 9 y las imágenes de los contornos son independientes. El cierre introduce ocho triángulos. Cada uno contiene una arista del contorno que le es exclusiva, así que sus fronteras son independientes. Al sumarlas se obtiene la suma de los dos contornos. Ninguno de ellos por sí solo es frontera, pues habría que seleccionar las cuatro caras exteriores y ninguna interior, lo que dejaría aristas transversales sin cancelar. Ahora la clase común genera un espacio de dimensión uno.""")

lab("bifiltracion","mapas","16",
    "Oculta el rango vertical y cambia de centro. ¿Qué evidencia distingue la supervivencia de un ciclo de la aparición simultánea de otro?",
    r"""En la fila $u=0$ están las cuatro esquinas del cuadrado unitario izquierdo. En $u=1$ se admiten además las cuatro esquinas del derecho y uno de los centros. La separación mínima entre cuadrados es 3. A escala $s$ usamos el complejo de Vietoris–Rips por diámetro. Aumentar $u$ admite vértices. Aumentar $s$ admite caras. Los dos cambios preservan los símplices anteriores.

Cada casilla registra $\beta_1$ sobre $\mathbb F_2$. La línea naranja sigue una ruta monótona. Sus cinco posiciones se numeran del 0 al 4. Los intervalos se calculan por reducción de la filtración restringida a esa ruta. Se usa la convención $[b,d)$ en índices de paso. El ancho en pantalla no expresa una duración física.

En una columna $s$, el rango vertical es la dimensión de la imagen de $H_1(K_{s,0})\to H_1(K_{s,1})$. Puede obtenerse restando la dimensión del espacio de fronteras de arriba a la del espacio que generan esas fronteras junto con los ciclos de abajo. Los ciclos previos que se vuelven fronteras se pierden al pasar al cociente.

En general, los rangos aportan información adicional a los conteos. Aun conocer todos los rangos no clasifica por completo los módulos multiparamétricos. Consulta la [introducción de Botnan y Lesnick](https://arxiv.org/abs/2203.14289).""",
    r"""Sube de fila al llegar a $s=1$. Anota las dos matrices de números de Betti. Localiza una única flecha que permita distinguir las historias. Cambia el lugar de subida a $s=0$ y explica por qué esa ruta ya no detecta la diferencia.""",
    r"""Ambas matrices tienen filas $(0,0,1,0)$. En $s=1$, el cuadrado izquierdo contiene un ciclo abajo. Con el centro derecho, ese ciclo permanece arriba y el otro cuadrado es un cono. El rango es uno. Con el centro izquierdo, el primer ciclo se vuelve frontera y aparece el del otro cuadrado. El rango es cero.

La subida en $s=1$ da $[2,4)$ en el primer caso y $[2,3),[3,4)$ en el segundo. Al subir en $s=0$ se observa un único ciclo en el paso 3 y su muerte en el paso 4 en ambas historias. La ruta evitó la flecha decisiva.

**Cuando todas las rutas coinciden.** Usa las primeras dos escenas del [laboratorio de zigzag](../zigzag/index.html), sin completar la unión. Para cada escena construye una cuadrícula de dos por dos con los ocho vértices aislados en el mínimo, $X$ y $Y$ en las esquinas intermedias y $U$ en el máximo. Se trata de una bifiltración porque todas las flechas son inclusiones. En grado uno los dos recorridos maximales tienen dimensiones $0,1,2$, con una inyección de rango uno al final. Las barras de las restricciones a todas las cadenas son iguales en las dos historias.

Sin embargo, la intersección de las imágenes en $H_1(U)$ tiene dimensión uno en la primera y cero en la segunda. Un isomorfismo de módulos preservaría esa dimensión porque conmutaría con ambas flechas. Se obtienen dos módulos no isomorfos con el mismo invariante de rango.""")

lab("densidad","densidad","17",
    "Ocho puntos rodean un registro central. Con tu colega fija una regla de exclusión antes de saber si el punto aislado es una falla o una medición que casi nadie hizo.",
    r"""En el octágono de radio uno, el lado mide $a=\sqrt{2-\sqrt 2}$. Para cada punto $x$, calcula $\rho_k(x)$, la distancia a su vecino número $k$ sin contarse a sí mismo, **en la muestra completa**. Definimos
$$K(s,t)=\operatorname{Rips}_s\{x:\rho_k(x)\le t\}.$$
Al aumentar $s$ o $t$ solo se añaden símplices. Este es un ejemplo de bifiltración. El corte fijo conserva la misma selección al aumentar el diámetro. La diagonal $t=s$ conserva un punto si tiene al menos $k$ vecinos a distancia a lo sumo $s$ en la nube completa. No se recalculan los grados después de retirar vértices.

Despliega la gráfica de dos parámetros. Una región azul indica $H_1\ne 0$ en esa celda. Para saber si una clase sobrevive entre dos celdas hacen falta los mapas. Los intervalos se calculan sobre $\mathbb F_2$, con complejos cerrados y las distancias redondeadas a diez decimales para tratar los empates. El dibujo muestra el 2-esqueleto. Al cruzarse dos aristas no crean un vértice.""",
    r"""Con $k=2$, $t=0.85$ y $s=1.15$, una persona decide si apartaría el registro central y cuál sería el costo de equivocarse. La otra elige una de dos situaciones. O el equipo duplicó eventos durante una falla o el centro es la única visita de una brigada. En ambos casos pide la prueba de procedencia que aceptarías antes de borrar nada.

Pulsa "Probar tres" sin corregir la regla. ¿Podrías separar los ocho puntos exteriores y los tres interiores con otro corte del mismo tipo? Escribe qué afirmación de tu artículo seguiría siendo cierta si el registro central fuese válido.""",
    r"""Con un solo centro, los ocho vértices tienen $\rho_2=a\approx0.7654$ y el centro tiene $\rho_2=1$. El corte fijo lo aparta. La barra del octágono es $[a,\sqrt{2+\sqrt2})$. Sin filtro el centro forma un cono desde uno. En la diagonal de grado dos el centro entra justo en uno y el intervalo vuelve a ser $[a,1)$.

Los tres nuevos puntos forman un triángulo de radio circunscrito $0.04$. Su segunda distancia es $0.04\sqrt3<a$. Un subnivel que conserve el octágono retendrá también los tres puntos. En $s=1.15$ cada uno de ellos se une a todos los demás. No queda $H_1$. La geometría no certifica una falla del instrumento. Hace falta un registro independiente. El [cuaderno 17](../../cuadernos/17-densidad.ipynb) incluye la prueba de los extremos y una comparación de costos.""")

lab("promedios","promedios","08",
    "Tienes recursos para revisar unidades con al menos una barra. ¿Puedes decidir cuántas son viendo únicamente el panorama medio? Pregunta a otra persona qué elegiría contar antes de abrir la gráfica.",
    r"""Cada grupo consta de seis unidades, con diagramas sintéticos. En A tres tienen una barra $I=[0,2)$ y las otras tres una barra $J=[d,d+2)$. En B hay $h$ unidades con las dos, $h$ sin barras y $3-h$ con cada una por separado. Una barra en el mismo intervalo cuenta por su multiplicidad.

Con $u$ y $v$ las respectivas tiendas, en A el promedio de la primera capa es $(u+v)/2$ y la segunda es cero. En B,
$$\bar\lambda_1=\frac{u+v}{2}-\frac h6\min(u,v),\qquad
\bar\lambda_2=\frac h6\min(u,v).$$
Para $d\ge2$, el mínimo es siempre cero. Todos los panoramas medios son iguales aunque $h$ cambie. El máximo de la diferencia absoluta en cada una de las dos primeras capas es $(h/6)\max(0,1-d/2)$. La gráfica se construye en los puntos de quiebre, sin depender de una cuadrícula de muestreo.""",
    r"""Una persona elige para qué usará la media. La otra puede empezar por dibujar las filas o pedir a una IA la explicación más convincente para usar esa media. Activen "Mostrar solo los panoramas medios" y consideren qué información necesitaría realmente la decisión. Descubran el reparto y cambien el solapamiento.

¿En qué momento confundieron conocer una definición con saber cuándo usarla? Compartan una estrategia que llevarían a un proyecto propio. No se recogen respuestas.""",
    r"""Para $h=3$ y $d=4$, todas las unidades de A tienen alguna barra y solo tres de B la tienen. El número total de barras es seis en ambos grupos. En B hay tres unidades con dos barras y en A ninguna. Con $d=1$ la diferencia máxima de las medias de la primera capa es $1/4$. La segunda capa revela la coexistencia. Una regla para contar equipos con señales debe conservar las unidades y una definición de señal justificada. Los intervalos de este ejemplo no describen equipos reales.""")

lab("agenda","agenda","02",
    "¿Puedes usar tres recursos a la vez si cada pareja coincide noventa segundos? Decide qué perderías si tuvieras que separar el mapa, el cálculo y la elección de una ruta.",
    r"""Cada columna representa un tramo de $90$ segundos. En P se abren $AB, AC, BC, \varnothing$. En Q se abren $A,B,C,ABC$. Para cada conjunto no vacío de tareas $S$ contamos los tramos donde todas están disponibles, $c(S)$. Definimos
$$K_q=\{S\ne\varnothing:c(S)\ge q\} \cup \{\varnothing\}.$$
Tomamos como vértices activos las tareas que satisfacen el umbral. Toda subcara no vacía $T\subset S$ tiene $c(T)\ge c(S)$. Al **disminuir** $q$ obtenemos una filtración creciente.

En $q=1$ cada par coincide en un tramo. En P el contorno no tiene relleno. En Q hay una cara y su borde. Completar cliques añade la cara en ambos grafos. Esa regla es apropiada para Rips. Si se desea afirmar simultaneidad, requiere una justificación adicional.""",
    r"""**Una mesa de veinte minutos.** Tomen cuatro para comparar P y Q. Dediquen otros cuatro a elegir qué caso quieren resolver y qué agenda les serviría. Pueden pedir a la IA una solución desde el comienzo. Una variante consiste en probar las dos agendas en mesas simultáneas y comparar lo que cada una permitió hacer.

**Ejemplo.** Una persona necesita elegir entre dos rutas con una conexión incierta. Con A se consulta el [plano](../pasillos/index.html), con B se calcula el recorrido y con C se discute qué dato falta para recomendarlo. Pueden usar cualquier pregunta del grupo. Durante seis minutos la mesa común ofrece los recursos abiertos en cada tramo. No hace falta votar, dar nombres ni registrar preferencias. Cualquiera puede trabajar por su cuenta o pedir detener el reloj.

**Últimos seis minutos.** ¿Para qué bastaron las parejas? ¿Qué se perdió al elegir? Si un argumento interesante se queda sin tiempo, terminen el reloj y continúen. El temporizador es opcional. El selector del mínimo y la construcción de cliques solo cambian el análisis de la agenda.""",
    r"""Sea $x$ el número de tramos con las tres tareas abiertas. Al haber solo un tramo por par, $x$ es cero o uno y hay $1-x$ tramos exclusivos de cada par. Cada tarea está presente en dos tramos, de los cuales $2(1-x)+x$ son compartidos. Aparece, por tanto, $x$ veces a solas. Hay $1-x$ pausas. Salvo reordenar, P y Q son las únicas agendas de cuatro tramos con esos totales.

Antes de añadir caras, $\beta_1(K_1)$ vale uno en P y cero en Q sobre cualquier campo. Para $q=2$ hay tres vértices aislados en ambas. Mirar únicamente el grafo al nivel uno no permite decidir cuál es la agenda. La utilidad de una pausa o de una discusión conjunta la decide quien va a usar el tiempo.""")
