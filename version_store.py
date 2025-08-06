import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction

client = chromadb.Client()
collection = client.get_or_create_collection("chapters")

def save_version(title, version_num, text, reward):
    doc_id = f"{title}_v{version_num}"
    collection.add(
        documents=[text],
        metadatas=[{"version": version_num, "reward": reward}],
        ids=[doc_id]
    )

def search_versions(query):
    return collection.query(query_texts=[query], n_results=3)
