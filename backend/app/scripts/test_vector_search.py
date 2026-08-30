from app.services.vector_store import search_travel_knowledge


query = "I want an adventurous trip in the mountains with trekking"

results = search_travel_knowledge(query)

print("\nSEARCH RESULTS:\n")

for document in results["documents"][0]:
    print(document)
    print("-" * 50)