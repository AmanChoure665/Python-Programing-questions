''' Store Frequency in Dictionary '''


n = [1,3,4,5,3,87,34,2,2,21,1,1,4,3,3]

m = [1,4,3,34,643,45,87,5,2,7]

hash_map = {}
result = []

for nums in range(0,len(n)):
    hash_map[n[nums]] = hash_map.get(n[nums],0) + 1

# print(hash_map)

for i in m:
    if i in n:
        result.append(hash_map[i])
    else:
        result.append(0)

print(m)        
print(result)                         # TC = o(n+m)   SC = o(1)






''' If stored in a list 
constraints: 
1 <= k[i] <= 10
k can have 10^8 elements
l can have 10^8 elements'''

k = [1,2,2,3,6,7,3,4,8,4,3,9,10,6,6]
l = [1,2,5,7,8,58,69,54,3,9,10,4,6]
hash_list = [0] * 11
result2 = []

for nums in k:
    hash_list[nums] += 1

for i in l:
    if i < 0 or i > 10:
        result2.append(0)
    else:
        result2.append(hash_list[i])

# print(l)
# print(result2)             # TC = o(n+m)   SC = o(1)
    
    
    
    
    
    
    

''' If stored in a list for characters
constraints: 
"a" <= s[i] <= "z"
'''

s = ['a','d','s','g','r','r','t','t','a']
t = ['a','z','p','g','r','s','t']

hash_list = [0] * 26

result3 = []

for ch in s:
    ascii_val = ord(ch)
    index = ascii_val - 97
    hash_list[index] += 1

for i in t:
    ascii_val = ord(i)
    index = ascii_val - 97
    result3.append(hash_list[index])

# print(t)
# print(result3)                        # TC = o(n+m)   SC = o(1)