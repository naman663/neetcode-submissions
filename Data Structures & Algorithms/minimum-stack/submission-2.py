class MinStack:

    def __init__(self):
        self.items = []
        self.min_items = []
        self.current_min = None

    def push(self, val: int) -> None:
        self.items.append(val) 
        if not self.min_items:
            self.min_items.append(val)
            self.current_min = val
        else:
            if val >= self.current_min:
                self.min_items.append(self.current_min)
            else:
                self.min_items.append(val)
                self.current_min = val

    def pop(self) -> None:
        while self.min_items[-1] == self.items[-1]:
            self.min_items.pop()

        return self.items.pop()

    def top(self) -> int:
        return self.items[-1]

    def getMin(self) -> int:
        return self.min_items[-1]
