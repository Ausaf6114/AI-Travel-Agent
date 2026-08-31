from app.rag.wikivoyage_service import (
    fetch_destination_data
)

from app.rag.vector_store import (
    store_destination
)


# =================================
# INGEST DESTINATION
# =================================

def ingest_destination(destination: str):

    print(
        "\n================================"
    )

    print(
        "DESTINATION INGESTION STARTED"
    )

    print(
        "================================"
    )


    # Step 1: Fetch destination data

    data = fetch_destination_data(
        destination
    )


    if not data:

        print(
            "\nFailed to fetch destination data."
        )

        return


    # Step 2: Extract content

    destination_name = data[
        "destination"
    ]

    content = data[
        "content"
    ]


    # Step 3: Store in ChromaDB

    store_destination(

        destination=destination_name,

        content=content

    )


    print(
        "\n================================"
    )

    print(
        "DESTINATION INGESTION COMPLETE"
    )

    print(
        "================================\n"
    )


# =================================
# TEST
# =================================

if __name__ == "__main__":

    ingest_destination(
        "Manali"
    )