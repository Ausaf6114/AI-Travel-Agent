from app.services.vector_store import search_knowledge
from app.services.llm_service import generate_llm_response


def generate_itinerary(
    destination: str,
    budget: int,
    days: int,
    interests: str | None = None,
    travel_style: str | None = None
):

    # -----------------------------
    # RAG: Retrieve travel knowledge
    # -----------------------------

    search_query = f"""
Travel information about {destination}.
Interests: {interests or "general travel"}.
Travel style: {travel_style or "general"}.
"""

    rag_results = search_knowledge(
        search_query,
        n_results=3
    )

    # -----------------------------
    # Extract retrieved documents
    # -----------------------------

    retrieved_documents = rag_results.get(
        "documents",
        [[]]
    )[0]

    # -----------------------------
    # RAG Debugging
    # -----------------------------

    print("\n===== RAG DEBUG =====")

    print("Search Query:")
    print(search_query)

    print("\nRetrieved Documents:")

    for index, document in enumerate(retrieved_documents):
        print(f"\n--- Result {index + 1} ---")
        print(document)

    print("\n=====================\n")

    # -----------------------------
    # Combine RAG context
    # -----------------------------

    travel_context = "\n\n".join(
        retrieved_documents
    )

    # -----------------------------
    # User prompt
    # -----------------------------

    prompt = f"""
Create a personalized travel itinerary.

Use the travel knowledge context below when relevant.
Do not blindly copy it. Use it as supporting information
while creating a practical itinerary.

==============================
TRAVEL KNOWLEDGE CONTEXT
==============================

{travel_context}

==============================
USER TRIP DETAILS
==============================

Destination: {destination}
Total Budget: ₹{budget}
Number of Days: {days}
Interests: {interests or "Not specified"}
Travel Style: {travel_style or "Not specified"}

==============================
TASK
==============================

Create a practical and realistic day-by-day itinerary.

For each day include:

- Morning activity
- Afternoon activity
- Evening activity
- Food recommendation

Also include:

- Estimated budget breakdown
- Important travel tips

Important instructions:

- Respect the user's budget.
- Match recommendations to travel style.
- Prioritize the user's interests.
- Avoid unrealistic schedules.
- Use retrieved travel knowledge when useful.
- Clearly structure the response using Markdown.

Keep the response useful, practical and personalized.
"""

    # -----------------------------
    # System prompt
    # -----------------------------

    system_prompt = """
You are an intelligent AI travel planning assistant.

You create realistic and personalized travel plans.

Use the provided travel context when relevant,
but also apply reasoning to create the best itinerary.

Always answer the user's travel planning request directly.
Do not act as a safety classifier.
"""

    # -----------------------------
    # Generate LLM response
    # -----------------------------

    return generate_llm_response(
        prompt=prompt,
        system_prompt=system_prompt
    )