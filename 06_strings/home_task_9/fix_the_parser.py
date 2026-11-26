# fix_the_parser.py
LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""
    return line[0:4]


def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    user.lower()
    return user


def is_failed(line):
    """Return True if the line reports a failed login."""
    return "failed" in line


def hide_first(user):
    """Return user with its first letter replaced by *."""
    user[0] = "*"
    return user


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
print(f"Length: {LINE.len()}")
