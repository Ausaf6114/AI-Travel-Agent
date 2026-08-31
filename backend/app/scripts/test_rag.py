from app.rag.rag_service import (
    get_destination_context
)


query = (
    "What adventurous activities and trekking "
    "options are available?"
)


destination = "Manali"


context = get_destination_context(

    query=query,

    destination=destination,

    n_results=5
)


print("\n===== FINAL RAG CONTEXT =====\n")

print(context)