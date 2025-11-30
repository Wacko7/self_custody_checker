from questions import QUESTIONS

def ask_questions(questions):
    print()     #blank line for better readability
    print(questions["text"])
    print()

    for idx, option_key in enumerate(questions["options"], start=1): # The user will choose a number to answer
        print(f"{idx}. {option_key}")

    while True: # We keep asking until we get a valid answer, If the user type something invalid we ask again
        choice = input("\nYour choice (number): ").strip() # .strip() removes any leading/trailing whitespace

        if not choice.isdigit(): # Check if the input is a number
            print("Please enter a number.")
            continue # Go back to the start of the loop

        choice_idx = int(choice) # Convert the input to an integer

        if 1 <= choice_idx <= len(questions["options"]): # Check if the number is within the valid range
            selected_key = questions["options"][choice_idx - 1] # Get the corresponding option key
            return selected_key

        print("Invalid choice. Please try again.")

def main():
    print("=== Bitcoin Self Custody Safety Checker ===")
    total_risk_score = 0
    answers = {}
    for q in QUESTIONS:
        answer_key = ask_questions(q)
        answers[q["id"]] = answer_key
        risk = q["risk_points"][answer_key]
        total_risk_score += risk

    print("\n===============================")
    print(f"Your total self custody risk score is: {total_risk_score}")
    print("================================")

    print("\nYour answers:")
    print(answers)


if __name__ == "__main__":
        main()