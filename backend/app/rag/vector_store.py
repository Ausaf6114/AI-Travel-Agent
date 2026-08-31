import chromadb
from chromadb.utils.embedding_functions import (
    SentenceTransformerEmbeddingFunction
)


# =================================
# CHROMADB CONFIGURATION
# =================================

CHROMA_DB_PATH = "chroma_db"

COLLECTION_NAME = "travel_knowledge"


# =================================
# EMBEDDING MODEL
# =================================

embedding_function = (
    SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )
)


# =================================
# CHROMADB CLIENT
# =================================

client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH
)


# =================================
# COLLECTION
# =================================

collection = client.get_or_create_collection(

    name=COLLECTION_NAME,

    embedding_function=embedding_function
)


# =================================
# TEXT CHUNKING
# =================================

def chunk_text(
    text: str,
    chunk_size: int = 800,
    overlap: int = 150
):

    """
    Split large text into smaller overlapping chunks.
    """

    chunks = []

    start = 0

    text_length = len(text)


    while start < text_length:

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(
            chunk.strip()
        )

        start += (
            chunk_size - overlap
        )


    return chunks


# =================================
# STORE DOCUMENTS
# =================================

def store_destination(

    destination: str,

    content: str

):

    """
    Split destination content into chunks
    and store them in ChromaDB.
    """

    print(
        "\n===== VECTOR STORE STARTED ====="
    )


    # Split content

    chunks = chunk_text(
        content
    )


    print(
        "Destination:",
        destination
    )

    print(
        "Chunks Created:",
        len(chunks)
    )


    # Create IDs

    ids = [

        f"{destination.lower()}_{index}"

        for index in range(
            len(chunks)
        )

    ]


    # Metadata

    metadatas = [

        {
            "destination": destination
        }

        for _ in chunks

    ]


    # Store in ChromaDB

    collection.upsert(

        documents=chunks,

        ids=ids,

        metadatas=metadatas

    )


    print(
        "Stored Successfully."
    )

    print(
        "===== VECTOR STORE COMPLETE =====\n"
    )


# =================================
# SEARCH VECTOR DATABASE
# =================================

def search_destination(

    query: str,

    destination: str | None = None,

    n_results: int = 5

):

    """
    Perform semantic search on
    stored travel knowledge.
    """


    print(
        "\n===== VECTOR SEARCH STARTED ====="
    )

    print(
        "Query:",
        query
    )


    where_filter = None


    # Filter by destination

    if destination:

        where_filter = {

            "destination": destination

        }


    results = collection.query(

        query_texts=[query],

        n_results=n_results,

        where=where_filter

    )


    documents = (

        results
        .get("documents", [[]])[0]
    )


    print(
        "Results Found:",
        len(documents)
    )


    print(
        "===== VECTOR SEARCH COMPLETE =====\n"
    )


    return documents