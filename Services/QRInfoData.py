import sys
from pathlib import Path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from Interface.AligmentPattern import AlignmentPattern
from Interface.version import Version
from Models.cell import Cell


# Generate an empty QR matrix of given size
def genQRBlanck(size: Version):
    n = size.value # Size of each side of the QR matrix
    qr = [[Cell(i,j) for j in range(n)] for i in range(n)] # create n x n matrix of Cell objects
    return qr

# Set alignment pattern positions based on version
def AlignmentPatternPositions(size: Version, qr):
    # get the corresponding alignment pattern enum member
    pattern = AlignmentPattern[size.name]
    
    # access individual positions from the tuple
    positions = pattern.value  # this is a tuple like (28, 50)
    
    # draw 5x5 alignment pattern at every combination of row/col positions
    for row_pos in positions:
        for col_pos in positions:
            # skip if it overlaps with finder patterns (corners)
            # top-left, top-right, bottom-left
            if (row_pos < 9 and col_pos < 9) or \
               (row_pos < 9 and col_pos > size.value - 9) or \
               (row_pos > size.value - 9 and col_pos < 9):
                continue
            
            # draw 5x5 alignment pattern centered at (row_pos, col_pos)
            # outer 5x5 border
            for i in range(-2, 3):
                qr[row_pos - 2][col_pos + i].setValue(1)  # top
                qr[row_pos + 2][col_pos + i].setValue(1)  # bottom
                qr[row_pos + i][col_pos - 2].setValue(1)  # left
                qr[row_pos + i][col_pos + 2].setValue(1)  # right
            
            # center dot
            qr[row_pos][col_pos].setValue(1)
    
    return positions


# Set finder-like square figure at given position
def setSquareFigure(qr, initialPosx: int, initialPosy: int):
    # 7x7 finder-like square with 1-pixel border and 3x3 inner block
    for i in range(7):  # indices 0..6
        qr[initialPosx + i][initialPosy].setValue(1)
        qr[initialPosx][initialPosy + i].setValue(1)
        qr[initialPosx + i][initialPosy + 6].setValue(1)
        qr[initialPosx + 6][initialPosy + i].setValue(1)

    # fill inner 3x3 block at offsets 2..4
    for x in range(2, 5):
        for y in range(2, 5):
            qr[initialPosx + x][initialPosy + y].setValue(1)

# Set positions for the three finder-like squares
def setSquarePositions(qr, size: Version):
    firstPosX = 0
    firstPosY = 0
    secondPosX = size.value - 7
    secondPosY = 0
    thirdPosX = 0
    thirdPosY = size.value - 7

    setSquareFigure(qr, firstPosX, firstPosY)
    setSquareFigure(qr, secondPosX, secondPosY)
    setSquareFigure(qr, thirdPosX, thirdPosY)




# Generate the QR code matrix
def setInfoData(data: str, size: Version):
    qr = genQRBlanck(size)
    setSquarePositions(qr, size)
    AlignmentPatternPositions(size, qr)

    for i in range(size.value):
        for j in range(size.value):
            print(qr[i][j].getValue(), end=" ")
        print()

