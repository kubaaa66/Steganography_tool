from PIL import Image
import random

# for now this func appears to be useless,
# we don't need the binary representation in str format
def toBinary(char):
    if isinstance(char, str):
        char = ord(char)
    return f"{char:08b}"

def sliceByte(byte):
    first = (byte >> 5) & 0b111
    second = (byte >> 2) & 0b111
    last = byte & 0b11
    return first, second, last

def encrypt(x,y, char, pixels):
    randX = random.randint(1, x)
    randY = random.randint(1, y)
    #    print("generated pixel coordinates: ", randX, randY)
    r, g, b = pixels[randX, randY]
    if isinstance(char, str):
        maskR, maskB, maskG = sliceByte(ord(char))
    else:
        maskR, maskB, maskG = sliceByte(char)
    newR = (r & 0b11111000) | maskR
    newG = (g & 0b11111000) | maskG
    newB = (b & 0b11111100) | maskB

    # code below used for debugging
    # print()
    # print(f"{char} = {toBinary(char)}")
    # print(str(f"R pxl value: {r:0b}"))
    # print(str(f"new R pxl value: {newR:0b}"))
    # print(str(f"G pxl value: {g:0b}"))
    # print(str(f"new G pxl value: {newG:0b}"))
    # print(str(f"B pxl value: {b:0b}"))
    # print(str(f"new B pxl value: {newB:0b}"))


    pixels[randX, randY] = (newR, newG, newB)


img = Image.open(r"")

x, y = img.size
totalPixels = x * y
pixels = img.load()

message = "Hello"
if not message.isascii():
    raise ValueError("The message must contain only ASCII signs")
key = "123"

random.seed(key)
msgLength = len(message)

if msgLength > 256:
    raise ValueError("The message is too long to encrypt (max 255 characters)")

headline = msgLength

# at first we encrypt the headline which is int type
encrypt(x,y, headline, pixels)

# encrypting the message

for i in range(0, msgLength):
#     randX = random.randint(1, x)
#     randY = random.randint(1, y)
# #    print("generated pixel coordinates: ", randX, randY)
#     r, g, b = pixels[randX, randY]
#     maskR, maskB, maskG = sliceByte(ord(message[i]))
#     newR = (r & 0b11111000) | maskR
#     newG = (g & 0b11111000) | maskG
#     newB = (b & 0b11111100) | maskB
#
#     pixels[randX, randY] = (newR, newG, newB)

    encrypt(x,y,message[i], pixels)

img.save("encrypted picture.png")
