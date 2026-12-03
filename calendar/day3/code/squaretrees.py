file = "../input/input.in"

text = open(file)

def lowerneigbours(tree):
    row, col = treeCords[tree]
    treesInRow = lowerTreesRow[row]
    treesInCol = lowerTreesCol[col]
    return treesInRow,treesInCol

# Tree -> Row/Col
treeCords = dict()
# Row -> Trees on the same row in sorted list
lowerTreesRow = dict()
# Col -> Trees on the same col in sorted list
lowerTreesCol = dict()

treeId = 0
for row,line in enumerate(text):
    for col,c in enumerate(line.strip()):
        if c == '#':
            print(c,row,col)
            treeCords[treeId] = (row,col)
            
            lowerTreesRow[row] = lowerTreesRow.get(row,[])
            lowerTreesRow[row].append(treeId)
            lowerTreesCol[col] = lowerTreesCol.get(col,[])
            lowerTreesCol[col].append(treeId)
            treeId+=1

for tree in treeCords.keys():
    treesInRow,treesInCol = lowerneigbours(tree)
    rowIndex = treesInRow.index(tree)
    colIndex = treesInCol.index(tree)
    for nTreeIndex in range(rowIndex+1,len(treesInRow)):
        print(nTreeIndex)
    