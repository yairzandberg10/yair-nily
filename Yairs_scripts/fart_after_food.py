def removeing(text):
    return text[:-1]

print("╔════════════════════════════╗")
print("  ║ Temperature converter ║")
print("╚════════════════════════════╝")

print("Choose a converter:")
print("1. c --> f")
print("2. f --> c")  # תיקון פה

choose = int(input("Write here which converter you are interested in: "))

if choose == 1:
    c = input("Enter temperature in Celsius (like 25c): ")
    #1. remove extension
    if "c" in c:
        c1 = removeing(c)  # מסיר את ה-'c'
    else:
        print("You need to include the 'c' at the end, like '25c'")

    #2. calculate c->f
    c1 = float(c1)  # המרה למספר כדי שאפשר יהיה לחשב
    f = c1 * 9 / 5 + 32
    print("Temperature in Fahrenheit:", f)
elif choose == 2:
    f = input("Enter temperature in Fahrenheit (like 77f): ")
    if "f" in f:
        f1 = removeing(f)
        f1 = float(f1)
        c = (f1 - 32) * 5/9
        print("Temperature in Celsius:", c)
    else:
        print("You need to include the 'f' at the end, like '77f'")

else:
    print("Invalid choice. Please select 1 or 2.")
