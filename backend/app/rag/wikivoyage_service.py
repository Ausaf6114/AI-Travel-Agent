import requests
import re


# =================================
# WIKIVOYAGE CONFIG
# =================================

WIKIVOYAGE_API_URL = (
    "https://en.wikivoyage.org/w/api.php"
)


HEADERS = {
    "User-Agent": (
        "AI-Travel-Agent/1.0 "
        "(Educational Travel Planning Project)"
    ),
    "Accept": "application/json"
}


# =================================
# CLEAN TEXT
# =================================

def clean_text(text: str):

    """
    Clean destination content before
    sending it to the RAG pipeline.
    """

    if not text:
        return ""

    # Remove templates
    text = re.sub(
        r"\{\{.*?\}\}",
        "",
        text,
        flags=re.DOTALL
    )

    # Remove HTML tags
    text = re.sub(
        r"<.*?>",
        "",
        text
    )

    # Remove multiple blank lines
    text = re.sub(
        r"\n\s*\n+",
        "\n\n",
        text
    )

    # Remove excessive spaces
    text = re.sub(
        r"[ \t]+",
        " ",
        text
    )

    return text.strip()


# =================================
# FETCH DESTINATION DATA
# =================================

def fetch_destination_data(destination: str):

    """
    Fetch destination information
    from Wikivoyage.
    """

    print(
        "\n===== WIKIVOYAGE FETCH STARTED ====="
    )

    print(
        "Destination:",
        destination
    )


    params = {

        "action": "query",

        "prop": "extracts",

        "explaintext": "1",

        "titles": destination,

        "format": "json",

        "redirects": "1"

    }


    try:

        response = requests.get(

            WIKIVOYAGE_API_URL,

            params=params,

            headers=HEADERS,

            timeout=20

        )


        print(
            "Status Code:",
            response.status_code
        )


        response.raise_for_status()


        data = response.json()


        pages = (
            data
            .get("query", {})
            .get("pages", {})
        )


        if not pages:

            print(
                "No pages returned."
            )

            return None


        page = list(
            pages.values()
        )[0]


        # =================================
        # CHECK IF PAGE EXISTS
        # =================================

        if "missing" in page:

            print(
                "Destination not found."
            )

            return None


        title = page.get(
            "title",
            destination
        )


        extract = page.get(
            "extract",
            ""
        )


        cleaned_content = clean_text(
            extract
        )


        if not cleaned_content:

            print(
                "No content found."
            )

            return None


        print(
            "Destination Found:",
            title
        )

        print(
            "Content Length:",
            len(cleaned_content)
        )

        print(
            "===== WIKIVOYAGE FETCH COMPLETE =====\n"
        )


        return {

            "destination": title,

            "content": cleaned_content

        }


    except requests.exceptions.RequestException as error:

        print(
            "\n===== WIKIVOYAGE REQUEST ERROR ====="
        )

        print(error)

        return None


    except Exception as error:

        print(
            "\n===== WIKIVOYAGE ERROR ====="
        )

        print(error)

        return None


# =================================
# TEST
# =================================

if __name__ == "__main__":

    result = fetch_destination_data(
        "Manali"
    )


    print(
        "\n===== RESULT =====\n"
    )


    if result:

        print(
            "Destination:",
            result["destination"]
        )

        print()

        print(
            "Content Preview:\n"
        )

        print(
            result["content"][:3000]
        )

    else:

        print(
            "No data found."
        )