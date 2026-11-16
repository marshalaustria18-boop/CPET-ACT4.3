#Maderazo, Marshal Reign A.
#BAET 2102

total = 0

for number in range(1, 51):
    if number % 3 == 0:
        continue

    print(number, end=" ")
    total += number

print()
print("Sum:", total)