# Simple Playlist Manager

# Store song names in a list
playlist = []

while True:
    print("\n--- Playlist Manager ---")
    print("1. Add Song")
    print("2. View Playlist")
    print("3. Remove Song")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add a song to the playlist
    if choice == "1":
        song = input("Enter song name: ")
        playlist.append(song)
        print("Song added!")

    # Show all songs
    elif choice == "2":
        if len(playlist) == 0:
            print("Playlist is empty.")
        else:
            print("Your Playlist:")
            for song in playlist:
                print(song)

    # Remove a song from the playlist
    elif choice == "3":
        song = input("Enter song name to remove: ")
        if song in playlist:
            playlist.remove(song)
            print("Song removed!")
        else:
            print("Song not found.")

    # Stop the program
    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
