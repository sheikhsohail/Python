"""Topic 24: Your own modules and packages"""

import importlib
from pathlib import Path

# Any .py file is a module. This creates one so that we can import it.
Path("my_tools.py").write_text(
    "def shout(text):\n    return text.upper() + '!'\n", encoding="utf-8"
)
importlib.invalidate_caches()

import my_tools

print(my_tools.shout("it works"))

# A package is a folder of modules, usually with an __init__.py file.
#
# Run these in a terminal, not inside Python:
#   python -m venv .venv               create a virtual environment
#   source .venv/bin/activate          activate (macOS, Linux)
#   .venv\Scripts\activate             activate (Windows)
#   pip install requests               install a package
#   pip freeze > requirements.txt      save the package list

# PRACTICE
# 1. Add a whisper() function to my_tools and use it.
#    (Remove the write_text lines first, or they overwrite your change.)
# 2. Make a folder called shapes with two modules and import them.
