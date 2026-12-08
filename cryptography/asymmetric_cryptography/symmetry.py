
import requests

BASE_URL = "https://aes.cryptohack.org/symmetry/"

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

response = requests.get(BASE_URL + "encrypt_flag/")
response.raise_for_status()

data = bytes.fromhex(response.json()["ciphertext"])

iv = data[:16]
ciphertext = data[16:]

zeros = bytes(len(ciphertext))

url = (
    BASE_URL
    + "encrypt/"
    + zeros.hex()
    + "/"
    + iv.hex()
    + "/"
)

response = requests.get(url)
response.raise_for_status()

keystream = bytes.fromhex(response.json()["ciphertext"])

plaintext = xor_bytes(ciphertext, keystream)

print("Recovered plaintext:", plaintext)
print("Flag:", plaintext.decode("utf-8"))
