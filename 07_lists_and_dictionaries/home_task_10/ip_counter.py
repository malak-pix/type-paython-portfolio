#IP_Counter
# Counts IP addresses and finds the most frequent one.
def count_ips(ips):
    counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts

def most_frequent(counts):
    best = None
    for ip in sorted(counts):
        if best is None or counts[ip] > best[1]:
            best = (ip, counts[ip])
    return best

def main():
    text = input("IP addresses: ")
    ips = text.split()
    if not ips:
        print("No addresses.")
        return
    counts = count_ips(ips)
    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    ip, n = most_frequent(counts)
    print(f"Most frequent: {ip} ({n})")

main()
