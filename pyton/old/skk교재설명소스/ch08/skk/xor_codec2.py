import secrets
import string

def xor_encrypt(message) :
    num_list=[ord(char) for char in message]
    key=secrets.choice (range(128)) #임시비밀번호생성
    encrypt_list=[num ^ key for num in num_list]
    return [''.join([chr(num) for num in encrypt_list]), key ]

def xor_decrypt(cipher_text,key) :
    num_list=[ord(char) ^ key for char in cipher_text]    
    return ''.join([chr(num) for num in num_list])


#message='hello world!'
message='I hate programming!!!'

print("message: ", message)
encoded, key =xor_encrypt(message)
print("encoded: ", encoded, "   key: ", key)

decoded=xor_decrypt(encoded,key)
print("decoded: ", decoded)
