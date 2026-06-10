import time
import random
import sys

messages = [
    "Connecting to remote server",
    "Bypassing firewall",
    "Decrypting security keys",
    "Accessing encrypted database",
    "Injecting payload",
    "Escalating privileges",
    "Downloading confidential files",
    "Erasing logs"
]

for i in range(40):
    msg = random.choice(messages)
    print(msg + "...", end="")
    sys.stdout.flush()
    time.sleep(random.uniform(0.3, 1))
    print(" DONE")

time.sleep(1)
print("\nACCESS GRANTED")
print("Root privileges obtained.")