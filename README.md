# Análisis Topológico de Datos · 2027-1

[![Portada del curso de Análisis Topológico de Datos](docs/assets/portada.png)](https://jfespinoza.github.io/mcd-tda-2027-1/)

**Maestría en Ciencia de Datos · Universidad de Sonora**

Profesor [Jesús Francisco Espinoza Fierro](https://jfespinoza.github.io/)

[Entrar al curso](https://jfespinoza.github.io/mcd-tda-2027-1/) · [Programa y calendario](https://jfespinoza.github.io/mcd-tda-2027-1/programa/) · [Laboratorio](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/) · [Proyecto](https://jfespinoza.github.io/mcd-tda-2027-1/proyecto/) · [Evaluación](https://jfespinoza.github.io/mcd-tda-2027-1/evaluacion/)

¿Qué revela la forma de los datos y qué depende de cómo los observamos? Empezamos con dos mecanismos que producen la misma distribución de registros. Solo se evalúa el proyecto individual terminado. Se presenta como un artículo de investigación aplicada con sustento verificable. La [clínica de proyectos](https://jfespinoza.github.io/mcd-tda-2027-1/clinica/) y las asesorías son espacios de trabajo sin calificación.

## Para comenzar

1. Explora [Un anillo, dos historias](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/observacion/). En pareja, elige una sola consulta al sensor.
2. Estudia la [unidad 01](https://jfespinoza.github.io/mcd-tda-2027-1/unidades/01/). En cada unidad encontrarás lecturas, simuladores, una presentación para el aula y preguntas con retroalimentación.
3. Si te resulta útil, guarda una copia de la [bitácora](https://jfespinoza.github.io/mcd-tda-2027-1/bitacora/). El archivo JSON permite continuar en otro dispositivo. Las entradas sin guardar se pierden al cerrar.
4. Usa los [cuadernos de Python](https://jfespinoza.github.io/mcd-tda-2027-1/recursos/) en Colab o en un entorno local. Puedes consultar a un asistente, auditar los ejemplos preparados o trabajar con otro estudiante según la actividad. Justifica y comprueba las decisiones que adoptes.

| Material | Descarga |
| --- | --- |
| Programa de 28 sesiones esenciales y cuatro fechas flexibles | [Programa](docs/materiales/programa.pdf) |
| Cuatro talleres independientes tras la entrega final | [Hojas para las ampliaciones](docs/materiales/talleres.pdf) |
| Ocho unidades, 44 temas y 32 preguntas para conversar | [Apuntes y problemas](docs/materiales/apuntes.pdf) |
| Prácticas para la mesa y criterios de evaluación | [Hojas de trabajo](docs/materiales/hojas.pdf) · [Guía del proyecto](docs/materiales/rubricas.pdf) |
| Diecisiete cuadernos, versiones y datos | [Prácticas](docs/materiales/laboratorios-tda.zip) |
| Protocolo, artículo en LaTeX y Markdown, revisión y réplica | [Expediente editable](docs/materiales/proyecto-tda.zip) |
| Sitio portátil con 24 laboratorios, láminas y materiales | [Curso sin conexión](docs/materiales/curso-tda.zip) |

Descomprime el curso portátil y abre `index.html`. Los simuladores se ejecutan en el dispositivo. Para trabajar sin conexión con Python hay que instalar el entorno previamente. Las referencias externas, los enlaces a Colab y los códigos QR requieren internet.

Este repositorio es público. Conserva en el canal académico acordado el proyecto final, la comunicación individual y los datos de acceso restringido. La aplicación no envía las entradas de la bitácora a un servidor ni incorpora servicios de analítica.

## Un recorrido por los experimentos

- [Seis minutos en común](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/agenda/). Dos agendas con los mismos tiempos por par admiten distintas oportunidades de trabajo conjunto.
- [Densidad y escala](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/densidad/). Una regla que alarga una barra puede dejar fuera la observación de mayor interés.
- [Panoramas medios](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/promedios/). Distingue el número de barras de la cantidad de sitios que necesitan atención.
- [Filtración de Vietoris–Rips](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/rips/). Edita las coordenadas y observa el complejo, los intervalos y el diagrama calculados sobre el campo de dos elementos.
- [El séptimo punto](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/hexagono/). Investiga una cavidad de grado dos en un complejo construido con puntos del plano.
- [Cabeceras de Sonora](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/cabeceras/). Compara un conteo por localidad con un porcentaje ponderado por población.
- [Intersecciones de discos](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/discos/). Contrasta el contacto por pares con la primera intersección común. Examina las cotas de un candidato numérico.
- [Persistencia en zigzag](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/zigzag/) y [bifiltraciones](https://jfespinoza.github.io/mcd-tda-2027-1/laboratorio/bifiltracion/). Encuentra mapas que distinguen dos historias con los mismos números de Betti.

Las rutinas de navegador privilegian el cálculo inspeccionable en ejemplos pequeños. Para trabajar a otra escala, los cuadernos muestran cómo contrastar resultados con GUDHI, Ripser y Persim.

## Editar y reproducir

GitHub Pages publica `docs/` desde la rama `main`. Se puede inspeccionar la edición construida sin compilar.

```bash
python3 -m http.server 8700 --directory docs --bind 127.0.0.1
```

Abre [la copia local](http://127.0.0.1:8700/). Los enlaces entre páginas y recursos del curso son relativos. La dirección canónica y los enlaces a Colab apuntan a la edición en línea.

| Cambio | Fuentes |
| --- | --- |
| Programa, contenidos y criterios | `fuentes/sesiones.py`, `fuentes/contenido/`, `fuentes/criterios.py` |
| Unidades, prácticas y lecturas | `fuentes/catalogo.py`, `fuentes/experimentos.py`, `fuentes/cuadernos/` |
| Interfaz y cálculo en el navegador | `fuentes/plantillas/`, `docs/assets/css/`, `docs/assets/js/` |
| Impresos y plantillas de artículo | `fuentes/impresos/`, `fuentes/proyecto/` |
| Conjuntos congelados y procedencia | `docs/datos/` y `fuentes/regionales.py` |

Edita los archivos fuente. Los HTML de `docs/`, los cuadernos de distribución, los PDF, los ZIP y los archivos `muestra.js`, `golfo.js`, `temperatura.js` y `cabeceras.js` son productos generados.

La edición se probó con Python 3.12, Node.js 24 y Chrome en Linux. Se requiere un navegador Chromium para las pruebas visuales y los impresos. La plantilla de artículo usa una distribución de TeX con pdfLaTeX, español, Latin Modern y los paquetes indicados en `fuentes/proyecto/articulo.tex`. Las versiones de las dependencias directas de Python se encuentran en los dos archivos `requirements`. La tipografía y KaTeX se distribuyen localmente.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
# Si no hay Chrome o Chromium en el sistema
python -m playwright install chromium
```

La variable `CHROME` permite indicar la ruta del ejecutable. Para regenerar la edición, desde la raíz del repositorio ejecuta en este orden

```bash
node fuentes/portada.cjs
python fuentes/cuadernos.py
python fuentes/construir.py
python fuentes/vista_previa.py
python fuentes/paquetes.py
python fuentes/imprimir.py
python fuentes/apuntes.py
python fuentes/portatil.py
```

## Verificación

```bash
node pruebas/agenda.cjs
node pruebas/promedios.cjs
node pruebas/algoritmos.cjs
node pruebas/representantes.cjs
node pruebas/discos.cjs
node pruebas/calendario.cjs
python pruebas/densidad.py
python pruebas/contraste.py
python pruebas/hexagono.py
python pruebas/mapas.py
python pruebas/sitio.py
python pruebas/navegador.py
python pruebas/interfaz.py
python pruebas/portatil.py
python pruebas/cuadernos.py --paquete -j 2
```

Los contrastes numéricos cubren casos de referencia, degeneraciones y ejemplos aleatorios con semilla fija. La enumeración de zigzags recorre los pares de grafos simples sobre cuatro vértices, dos grados y dos construcciones intermedias. La revisión del sitio comprueba enlaces locales y estructura de las descargas. El navegador recorre tamaños de 320 a 1440 píxeles. Para incluir en esa prueba un análisis automático de accesibilidad, define `AXE_JS` con la ruta local a `axe.min.js` de axe-core. El resultado requiere además revisión humana.

## Fuentes y créditos

La [biblioteca](https://jfespinoza.github.io/mcd-tda-2027-1/recursos/) enlaza las referencias por unidad y distingue los preprints. Las fichas del [catálogo sísmico](docs/datos/procedencia.txt), las [cabeceras municipales](docs/datos/cabeceras.txt) y la [temperatura diaria](docs/datos/temperatura.txt) documentan las fuentes, transformaciones y límites de uso. Los datos proceden de USGS y redes contribuyentes, INEGI y NASA POWER. Los ejemplos e interpretaciones del curso son responsabilidad de sus elaboradores.

Se utilizaron asistentes de IA para proponer y cuestionar actividades, preparar textos, programar simulaciones y diseñar pruebas. Los argumentos matemáticos, comprobaciones y fuentes están disponibles para su revisión. Las [licencias de terceros](docs/assets/licencias/) acompañan a KaTeX, Newsreader, DM Sans e IBM Plex Mono.
