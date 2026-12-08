message = "label"
result = ""

for char in message:
    x = ord(char) ^ 13
    result += chr(x)

print(result) 