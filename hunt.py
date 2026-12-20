from collections import Counter
# Load a small helper that is good at counting things (we'll count attacker IPs).

THRESHOLD = 259
# Any web address longer than 259 characters will look suspicious to us.

total = 0
# A counter for how many requests we check. It starts at zero.

suspicious = []
# An empty list. We'll put the suspicious requests in here.

with open("access.log") as f:
    # Open the fake log file we made earlier. "f" is our name for it.
    for line in f:
        # Go through the file one line at a time.
        line = line.strip()
        # Remove the invisible new-line at the end of the line.
        if not line:
            # If the line is empty...
            continue
            # ...skip it and move to the next line.
        total += 1
        # Add 1 to our count of checked requests.
        ip, method, url, status = line.split(" ")
        # Cut the line at each space into 4 pieces: who, what action, which address, result.
        if len(url) > THRESHOLD:
            # If the web address is longer than 259 characters...
            suspicious.append((ip, url))
            # ...save who sent it and the address in our suspicious list.

ip_counts = Counter(ip for ip, url in suspicious)
# Count how many suspicious requests each IP address sent.

print("=== LogHunter Report ===")
# Print the report title.
print("Requests checked :", total)
# Print how many requests we looked at.
print("Suspicious       :", len(suspicious))
# Print how many looked suspicious.
print()
# Print an empty line to make the report easier to read.
print("Attacker IPs (most active first):")
# Print a heading for the list of IPs.
for ip, count in ip_counts.most_common():
    # Go through the IPs, starting with the one that sent the most.
    print("  ", ip, "->", count, "suspicious requests")
    # Print each IP and how many suspicious requests it sent.
print()
# Print another empty line.
if suspicious:
    # If we found at least one suspicious request...
    print("VERDICT: SUSPICIOUS ACTIVITY FOUND - check these servers!")
    # ...print a warning.
    print("Example (first 40 characters of one long URL):", suspicious[0][1][:40] + "...")
    # Show the start of one suspicious address as an example.
else:
    # Otherwise (we found nothing)...
    print("VERDICT: CLEAN - no long-URL requests found.")
    # ...say the log looks clean.