print("╔════════════════════════════╗")
print("  ║ Temperature converter ║")
print("╚════════════════════════════╝")

kelet= input("Enter temperature (like 25c or 55f): ")
keleti = kelet.lower()
ending = keleti[-1]
t = keleti[:-1]
temp = float(t)
if "c" in keleti:
    print (temp * 9 / 5 + 32, "f")
elif "f" in keleti:
    print(temp - 32 * 5/9, "c")
else:
    print("You typed the input incorrectly.")