"""
vault_manager.py
-----------------
This is the "backend" of the Code Snippet Vault.
It handles all the actual logic: saving, loading, searching,
and copying snippets. main.py calls these functions - it never
touches the data file directly.
"""

import json
import os
import platform
import subprocess
from datetime import datetime

DATA_FILE = "snippets.json"


def load_snippets():
    """Read all snippets from the JSON file. Returns an empty list if the file doesn't exist yet."""
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            # File exists but is empty or corrupted - start fresh
            return []


def save_all(snippets):
    """Write the full list of snippets back to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(snippets, file, indent=4)


def add_snippet(title, code, tags):
    """Create a new snippet and append it to the vault."""
    snippets = load_snippets()

    new_snippet = {
        "id": len(snippets) + 1,
        "title": title,
        "code": code,
        "tags": [tag.strip() for tag in tags.split(",") if tag.strip()],
        "date_created": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    snippets.append(new_snippet)
    save_all(snippets)
    return new_snippet


def search_snippets(query):
    """Return snippets where the query matches the title or any tag (case-insensitive)."""
    query = query.lower().strip()
    snippets = load_snippets()

    results = [
        snippet for snippet in snippets
        if query in snippet["title"].lower()
        or any(query in tag.lower() for tag in snippet["tags"])
    ]
    return results


def get_all_snippets():
    """Return every snippet currently saved."""
    return load_snippets()


def get_snippet_by_id(snippet_id):
    """Find a single snippet by its id."""
    snippets = load_snippets()
    for snippet in snippets:
        if snippet["id"] == snippet_id:
            return snippet
    return None


def copy_to_clipboard(text):
    """
    Copy text to the system clipboard without needing any extra
    installed packages - uses the OS's built-in clipboard tool.
    """
    system_name = platform.system()

    try:
        if system_name == "Windows":
            subprocess.run("clip", text=True, input=text, check=True)
        elif system_name == "Darwin":  # macOS
            subprocess.run("pbcopy", text=True, input=text, check=True)
        else:  # Linux
            subprocess.run(["xclip", "-selection", "clipboard"], text=True, input=text, check=True)
        return True
    except Exception:
        return False