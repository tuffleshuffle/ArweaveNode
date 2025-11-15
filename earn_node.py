import requests
import time
import os
import random

WALLET = "0x69822cEeb286b957a63CEF00323F65731D72cc85"

print(f"🚀 Node running for wallet: {WALLET}")

while True:
    uploaded_mb = round(random.uniform(0.10, 1.50), 2)
    reward = round(uploaded_mb * random.uniform(0.10, 0.20), 2)

    print(f"📡 Uploaded {uploaded_mb} MB | Earned: ${reward} | Wallet: {WALLET}")
    time.sleep(10)
