#!/usr/bin/env python3

# This program encrypts a message using a key and the XOR operator. It then decrypts the message using the same key.

#################
### FUNCTIONS ###
#################

# Define a function to covert a string to binary using ord() and format(). Return the binary as a string.
def stringToBinary(string, mod):
    binary = ''
    for char in string:
        binary += format(ord(char) + mod, '08b')
    return binary

# Define a function to repeat a binary string until it is equal to a specified length.
def repeatBinary(binary, length):
    i = 0
    while len(binary) < length:
        binary += binary[i]
        i += 1
    return binary

# Define a function to XOR each digit within two binary strings and return the new binary string.
def xorBinary(binary, keyBinary):
    newBinary = ''
    for i in range(len(binary)):
        newBinary += str(int(binary[i]) ^ int(keyBinary[i]))
    return newBinary

# Define a function to convert a binary string to a list which uses the next 8 numbers for each item.
def binaryStringToList(binaryString):
    binaryList = []
    x = 8
    octet = ""
    for i in range(len(binaryString)):
        if i <= x:
            octet += binaryString[i]
        if len(octet) == 8:
            binaryList.append(octet)
            x += 8
            octet = ''
    return binaryList

# Define a function to convert a list of binary strings to a message string using ASCII code.
def binaryListToMessage(binaryList, mod):
    message = ''
    for i in binaryList:
        message += (chr(int(i, 2) + mod))
    return message

def encryptMessage(message, key):
    # Convert message and key to binary using stringToBinary function.
    messageBinary = stringToBinary(message, 0)
    keyBinary = stringToBinary(key, 0)

    # Repeat keyBinary until it is equal to the length of messageBinary using repeatBinary.
    keyBinary = repeatBinary(keyBinary, len(messageBinary))

    # XOR messageBinary and keyBinary using xorBinary and store the new binary string in encryptedBinary.
    encryptedBinary = xorBinary(messageBinary, keyBinary)

    # Convert encryptedBinary to a list using binaryStringToList and store it in encryptedBinaryList.
    encryptedBinaryList = binaryStringToList(encryptedBinary)

    # Convert encryptedBinaryList to a character string using ASCII code. Modify the ASCII code value by 32 to avoid using unprintable characters.
    encryptedMessage = binaryListToMessage(encryptedBinaryList, 32)
    return encryptedMessage

def decryptMessage(message, key):
    # Convert message and key to binary using stringToBinary function. Modify the ASCII code value by -32 to reverse the encryption modification.
    encryptedBinary2 = stringToBinary(message, -32)
    decryptKeyBinary = stringToBinary(key, 0)

    # Repeat decryptKeyBinary as new items in decryptKeyBinary until it matches the length of encryptedBinary2.
    decryptKeyBinary = repeatBinary(decryptKeyBinary, len(encryptedBinary2))

    # XOR encryptedBinary2 and decryptKeyBinary using xorBinary and store the new binary string in decryptedBinary.
    decryptedBinary = xorBinary(encryptedBinary2, decryptKeyBinary)

    # Convert decryptedBinary to a list using binaryStringToList and store it in decryptedBinaryList.
    decryptedBinaryList = binaryStringToList(decryptedBinary)

    # Convert decryptedBinaryList to character using ASCII code.
    decryptedMessage = binaryListToMessage(decryptedBinaryList, 0)
    return decryptedMessage

####################
### INPUT/OUTPUT ###
####################

# Take user input for the message and key.
message = input("\nEnter a secret message:\n")
key = input("\nEnter a secret key:\n")

# Encrypt the message using the key, and print the encrypted message.
encryptedMessage = encryptMessage(message, key)
print ("\nencryptedMessage:\n" + encryptedMessage)

# Take user input for the decryption key.
decryptKey = input('\nEnter the secret key:\n')

# Decrypt the message using the decryption key, and print the decrypted message.
decryptedMessage = decryptMessage(encryptedMessage, decryptKey)
print ("\ndecryptedMessage:\n" + decryptedMessage)
