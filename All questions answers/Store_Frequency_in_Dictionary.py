''' Store Frequency in Dictionary '''


nums = [1,3,4,5,3,87,34,2,2,21,1,1,4,3,3]

hash_map = {}

for i in range(0,len(nums)):
    hash_map[nums[i]] = hash_map.get(nums[i],0) + 1
    
print(hash_map)     # TC(Average) = o(1),  SC = o(1)