import tkinter as tk
from tkinter import Entry, Label, Button
import webbrowser

root = tk.Tk()
root.title("Automate Search with Python")
root.configure(bg='gray')


def search_youtube():
    query = entry.get()
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)


def search_google():
    query = entry.get()
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)


def search_instagram():
    username = entry.get().replace('@', "")
    url = f"www.intagram.com/{username}/"
    webbrowser.open(url)


Label(root, text="Enter your search query:", bg='gray').pack(pady=10)
entry = Entry(root, width=50)
entry.pack(pady=10)
Button(root, text="search on Youtube", command=search_youtube).pack(pady=5)
Button(root, text="search on google", command=search_google).pack(pady=5)
Button(root, text="search on instagram", command=search_instagram).pack(pady=5)


root.mainloop()
