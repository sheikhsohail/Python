"""Topic 28: Getting data from a web API (needs internet)"""

import json
from urllib.error import URLError
from urllib.request import Request, urlopen

# A free test API that returns sample data
URL = "https://jsonplaceholder.typicode.com/todos/1"


def fetch(url):
    request = Request(url, headers={"User-Agent": "python-lesson"})
    with urlopen(request, timeout=10) as response:
        return json.load(response)


try:
    data = fetch(URL)
    print("Title:", data["title"])
    print("Completed:", data["completed"])
except (URLError, TimeoutError) as error:
    print("Could not reach the API:", error)

# PRACTICE
# 1. Change the URL to .../todos/2 and print the result.
# 2. Fetch .../users and print every user's name.
