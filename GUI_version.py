import random
import tkinter as tk

subjects = [
    "Ronaldo",
    "Priyanka Chopra",
    "Street Dog",
    "Little Boy",
    "Wild Lemur",
    "Old Woman",
    "Greedy Dolphin"
]

actions = [
    "dances",
    "celebrates",
    "cries",
    "sleeps",
    "asks for a beer",
    "makes bed",
    "takes a bath"
]

placesOrObjects = [
    "at Burj Khalifa",
    "inside a cave",
    "during FIFA",
    "on a Tree",
    "in the sea",
    "at Mumbai Airport",
    "in a rundown hut"
]

def generate_headline():
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(placesOrObjects)
    headline = f"BREAKING NEWS:\n{subject} {action} {place}"
    headline_label.config(text=headline)

# Create window
window = tk.Tk()
window.title("Fake News Headline Generator")
window.geometry("500x300")

# Heading
title_label = tk.Label(window, text="Fake News Headline Generator", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Headline display
headline_label = tk.Label(window, text="", font=("Arial", 12), wraplength=450, justify="center")
headline_label.pack(pady=20)

# Buttons
generate_button = tk.Button(window, text="Generate Headline", command=generate_headline)
generate_button.pack(pady=5)

exit_button = tk.Button(window, text="Exit", command=window.destroy)
exit_button.pack(pady=5)

window.mainloop()
