from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

def encrypt_data(data):
    key = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC)

    ciphertext = cipher.encrypt(pad(data.encode(), AES.block_size))

    return key, cipher.iv, ciphertext

def decrypt_data(key, iv, ciphertext):
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)

    return decrypted.decode()