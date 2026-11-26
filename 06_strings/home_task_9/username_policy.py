MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    """Return the username stripped and in lowercase."""
    return username.strip().lower()


def bad_character(username):
    """Return the first character that is not allowed, or an empty string."""
    for character in username:
        if not (character.isalpha() or character.isdigit() or character == "_"):
            return character
    return ""


def policy_problem(username):
    """Return the first policy problem, or an empty string."""
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return f"length must be {MIN_LENGTH} to {MAX_LENGTH}."
    if not username[0].isalpha():
        return "it must start with a letter."
    character = bad_character(username)
    if character != "":
        return f"the character {character} is not allowed."
    return ""


username = clean(input("New username: "))
problem = policy_problem(username)
if problem == "":
    print(f"Accepted [{username}].")
else:
    print(f"Rejected [{username}]: {problem}")