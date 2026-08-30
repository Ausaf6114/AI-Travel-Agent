import os
import chromadb
from sentence_transformers import SentenceTransformer


# Get the current directory of this file
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

# Path to our knowledge files
KNOWLEDGE_DIR = os.path.join(
    BASE_DIR,
    "knowledge"
)

# Path where ChromaDB will save vector data
CHROMA_DIR = os.path.join(
    os.path.dirname(BASE_DIR),
    "chroma_db"
)


# Load embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# Create persistent ChromaDB client
client = chromadb.PersistentClient(
    path=CHROMA_DIR
)


# Create or access our collection
collection = client.get_or_create_collection(
    name="travel_knowledge"
)


def chunk_text(text, chunk_size=500):
    """
    Split text into smaller chunks.
    """

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


def load_knowledge():
    """
    Read all knowledge files and store them in ChromaDB.
    """

    documents = []
    ids = []
    metadatas = []

    for filename in os.listdir(KNOWLEDGE_DIR):

        if filename.endswith(".txt"):

            file_path = os.path.join(
                KNOWLEDGE_DIR,
                filename
            )

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                text = file.read()

            chunks = chunk_text(text)

            for index, chunk in enumerate(chunks):

                documents.append(chunk)

                ids.append(
                    f"{filename}_{index}"
                )

                metadatas.append(
                    {
                        "source": filename
                    }
                )

    embeddings = embedding_model.encode(
        documents
    ).tolist()

    collection.upsert(
        documents=documents,
        embeddings=embeddings,
        ids=ids,
        metadatas=metadatas
    )

    return {
        "documents_loaded": len(documents)
    }


def search_knowledge(query, n_results=3):
    """
    Search our travel knowledge using semantic similarity.
    """

    query_embedding = embedding_model.encode(
        query
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    return results