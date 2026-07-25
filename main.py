"""
main.py
--------
This is the "frontend" of the Code Snippet Vault - a simple
terminal menu. It only handles user interaction (showing menus,
taking input, printing results). All the real logic lives in
vault_manager.py.
"""

import vault_manager as vm


def show_menu():
    print("\n===== CODE SNIPPET VAULT =====")
    print("1. Add a snippet")
    print("2. Search snippets")
    print("3. View all snippets")
    print("4. Copy a snippet to clipboard")
    print("5. Exit")


def print_snippet(snippet):
    print("-" * 40)
    print(f"ID: {snippet['id']}")
    print(f"Title: {snippet['title']}")
    print(f"Tags: {', '.join(snippet['tags'])}")
    print(f"Date: {snippet['date_created']}")
    print("Code:")
    print(snippet["code"])
    print("-" * 40)


def handle_add():
    print("\n--- Add a New Snippet ---")
    title = input("Title: ")
    print("Paste your code below. Type 'END' on a new line when finished:")

    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    code = "\n".join(lines)

    tags = input("Tags (comma-separated, e.g. Java, Arrays): ")

    vm.add_snippet(title, code, tags)
    print("\nSnippet saved successfully!")


def handle_search():
    query = input("\nEnter a keyword or tag to search: ")
    results = vm.search_snippets(query)

    if not results:
        print("No matching snippets found.")
        return

    print(f"\nFound {len(results)} matching snippet(s):")
    for snippet in results:
        print_snippet(snippet)


def handle_view_all():
    snippets = vm.get_all_snippets()

    if not snippets:
        print("\nYour vault is empty. Add a snippet first!")
        return

    print(f"\nYou have {len(snippets)} snippet(s) saved:")
    for snippet in snippets:
        print_snippet(snippet)


def handle_copy():
    snippet_id = input("\nEnter the ID of the snippet to copy: ")

    if not snippet_id.isdigit():
        print("Please enter a valid numeric ID.")
        return

    snippet = vm.get_snippet_by_id(int(snippet_id))

    if not snippet:
        print("No snippet found with that ID.")
        return

    success = vm.copy_to_clipboard(snippet["code"])
    if success:
        print(f"'{snippet['title']}' copied to clipboard!")
    else:
        print("Could not copy automatically. Here is the code instead:\n")
        print(snippet["code"])


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            handle_add()
        elif choice == "2":
            handle_search()
        elif choice == "3":
            handle_view_all()
        elif choice == "4":
            handle_copy()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()