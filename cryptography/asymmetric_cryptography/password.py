import requests
import hashlib
from Crypto.Cipher import AES

url = "https://aes.cryptohack.org/passwords_as_keys/encrypt_flag/"
response = requests.get(url)
ciphertext = bytes.fromhex(response.json()["ciphertext"])

wordlist_url = "https://gist.githubusercontent.com/wchargin/8927565/raw/d9783627c731268fb2935a731a618aa8e95cf465/words"

response = requests.get(wordlist_url)
words = response.text.splitlines()

for word in words:

    key = hashlib.md5(word.encode()).digest()

    cipher = AES.new(key, AES.MODE_ECB)
    plaintext = cipher.decrypt(ciphertext)

    if plaintext.startswith(b"crypto{"):
        print("Password found:", word)
        print("Flag:", plaintext.decode())
        break
