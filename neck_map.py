import random

# Chromatic Scale
notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

# Open string notes
strings = {"E_low": "E", "A": "A", "D": "D", "G": "G", "B": "B", "E_high": "E"}


def note_on_fret(open_note, fret):
    start = notes.index(open_note)
    return notes[(start + fret) % 12]


score = 0

print("Guitar Note Trainer")
print("Type 'quit' to exit\n")

while True:
    string_name = random.choice(list(strings.keys()))
    fret = random.randint(0, 12)

    answer = input(f"What note is on the {string_name} string, fret {fret}? ")

    if answer.lower() == "quit":
        break

    correct = note_on_fret(strings[string_name], fret)

    if answer.upper() == correct:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong. Correct answer: {correct}\n")

print(f"Final score: {score}")
