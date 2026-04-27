nums = [1, 2, 3, 2, 4, 2, 5]
value = 2
j = 0
for i in range(len(nums)):
    if nums[i] != value:
        nums[j] = nums[i]
        j += 1

new_length = j

print("New length:", new_length)
print("Updated list:", nums[:new_length])