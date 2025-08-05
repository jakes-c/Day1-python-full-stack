n= int(input("Enter the amount:"))
brand = input("Enter the drink:")
if n == 10:
    print("Take the chips packet")
elif n == 20:
    if brand  == "M":
        print("Maaza")
    elif brand == "S":
        print("Sprite")
    elif brand == "W":
        print("Water Bottle")
else:
    print("Invalid token")