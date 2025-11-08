IDENTIFICAR TÓPICOS EN DOCUMENTOS EN LENGUA INDÍGENA PURÉPECHA

By:
Artemisa Cortés Jacobo (1825812h@umich.mx)
Juan Diego Torres Cornelio (2134668e@umich.mx)
Samuel Ismael Martinez Villa (1578636g@umich.mx)
Miguel Angel Garcia Trillo (miguel.garcia@umich.mx)

Universidad Michoacana de San Nicolás de Hidalgo
Facultad de Ingeniería Eléctrica

Corpus, Lingüística y Aplicaciones del PLN
Palabras clave: tópicos – corpus – Purépecha – clustering

1. Introducción
Las lenguas indígenas constituyen una parte fundamental de nuestra identidad nacional,
a pesar de ello, ante su amenazante desaparición es de suma importancia promover su
preservación y práctica en el contexto actual.
Existen alrededor de un millón de personas monolingües dentro del territorio nacional
que hacen uso solamente de su lengua nativa (indígena). Debido a la poca cantidad de
herramientas para el sector antes mencionado, su participación social podría verse limitada.
¿Cómo podemos contribuir con este objetivo? Nuestro equipo ha decidido diseñar un
programa capaz de detectar tópicos en documentos en lengua purépecha para identificar
contenido general y crucial.

2. Desarrollo
El dataset que utilizamos en nuestro proyecto está compuesto por un conjunto de documentos
con temáticas variadas, los cuales analizamos para asignarles de forma automática una
etiqueta mediante técnicas de inteligencia; lo que puede ser útil para organizarlos en
directorios específicos, proporcionar datos estadísticos referente a los tópicos en tendencia, 
e incluso contribuir a la mejora de coincidencias en motores de búsqueda.
Para realizar dicho análisis, primeramente realizamos la vectorización del texto
previamente ingresado utilizando la medida TF-IDF. Esta técnica nos permite expresar cuán
relevante es una palabra dentro de un documento, atenuando la influencia de términos con una
frecuencia alta que no proporciona mucha información en un contexto dado.
Una vez que el corpus fue vectorizado, el algoritmo K-means de clustering para
agrupar palabras similares en clusters que representan cada uno de los tópicos. Para
determinar el número adecuado de clusters de forma automática se implementó el método
Silhouette el cual evalúa la calidad del número de clusters propuestos a partir de la
pertenencia de los datos respecto a los grupos definidos y entregando un puntaje.
Para finalizar, mostramos una sugerencia de etiqueta para los tópicos identificados a
partir de las listas de palabras más representativas de cada cluster, que también son mostradas
como parte de la salida del programa.

3. Conclusiones
En conclusión, este proyecto se presenta como una herramienta con uso potencial en el ámbito
de procesamiento de lenguas indígenas, que puede ser utilizada para el entrenamiento de
diversos modelos de lenguaje. A través del uso de diferentes técnicas (TF-IDF, K-means y
Silhouette) realizamos un programa capaz de otorgarnos un panorama general del contenido
tratado en un conjunto de documentos, a partir del análisis de una lista de palabras
representativas que pertenecen a tópicos bien definidos. Este trabajo puede ser la base para
futuros proyectos de procesamiento de lenguaje natural para lenguas indígenas.
