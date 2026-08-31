from app.rag.vector_store import search_destination


query = "I want an adventurous trip in the mountains with trekking"


results = search_destination(
    query=query,
    destination="Manali",
    n_results=5
)


print("\n===== SEARCH RESULTS =====\n")


for index, document in enumerate(results):

    print(f"--- RESULT {index + 1} ---\n")

    print(document)

    print("\n" + "-" * 50 + "\n")