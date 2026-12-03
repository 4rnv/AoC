import time
start_time = time.time()

def check_square(grid, k, i, j):
    if i + k < len(grid) and j + k < len(grid[0]):
        return grid[i+k][j+k]=='#' and grid[i][j+k]=='#' and grid[i+k][j]=='#'
    return False

with open('input.txt') as file:
    lines = [line.rstrip() for line in file.readlines()]

print(lines)
print(len(lines), len(lines[0]))
grid = [list(line) for line in lines]
print(grid)
count = 0
squares = set()
for i, line in enumerate(grid):
    for j, char in enumerate(line):
        if char=='#':
            squares.add(i+j*1j)
            for k in range(1, len(grid)):
                if check_square(grid, k, i, j):
                    count += 1
print(count)

squares2 = set()
for s in squares:
    for t in squares - {s}:
        diff = s - t
        u,v = s + diff * 1j, t + diff * 1j
        if u in squares and v in squares:
            squares2.add(frozenset((s,t,u,v)))
print(len(squares2))

end_time = time.time()
execution_time = end_time - start_time
print(f"Execution time: {execution_time} seconds")