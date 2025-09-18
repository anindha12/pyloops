Base = int(input("Enter The Base:"))
Power = int(input("Enter The Power:"))
n = 1
for i in range(1, Power + 1):
    n = n * Base
print("The Result is:", n)