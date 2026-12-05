''' Print All Factors of a Given Number '''

num = int(input("Enter a number: "))
ans = []


"""for i in range(1,(num//2)+1):
    if num % i == 0:
        ans.append(i)

ans.append(num)       # TC ~= o(n)  SC = o(1)    """   



#optimal solution  
n = int(num ** 0.5)

for i in range(1,n+1):
    if num % i == 0:
        ans.append(i)      
        if num//i != i:
            ans.append(num//i)

print(ans)                 # TC = o(✓n) or ~= o(n),   SC = o(1)