"""main.py
Command-line interface and main loop for diary application.
"""

import diary

diary_entries = diary.load_entries(diary.FILENAME)

while True:
    print("What would you like to do?: ")
    print("1. Add entry")
    print("2. View all entries")
    print("3. Find entry by title")
    print("4. Find entry by tag")
    print("5. Edit entry")
    print("6. Delete entry")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        title = input("Enter the title of the entry: ")
        content = input("Enter the content of the entry: ")
        tags = input("Enter a tag for the entry: ").split()
        next_id = max((e["unique_id"] for e in diary_entries), default=0) + 1
        entry = diary.create_entry(next_id, title, content, tags)
        diary_entries.append(entry)
        diary.save_entries(diary_entries, diary.FILENAME)
        print("Entry saved.\n")

    elif choice == "2":
        diary.view_all_entries(diary_entries)

    elif choice == "3":
        search = input("Please enter an entry title: ").lower()
        diary.find_entries_by_title(diary_entries, search)

    elif choice == "4":
        tag = input("Please enter a tag: ").lower()
        diary.find_entries_by_tag(diary_entries, tag)

    elif choice == "5":
        entry_id = int(input("Enter entry ID to edit: "))
        title = input("Enter the title of the entry: ")
        content = input("Enter the content of the entry: ")
        tags = input("Enter a tag for the entry: ").split()
        if diary.edit_entry(diary_entries, entry_id, title, content, tags):
            diary.save_entries(diary_entries, diary.FILENAME)
            print("Entry updated.\n")

    elif choice == "6":
        entry_id = int(input("Enter entry ID to delete: "))
        diary.delete_entry(diary_entries, entry_id)

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.\n")
