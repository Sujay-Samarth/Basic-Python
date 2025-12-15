import random
import string

characters = string.ascii_letters + string.digits + string.punctuation + " "
characters = list(characters)
key=characters.copy()

random.shuffle(key)

print("characters:", characters)
print("key:", key)

#encrypt
plain_text = input("Enter the text to encrypt: ")
cipher_text = ""
for char in plain_text:
    index = characters.index(char)
    cipher_text += key[index]

print("Plain text:", plain_text)
print("Cipher text:", cipher_text)

#decrypt
cipher_text = input("Enter the text to encrypt: ")
plain_text = ""
for char in cipher_text:
    index = key.index(char)
    plain_text += characters[index]

print("Cipher text:", cipher_text)
print("Plain text:", plain_text)