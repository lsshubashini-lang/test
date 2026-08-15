def ai_mind_reader():
       steps = [
        "Multiply your number by 2.",
        "Add 8 to the result.",
        "Divide the result by 2.",
        "Subtract your original number.",
        " Reading your mind...",
        " The number in your mind is... 4 "
    ]

    while True:
        print("--- AI Mind Reader ---")
        print("Think of a number between 1 and 10.")
        input("[Press Enter to Start]")
        print("")

            for step in steps:
            print(step)
            input("[Press Enter for next step]")
            print("")
            
        print("\nResetting to the beginning...\n")

if __name__ == "__main__":
    ai_mind_reader()


