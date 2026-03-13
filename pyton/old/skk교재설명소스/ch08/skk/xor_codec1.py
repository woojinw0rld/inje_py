import secrets
import string


def xor_encrypt(message) :
    num_list=[ord(char) for char in message]
    encrypt_list=[num ^ key for num in num_list]
    return encrypt_list

def xor_decrypt(cipher_text) :
    num_list=[num ^ key for num in cipher_text]    
    return num_list

key=secrets.choice (range(128))
print(key)

message='hello world!'
message_list=[ord(char) for char in message]
print(message_list)

encoded=xor_encrypt(message)
print(encoded)
decoded=xor_decrypt(encoded)
print(decoded)
