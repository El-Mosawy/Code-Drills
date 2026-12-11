class DynamicArray:
    
    def __init__(self, capacity: int):
        self.length = 0
        self.capacity = capacity
        self.data = [0]*capacity

    def get(self, i: int) -> int:
        return self.data[i]

    def set(self, i: int, n: int) -> None:
        if 0<=i<self.length:
            self.data[i] = n

    def pushback(self, n: int) -> None:
        if self.length==self.capacity:
            self.resize()
        self.length+=1
        self.set(self.length-1, n)
        

    def popback(self) -> int:
        x = self.data[self.length-1]
        self.length-=1
        return x

    def resize(self) -> None:
        self.capacity = self.capacity*2
        for i in range(self.capacity-self.length):
            self.data+=[0]

    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity