import random
random.seed(7)
normal_ips=["192.0.2.10", "192.0.2.11", "192.0.2.12", "192.0.2.13"]
attacker_ips=["203.0.113.5","198.51.100.77"]
pages=["/","/login","/about","/products","/contact","/images/logo.png"]
lines=[]

for i in range(40):
    ip=random.choice(normal_ips)
    page=random.choice(pages)
    lines.append(f"{ip} GET {page} 200")

for i in range(6):
    ip=random.choice(attacker_ips)
    long_url="/" + "./" * 150 + "app.aspx"
    lines.append(f"{ip} GET {long_url} 500")
random.shuffle(lines)

with open("access.log","w") as f:
    f.write("\n".join(lines) + "\n")

print(f"Fake log created: {len(lines)} requests written to access.log")
