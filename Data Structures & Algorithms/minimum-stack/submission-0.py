class MinStack:

    def __init__(self):
        self.list = []
        self.minArr = []

    def push(self, val: int) -> None:
        self.list.append(val)
        if self.minArr:
            curMin = self.minArr[len(self.minArr)-1]
        else: curMin = val
        if val < curMin: self.minArr.append(val)
        else: self.minArr.append(curMin)

    def pop(self) -> None:
        self.list.pop()
        self.minArr.pop()

    def top(self) -> int:
        return self.list[len(self.list)-1]

    def getMin(self) -> int:
        return self.minArr[len(self.minArr)-1]
