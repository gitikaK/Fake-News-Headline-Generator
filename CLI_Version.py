import random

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

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    objects = random.choice(placesOrObjects)
    
    headline = f"BREAKING NEWS: {subject} {action} {objects}"
    print("\n" + headline)

    user_input = input("\nDo you want to regenerate the headline? (Yes/No)").strip().lower()

    if user_input == "No":
        break
        
print("\nThanks for using Fake News Headline Generator")


