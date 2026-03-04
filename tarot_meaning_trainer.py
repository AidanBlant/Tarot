import random

# Mapping the number (key) to a list of acceptable string answers (values)
rank_meanings = {
    "Ace": ["seed"],
    "2": ["duality"],
    "3": ["growth"],
    "4": ["stability"],
    "5": ["disruption"],
    "6": ["adjustment"],
    "7": ["challenge"],
    "8": ["work"],
    "9": ["near completion"],
    "10": ["culmination", "overload"], # Multiple options allowed here
    "Page": ["student", "curiosity", "beginner"],
    "Knight": ["action", "pursuit", "movement"],
    "Queen": ["internal mastery", "embodiment"],
    "King": ["external mastery", "leadership"]
}

print("--- Meaning Training Game ---")
print("Type 'exit' to quit.\n")

# Get a list of the keys (Ace, 2, 3...) to pick from randomly
keys = list(rank_meanings.keys())

while True:
    current_key = random.choice(keys)
    correct_options = rank_meanings[current_key]
    
    attempts = 0
    success = False

    while attempts < 2:
        user_input = input(f"What is the meaning of Rank '{current_key}'? ").strip().lower()

        if user_input == "exit":
            print("Done!")
            exit()

        # Check if the input matches ANY of the valid answers for that key
        if user_input in correct_options:
            print("Correct! Nice memory.\n")
            success = True
            break
        else:
            attempts += 1
            if attempts < 2:
                print("Wrong! One more try.")
            else:
                # Show the first option as the primary answer
                primary_answer = correct_options[0].capitalize()
                print(f"Actually, it's {primary_answer}. Moving on...\n")

    if not success:
        pass