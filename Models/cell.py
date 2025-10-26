class Cell: 

    x: int 
    y: int
    value: int 
    ocuppied: bool 

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.value = 0  # default value is 0 (white/empty)
        self.ocuppied = False

    def setValue(self, value: int):
        self.value = value
        self.ocuppied = True

    def getValue(self):
        return self.value

    def getX(self):
        return self.x

    def getY(self):
        return self.y
