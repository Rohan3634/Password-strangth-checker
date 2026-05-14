import re

def check_password_strength(password):
    # Criteria flags
    length_criteria = len(password) >= 8
    upper_criteria = re.search(r"[A-Z]", password) is not None
    lower_criteria = re.search(r"[a-z]", password) is not None
    digit_criteria = re.search(r"\d", password) is not None
    special_criteria = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is not None

    # Calculate score
    criteria_met = [length_criteria, upper_criteria, lower_criteria, digit_criteria, special_criteria]
    score = sum(criteria_met)

    # Classification and Feedback
    print("\n--- Password Analysis ---")
    if score == 5:
        print("Strength: Strong ✅")
    elif 3 <= score < 5:
        print("Strength: Moderate ⚠️")
    else:
        print("Strength: Weak ❌")

    print("\nSuggestions to improve:")
    if not length_criteria: print("- Make it at least 8 characters long.")
    if not upper_criteria: print("- Add uppercase letters.")
    if not lower_criteria: print("- Add lowercase letters.")
    if not digit_criteria: print("- Include at least one number.")
    if not special_criteria: print("- Use special characters (e.g., @, #, $).")

# Get user input
user_pass = input("Enter a password to evaluate: ")
check_password_strength(user_pass)