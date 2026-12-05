''' Check if a number is armstrong number '''


num = int(input("Enter num: "))

copy_num = num
n = len(str(num))
res = 0

while copy_num > 0:
    res += (copy_num % 10) ** n
    copy_num //= 10

if res == num:
    print("It's a Armstrong Number")
else:
    print("It's not a Armstrong Number")