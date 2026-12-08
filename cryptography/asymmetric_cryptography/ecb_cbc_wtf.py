
import requests

BASE_URL = "https://aes.cryptohack.org/ecbcbcwtf/"

# Get the encrypted flag
response = requests.get(BASE_URL + "encrypt_flag/")
response.raise_for_status()

ciphertext = bytes.fromhex(response.json()["ciphertext"])

# Split into IV and ciphertext blocks
iv = ciphertext[:16]
encrypted = ciphertext[16:]

blocks = [
    encrypted[i:i + 16]
    for i in range(0, len(encrypted), 16)
]

# Decrypt one block using the ECB endpoint
def decrypt(block):
    url = BASE_URL + "decrypt/" + block.hex() + "/"
    response = requests.get(url)
    response.raise_for_status()

    return bytes.fromhex(response.json()["plaintext"])


# XOR two byte strings
def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


# Recover the plaintext
plaintext = b""

previous_block = iv

for block in blocks:
    decrypted = decrypt(block)
    plaintext_block = xor_bytes(decrypted, previous_block)

    plaintext += plaintext_block
    previous_block = block

print("Recovered flag:")
print(plaintext.decode())
