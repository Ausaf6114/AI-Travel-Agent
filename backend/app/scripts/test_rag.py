from app.services.rag_service import (
    load_knowledge,
    search_knowledge
)


# Load knowledge into ChromaDB
result = load_knowledge()

print("\nKnowledge loaded:")
print(result)


# Test semantic search
query = "I want to visit a royal city with beautiful palaces and lakes"

results = search_knowledge(query)

print("\nSEARCH RESULTS:\n")

for document in results["documents"][0]:
    print(document)
    print("-" * 60)