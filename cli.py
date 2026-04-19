import json
from datetime import datetime

FILENAME = "notes.json"

# ── 1. Load all notes from file ──────────────────────────────────────────
def load_notes():
    try:
        with open(FILENAME, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# ── 2. Save the full notes list to file ──────────────────────────────────
def save_notes(notes):
    try:
        with open(FILENAME, 'w') as file:
            json.dump(notes, file, indent=4)
    except IOError as e:
        print(f"Error saving notes: {e}")

# ── 3. Add a new note ─────────────────────────────────────────────────────
def add_notes():
    notes = load_notes()

    title = input("Enter title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    content = input("Enter content: ").strip()
    if not content:
        print("Content cannot be empty.")
        return

    new_id = max((note['id'] for note in notes), default=0) + 1
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    note = {
        "id": new_id,
        "title": title,
        "content": content,
        "created_at": timestamp
    }

    notes.append(note)
    save_notes(notes)
    print(f"Note '{title}' added successfully!")

# ── 4. List all notes ─────────────────────────────────────────────────────
def list_notes():
    notes = load_notes()

    if not notes:
        print("No notes yet!")
        return

    print("\n--- Your Notes ---")
    for note in notes:
        print(f"[{note['id']}] {note['title']}")
        print(f"    {note['content']}")
        print(f"    Created: {note['created_at']}")
        print("-" * 30)

# ── 5. Delete a note by ID ────────────────────────────────────────────────
def delete_notes():
    notes = load_notes()

    if not notes:
        print("No notes to delete.")
        return

    list_notes()

    try:
        note_id = int(input("Enter the ID of the note to delete: ").strip())
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    updated_notes = [note for note in notes if note['id'] != note_id]

    if len(updated_notes) == len(notes):
        print(f"No note found with ID {note_id}.")
        return

    save_notes(updated_notes)
    print(f"Note with ID {note_id} deleted successfully!")

# ── 6. Main menu loop ─────────────────────────────────────────────────────
def menu():
    print("Welcome to CLI Notes Manager!")
    while True:
        print("\n1. Add Note")
        print("2. List Notes")
        print("3. Delete Note")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            add_notes()
        elif choice == '2':
            list_notes()
        elif choice == '3':
            delete_notes()
        elif choice == '0':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()