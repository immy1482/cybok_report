import requests

ciphertext = "5efb3db58e53c444c51bee8a6e7cc4f63132d3fa2609e3f373374a48ab46f23d"

url = f"https://aes.cryptohack.org/block_cipher_starter/decrypt/{ciphertext}/"

response = requests.get(url)
plaintext_hex = response.json()["plaintext"]

plaintext = bytes.fromhex(plaintext_hex).decode()

print(plaintext)