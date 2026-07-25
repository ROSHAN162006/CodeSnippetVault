# 🗂️ Code Snippet Vault

A lightweight, personal command-line tool to save, tag, and search your most useful code snippets — so you never lose a good solution in a random folder again.

---

## 💡 Why This Exists

Every developer has been there: you write a clean, working piece of code, move on, and a month later you can't remember where you put it. **Code Snippet Vault** is a private, searchable notebook built specifically for that problem — save it once, find it instantly, reuse it anytime.

---

## ✨ Features

- **Add Snippets** — Save any piece of code with a title and custom tags
- **Search** — Instantly filter snippets by title or tag (e.g. searching "Java" surfaces every Java snippet you've saved)
- **View Vault** — Browse every snippet you've stored, in one place
- **Copy to Clipboard** — Copy any saved snippet with a single command, ready to paste

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Storage:** JSON (simple, human-readable, zero setup)
- **Interface:** Command-line (no external dependencies required)

---

## 📁 Project Structure

```
code-snippet-vault/
│
├── main.py             # Handles the menu and user interaction
├── vault_manager.py     # Handles saving, searching, and copying logic
└── snippets.json        # Auto-generated data file (your saved snippets)
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3 installed on your machine

### Run It

```bash
git clone https://github.com/your-username/code-snippet-vault.git
cd code-snippet-vault
python main.py
```

That's it — no installs, no configuration, no servers.

> **Note (Linux users only):** clipboard copying uses `xclip`. If it's not already installed: `sudo apt install xclip`. Windows and macOS work out of the box.

---

## 🎯 How It Works

1. Choose **"Add a snippet"** and enter a title, paste your code, and add comma-separated tags
2. Choose **"Search snippets"** to find anything by keyword or tag
3. Choose **"Copy a snippet"** and paste it wherever you need it

All data is stored locally in `snippets.json` — nothing ever leaves your machine.

---

## 🔭 Possible Future Improvements

- Syntax highlighting in the terminal
- Export snippets to a shareable file
- A simple web-based UI

---

## 📄 License

This project is open source and available for anyone to use or adapt.

---

<p align="center"><i>Built as a personal productivity tool — and a small proof that useful software doesn't need to be complicated.</i></p>