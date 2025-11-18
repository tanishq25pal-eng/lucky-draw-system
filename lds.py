import random

# List of participants
participants = ["Amit", "Riya", "Suresh", "Neha", "Karan", "Meera"]

if not participants:
    print("No participants available.")
else:
    winner = random.choice(participants)
    print("Lucky Draw Winner:", winner)
