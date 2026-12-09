# Tracks suspicious IP addresses and failed login events.

ALERT_LIMIT = 3

LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]

BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    result = []
    for event in LOG:
        if event[1] == "FAILED":
            result.append(event)
    return result


def count_by_ip(events):
    counts = {}
    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def users_of(events):
    users = set()
    for event in events:
        users.add(event[2])
    return users


def group_by_user(events):
    grouped = {}
    for event in events:
        user = event[2]
        ip = event[3]
        if user not in grouped:
            grouped[user] = []
        grouped[user].append(ip)
    return grouped


def top_ip(counts):
    best = None
    for ip in sorted(counts):
        if best is None or counts[ip] > best[1]:
            best = (ip, counts[ip])
    return best


def show_summary():
    failed = failed_events()
    users = users_of(failed)

    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len({e[3] for e in LOG})}")
    print(f"Users with failures: {', '.join(sorted(users))}")


def show_counts():
    counts = count_by_ip(failed_events())

    if not counts:
        print("No failed events.")
        return

    for ip in sorted(counts):
        alert = " ALERT" if counts[ip] >= ALERT_LIMIT else ""
        print(f"{ip}: {counts[ip]}{alert}")

    result = top_ip(counts)
    ip, n = result
    print(f"Top: {ip} ({n})")


def show_user():
    typed = input("User: ").strip()
    user = typed.lower()

    grouped = group_by_user(failed_events())

    found = None
    for key in grouped:
        if key.lower() == user:
            found = key
            break

    if found is None:
        print(f"No failures for {typed}.")
        return

    ips = grouped[found]
    unique_ips = sorted(set(ips))

    print(f"{typed}: {len(ips)} failures from {', '.join(unique_ips)}")


def show_blocked():
    seen = sorted({e[3] for e in LOG if e[3] in BLOCKLIST})

    if seen:
        print(f"Block-listed IPs seen: {', '.join(seen)}")
    else:
        print("Block-listed IPs seen: None")


def watch(ip):
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        count = sum(1 for e in LOG if e[3] == ip)
        print(f"Watching {ip}: {count} events")

    print(f"Watchlist: {', '.join(sorted(watchlist))}")


def show_menu():
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


def main():
    show_menu()

    while True:
        choice = input("Choice: ").strip().lower()

        if choice == "1":
            show_summary()
        elif choice == "2":
            show_counts()
        elif choice == "3":
            show_user()
        elif choice == "4":
            show_blocked()
        elif choice == "5":
            ip = input("IP: ").strip()
            watch(ip)
        elif choice == "q":
            print("Bye.")
            break
        else:
            print("Unknown choice.")


if __name__ == "__main__":
    main()
