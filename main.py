
n = input("შეიყვანე რიცხვი: ")
saidan = int(input("რომელი სისტემის არის (2-16): "))
gadam = int(input("რომელ სისტემაში გადაგვყავს (2-16): "))

i = len(n) - 1
xarisxi = 1
a = 0

while i >= 0:
    ch = n[i]

    if ch == "A":
        value = 10
    elif ch == "B":
        value = 11
    elif ch == "C":
        value = 12
    elif ch == "D":
        value = 13
    elif ch == "E":
        value = 14
    elif ch == "F":
        value = 15
    else:
        value = int(ch)

    a = a + value * xarisxi
    xarisxi = xarisxi * saidan
    i = i - 1


shedegi = ""

while a > 0:
    i = a % gadam

    if i == 10:
        nasht = "A"
    elif i == 11:
        nasht = "B"
    elif i == 12:
        nasht = "C"
    elif i == 13:
        nasht = "D"
    elif i == 14:
        nasht = "E"
    elif i == 15:
        nasht = "F"
    else:
        nasht = str(i)

    shedegi = nasht + shedegi
    a = a // gadam

print("შედეგი:", shedegi)