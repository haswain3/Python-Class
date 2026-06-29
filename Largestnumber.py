#python program that determines which number is largest among three numbers

num1 = 20
num2 = 50
num3 = 40

if (num1 >= num2) and (num1 >= num3):
    print("{num1} largest")
elif (num2 >= num1) and (num2 >= num3):
    print("{num2} largest")
else:
    print("{num3} largest")
