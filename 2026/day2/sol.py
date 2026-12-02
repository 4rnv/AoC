import time
start_time = time.time()

with open('input.txt') as file:
    lines = [line.rstrip() for line in file.readlines()]
program = "r" + lines[0]
print(program)

mapping = {
    "rr":6,"ro":1,"ry":2,"rg":3,"rb":4,"rv":5,
    "or":5,"oo":6,"oy":1,"og":2,"ob":3,"ov":4,
    "yr":4,"yo":5,"yy":6,"yg":1,"yb":2,"yv":3,
    "gr":3,"go":4,"gy":5,"gg":6,"gb":3,"gv":2,
    "br":2,"bo":3,"by":4,"bg":5,"bb":6,"bv":1,
    "vr":1,"vo":2,"vy":3,"vg":4,"vb":5,"vv":6,
}
program = list(program)

distance = 0
for i in range(len(program)-1):
    print(mapping[f"{program[i]}{program[i+1]}"])
    distance += mapping[f"{program[i]}{program[i+1]}"]
print(distance)

ranking = {"r":0,"v":1,"b":2,"g":3,"y":4,"o":5}
program.sort(key=lambda c : ranking[c])

distance2 = 0
for i in range(len(program)-1):
    distance2 += mapping[f"{program[i]}{program[i+1]}"]
print(distance2)

end_time = time.time()
execution_time = end_time - start_time
print(f"Execution time: {execution_time} seconds")