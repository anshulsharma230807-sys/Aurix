import webbrowser
from urllib.parse import quote_plus


# ============================================================
# GOOGLE SEARCH
# ============================================================

def google_search(query):
    """
    Search Google for the given query.
    """

    if not query:
        return None

    query = str(query).strip()

    if not query:
        return None

    url = (
        "https://www.google.com/search?q="
        + quote_plus(query)
    )

    webbrowser.open(url)

    return url


# ============================================================
# CREATE URL
# ============================================================

def create_url(text):
    """
    Convert text into a website URL or Google search URL.
    """

    if not text:
        return "https://www.google.com"

    text = str(text).strip()

    if not text:
        return "https://www.google.com"

    # Already a URL
    if (
        text.startswith("http://")
        or text.startswith("https://")
    ):
        return text

    # Website address
    if "." in text and " " not in text:

        return "https://" + text

    # Otherwise Google search
    return (
        "https://www.google.com/search?q="
        + quote_plus(text)
    )


# ============================================================
# SEARCH COMMAND
# ============================================================

def search_command(command, query=None):
    """
    Handle search commands from AURIX.

    Accepts both:

        search_command("search Java")

    and:

        search_command("search", "Java")
    """

    # --------------------------------------------------------
    # If two arguments are supplied
    # --------------------------------------------------------

    if query is not None:

        search_text = str(query).strip()

    else:

        search_text = str(command).strip()

    if not search_text:

        return None

    # --------------------------------------------------------
    # Remove "search" from the beginning
    # --------------------------------------------------------

    if search_text.lower().startswith("search "):

        search_text = search_text[
            len("search "):
        ].strip()

    # --------------------------------------------------------
    # Remove "open" if used by the brain
    # --------------------------------------------------------

    if search_text.lower().startswith("open "):

        search_text = search_text[
            len("open "):
        ].strip()

    if not search_text:

        return None

    # --------------------------------------------------------
    # Search Google
    # --------------------------------------------------------

    return google_search(
        search_text
    )


# ============================================================
# DIRECT TEST
# ============================================================

if __name__ == "__main__":

    print(
        search_command(
            "search Java tutorials"
        )
    )