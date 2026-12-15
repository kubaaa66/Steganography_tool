from PIL import Image
import random


def decryptRGB(r,g,b):
    first = (r & 0b00000111) << 5
    second = (g & 0b111) << 2
    last = b & 0b11
    return (first | second) | last


def decryptCharacter(x,y, pixels):
    randX = random.randint(1, x)
    randY = random.randint(1, y)
    #    print("generated pixel coordinates: ", randX, randY)
    r, g, b = pixels[randX, randY]
    char = decryptRGB(r,g,b)
    return chr(char)

def decryptHeadline(x,y,pixels):
    randX = random.randint(1, x)
    randY = random.randint(1, y)
    #    print("generated pixel coordinates: ", randX, randY)
    r, g, b = pixels[randX, randY]
    headline = decryptRGB(r, g, b)
    return headline

img = Image.open(r"encrypted picture.png")

x, y = img.size
totalPixels = x*y
pixels = img.load()


key = input("Enter decryption key: ")

random.seed(key)

# at first, we need to decrypt the headline containing the length of the encrypted message
headline = decryptHeadline(x,y,pixels)
print(f"The message is {headline} characters long")

# decoding whole message
decodedMessage = ""
for i in range(0,headline):
    character = decryptCharacter(x,y,pixels)
    decodedMessage += character

print(f"Decoded message: {decodedMessage}")