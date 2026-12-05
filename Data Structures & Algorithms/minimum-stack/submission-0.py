class MinStack:

    def __init__(self):
        self.lst = list()

    def push(self, val: int) -> None:
        self.lst.append(val)
        return

    def pop(self) -> None:
        if self.lst:
            temp = self.lst.pop()
            return temp

    def top(self) -> int:
        if self.lst:
            return self.lst[-1]
        

    def getMin(self) -> int:
        if len(self.lst) > 0:
            return min(self.lst)
    