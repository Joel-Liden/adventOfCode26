file = "../input/inputhard.in"

text = open(file)
ids = dict()

for line in text:
    id = int(line)
    ids[id] = ids.get(id,0) + 1

entries = [(key,ids[key]) for key in ids.keys()]

# entries.sort(key= lambda a: a[1],reverse=True) #1
entries.sort(key= lambda a: a[1],reverse=False) #2

nbrElements = 3
sum = 0
for e in entries[:nbrElements]:
    sum = e[0] if sum == 0 else sum * e[0]

print(sum)