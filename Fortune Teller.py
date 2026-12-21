
print("Fortune Teller")
print("____________________________")
print("Pick a Color and type the corresponding number:")
print("    1. Pink")
print("    2. Green")
print("    3. White")
print("    4. Blue")

color = input()
color = int(color)

if color == 1:
    print("Pick a number:")
    print("    - 2")
    print("    - 5")
    print("    - 8")
    print("    - 0")
    number = input()
    number = int(number)


if color == 2:
    print("Pick a number:")
    print("    - 1")
    print("    - 3")
    print("    - 5")
    print("    - 7")
    number = input()
    number = int(number)

if color == 3:
    print("Pick a number:")
    print("    - 0")
    print("    - 7")
    print("    - 8")
    print("    - 2")
    number = input()
    number = int(number)

if color == 4:
    print("Pick a number:")
    print("    - 2")
    print("    - 4")
    print("    - 6")
    print("    - 8")
    number = input()
    number = int(number)

if number == 0:
    print("Your fortune is:")
    print("An exciting opportunity is coming your way!")
if number == 1:
    print("Your fourtune is:")
    print("..you will fail you next big examination or presentation")
if number == 2:
    print("Your fourtune is:")
    print(".. your loved one will present you a gift or labor of love")
if number == 3:
    print("Your fourtune is:")
    print(".. you will recive an unexpected makeover")
if number == 4:
    print("Your fourtune is:")
    print(".. something you love material-wise will disappear/go away")
if number == 5:
    print("Your fourtune is:")
    print(".. you will experience please, prosperity, and peace")
if number == 6:
    print("Your fourtune is:")
    print(".. nothing! You will have a great day!")
if number == 7:
    print("Your fourtune is:")
    print(".. you will forget something very important")
if number == 8:
    print("Your fourtune is:")
    print(".. you will not recieve what you want, but will end up liking what you get")
