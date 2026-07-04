import sys
sys.stdout.reconfigure(encoding='utf-8')

from langchain_text_splitters import RecursiveCharacterTextSplitter

# Simulamos contenido extraído de un PDF o una DB enterprise
contenido_data = """
El Bootcamp de Data Engineering inicia el 27 de abril.
Las clases son lunes y miércoles a las 7:00 PM hora Perú.
El stack incluye Databricks, dbt, Airflow y sistemas RAG con LangChain.
El proyecto final consiste en un portafolio profesional para LATAM.
"""

# Configuramos el segmentador (Crucial para no exceder el límite de tokens de la IA)
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,     # Tamaño de cada pedazo
    chunk_overlap=20    # Traslape para no perder contexto entre pedazos
)

chunks = text_splitter.split_text(contenido_data)

print("Proceso completado.")
print(f"Tu información se dividió en {len(chunks)} fragmentos listos para la Vector DB.")
for i, chunk in enumerate(chunks):
    print(f"Fragmento {i+1}: {chunk}")