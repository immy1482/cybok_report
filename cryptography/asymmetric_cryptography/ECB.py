
import requests

BASE_URL = "https://aes.cryptohack.org/ecb_oracle/encrypt/"
session = requests.Session()

def encrypt(plaintext):
    url = BASE_URL + plaintext.hex() + "/"
    response = session.get(url, timeout=20)
    response.raise_for_status()
    return bytes.fromhex(response.json()["ciphertext"])


BLOCK_SIZE = 16
FLAG_LENGTH = 25
recovered = b""

for i in range(FLAG_LENGTH):

    padding_length = BLOCK_SIZE - 1 - (i % BLOCK_SIZE)
    padding = b"A" * padding_length
    block_index = i // BLOCK_SIZE

    if padding_length == 0:
        target = encrypt(b"A" * BLOCK_SIZE)
        target_block = target[BLOCK_SIZE:2 * BLOCK_SIZE]
    else:
        target = encrypt(padding)
        target_block = target[
            block_index * BLOCK_SIZE:(block_index + 1) * BLOCK_SIZE
        ]

    for guess in range(256):

        attempt = padding + recovered + bytes([guess])
        encrypted = encrypt(attempt)

        guess_block = encrypted[
            block_index * BLOCK_SIZE:(block_index + 1) * BLOCK_SIZE
        ]

        if guess_block == target_block:
            recovered += bytes([guess])
            print(f"Recovered {i + 1}/{FLAG_LENGTH}: {recovered!r}")
            break

    else:
        print(f"Failed to recover byte {i + 1}")
        break

print("\nRecovered flag:")
print(recovered.decode("utf-8", errors="replace"))
