#Name: Armin Zare Zadeh
#Student Number: 000881169
from cryptography.fernet import Fernet

def encrypt(fernet, message):
    encrypted = fernet.encrypt(message.encode())
    return encrypted

def decrypt(fernet, encrypted):
    decrypted = fernet.decrypt(encrypted).decode()
    return decrypted

def main():
    mode = ""
    while mode not in ("encrypt", "decrypt"):
        mode = input("Would you like to encrypt or decrypt today? ").strip().lower()
    filename = input("Enter the name of the file you like encrypt or decrypt: ")

    try:
        if mode == "encrypt":
            message = input("Enter the message you want to encrypt: ")
            key = Fernet.generate_key()
            fernet = Fernet(key)
            encrypted = encrypt(fernet, message)

            with open(filename, "wb") as file:
                file.write(encrypted)

            key_file = filename.split(sep=".")[0] + "key.txt"
            with open(key_file, "wb") as file:
                file.write(key)

            print(f"Encrypted: {encrypted.decode()}")
            print(f"Message saved to {filename}.txt")
            print(f"The key for your file is saved to {key_file}. Your gonna need it to decrypt your message.")
        else:
            key = input("You can now enter your key to decrypt: ")

            with open(filename, "rb") as file:
                encrypted = file.read()

            fernet = Fernet(key.encode())
            decrypted = decrypt(fernet, encrypted)
            print(f"Decrypted: {decrypted}")
            New_file = filename.split(sep=".")[0] + "Decrypted.txt"
            with open(New_file, "w") as file:
                file.write(decrypted)
            print(f"Decrypted message has been saved to {New_file}")
    
    except FileNotFoundError:
        print(f"Error: the script couldn't find the file '{filename}'")
    except:
        print("Error: you probably entered the wrong key, or the file you gave isn't encrypted")

main()

#Name: Armin Zare Zadeh
#Student Number: 000881169
