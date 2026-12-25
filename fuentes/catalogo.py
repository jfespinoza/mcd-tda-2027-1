"""Índice editorial del curso y referencias entre recursos."""
from types import SimpleNamespace as NS

NAV = [
    ("programa","Programa"),("unidades","Unidades"),("laboratorio","Laboratorio"),
    ("proyecto","Proyecto"),("evaluacion","Evaluación"),("recursos","Recursos"),
]
UNITS = [
    NS(id="01", title="La forma de una muestra", question="¿Cómo distinguir un vacío real de uno causado por el muestreo?", first=1, last=3,
       labs=["observacion","pasillos","golfo","cabeceras"], notebooks=["01","13"], topic="Observación, distancia y componentes"),
    NS(id="02", title="Complejos y filtraciones", question="¿En qué momento tres aristas delimitan una cara?", first=4, last=6,
       labs=["agenda","rips","cech","discos"], notebooks=["02","15"], topic="Vietoris–Rips, Čech y alfa"),
    NS(id="03", title="Homología persistente", question="¿Cuándo nace un ciclo y qué significa que muera?", first=7, last=10,
       labs=["reduccion","rips","hexagono"], notebooks=["03","04"], topic="Cadenas, fronteras, barras y diagramas"),
    NS(id="04", title="Estabilidad, incertidumbre y costo", question="¿Cuánto puede cambiar el diagrama y cuánto cuesta averiguarlo?", first=11, last=14,
       labs=["estabilidad","costo","golfo"], notebooks=["05","06"], topic="Distancias, controles y aproximaciones"),
    NS(id="05", title="Filtros, imágenes y redes", question="¿Qué desaparece al seleccionar observaciones o cambiar una resolución?", first=15, last=17,
       labs=["densidad","reeb","cubico","mapper"], notebooks=["07","17"], topic="Densidad, bifiltraciones, complejos cúbicos y Mapper"),
    NS(id="06", title="Del diagrama al modelo", question="¿Cuándo ayuda una representación topológica a predecir?", first=18, last=20,
       labs=["panoramas","promedios","redes","estabilidad"], notebooks=["08","09"], topic="Panoramas, imágenes de persistencia y validación"),
    NS(id="07", title="Topología en el tiempo", question="¿Sigues al mismo ciclo o a otro con una historia parecida?", first=21, last=23,
       labs=["retardos","vineyards","temperatura","zigzag","bifiltracion"], notebooks=["10","11","14","16"], topic="Retardos, vineyards, CROCKER y zigzag"),
    NS(id="08", title="El artículo y sus lectores", question="¿Qué afirmación resistió el intento de refutación de otra persona?", first=24, last=28,
       labs=["golfo","observacion"], notebooks=["12"], topic="Reproducción, revisión y comunicación científica"),
]
for u in UNITS:
    u.range=f"{u.first:02}–{u.last:02}"

LABS = dict((k,NS(slug=k,title=t,question=q,unit=u)) for k,t,q,u in [
    ("observacion","Un anillo, dos historias","Decide dónde medir cuando dos explicaciones producen exactamente la misma muestra.","01"),
    ("rips","Filtración de Vietoris–Rips","Mueve puntos, añade caras y sigue una clase en el código de barras y el diagrama.","02"),
    ("cech","Tres discos y un triángulo","Distingue intersecciones por pares de una intersección común.","02"),
    ("reduccion","Reducir la matriz de frontera","Suma columnas sobre el campo de dos elementos y localiza cada pareja.","03"),
    ("hexagono","El séptimo punto","Busca nubes distintas con las mismas barras en dos dimensiones homológicas.","03"),
    ("estabilidad","Distancia de cuello de botella","Mueve un punto y averigua cuándo conviene enviarlo a la diagonal.","04"),
    ("costo","El precio de una escala","Estima cuántos símplices exige cada dimensión antes de reservar memoria.","04"),
    ("reeb","Secciones de un toro","Corta un toro por niveles y recorre las ramas de su gráfica de Reeb.","05"),
    ("cubico","Del píxel al agujero","Pinta una imagen y explora los subniveles de una filtración cúbica.","05"),
    ("mapper","Construir Mapper","Cambia la lente, la cubierta y el agrupamiento para reconstruir la red.","05"),
    ("panoramas","Panoramas de persistencia","Modifica intervalos para ver cómo se ordenan las funciones triangulares.","06"),
    ("redes","Dos redes, los mismos resúmenes","Distingue dos grafos con los mismos grados, espectro de adyacencia y distancias por pares sin etiquetas.","06"),
    ("retardos","La geometría de una señal","Desplaza el retardo y observa cómo una oscilación puede perder su ciclo.","07"),
    ("vineyards","Cruces en un vineyard","Compara dos trayectorias etiquetadas que producen los mismos diagramas.","07"),
    ("golfo","Sismicidad del golfo de California","Compara la conectividad de 158 epicentros al cambiar el criterio de selección.","01"),
    ("cabeceras","¿Qué localidades quedan aisladas?","Compara el porcentaje de cabeceras sin vecinas con el de habitantes registrados en ellas.","01"),
    ("temperatura","El ciclo anual en Hermosillo","Explora el efecto del retardo y de retirar la media estacional de una serie de temperatura.","07"),
    ("discos","Discos de radios distintos","¿Por qué factor hay que multiplicar los radios para cubrir un mismo punto con los tres discos?","02"),
    ("pasillos","Una puerta cambia la distancia","Decide qué preguntar si dos edificios tienen las mismas barras y diferentes rutas de acceso.","01"),
    ("zigzag","Persistencia en zigzag","Construye dos complejos y su unión. Distingue una clase común de dos clases que se reemplazan.","07"),
    ("agenda","Seis minutos en común","Dos agendas conceden el mismo tiempo a cada tarea y a cada par. ¿Qué se pierde si solo conservas el grafo?","02"),
    ("densidad","¿Qué observación descartarías?","Contrasta la escala y la densidad en un octágono. ¿Qué ocurre cuando el registro dudoso se repite?","05"),
    ("promedios","¿A quién representa la media?","Reparte las mismas barras entre seis unidades. Un panorama medio idéntico puede ocultar distribuciones distintas.","06"),
    ("bifiltracion","Dos maneras de recorrer una bifiltración","Sigue una ruta en la cuadrícula y busca el mapa que distingue dos historias con idénticos conteos.","07"),
])
BOOKS = dict((f"{i:02}",NS(id=f"{i:02}",title=t,slug=s,file=f"{i:02}-{s}.ipynb",unit=u)) for i,(s,t,u) in enumerate([
    ("muestreo","Muestreo, métricas y componentes","01"),
    ("complejos","Rips, Čech y alfa a la misma escala","02"),
    ("reduccion","Reducción de frontera desde cero","03"),
    ("intervalos","Barras, diagramas y números de Betti","03"),
    ("estabilidad","Estabilidad y costo de la aproximación","04"),
    ("golfo","Un control geométrico con el catálogo del golfo","04"),
    ("imagenes","Subniveles en imágenes y Mapper","05"),
    ("panoramas","Panoramas, curvas, entropía e imágenes","06"),
    ("validacion","Fuga de información y comparación por grupos","06"),
    ("retardos","Retardos y controles temporales","07"),
    ("vineyards","Vineyards y matrices CROCKER","07"),
    ("replica","Auditoría de una figura y su afirmación","08"),
    ("cabeceras","Cabeceras de Sonora y ponderación por población","01"),
    ("temperatura","Temperatura, estacionalidad y retardos en Hermosillo","07"),
    ("discos","Cómo certificar una intersección de discos","02"),
    ("mapas","Zigzag, mapas y cortes de una bifiltración","07"),
    ("densidad","Una decisión de filtrado y su contraejemplo","05"),
],1))
