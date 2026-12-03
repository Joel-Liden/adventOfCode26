file = "../input/inputhard.in"

text = open(file)
colors="roygbv"
colorOrder = dict({(color,i) for i,color in enumerate(colors)})
nbrColors = len(colorOrder) 

line = text.readline()

prevColor = 'r'
result = 0

def longestSort(coloritem):
    color = coloritem[0]
    distance = colorOrder.get(color) 
    print(distance)
    return 6 if color == 'r' else distance

# part 2
availableColors = dict()
for color in line:
    availableColors[color] = availableColors.get(color,0) +1

sortedColorCount = [(color,amount) for color,amount in availableColors.items()]
sortedColorCount.sort(key=longestSort,reverse=True)
print(sortedColorCount)

for color,amount in sortedColorCount:
    distance = colorOrder[color]-colorOrder[prevColor]
    if distance > 0:
        result += distance
    else:
        result += distance + nbrColors
    result += 6 * (amount-1)
    prevColor = color 

""" for color in line:
    distance = colorOrder[color]-colorOrder[prevColor]
    if distance > 0:
        result += distance
    else:
        result += distance + nbrColors
    prevColor = color  """

print(result)