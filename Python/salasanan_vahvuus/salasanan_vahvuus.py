import string

def check_password(password):
    score = 0

    # Check length
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1

    # Check numbers
    if any(char.isdigit() for char in password):
        score += 1

    # Check special characters
    if any(char in string.punctuation for char in password):
        score += 1

    # Determine rating (Heikko, Kohtalainen, Hyvä, Erinomainen)
    if score <= 2:
        return "Weak (Heikko)"
    elif score == 3:
        return "Moderate (Kohtalainen)"
    elif score == 4:
        return "Good (Hyvä)"
    else:
        return "Excellent (Erinomainen)"

if __name__ == "__main__":
    pwd = input("Enter a password to evaluate: ")
    rating = check_password(pwd)
    print(f"Password strength: {rating}")
