# Identifies common ports and counts known and unknown ports.
SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}

def describe(port):
    return SERVICES.get(port, "unknown")

def main():
    known = 0
    unknown = 0
    unknown_ports = []
    while True:
        text = input("Port (or done): ")
        if text == "done":
            break
        if not text.isdigit():
            print("Not a number.")
            continue
        port = int(text)
        name = describe(port)
        print(f"{port}: {name}")
        if name == "unknown":
            unknown += 1
            unknown_ports.append(port)
        else:
            known += 1
    print(f"Known: {known}, Unknown: {unknown}")
    print(f"Unknown ports: {sorted(unknown_ports)}")

main()
