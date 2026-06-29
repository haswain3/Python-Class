#break - used to stop an iteration in a loop once the condition is met

for a in range(1, 50):
    if a == 25:
        break
    print(a)


number = 10
while number <= 25:
    if number == 25:
        break
    print("number: ", number)
    number += 1


# continue - it skips to the next iteration if the condition is met

for i in range(100):
    if i == 50:
        continue
    print(i)

x = 60
while x <= 50:
    if x == 50:
        continue
    print("x:", x)
    x += 1


