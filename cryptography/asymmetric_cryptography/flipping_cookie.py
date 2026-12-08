
import requests

BASE_URL = "https://aes.cryptohack.org/flipping_cookie/"

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


response = requests.get(BASE_URL + "get_cookie/")
response.raise_for_status()

cookie_data = bytes.fromhex(response.json()["cookie"])

iv = cookie_data[:16]
ciphertext = cookie_data[16:]

original = b"admin=False;expi"
modified = b"admin=True;expir"

print("Original length:", len(original))
print("Modified length:", len(modified))

new_iv = xor_bytes(
    iv,
    xor_bytes(original, modified)
)

url = (
    BASE_URL
    + "check_admin/"
    + ciphertext.hex()
    + "/"
    + new_iv.hex()
    + "/"
)

response = requests.get(url)
response.raise_for_status()

print(response.json())
