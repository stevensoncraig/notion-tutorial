"""diary.py
Functions for creating, viewing, editing, deleting, and saving diary entries.
"""

from datetime import datetime
import json
import os

FILENAME = "entries.json"

def create_entry(next_id, title, content, tags):
    """Prompt user for entry fields and return a new diary entry dictionary.

    Args:
        next_id (int): The unique ID for the new entry.

    Returns:
        entry (dict): The new diary entry.
    """
    return {
        "unique_id": next_id,
        "title": title,
        "content": content,
        "tags": tags,
        "created_at": datetime.now().isoformat()
    }

def view_all_entries(entries):
    """Display all entries in the list.

    Args:
        entries (list): List of dictionaries representing entries
    """
    if not entries:
        print("No entries yet!\n")
    else:
        for entry in entries:
            view_entry(entry)

def view_entry(entry):
    """Lists a single entry in a given file

    Args:
        entry (dict): A dictionary representing a single entry
    """
    datetime_obj = datetime.fromisoformat(entry["created_at"])
    print("Your Diary Entry:")
    print("Unique_id:", entry["unique_id"])
    print("Title:", entry["title"])
    print("Content:", entry["content"])
    print("Tags:", entry["tags"])
    print("Date created:", datetime_obj.strftime("%b %d %Y %I:%M%p"))
    print("---")

def find_entries_by_title(entries, search_term):
    """Given a valid search term display all matching entries.

    Args:
        entries (list): List of dictionaries representing entries
        search_term (str): A term used to find specific entries

    Returns:
        list: All entries whose title contains the search term.
    """
    results = [e for e in entries if search_term in e["title"].lower()]
    if results:
        for entry in results:
            view_entry(entry)
    else:
        print("No entries found with that title.\n")
    return results

def find_entries_by_tag(entries, tag):
    """Find and display all entries that have a given tag.

    Args:
        entries (list): List of dictionaries representing entries
        tag (str): The tag to search for

    Returns:
        list: All entries that contain the tag.
    """
    results = []
    for entry in entries:
        tags = entry["tags"]
        if isinstance(tags, list):
            if tag in [t.lower() for t in tags]:
                results.append(entry)
        elif isinstance(tags, str):
            if tag in tags.lower():
                results.append(entry)

    if results:
        for entry in results:
            view_entry(entry)
    else:
        print("No entries found with that tag.\n")
    return results

def save_entries(entries, filename):
    """Write entries to given JSON file

    Args:
        filename (str): The filename to write to
        entries (list): List of dictionaries representing entries
    """
    with open(filename, "w") as file:
        json.dump(entries, file)

def load_entries(filename):
    """Load entries from a given JSON file

    Args:
        filename (str): The filename to load from

    Returns:
        list: List of dictionaries representing entries.
    """
    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        return []
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)

def edit_entry(entries, entry_id, new_title=None, new_content=None, new_tags=None):
    """Given a valid entry id update the entry fields.

    Args:
        entries (list): List of dictionaries representing entries
        entry_id (int): The unique entry id used to find the entry

    Returns:
        bool: True if the entry was found and updated, False otherwise.
    """
    entry = next((e for e in entries if e["unique_id"] == entry_id), None)
    if entry is None:
        print("No valid entry found")
        return False
    if new_title is not None:
        entry['title'] = new_title
    if new_content is not None:
        entry['content'] = new_content
    if new_tags is not None:
        entry['tags'] = new_tags
    entry['created_at'] = datetime.now().isoformat()
    return True

def delete_entry(entries, entry_id):
    """Given a valid entry id delete the entry

    Args:
        entries (list): List of dictionaries representing entries
        entry_id (int): The unique entry id used to find the entry
    """
    entry = next((e for e in entries if e["unique_id"] == entry_id), None)
    if entry is None:
        print("No valid entry found")
    else:
        confirm = input(f"Are you sure you want to delete entry {entry_id}? (y/n): ")
        if confirm.lower() == 'y':
            entries.remove(entry)
            save_entries(entries, FILENAME)
            print("Entry deleted.\n")
        else:
            print("Delete cancelled.\n")
