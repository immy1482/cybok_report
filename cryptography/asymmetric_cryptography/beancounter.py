
import requests

BASE_URL = "https://aes.cryptohack.org/bean_counter/encrypt/"

response = requests.get(BASE_URL)
response.raise_for_status()

encrypted = bytes.fromhex(response.json()["encrypted"])

png_header = bytes.fromhex(
    "89504e470d0a1a0a0000000d49484452"
)

keystream = bytes(
    a ^ b for a, b in zip(encrypted[:16], png_header)
)

decrypted = bytes(
    encrypted[i] ^ keystream[i % 16]
    for i in range(len(encrypted))
)

with open("bean_flag.png", "wb") as f:
    f.write(decrypted)

print("Image recovered!")
print("Saved as bean_flag.png")
