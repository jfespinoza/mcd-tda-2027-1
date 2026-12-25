## cuadernos | Cuadernos de Python

Para trabajar en papel, descarga los [apuntes y problemas de las ocho unidades](../materiales/apuntes.pdf), el [programa](../materiales/programa.pdf), las [hojas de trabajo](../materiales/hojas.pdf) o la [guía del proyecto final](../materiales/rubricas.pdf). Las [presentaciones de cada unidad](../unidades/index.html) se pueden proyectar, imprimir y recorrer con las flechas del teclado. Las fichas de sesión del [programa](../programa/index.html#sesiones) enlazan a su primera lámina.

Son diecisiete cuadernos de consulta. Si el obstáculo es elegir observaciones, empieza por el [17](#cuaderno17). Para comparar dos formas de medir cambio ve a [11](#cuaderno11) y [16](#cuaderno16). Si una idea parece prometedora, ensaya tu propio ejemplo antes de modificar una sola condición. Guarda el código útil para el artículo. No hay una secuencia que debas entregar.

## entorno | Ejecución local

**Para trabajar sin conexión**, [descarga el sitio completo](../materiales/curso-tda.zip), extrae todos los archivos y abre el archivo de inicio en la carpeta principal. Los laboratorios, láminas y apuntes funcionan sin conexión. Los enlaces a Colab, las referencias externas y los códigos QR requieren internet.

**Para ejecutar los cuadernos en tu computadora**, descarga y descomprime el [paquete de prácticas, datos y versiones](../materiales/laboratorios-tda.zip). Incluye los cuadernos sin salidas de ejecución, los tres conjuntos de datos y sus fichas. La primera instalación requiere conexión o copias locales de las dependencias. En la carpeta descomprimida con Python 3.12, para Linux o macOS puedes ejecutar lo siguiente.

~~~bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab
~~~

En Windows, desde PowerShell, utiliza el intérprete del entorno recién creado.

~~~powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m jupyter lab
~~~

En [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html), abre el archivo de la carpeta `cuadernos`. Conserva la carpeta `datos` contigua. En una copia aislada puedes colocar el CSV junto al cuaderno. Si falta el archivo, los cuadernos regionales intentan recuperarlo del sitio del curso y comprueban su huella antes de proceder.

**Si algo falla**, guarda el nombre del archivo, la primera celda que falla, la versión de Python, las de las dependencias y el mensaje de error sin datos privados. Reinicia el núcleo y ejecuta desde el inicio. Ante un archivo modificado, conserva la copia con tus cambios y compárala con una descarga nueva antes de cambiar las comprobaciones.

Manuales de consulta para [Ripser.py](https://ripser.scikit-tda.org/en/latest/), [Delaunay y alfa en GUDHI](https://gudhi.inria.fr/python/latest/delaunay_complex_user.html), [cúbicos en GUDHI](https://gudhi.inria.fr/python/latest/cubical_complex_ref.html) y [validación por grupos en scikit-learn](https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data). Identifica en cada función la unidad de la escala, el campo, la aridad de los datos y el tratamiento de infinitos.

## datos | Datos de Sonora y del golfo

Las copias conservan la consulta, la fecha, las variables, los cambios de formato y una huella de verificación. Las fuentes pueden actualizarse. Para repetir las cifras de clase, usa la versión distribuida con los cuadernos. En una investigación nueva registra tu propia extracción.

- **Golfo de California.** Fuente [USGS ComCat y redes contribuyentes](https://earthquake.usgs.gov/data/comcat/). Recorte rectangular de eventos de 2000 a 2024. El ejercicio explora selección y conectividad espacial.
- **Cabeceras de Sonora.** Fuente [INEGI, Catálogo Único de Claves Geoestadísticas](https://www.inegi.org.mx/servicios/catalogoUnico.html) y Censo de Población y Vivienda 2020. El curso unió tablas municipales y de localidad. Los indicadores son cálculos propios.
- **Temperatura cerca de Hermosillo.** Fuente [NASA POWER](https://power.larc.nasa.gov/docs/referencing/), proyecto de NASA Langley Research Center financiado por NASA Earth Science Division. Servicio POWER Daily API v2.10.6, consulta del 25 de diciembre de 2026. El curso convirtió a CSV las series diarias de 2010 a 2025 y calculó los promedios mensuales.

## articulos | Qué leer cuando una decisión se atasca

Elige una lectura que pueda cambiar tu juicio. Las siguientes son dos puertas de entrada. También puedes empezar con un antecedente de tu campo. Los textos se usan para investigar y conversar. No hay informes de lectura. Consulta [cómo se acompaña el proyecto](../evaluacion/index.html#seguimiento).

- **A, métodos.** En [Ripser, de Ulrich Bauer](https://arxiv.org/pdf/1908.02518#page=8), estudia la sección 3.2 y compara los algoritmos 1 y 2. ¿Por qué puede omitirse la reducción de ciertas columnas? Repite el cálculo del [cuaderno 03](#cuaderno03) con y sin esa optimización. Explica qué información conservaste y qué tendrías que hacer para reconstruir una base de ciclos. [Edición de la revista](https://doi.org/10.1007/s41468-021-00071-5).
- **B, aplicación.** En [A persistent homology model of street network connectivity](https://orca.cardiff.ac.uk/id/eprint/143791/4/tgis.12844.pdf), localiza cómo se incorpora la jerarquía de calles en el análisis. Contrasta el significado de conexión con el del laboratorio de cabeceras. Pide una comparación que podría cambiar la interpretación urbana. [Ficha editorial](https://doi.org/10.1111/tgis.12844).

Al discutir un resultado ten a mano la página exacta y considera cómo usarlo si otra persona cambia una hipótesis. Si utilizas una versión de autor o una prepublicación, identifica la versión que realmente leíste.

## lectura01 | 01 · Forma y observación

- Espinoza-Fierro, Gutiérrez-Moya y Hernández-Amador, [Sobre el análisis de la forma de los datos](https://cienciauanl.uanl.mx/ojs/index.php/revista/article/view/106). Lleva una pregunta en español sobre qué representa la forma y qué información exige la elección del complejo.
- Chazal y Michel, [introducción al TDA para ciencia de datos](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2021.667963/full). Localiza la conexión entre muestra finita, espacio subyacente y estabilidad. ¿Qué supuesto pondría en duda el sensor que omite una región?
- Sekuloski y Dimitrievska Ristovska, [caso de estudio con datos sismológicos](https://proceedings.ictinnovations.org/2023/paper/592/application-of-persistent-homology-in-tda--a-case-study-on-seismology-dataset). Como lectura de contraste, busca una decisión que habría que especificar antes de cambiar de catálogo.

## lectura02 | 02 · Construcciones geométricas

- Equipo de GUDHI, [manual del complejo de Delaunay](https://gudhi.inria.fr/python/latest/delaunay_complex_user.html). Localiza la regla de entrada para la filtración alfa y la unidad de las salidas. Reproduce un caso del [cuaderno 02](#cuaderno02) con coordenadas multiplicadas por tres.
- Bauer, Kerber, Roll y Rolle, [variantes del teorema del nervio](https://arxiv.org/abs/2203.03571). ¿Qué hace falta para comparar una familia de cubiertas a varias escalas? Identifica el papel de la naturalidad de los mapas.

## lectura03 | 03 · Homología y algoritmos

- Zomorodian y Carlsson, [Computing Persistent Homology](https://geometry.stanford.edu/lgl_2024/papers/zc-cph-05/zc-cph-05.pdf). Distingue la estructura algebraica del módulo y las operaciones usadas para calcular un código de barras.
- Bauer, [Ripser](https://arxiv.org/abs/1908.02518). Al pasar de la sección 3.2 al cálculo con cohomología, ¿qué cambia en el orden en que se recorren las dimensiones? Distingue el costo de enumerar símplices del costo de reducir columnas.

## lectura04 | 04 · Estabilidad e inferencia

- Chazal, de Silva y Oudot, [Persistence stability for geometric complexes](https://arxiv.org/abs/1207.3885). Explica el factor dos en la comparación de Rips bajo una perturbación de la nube.
- Fasy y colaboradores, [Confidence sets for persistence diagrams](https://arxiv.org/abs/1303.7117). Especifica el objeto poblacional y los supuestos de muestreo antes de interpretar una banda alrededor de la diagonal.
- Damrich, Berens y Kobak, [métodos espectrales para persistencia en alta dimensión](https://arxiv.org/abs/2311.03087). ¿Qué significa cambiar de distancia para recuperar una forma con ruido? Separa la ganancia empírica de una garantía bajo hipótesis.

## lectura05 | 05 · Dos parámetros, niveles e imágenes

- Blumberg y Lesnick, [Stability of 2-Parameter Persistent Homology](https://doi.org/10.1007/s10208-022-09576-6), publicado en volumen en 2024. Compara la bifiltración por grado con la del [laboratorio de densidad](../laboratorio/densidad/index.html). ¿Qué métrica, perturbación y normalización compara cada afirmación?
- [A Framework for Fast and Stable Representations of Multiparameter Persistent Homology Decompositions](https://proceedings.neurips.cc/paper_files/paper/2023/hash/702b67152ec4435795f681865b67999c-Abstract-Conference.html), NeurIPS 2023. Determina qué se representa antes de usar un vector en un modelo. Compara con la [documentación de multipers](https://davidlapous.github.io/multipers/) y explica qué deja sin responder una cuadrícula de dimensiones.

- Gualtieri, [notas de teoría de Morse](https://www.math.utoronto.ca/mgualt/Morse%20Theory/Notes1-4.pdf). Reconstruye los signos de la forma local en una silla y relaciónalos con el ejemplo del toro.
- Singh, Mémoli y Carlsson, [construcción original de Mapper](https://graphics.stanford.edu/courses/cs233-26-spring/ReferencedPapers/mapperPBG.pdf). Encuentra qué procedimientos de agrupamiento son decisiones del análisis.
- Carrière y Oudot, [estructura y estabilidad de Mapper unidimensional](https://arxiv.org/abs/1511.05823), y Carrière, Michel y Oudot, [selección de parámetros](https://arxiv.org/abs/1706.00204). ¿En qué condiciones sería legítimo aproximar un objeto de Reeb mediante la red?

## lectura06 | 06 · Representar y comparar

- Bubenik, [Statistical Topological Data Analysis using Persistence Landscapes](https://jmlr.org/papers/v16/bubenik15a.html). Deriva el área que aporta una barra. ¿Qué se requiere para tratar un promedio de panoramas como estimador?
- Adams y colaboradores, [Persistence Images](https://jmlr.org/papers/v18/16-337.html). Identifica una hipótesis sobre la función de peso y construye un caso donde la discretización sea problemática.
- Turkeš, Montúfar y Otter, [On the effectiveness of persistent homology](https://arxiv.org/abs/2206.10551). ¿Con qué controles se podría atribuir una mejora a información topológica?
- Brouwer, [grafo de Shrikhande](https://aeb.win.tue.nl/drg/graphs/Shrikhande.html). Comprueba la diferencia entre dos vecindades y los invariantes globales que sí coinciden.

## lectura07 | 07 · Tiempo y parámetros

- Perea y Harer, [ventanas deslizantes y persistencia](https://arxiv.org/abs/1307.6188). Determina cuándo una sinusoide muestreada produce una nube degenerada y qué añade usar más coordenadas.
- Cohen-Steiner, Edelsbrunner y Morozov, [Vines and Vineyards by Updating Persistence in Linear Time](https://graphics.stanford.edu/courses/cs233-21-spring/ReferencedPapers/Vines%20and%20Vineyards.pdf). ¿Qué actualiza el algoritmo al intercambiar símplices consecutivos? Contrasta con recalcular cada diagrama.
- Xian, Adams, Topaz y Ziegelmeier, [dinámica de datos que varían en el tiempo](https://www.aimsciences.org/article/doi/10.3934/fods.2021033). Compara la matriz de conteos con la información que conservan otros resúmenes. [Versión de autor](https://arxiv.org/abs/2010.05780).
- Carlsson y de Silva, [Zigzag Persistence](https://arxiv.org/abs/0812.0197), y Botnan y Lesnick, [persistencia multiparamétrica](https://arxiv.org/abs/2203.14289). Dibuja un caso con flechas invertidas y otro con un orden parcial genuino.
- Como alternativa aplicada para B, Strommen y colaboradores, [A topological perspective on weather regimes](https://link.springer.com/article/10.1007/s00382-022-06395-x). También está disponible la [versión de los autores](https://arxiv.org/abs/2104.03196). ¿Cuál es la unidad meteorológica de análisis? Explica qué cambiaría al observar solo una coordenada.

## lectura08 | 08 · Revisión y publicación

- Compara [CRediT](https://credit.niso.org/) con las reglas de autoría de una revista de tu dominio. ¿Qué contribución necesita reconocimiento y quién debe aprobar el envío?
- Examina la [guía para evaluar revistas](https://thinkchecksubmit.org/journals/) junto con [Master Journal List](https://mjl.clarivate.com/) o las [fuentes de Scopus](https://www.elsevier.com/products/scopus/content). Reconstruye la cobertura por ISSN y fecha de una candidata.
- Usa el [protocolo de revisión del curso](../proyecto/index.html#revision). ¿Qué afirmación queda respaldada por el comando que ejecutó tu colega? ¿Qué otra requeriría datos nuevos?

## frontera | Seminario de investigación 2025–2026

Elige una propuesta reciente y reconstruye el experimento más pequeño que podría contradecirla. Los textos enlazados en arXiv se tratan aquí como versiones de prepublicación. Comprueba si hay una versión editorial posterior antes de citarla.

- **ICML 2026.** Castilla Rieso, Peltier y Carre, [Position: Topological Machine Learning Cannot Progress without Experimental Standards](https://proceedings.mlr.press/v306/rieso26a.html). Es un artículo de posición. Elige un problema de comparación que señalan y modifica tu análisis para que otra persona pueda juzgar el costo de usar topología con y sin perturbaciones.
- **PMLR 2026.** Amarel y colaboradores, [On Predicting Material Fracture from Persistence Homology](https://proceedings.mlr.press/v321/amarel26a.html). En un estudio de fracturas simuladas, ¿qué información aporta el grado cero y qué cambiaría al calcular la persistencia por regiones? Separa el resultado de esas simulaciones de cualquier generalización a mediciones físicas.
- **ICML 2025.** Grande y Schaub, [Point-Level Topological Representation Learning on Point Clouds](https://proceedings.mlr.press/v267/grande25a.html). ¿Cómo llevar información global a una predicción por punto? Diseña una alternativa local con el mismo acceso a las etiquetas.
- **Abril de 2026.** Kudeshia y colaboradores, [A Persistent Homology Design Space for 3D Point Cloud Deep Learning](https://arxiv.org/abs/2604.04299). Identifica en qué paso se incorpora la topología. Propón una comparación que retire solo ese componente y conserve la capacidad del modelo.
- **Julio de 2026.** Pegoraro, Conforti y Carrière, [Building confidence regions for Reeb graphs using the interleaving distance](https://arxiv.org/abs/2607.08458). ¿Qué supuesto distingue el error de estimar una función del error de muestrear su dominio?
- **Diciembre de 2026.** Cho, Kim y Tak, [On the Value of Chromatic Information in Persistent Homology](https://arxiv.org/abs/2612.21693). ¿Qué información se perdería si se olvidaran los colores? Define cuándo el color está disponible y cuándo equivaldría a usar una etiqueta futura.
