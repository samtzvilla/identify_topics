'''
Para usar KMeans en lugar de NMF, se reemplaza el modelo NMF por KMeans, y en lugar de acceder a componentes temáticos, accederemos a los clusters generados.

Explicación de cambios:

1.- Cambio de modelo: Se usa KMeans en lugar de NMF.
2.- Extracción de palabras representativas: En lugar de nmf_model.components_, se utiliza kmeans_model.cluster_centers_ para obtener las palabras más representativas de cada cluster.
3.- Muestra de resultados: Se muestran las palabras de cada cluster sin los valores numéricos de probabilidad, solo la palabra.

Con este enfoque, KMeans agrupa palabras similares en clusters, mostrando los términos que caracterizan cada grupo.
'''

import re
import os
import string
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from nltk.tokenize import word_tokenize
import nltk
nltk.download('punkt_tab')

# Función para cargar stopwords desde un archivo
def cargar_stopwords(archivo_stopwords):
  stopwords_personalizadas = set()
  with open(archivo_stopwords, 'r', encoding='utf-8') as f:
    for linea in f:
      palabra = linea.split(':')[0].strip().lower()
      stopwords_personalizadas.add(palabra)
  return list(stopwords_personalizadas)  # Convertimos el conjunto a una lista

# Función para cargar y preprocesar el corpus desde una carpeta con archivos .txt
def cargar_corpus(carpeta, stopwords):
  corpus = []
  for archivo in os.listdir(carpeta):
    if archivo.endswith('.txt'):
      ruta = os.path.join(carpeta, archivo)
      print(f"Leyendo archivo: {archivo}")

      with open(ruta, 'r', encoding='utf-8') as f:
        texto = f.read().lower()  # Convertir a minúsculas
        texto = re.sub(r'\d+', '', texto)  # Eliminar números
        texto = re.sub(f"[{string.punctuation}«»”“•‘’¿?¡●ʻ–©…—]", " ", texto)  # Eliminar puntuación

        palabras = word_tokenize(texto)
        palabras = [palabra for palabra in palabras if palabra not in stopwords]
        corpus.append(" ".join(palabras))
  return corpus

# Función para selección automática del número óptimo de clusters usando Silhouette Score
def seleccionar_num_clusters(X, min_k=2, max_k=10):
  silhouette_scores = []
  posibles_k = range(min_k, max_k + 1)
  for k in posibles_k:
    kmeans = KMeans(n_clusters=k, random_state=0)
    labels = kmeans.fit_predict(X)
    score = silhouette_score(X, labels)
    silhouette_scores.append(score)
  # Opcional: mostrar la gráfica del Silhouette Score
  plt.plot(posibles_k, silhouette_scores, marker='o')
  plt.xlabel('Número de clusters (k)')
  plt.ylabel('Silhouette Score')
  plt.title('Selección automática de clusters')
  plt.show()
  # Selecciona el k con mayor Silhouette Score
  mejor_k = posibles_k[silhouette_scores.index(max(silhouette_scores))]
  print(f"Mejor número de clusters según Silhouette Score: {mejor_k}")
  return mejor_k

# Función para sugerencia de etiqueta de tópico
def sugerencia_etiqueta(palabras_representativas, n=2):
  '''
  Se toman las n palabras más representativas para formar una sugerencia
  de etiqueta.
  '''
  etiqueta = "-".join(palabras_representativas[:n])
  del palabras_representativas[:n]
  return etiqueta

# Cargar las stopwords
archivo_stopwords = 'stopwords/Español_stopwords.txt'
stopwords_personalizadas = cargar_stopwords(archivo_stopwords)

# Cargar el corpus desde la carpeta
carpeta_corpus = "corpus2/"
corpus = cargar_corpus(carpeta_corpus, stopwords_personalizadas)

# Convertir el corpus a una representación TF-IDF
# e.g. max_df=0.5 elimina palabras que aparecen en más del 50% de los documentos
# e.g. min_df=2 elimina palabras que aparecen en solo 1 documento

# En corpus pequeños, valores altos de min_df pueden eliminar demasiadas palabras útiles.
# En corpus grandes, puedes usar valores más altos para ambos parámetros para filtrar mejor palabras poco informativas o demasiado raras.
vectorizer = TfidfVectorizer(max_df=0.45, min_df=1, stop_words=stopwords_personalizadas)
X = vectorizer.fit_transform(corpus)

# Entrenar el modelo KMeans
num_clusters = seleccionar_num_clusters(X, 2, len(os.listdir(carpeta_corpus)) - 1) # Número máximo de clusters igual al número total de docuemntos menos uno
kmeans_model = KMeans(n_clusters=num_clusters, random_state=0)
kmeans_model.fit(X)

# Mostrar los tópicos y palabras más representativas
print("Tópicos detectados y palabras más representativas:")
feature_names = vectorizer.get_feature_names_out()
for cluster_idx in range(num_clusters):
  # Obtener los índices de los términos más cercanos al centroide del cluster
  centroide = kmeans_model.cluster_centers_[cluster_idx]
  palabras_representativas = [feature_names[i] for i in centroide.argsort()[:-11:-1]]
  # Se obtiene una sugerencia de etiqueta
  etiqueta = sugerencia_etiqueta(palabras_representativas)
  print(f"\nTópico {cluster_idx + 1} {etiqueta}: {' '.join(palabras_representativas)}")