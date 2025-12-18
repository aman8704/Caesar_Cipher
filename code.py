#Encrypt
"""
def encrypt(text, shift):
    text = text.lower()
    encrypted_text = ""

    for char in text:
        if char in alphabet:
            new_index = (alphabet.index(char) + shift) % 26
            encrypted_text += alphabet[new_index]
        else:
            encrypted_text += char   # spaces & symbols

    return encrypted_text

#Decrypt
def decrypt(text, shift):
    decrypted_text = ""
    for char in text:
        if char in alphabet:
            new_index = (alphabet.index(char) - shift) % 26   # (-2) % 26 = 24 -→'y'   {0-->a, 25-->z}
            decrypted_text += alphabet[new_index]
        else:
            decrypted_text += char
    return decrypted_text


alphabet="abcdefghijklmnopqrstuvwxyz"
text=str(input("enter your message"))
shift=int(input("enter your shift"))
encode=encrypt(text,shift)
print(encode)
decode=decrypt(encode,shift)
print(decode)
"""


# encode and decode into a single function
alphabet = "abcdefghijklmnopqrstuvwxyz"

def caesar(mess, shift, mode):
    result = ""
    mess = mess.lower()

    if mode == "Decode":
        shift = -shift   # reverse direction

    for char in mess:
        if char in alphabet:
            new_index = (alphabet.index(char) + shift) % 26
            result += alphabet[new_index]
        else:
            result += char   # spaces & symbols unchanged
    print(result)

mode=str(input("Type Encode or Decode: "))
if mode== "Encode" or mode== "Decode":
    text=str(input("Enter your message:\n"))
    shift=int(input("Enter shift: "))
    caesar(text, shift, mode)
else:
    print("Invalid Input")