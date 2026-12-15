class MinStack:

    def __init__(self):
        self.s1 = []
        self.s_min = []

    def push(self, val: int) -> None:
        self.s1.append(val)
        if not self.s_min:
            self.s_min.append(val)
        else:
            if self.s_min[-1] >= val:
                self.s_min.append(val)
            else:
                self.s_min.append(self.s_min[-1])

    def pop(self) -> None:
        self.s1.pop()
        self.s_min.pop()

    def top(self) -> int:
        return self.s1[-1]

    def getMin(self) -> int:
        return self.s_min[-1]
