import time
start_time = time.time()

with open('input.txt') as file:
    nums = [int(line.rstrip()) for line in file.readlines()]
print(nums)

pairs = {}
for num in nums:
    if num not in pairs:
        pairs[num] = 1
    else:
        pairs[num] += 1

sorted_pairs = sorted(pairs.items(), key=lambda pair : pair[1], reverse=True)
print(sorted_pairs[0][0]*sorted_pairs[1][0]*sorted_pairs[2][0])
print(sorted_pairs[-1][0]*sorted_pairs[-2][0]*sorted_pairs[-3][0])

end_time = time.time()
execution_time = end_time - start_time
print(f"Execution time: {execution_time} seconds")