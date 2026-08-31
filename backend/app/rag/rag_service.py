# =================================
# RAG SERVICE
# =================================

from app.rag.vector_store import search_destination


def get_destination_context(
    query: str,
    destination: str,
    n_results: int = 5
):
    """
    Retrieve relevant destination knowledge
    from the vector database.

    Flow:

    User Query
        ↓
    Semantic Search
        ↓
    ChromaDB
        ↓
    Relevant Knowledge Chunks
        ↓
    Combined Context
    """

    print("\n===== RAG SERVICE STARTED =====")

    print("Destination:", destination)
    print("Query:", query)


    # Search vector database

    results = search_destination(

        query=query,

        destination=destination,

        n_results=n_results
    )


    # Combine retrieved chunks

    context_chunks = []


    for document in results:

        context_chunks.append(document)


    context = "\n\n".join(
        context_chunks
    )


    print(
        "Context Chunks Retrieved:",
        len(context_chunks)
    )

    print(
        "===== RAG SERVICE COMPLETE =====\n"
    )


    return context