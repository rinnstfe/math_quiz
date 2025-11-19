# math game
import random

x = random.randint(1, 10)
y = random.randint(1, 10)
z = random.randint(1, 10)

while True:
    print("1. Main")
    print("2. Keluar")
    cois = int(input("= "))
    if cois == 1:
        print("--Level--")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        print("4. Extreme")
        cois = int(input("Pilih level: "))

        if cois == 1:
            print("Level Easy")
            print(x, "+", y)
            ans = int(input("= "))
            if ans == x + y:
                print("The answer is ", x+y)
                print("Yes u got it!")
                break
            else:
                print("Wrong, the answer is ", x + y)
                print("Try again!")

        elif cois == 2:
            print("Level Medium")
            print(x, "+", y, "-", z)
            ans = int(input("= "))
            if ans == x + y - z:
                print("The answer is ", x + y - z)
                print("Nice one!")
                break
            else:
                print("Wrong, the answer is ", x + y - z)
                print("Try again!")

        elif cois == 3:
            print("Level Hard")
            print(x, "*", y)
            ans = int(input("= "))
            if ans == x * y:
                print("The answer is ", x * y)
                print("You're amazing!")
                break
            else:
                print("Wrong, the answer is ", x * y)
                print("Try again!")

        elif cois == 4:
            print("Level Extreme")
            x = z * random.randint(1, 10)
            print(x, "*", y, "/", z)
            ans = int(input("= "))
            if ans == x * y // z:
                print("The answer is ", x * y // z)
                print("UNSTOPPABLE!!")
                break
            else:
                print("Wrong, the answer is ", x * y // z)
                print("Try again!")

    else:
        print("Thanks for playing")
        break
